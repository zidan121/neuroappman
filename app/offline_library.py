import os
import subprocess
import sys
from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QTableWidget,
    QTableWidgetItem, QHeaderView, QMessageBox, QFileDialog, QFrame,
)


SOFTWARE_CATALOG = [
    ("Google Chrome", "Browser", ("chrome", "googlechrome")),
    ("Mozilla Firefox", "Browser", ("firefox", "mozilla")),
    ("7-Zip", "Utilities", ("7zip", "7-zip")),
    ("WinRAR", "Utilities", ("winrar", "rar")),
    ("GOM Player", "Multimedia", ("gomplayer", "gom player", "gomplayerglobal")),
    ("Zoom Workplace", "Communication", ("zoom", "zoomworkplace")),
    ("Adobe Acrobat Reader", "PDF", ("acrobat", "adobereader", "reader")),
]


def iso_software_directory() -> Path:
    """Return the Software directory beside the mounted App folder or source tree."""
    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent.parent / "Software"
    return Path(__file__).resolve().parents[1] / "Software"


class OfflineSoftwareWidget(QWidget):
    """Offline installer library that reads packages directly from the mounted ISO."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.software_dir = iso_software_directory()
        self.matches = []
        self._build_ui()
        self.scan_packages()

    def _build_ui(self):
        root = QVBoxLayout(self)
        root.setContentsMargins(8, 12, 8, 8)
        root.setSpacing(12)

        banner = QFrame()
        banner.setObjectName("hero")
        banner_layout = QVBoxLayout(banner)
        banner_layout.setContentsMargins(18, 15, 18, 15)
        title = QLabel("Offline Software Library")
        title.setStyleSheet("font-size:18px;font-weight:800;color:white;")
        subtitle = QLabel(
            "Installer dibaca langsung dari folder Software pada ISO. "
            "Tidak membutuhkan internet dan tidak menyalin file ke komputer."
        )
        subtitle.setObjectName("muted")
        subtitle.setWordWrap(True)
        banner_layout.addWidget(title)
        banner_layout.addWidget(subtitle)
        root.addWidget(banner)

        toolbar = QHBoxLayout()
        self.location_label = QLabel(str(self.software_dir))
        self.location_label.setObjectName("muted")
        self.location_label.setWordWrap(True)
        scan = QPushButton("↻  Pindai ulang")
        scan.setObjectName("primary")
        scan.clicked.connect(self.scan_packages)
        choose = QPushButton("Pilih folder")
        choose.clicked.connect(self.choose_folder)
        toolbar.addWidget(self.location_label, 1)
        toolbar.addWidget(scan)
        toolbar.addWidget(choose)
        root.addLayout(toolbar)

        self.table = QTableWidget(0, 4)
        self.table.setHorizontalHeaderLabels(
            ["Software", "Kategori", "Status", "Installer ditemukan"]
        )
        self.table.horizontalHeader().setSectionResizeMode(0, QHeaderView.Stretch)
        self.table.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeToContents)
        self.table.horizontalHeader().setSectionResizeMode(2, QHeaderView.ResizeToContents)
        self.table.horizontalHeader().setSectionResizeMode(3, QHeaderView.Stretch)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setSelectionMode(QTableWidget.SingleSelection)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.doubleClicked.connect(self.install_selected)
        root.addWidget(self.table, 1)

        actions = QHBoxLayout()
        self.summary = QLabel("0 installer ditemukan")
        self.summary.setObjectName("muted")
        install = QPushButton("▶  Instal software terpilih")
        install.setObjectName("primary")
        install.clicked.connect(self.install_selected)
        actions.addWidget(self.summary, 1)
        actions.addWidget(install)
        root.addLayout(actions)

        note = QLabel(
            "Catatan: file EXE/MSI dijalankan dengan wizard resminya. "
            "Periksa penerbit dan sumber installer sebelum menyetujui instalasi."
        )
        note.setObjectName("muted")
        note.setWordWrap(True)
        root.addWidget(note)

    def choose_folder(self):
        folder = QFileDialog.getExistingDirectory(
            self, "Pilih folder Software offline", str(self.software_dir)
        )
        if folder:
            self.software_dir = Path(folder)
            self.location_label.setText(str(self.software_dir))
            self.scan_packages()

    @staticmethod
    def _matches_product(path: Path, aliases) -> bool:
        haystack = (str(path.parent) + " " + path.name).casefold()
        normalized = haystack.replace("-", "").replace("_", "").replace(" ", "")
        return any(
            alias.casefold() in haystack
            or alias.casefold().replace("-", "").replace("_", "").replace(" ", "") in normalized
            for alias in aliases
        )

    def scan_packages(self):
        self.table.setRowCount(0)
        self.matches = []
        files = []
        if self.software_dir.is_dir():
            files = [
                path for path in self.software_dir.rglob("*")
                if path.is_file() and path.suffix.casefold() in (".exe", ".msi")
            ]

        for name, category, aliases in SOFTWARE_CATALOG:
            candidates = [p for p in files if self._matches_product(p, aliases)]
            chosen = candidates[0] if candidates else None
            row = self.table.rowCount()
            self.table.insertRow(row)
            status = "TERSEDIA" if chosen else "BELUM ADA"
            values = [name, category, status, str(chosen) if chosen else "Letakkan installer di folder Software"]
            for column, value in enumerate(values):
                item = QTableWidgetItem(value)
                if column == 0:
                    item.setData(Qt.UserRole, str(chosen) if chosen else "")
                self.table.setItem(row, column, item)
            self.matches.append(chosen)

        available = sum(1 for item in self.matches if item)
        self.summary.setText(
            f"{available} dari {len(SOFTWARE_CATALOG)} installer tersedia  •  "
            f"{len(files)} file EXE/MSI terdeteksi"
        )

    def install_selected(self):
        row = self.table.currentRow()
        if row < 0:
            QMessageBox.information(self, "Offline Software", "Pilih software yang ingin diinstal.")
            return
        path_text = self.table.item(row, 0).data(Qt.UserRole)
        if not path_text:
            QMessageBox.warning(
                self, "Installer belum tersedia",
                "Installer untuk software ini belum dimasukkan ke folder Software pada ISO."
            )
            return
        installer = Path(path_text)
        if not installer.is_file():
            QMessageBox.warning(self, "File tidak ditemukan", f"Installer tidak ditemukan:\n{installer}")
            self.scan_packages()
            return

        product = self.table.item(row, 0).text()
        answer = QMessageBox.question(
            self,
            "Konfirmasi instalasi",
            f"Jalankan installer {product}?\n\n{installer}\n\n"
            "Pastikan file berasal dari sumber resmi/tepercaya. "
            "Installer dapat meminta hak administrator dan mengubah Windows.",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No,
        )
        if answer != QMessageBox.Yes:
            return

        try:
            if installer.suffix.casefold() == ".msi":
                subprocess.Popen(["msiexec.exe", "/i", str(installer)], shell=False)
            elif sys.platform == "win32":
                os.startfile(str(installer))
            else:
                QMessageBox.warning(self, "Platform tidak didukung", "Instalasi hanya didukung di Windows.")
                return
        except OSError as exc:
            QMessageBox.critical(self, "Gagal menjalankan installer", str(exc))
