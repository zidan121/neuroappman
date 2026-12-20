from PySide6.QtCore import Qt
from PySide6.QtWidgets import QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, QFrame, QLabel, QPushButton, QStackedWidget, QGridLayout, QProgressBar, QMessageBox
from app.system_info import get_system_snapshot, format_bytes
from app.software_center import SoftwareCenterWidget
from app.hardware_test import HardwareTestWidget

NAV_ITEMS = [('⌂', 'Dashboard'), ('▣', 'System Information'), ('◈', 'Software Center'), ('▤', 'Driver Center'), ('⌘', 'Hardware Test'), ('⚙', 'Maintenance'), ('⌁', 'Network Tools'), ('☷', 'Settings')]

class MetricCard(QFrame):
    def __init__(self, label, value, detail=''):
        super().__init__()
        self.setObjectName('card')
        layout = QVBoxLayout(self)
        layout.setContentsMargins(17, 15, 17, 15)
        layout.setSpacing(5)
        lbl = QLabel(label.upper()); lbl.setObjectName('metric_label')
        val = QLabel(value); val.setObjectName('metric_value')
        det = QLabel(detail); det.setObjectName('muted'); det.setWordWrap(True)
        layout.addWidget(lbl); layout.addWidget(val); layout.addWidget(det)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('NEURO APPMAN')
        self.resize(1280, 820)
        self.setMinimumSize(1024, 680)
        self.snapshot = get_system_snapshot()
        root = QWidget(); root.setObjectName('root'); self.setCentralWidget(root)
        main = QHBoxLayout(root); main.setContentsMargins(0, 0, 0, 0); main.setSpacing(0)
        main.addWidget(self._build_sidebar())
        content = QWidget(); content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(28, 24, 28, 24); content_layout.setSpacing(18)
        content_layout.addWidget(self._build_topbar())
        self.stack = QStackedWidget(); self.pages = {}
        for _, name in NAV_ITEMS:
            page = self._build_page(name); self.pages[name] = page; self.stack.addWidget(page)
        content_layout.addWidget(self.stack, 1); main.addWidget(content, 1)
        self.navigate('Dashboard')

    def _build_sidebar(self):
        side = QFrame(); side.setObjectName('sidebar'); side.setFixedWidth(228)
        layout = QVBoxLayout(side); layout.setContentsMargins(17, 23, 17, 18); layout.setSpacing(9)
        brand = QLabel('◈  NEURO'); brand.setObjectName('brand')
        sub = QLabel('A P P M A N   /   TECH TOOLKIT'); sub.setObjectName('brand_sub')
        layout.addWidget(brand); layout.addWidget(sub); layout.addSpacing(27)
        cap = QLabel('WORKSPACE'); cap.setObjectName('muted'); cap.setStyleSheet('font-size:10px; letter-spacing:1px; padding-left:8px;')
        layout.addWidget(cap); self.nav_buttons = {}
        for icon, name in NAV_ITEMS:
            btn = QPushButton(f'  {icon}    {name}'); btn.setObjectName('nav'); btn.setCursor(Qt.PointingHandCursor)
            btn.clicked.connect(lambda checked=False, n=name: self.navigate(n))
            self.nav_buttons[name] = btn; layout.addWidget(btn)
        layout.addStretch()
        offline = QLabel('●  OFFLINE-FIRST'); offline.setObjectName('chip'); layout.addWidget(offline)
        version = QLabel('NEURO APPMAN  •  v0.1.0'); version.setObjectName('muted'); version.setStyleSheet('font-size:10px;'); layout.addWidget(version)
        return side

    def _build_topbar(self):
        bar = QWidget(); row = QHBoxLayout(bar); row.setContentsMargins(0, 0, 0, 0)
        titlebox = QVBoxLayout(); self.page_title = QLabel('Dashboard'); self.page_title.setObjectName('page_title')
        subtitle = QLabel('Pusat kendali dan toolkit teknisi komputer'); subtitle.setObjectName('muted')
        titlebox.addWidget(self.page_title); titlebox.addWidget(subtitle); row.addLayout(titlebox); row.addStretch()
        status = QLabel('●  LOCAL MODE'); status.setObjectName('chip'); row.addWidget(status)
        return bar

    def _build_page(self, name):
        if name == 'Dashboard': return self._dashboard_page()
        if name == 'System Information': return self._system_page()
        if name == 'Software Center': return SoftwareCenterWidget(self)
        if name == 'Hardware Test': return HardwareTestWidget(self)
        return self._placeholder_page(name)

    def _dashboard_page(self):
        page = QWidget(); layout = QVBoxLayout(page); layout.setContentsMargins(0, 0, 0, 0); layout.setSpacing(17)
        hero = QFrame(); hero.setObjectName('hero'); h = QHBoxLayout(hero); h.setContentsMargins(24, 21, 24, 21)
        left = QVBoxLayout()
        eyebrow = QLabel('WELCOME TO YOUR TECHNICIAN WORKSPACE'); eyebrow.setStyleSheet('color:#83B9F5; font-size:10px; letter-spacing:1.5px; font-weight:700;')
        heading = QLabel('Everything your PC needs.'); heading.setStyleSheet('font-size:25px; font-weight:800; color:white;')
        desc = QLabel('Diagnose, manage, and maintain Windows from one portable workspace.'); desc.setObjectName('muted')
        left.addWidget(eyebrow); left.addWidget(heading); left.addWidget(desc); h.addLayout(left, 1)
        launch = QPushButton('View system  →'); launch.setObjectName('primary'); launch.clicked.connect(lambda: self.navigate('System Information')); h.addWidget(launch, 0, Qt.AlignVCenter)
        layout.addWidget(hero); grid = QGridLayout(); grid.setSpacing(13)
        ram = self.snapshot.get('ram_percent'); ram_text = f'{ram:.0f}%' if ram is not None else 'N/A'
        cards = [('OPERATING SYSTEM', self.snapshot['os'], self.snapshot['architecture']), ('PROCESSOR', f"{self.snapshot['cpu_cores']} logical cores", self.snapshot['processor'][:42]), ('MEMORY USAGE', ram_text, format_bytes(self.snapshot['ram_total'])), ('DEVICE NAME', self.snapshot['computer'], self.snapshot['machine'])]
        for i, (label, value, detail) in enumerate(cards): grid.addWidget(MetricCard(label, value, detail), i // 2, i % 2)
        layout.addLayout(grid); section = QLabel('Quick access'); section.setObjectName('section_title'); layout.addWidget(section)
        quick = QGridLayout(); quick.setSpacing(13)
        shortcuts = [('◈', 'Software Center', 'Install and organize applications'), ('⌘', 'Hardware Test', 'Check key PC components'), ('⚙', 'Maintenance', 'Keep Windows running smoothly'), ('⌁', 'Network Tools', 'Inspect local network status')]
        for i, (icon, title, desc_text) in enumerate(shortcuts):
            card = QPushButton(); card.setObjectName('shortcut'); card.setCursor(Qt.PointingHandCursor); card.setMinimumHeight(82)
            box = QVBoxLayout(card); box.setContentsMargins(16, 12, 16, 12); box.setSpacing(6)
            top = QLabel(icon + '   ' + title); top.setObjectName('shortcut_title')
            detail = QLabel(desc_text); detail.setObjectName('muted'); detail.setStyleSheet('font-size:11px;')
            box.addWidget(top); box.addWidget(detail); card.clicked.connect(lambda checked=False, n=title: self.navigate(n)); quick.addWidget(card, i // 2, i % 2)
        layout.addLayout(quick); layout.addStretch(); return page

    def _system_page(self):
        page = QWidget(); layout = QVBoxLayout(page); layout.setContentsMargins(0, 0, 0, 0); layout.setSpacing(14)
        row = QHBoxLayout(); intro = QLabel('Ringkasan perangkat keras dan sistem operasi yang terdeteksi.'); intro.setObjectName('muted')
        row.addWidget(intro); row.addStretch(); refresh = QPushButton('↻  Refresh'); refresh.setObjectName('primary'); refresh.clicked.connect(self.refresh_system); row.addWidget(refresh); layout.addLayout(row)
        self.system_details = QFrame(); self.system_details.setObjectName('card'); self.system_details_layout = QVBoxLayout(self.system_details)
        self.system_details_layout.setContentsMargins(20, 18, 20, 18); self._populate_system_details(); layout.addWidget(self.system_details); layout.addStretch(); return page

    def _populate_system_details(self):
        while self.system_details_layout.count():
            item = self.system_details_layout.takeAt(0)
            if item.widget(): item.widget().deleteLater()
        data = self.snapshot
        rows = [('Nama komputer', data['computer']), ('Sistem operasi', data['os']), ('Versi Windows / Kernel', data['version']), ('Arsitektur', data['architecture']), ('Processor', data['processor']), ('Logical CPU cores', str(data['cpu_cores'])), ('Total RAM', format_bytes(data['ram_total'])), ('RAM digunakan', format_bytes(data['ram_used']))]
        for label, value in rows:
            line = QHBoxLayout(); key = QLabel(label); key.setObjectName('muted')
            val = QLabel(value or 'Tidak tersedia'); val.setWordWrap(True); val.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
            line.addWidget(key, 1); line.addWidget(val, 2); self.system_details_layout.addLayout(line)
        if data['drives']:
            heading = QLabel('PENYIMPANAN'); heading.setStyleSheet('font-weight:700; color:#8FB8ED; padding-top:12px;'); self.system_details_layout.addWidget(heading)
            for drive in data['drives']:
                label = QLabel(f"{drive['device']}  •  {format_bytes(drive['used'])} / {format_bytes(drive['total'])}"); label.setObjectName('muted'); self.system_details_layout.addWidget(label)
                bar = QProgressBar(); bar.setTextVisible(False); bar.setValue(int(drive['percent'])); self.system_details_layout.addWidget(bar)

    def _placeholder_page(self, name):
        page = QWidget(); layout = QVBoxLayout(page); layout.setContentsMargins(0, 0, 0, 0)
        card = QFrame(); card.setObjectName('card'); inner = QVBoxLayout(card); inner.setContentsMargins(26, 25, 26, 25)
        title = QLabel(name); title.setObjectName('section_title')
        desc = QLabel('Modul ini disiapkan untuk fase pengembangan berikutnya.'); desc.setObjectName('muted'); desc.setWordWrap(True)
        status = QLabel('PLANNED MODULE  •  PHASE 2+'); status.setObjectName('chip')
        inner.addWidget(title); inner.addWidget(desc); inner.addSpacing(8); inner.addWidget(status, 0, Qt.AlignLeft); inner.addStretch()
        layout.addWidget(card); layout.addStretch(); return page

    def navigate(self, name):
        self.page_title.setText(name); self.stack.setCurrentWidget(self.pages[name])
        for key, btn in self.nav_buttons.items():
            btn.setProperty('active', key == name); btn.style().unpolish(btn); btn.style().polish(btn)

    def refresh_system(self):
        self.snapshot = get_system_snapshot(); self._populate_system_details()
        QMessageBox.information(self, 'NEURO APPMAN', 'Informasi sistem berhasil diperbarui.')