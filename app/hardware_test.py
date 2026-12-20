"""Interactive, offline-first hardware checks for NEURO APPMAN."""
import platform
import subprocess

import psutil
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, QLabel, QPushButton,
    QFrame, QTabWidget, QMessageBox, QDialog
)

try:
    from PySide6.QtMultimedia import QMediaDevices
except Exception:
    QMediaDevices = None


class KeyCapturePanel(QFrame):
    def __init__(self, on_key):
        super().__init__()
        self.on_key = on_key
        self.setObjectName("card")
        self.setFocusPolicy(Qt.StrongFocus)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(18, 18, 18, 18)
        title = QLabel("AREA TES KEYBOARD")
        title.setObjectName("section_title")
        self.hint = QLabel("Klik area ini, lalu tekan tombol keyboard. Tekan Esc untuk menghapus indikator.")
        self.hint.setObjectName("muted")
        self.last_key = QLabel("Belum ada tombol ditekan")
        self.last_key.setObjectName("metric_value")
        self.last_key.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        layout.addWidget(self.hint)
        layout.addStretch()
        layout.addWidget(self.last_key)
        layout.addStretch()
        self.key_buttons = {}
        grid = QGridLayout()
        grid.setSpacing(5)
        rows = [
            ["ESC","1","2","3","4","5","6","7","8","9","0","-","=","BACK"],
            ["TAB","Q","W","E","R","T","Y","U","I","O","P","[","]","\\ "],
            ["CAPS","A","S","D","F","G","H","J","K","L",";","'","ENTER"],
            ["SHIFT","Z","X","C","V","B","N","M",",",".","/","SHIFT"],
            ["CTRL","WIN","ALT","SPACE","ALT","MENU","CTRL"],
        ]
        for r, row in enumerate(rows):
            c = 0
            for key in row:
                label = "SPACE" if key == "SPACE" else key.strip()
                button = QPushButton(label)
                button.setObjectName("keycap")
                button.setMinimumHeight(34)
                button.setFocusPolicy(Qt.NoFocus)
                if label == "SPACE":
                    grid.addWidget(button, r, c, 1, 4)
                    c += 4
                else:
                    grid.addWidget(button, r, c)
                    c += 1
                self.key_buttons[label] = button
        layout.addLayout(grid)

    def keyPressEvent(self, event):
        key = event.key()
        text = event.text()
        name = text.upper() if text and text.isprintable() else {
            Qt.Key_Escape: "ESC", Qt.Key_Space: "SPACE", Qt.Key_Return: "ENTER",
            Qt.Key_Enter: "ENTER", Qt.Key_Backspace: "BACK", Qt.Key_Tab: "TAB",
            Qt.Key_Shift: "SHIFT", Qt.Key_Control: "CTRL", Qt.Key_Alt: "ALT",
            Qt.Key_Left: "LEFT", Qt.Key_Right: "RIGHT", Qt.Key_Up: "UP",
            Qt.Key_Down: "DOWN", Qt.Key_CapsLock: "CAPS"
        }.get(key, event.key() and event.keyCombination().toString().upper())
        if key == Qt.Key_Escape:
            for button in self.key_buttons.values():
                button.setProperty("pressed", False)
                button.style().unpolish(button); button.style().polish(button)
            self.last_key.setText("Indikator direset")
        else:
            self.last_key.setText(f"Tombol terdeteksi: {name}")
            button = self.key_buttons.get(name)
            if button:
                button.setProperty("pressed", True)
                button.style().unpolish(button); button.style().polish(button)
        self.on_key(name)
        event.accept()


class ScreenPatternDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("NEURO APPMAN - Screen Test")
        self.setWindowFlags(Qt.Window | Qt.FramelessWindowHint)
        self.setStyleSheet("QDialog { background: #000000; }")
        self.setFocusPolicy(Qt.StrongFocus)
        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignCenter)
        self.label = QLabel("SCREEN TEST")
        self.label.setStyleSheet("color: white; font-size: 26px; font-weight: 800;")
        self.label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.label)
        row = QHBoxLayout()
        for name, color in [("White","#FFFFFF"),("Black","#000000"),("Red","#FF0000"),("Green","#00FF00"),("Blue","#0000FF")]:
            button = QPushButton(name)
            button.clicked.connect(lambda checked=False, n=name, c=color: self.set_pattern(n, c))
            row.addWidget(button)
        close = QPushButton("Close (Esc)")
        close.clicked.connect(self.close)
        row.addWidget(close)
        layout.addLayout(row)
        self.set_pattern("White", "#FFFFFF")

    def set_pattern(self, name, color):
        self.setStyleSheet(f"QDialog {{ background: {color}; }}")
        foreground = "#111111" if name in ("White", "Green") else "#FFFFFF"
        self.label.setText(f"{name.upper()}  •  Periksa dead pixel / warna layar")
        self.label.setStyleSheet(f"color: {foreground}; font-size: 24px; font-weight: 800;")
        for widget in self.findChildren(QPushButton):
            widget.setStyleSheet("background:#172B46;color:white;padding:8px;border:1px solid #7AADE8;border-radius:6px;")

    def keyPressEvent(self, event):
        if event.key() == Qt.Key_Escape:
            self.close()
        else:
            super().keyPressEvent(event)


class HardwareTestWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.key_count = 0
        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(14)
        intro = QLabel("Pemeriksaan interaktif perangkat. Hasil tes visual perlu dikonfirmasi oleh pengguna.")
        intro.setObjectName("muted")
        root.addWidget(intro)

        self.tabs = QTabWidget()
        root.addWidget(self.tabs, 1)
        self._build_keyboard_tab()
        self._build_display_tab()
        self._build_battery_tab()
        self._build_camera_audio_tab()

    def _build_keyboard_tab(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        self.key_status = QLabel("Tombol terdeteksi: 0")
        self.key_status.setObjectName("chip")
        self.keyboard = KeyCapturePanel(self._key_pressed)
        layout.addWidget(self.key_status, 0, Qt.AlignLeft)
        layout.addWidget(self.keyboard, 1)
        focus = QPushButton("Mulai tes keyboard")
        focus.setObjectName("primary")
        focus.clicked.connect(self.keyboard.setFocus)
        layout.addWidget(focus)
        self.tabs.addTab(page, "⌨ Keyboard")

    def _key_pressed(self, name):
        self.key_count += 1
        self.key_status.setText(f"Tombol terdeteksi: {self.key_count}  •  Terakhir: {name}")

    def _build_display_tab(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        card = QFrame(); card.setObjectName("card")
        box = QVBoxLayout(card)
        title = QLabel("Tes warna dan piksel layar"); title.setObjectName("section_title")
        desc = QLabel("Tampilkan warna solid untuk membantu melihat dead pixel, stuck pixel, dan ketidakmerataan warna. Tutup dengan Esc.")
        desc.setObjectName("muted"); desc.setWordWrap(True)
        start = QPushButton("Mulai tes layar fullscreen"); start.setObjectName("primary")
        start.clicked.connect(self._open_screen_test)
        box.addWidget(title); box.addWidget(desc); box.addSpacing(10); box.addWidget(start, 0, Qt.AlignLeft)
        layout.addWidget(card); layout.addStretch()
        self.tabs.addTab(page, "▣ Layar")

    def _open_screen_test(self):
        dialog = ScreenPatternDialog(self)
        dialog.showFullScreen()
        dialog.exec()

    def _build_battery_tab(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        card = QFrame(); card.setObjectName("card")
        self.battery_layout = QVBoxLayout(card)
        layout.addWidget(card); layout.addStretch()
        refresh = QPushButton("↻ Periksa ulang baterai"); refresh.setObjectName("primary")
        refresh.clicked.connect(self._refresh_battery)
        layout.insertWidget(0, refresh)
        self.tabs.addTab(page, "▰ Baterai")
        self._refresh_battery()

    def _refresh_battery(self):
        while self.battery_layout.count():
            item = self.battery_layout.takeAt(0)
            if item.widget(): item.widget().deleteLater()
        title = QLabel("Status baterai"); title.setObjectName("section_title")
        self.battery_layout.addWidget(title)
        battery = psutil.sensors_battery()
        if battery is None:
            text = "Baterai tidak terdeteksi. Ini normal pada PC desktop."
        else:
            state = "Terhubung ke charger" if battery.power_plugged else "Menggunakan baterai"
            remaining = "Tidak diketahui" if battery.secsleft < 0 else f"{battery.secsleft // 3600} jam {(battery.secsleft % 3600) // 60} menit"
            text = f"Kapasitas terlapor: {battery.percent:.0f}%\nStatus daya: {state}\nPerkiraan waktu tersisa: {remaining}\n\nCatatan: kesehatan/kapasitas desain baterai tidak tersedia melalui pemeriksaan standar ini."
        label = QLabel(text); label.setObjectName("muted"); label.setWordWrap(True)
        self.battery_layout.addWidget(label)

    def _build_camera_audio_tab(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        camera_card = QFrame(); camera_card.setObjectName("card")
        camera_box = QVBoxLayout(camera_card)
        camera_title = QLabel("Deteksi kamera"); camera_title.setObjectName("section_title")
        camera_btn = QPushButton("Deteksi perangkat kamera"); camera_btn.setObjectName("primary")
        self.camera_result = QLabel("Belum diperiksa"); self.camera_result.setObjectName("muted")
        camera_btn.clicked.connect(self._detect_cameras)
        camera_box.addWidget(camera_title); camera_box.addWidget(camera_btn); camera_box.addWidget(self.camera_result)
        audio_card = QFrame(); audio_card.setObjectName("card")
        audio_box = QVBoxLayout(audio_card)
        audio_title = QLabel("Tes speaker"); audio_title.setObjectName("section_title")
        audio_desc = QLabel("Putar nada uji singkat. Pastikan volume tidak terlalu tinggi.")
        audio_desc.setObjectName("muted")
        audio_btn = QPushButton("▶ Putar nada uji"); audio_btn.setObjectName("primary")
        audio_btn.clicked.connect(self._play_test_tone)
        audio_box.addWidget(audio_title); audio_box.addWidget(audio_desc); audio_box.addWidget(audio_btn)
        layout.addWidget(camera_card); layout.addWidget(audio_card); layout.addStretch()
        self.tabs.addTab(page, "◉ Kamera & Audio")

    def _detect_cameras(self):
        if QMediaDevices is None:
            self.camera_result.setText("Deteksi kamera tidak tersedia pada instalasi Qt ini.")
            return
        try:
            cameras = QMediaDevices.videoInputs()
            if not cameras:
                self.camera_result.setText("Tidak ada kamera terdeteksi oleh Windows/Qt.")
            else:
                self.camera_result.setText("Kamera terdeteksi:\n" + "\n".join(f"• {camera.description()}" for camera in cameras))
        except Exception as exc:
            self.camera_result.setText(f"Gagal mendeteksi kamera: {exc}")

    def _play_test_tone(self):
        try:
            if platform.system() == "Windows":
                import winsound
                winsound.Beep(880, 350)
                winsound.Beep(660, 350)
            else:
                from PySide6.QtWidgets import QApplication
                QApplication.beep()
            QMessageBox.information(self, "Tes speaker", "Nada uji sudah dikirim. Apakah suara terdengar dari speaker/headset?")
        except Exception as exc:
            QMessageBox.warning(self, "Tes speaker", f"Tidak dapat memutar nada uji: {exc}")
