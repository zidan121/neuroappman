import os
import re
import shutil
import sqlite3
import subprocess
import sys
import zipfile
from datetime import datetime
from pathlib import Path

from PySide6.QtCore import Qt
from app.offline_library import OfflineSoftwareWidget
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QFrame, QLabel, QPushButton,
    QLineEdit, QComboBox, QTableWidget, QTableWidgetItem, QHeaderView,
    QFileDialog, QMessageBox, QTabWidget, QAbstractItemView,
)


def app_root():
    if getattr(sys, 'frozen', False):
        return Path(sys.executable).resolve().parent
    return Path(__file__).resolve().parents[1]


class PackageStore:
    def __init__(self):
        # A mounted ISO is read-only. Frozen builds therefore keep the catalog
        # and imported packages in the user's writable LocalAppData directory.
        # Source/development runs keep data beside the project for easy testing.
        if getattr(sys, 'frozen', False):
            base = Path(os.environ.get('LOCALAPPDATA', Path.home() / 'AppData' / 'Local'))
            self.root = base / 'NEURO_APPMAN' / 'data' / 'software_center'
        else:
            self.root = app_root() / 'data' / 'software_center'
        self.installers = self.root / 'installers'
        self.portable = self.root / 'portable'
        self.database = self.root / 'software.db'
        self.installers.mkdir(parents=True, exist_ok=True)
        self.portable.mkdir(parents=True, exist_ok=True)
        self.connection = sqlite3.connect(self.database)
        self.connection.row_factory = sqlite3.Row
        self.connection.execute('''CREATE TABLE IF NOT EXISTS packages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT NOT NULL DEFAULT 'Other',
            kind TEXT NOT NULL,
            file_path TEXT NOT NULL,
            added_at TEXT NOT NULL
        )''')
        self.connection.commit()

    def list_packages(self, query='', category='All'):
        sql = 'SELECT * FROM packages WHERE name LIKE ?'
        params = [f'%{query}%']
        if category != 'All':
            sql += ' AND category = ?'
            params.append(category)
        sql += ' ORDER BY name COLLATE NOCASE'
        return self.connection.execute(sql, params).fetchall()

    def add_file(self, source, kind, category):
        source = Path(source)
        target_dir = self.portable if kind == 'Portable' else self.installers
        target = target_dir / source.name
        if target.exists():
            stem, suffix = source.stem, source.suffix
            index = 2
            while target.exists():
                target = target_dir / f'{stem}_{index}{suffix}'
                index += 1
        shutil.copy2(source, target)
        name = source.stem
        self.connection.execute(
            'INSERT INTO packages(name, category, kind, file_path, added_at) VALUES (?, ?, ?, ?, ?)',
            (name, category, kind, str(target), datetime.now().isoformat(timespec='seconds'))
        )
        self.connection.commit()

    def add_portable_zip(self, source, category):
        source = Path(source)
        folder_name = re.sub(r'[^A-Za-z0-9._ -]', '_', source.stem).strip() or 'PortableApp'
        target_dir = self.portable / folder_name
        index = 2
        while target_dir.exists():
            target_dir = self.portable / f'{folder_name}_{index}'
            index += 1
        target_dir.mkdir(parents=True)
        try:
            with zipfile.ZipFile(source) as archive:
                base = target_dir.resolve()
                for member in archive.infolist():
                    destination = (target_dir / member.filename).resolve()
                    if destination != base and base not in destination.parents:
                        raise ValueError('Arsip ZIP berisi jalur file yang tidak aman.')
                archive.extractall(target_dir)
        except Exception:
            shutil.rmtree(target_dir, ignore_errors=True)
            raise
        executables = list(target_dir.rglob('*.exe'))
        if not executables:
            shutil.rmtree(target_dir, ignore_errors=True)
            raise ValueError('Tidak ditemukan file EXE di dalam ZIP portable.')
        launcher = executables[0]
        name = source.stem
        self.connection.execute(
            'INSERT INTO packages(name, category, kind, file_path, added_at) VALUES (?, ?, ?, ?, ?)',
            (name, category, 'Portable', str(launcher), datetime.now().isoformat(timespec='seconds'))
        )
        self.connection.commit()

    def remove(self, package_id, delete_file=False):
        row = self.connection.execute('SELECT * FROM packages WHERE id = ?', (package_id,)).fetchone()
        if not row:
            return
        if delete_file:
            path = Path(row['file_path'])
            try:
                if path.is_dir():
                    shutil.rmtree(path)
                elif path.exists():
                    path.unlink()
                if row['kind'] == 'Portable' and path.parent != self.portable:
                    # ZIP imports are stored in their own subfolder.
                    try:
                        path.parent.rmdir()
                    except OSError:
                        pass
            except OSError as exc:
                raise OSError(f'Gagal menghapus file: {exc}') from exc
        self.connection.execute('DELETE FROM packages WHERE id = ?', (package_id,))
        self.connection.commit()

    def close(self):
        self.connection.close()


def installed_programs():
    if sys.platform != 'win32':
        return []
    import winreg
    results = {}
    locations = [
        (winreg.HKEY_LOCAL_MACHINE, r'SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall'),
        (winreg.HKEY_LOCAL_MACHINE, r'SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall'),
        (winreg.HKEY_CURRENT_USER, r'SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall'),
    ]
    for hive, key_path in locations:
        try:
            with winreg.OpenKey(hive, key_path) as root:
                count = winreg.QueryInfoKey(root)[0]
                for index in range(count):
                    try:
                        sub_name = winreg.EnumKey(root, index)
                        with winreg.OpenKey(root, sub_name) as sub:
                            name, _ = winreg.QueryValueEx(sub, 'DisplayName')
                            try:
                                version, _ = winreg.QueryValueEx(sub, 'DisplayVersion')
                            except OSError:
                                version = ''
                            if name and not str(name).startswith('KB') and 'Update for' not in str(name):
                                results[str(name).casefold()] = (str(name), str(version))
                    except OSError:
                        continue
        except OSError:
            continue
    return sorted(results.values(), key=lambda item: item[0].casefold())


class SoftwareCenterWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.store = PackageStore()
        self._build_ui()
        self.refresh_packages()

    def _build_ui(self):
        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(14)
        intro = QFrame(); intro.setObjectName('hero')
        hero_layout = QVBoxLayout(intro); hero_layout.setContentsMargins(20, 17, 20, 17)
        title = QLabel('Software Center'); title.setStyleSheet('font-size:20px;font-weight:800;color:white;')
        subtitle = QLabel('Kelola installer dan aplikasi portable dari penyimpanan lokal. Berfungsi tanpa koneksi internet.'); subtitle.setObjectName('muted'); subtitle.setWordWrap(True)
        hero_layout.addWidget(title); hero_layout.addWidget(subtitle); root.addWidget(intro)
        self.tabs = QTabWidget(); root.addWidget(self.tabs, 1)
        library = QWidget(); library_layout = QVBoxLayout(library); library_layout.setContentsMargins(8, 12, 8, 8); library_layout.setSpacing(10)
        controls = QHBoxLayout()
        self.search = QLineEdit(); self.search.setPlaceholderText('Cari nama aplikasi...'); self.search.textChanged.connect(self.refresh_packages)
        self.category = QComboBox(); self.category.addItems(['All', 'Utilities', 'Browser', 'Office', 'Security', 'Driver', 'Multimedia', 'Other']); self.category.currentTextChanged.connect(self.refresh_packages)
        controls.addWidget(self.search, 1); controls.addWidget(self.category)
        library_layout.addLayout(controls)
        self.package_table = QTableWidget(0, 4)
        self.package_table.setHorizontalHeaderLabels(['Nama aplikasi', 'Kategori', 'Jenis', 'Lokasi file'])
        self.package_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.Stretch)
        self.package_table.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeToContents)
        self.package_table.horizontalHeader().setSectionResizeMode(2, QHeaderView.ResizeToContents)
        self.package_table.horizontalHeader().setSectionResizeMode(3, QHeaderView.Stretch)
        self.package_table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.package_table.setSelectionMode(QAbstractItemView.SingleSelection)
        self.package_table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.package_table.doubleClicked.connect(self.launch_selected)
        library_layout.addWidget(self.package_table, 1)
        actions = QHBoxLayout()
        add_installer = QPushButton('+ Import Installer'); add_installer.setObjectName('primary'); add_installer.clicked.connect(self.import_installer)
        add_portable = QPushButton('+ Import Portable'); add_portable.setObjectName('primary'); add_portable.clicked.connect(self.import_portable)
        launch = QPushButton('▶ Jalankan'); launch.clicked.connect(self.launch_selected)
        remove = QPushButton('Hapus dari katalog'); remove.clicked.connect(self.remove_selected)
        actions.addWidget(add_installer); actions.addWidget(add_portable); actions.addStretch(); actions.addWidget(launch); actions.addWidget(remove)
        library_layout.addLayout(actions)
        self.tabs.addTab(library, 'Koleksi Lokal')
        self.offline_library = OfflineSoftwareWidget(self)
        self.tabs.addTab(self.offline_library, 'Installer ISO Offline')
        installed = QWidget(); installed_layout = QVBoxLayout(installed); installed_layout.setContentsMargins(8, 12, 8, 8)
        installed_bar = QHBoxLayout()
        note = QLabel('Daftar aplikasi terdeteksi dari Windows Registry (hanya baca).'); note.setObjectName('muted')
        refresh = QPushButton('↻ Refresh'); refresh.clicked.connect(self.refresh_installed)
        installed_bar.addWidget(note, 1); installed_bar.addWidget(refresh); installed_layout.addLayout(installed_bar)
        self.installed_table = QTableWidget(0, 2); self.installed_table.setHorizontalHeaderLabels(['Aplikasi terpasang', 'Versi'])
        self.installed_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.Stretch); self.installed_table.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeToContents)
        self.installed_table.setEditTriggers(QAbstractItemView.NoEditTriggers); installed_layout.addWidget(self.installed_table, 1)
        self.tabs.addTab(installed, 'Terpasang di Windows')
        self.refresh_installed()

    def refresh_packages(self, *_):
        rows = self.store.list_packages(self.search.text().strip(), self.category.currentText())
        self.package_table.setRowCount(0)
        for package in rows:
            row = self.package_table.rowCount(); self.package_table.insertRow(row)
            values = [package['name'], package['category'], package['kind'], package['file_path']]
            for col, value in enumerate(values):
                item = QTableWidgetItem(str(value))
                if col == 0: item.setData(Qt.UserRole, package['id'])
                self.package_table.setItem(row, col, item)

    def refresh_installed(self):
        self.installed_table.setRowCount(0)
        for name, version in installed_programs():
            row = self.installed_table.rowCount(); self.installed_table.insertRow(row)
            self.installed_table.setItem(row, 0, QTableWidgetItem(name))
            self.installed_table.setItem(row, 1, QTableWidgetItem(version or '-'))
        if sys.platform != 'win32':
            self.installed_table.setRowCount(1)
            self.installed_table.setItem(0, 0, QTableWidgetItem('Deteksi aplikasi terpasang hanya tersedia di Windows.'))

    def _category_choice(self):
        categories = ['Utilities', 'Browser', 'Office', 'Security', 'Driver', 'Multimedia', 'Other']
        from PySide6.QtWidgets import QInputDialog
        value, accepted = QInputDialog.getItem(self, 'Kategori aplikasi', 'Pilih kategori:', categories, 0, False)
        return value if accepted else None

    def import_installer(self):
        path, _ = QFileDialog.getOpenFileName(self, 'Pilih installer', '', 'Installer (*.exe *.msi);;Semua file (*.*)')
        if not path: return
        category = self._category_choice()
        if not category: return
        try:
            self.store.add_file(path, 'Installer', category)
            self.refresh_packages()
            QMessageBox.information(self, 'Software Center', 'Installer berhasil ditambahkan ke koleksi lokal.')
        except OSError as exc:
            QMessageBox.critical(self, 'Gagal mengimpor', str(exc))

    def import_portable(self):
        path, _ = QFileDialog.getOpenFileName(self, 'Pilih aplikasi portable', '', 'Portable (*.exe *.zip);;Semua file (*.*)')
        if not path: return
        category = self._category_choice()
        if not category: return
        try:
            if Path(path).suffix.lower() == '.zip':
                self.store.add_portable_zip(path, category)
            else:
                self.store.add_file(path, 'Portable', category)
            self.refresh_packages()
            QMessageBox.information(self, 'Software Center', 'Aplikasi portable berhasil ditambahkan.')
        except (OSError, ValueError, zipfile.BadZipFile) as exc:
            QMessageBox.critical(self, 'Gagal mengimpor', str(exc))

    def _selected_package(self):
        row = self.package_table.currentRow()
        if row < 0: return None
        item = self.package_table.item(row, 0)
        package_id = item.data(Qt.UserRole) if item else None
        if package_id is None: return None
        return self.store.connection.execute('SELECT * FROM packages WHERE id = ?', (package_id,)).fetchone()

    def launch_selected(self):
        package = self._selected_package()
        if not package:
            QMessageBox.warning(self, 'Software Center', 'Pilih aplikasi dari daftar terlebih dahulu.')
            return
        path = Path(package['file_path'])
        if not path.exists():
            QMessageBox.warning(self, 'File tidak ditemukan', f'File berikut tidak ditemukan:\n{path}')
            return
        if package['kind'] == 'Installer':
            answer = QMessageBox.question(self, 'Konfirmasi instalasi', f'Jalankan installer {package["name"]}?\n\nPastikan file berasal dari sumber tepercaya. Installer dapat mengubah sistem Windows.', QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
            if answer != QMessageBox.Yes: return
            try:
                if path.suffix.lower() == '.msi':
                    subprocess.Popen(['msiexec.exe', '/i', str(path)], shell=False)
                else:
                    os.startfile(str(path))
            except OSError as exc:
                QMessageBox.critical(self, 'Gagal menjalankan installer', str(exc))
        else:
            try:
                os.startfile(str(path))
            except OSError as exc:
                QMessageBox.critical(self, 'Gagal menjalankan aplikasi', str(exc))

    def remove_selected(self):
        package = self._selected_package()
        if not package:
            QMessageBox.warning(self, 'Software Center', 'Pilih aplikasi yang ingin dihapus dari katalog.')
            return
        answer = QMessageBox.question(self, 'Hapus katalog', 'Hapus entri aplikasi dari katalog? File sumber tidak ikut dihapus.', QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        if answer != QMessageBox.Yes: return
        try:
            self.store.remove(package['id'], delete_file=False)
            self.refresh_packages()
        except OSError as exc:
            QMessageBox.critical(self, 'Gagal menghapus', str(exc))

    def closeEvent(self, event):
        self.store.close()
        super().closeEvent(event)