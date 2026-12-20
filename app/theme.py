APP_STYLESHEET = """
* { font-family: "Segoe UI"; }
QMainWindow, QWidget#root { background: #080D18; color: #EAF1FF; }
QWidget { color: #EAF1FF; }
QFrame#sidebar {
  background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #101D33, stop:0.55 #0C1628, stop:1 #09111F);
  border-right: 1px solid #203653;
}
QLabel#brand { font-size: 23px; font-weight: 900; letter-spacing: 1px; color: #FFFFFF; }
QLabel#brand_sub { color: #78A8E8; font-size: 9px; letter-spacing: 1.2px; }
QLabel#page_title { font-size: 26px; font-weight: 800; color: #F5F8FF; }
QLabel#muted { color: #91A8CA; }
QPushButton#nav {
  text-align: left; padding: 12px 14px; border: 1px solid transparent;
  border-radius: 11px; color: #9FB2D1; background: transparent; font-size: 13px;
}
QPushButton#nav:hover { background: #172A45; color: #FFFFFF; border: 1px solid #29496F; }
QPushButton#nav[active='true'] {
  background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #1B65B5, stop:1 #153A70);
  color: #FFFFFF; border: 1px solid #398CEB;
}
QFrame#card {
  background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #192D49, stop:1 #101D31);
  border: 1px solid #2A4568; border-radius: 17px;
}
QFrame#hero {
  background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #174A80, stop:0.55 #12345E, stop:1 #101F3D);
  border: 1px solid #367FC7; border-radius: 20px;
}
QLabel#metric_value { font-size: 24px; font-weight: 800; color: #FFFFFF; }
QLabel#metric_label { color: #93AED3; font-size: 10px; font-weight: 700; letter-spacing: 1px; }
QLabel#section_title { font-size: 16px; font-weight: 800; color: #EAF1FF; }
QLabel#chip {
  color: #8AF0C2; background: #12372F; border: 1px solid #24634E;
  border-radius: 9px; padding: 6px 10px; font-size: 10px; font-weight: 800;
}
QPushButton#primary {
  background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #2788EE, stop:1 #1558A8);
  border: 1px solid #58A8FF; border-radius: 10px; padding: 11px 17px;
  color: white; font-weight: 800;
}
QPushButton#primary:hover { background: #329AFF; }
QPushButton#shortcut {
  text-align: left; background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #192F4D, stop:1 #111F34);
  border: 1px solid #2B496D; border-radius: 14px; padding: 2px;
}
QPushButton#shortcut:hover { background: #1D3C61; border: 1px solid #4B9BF0; }
QPushButton#keycap { background: #142944; color: #C8D9F1; border: 1px solid #355477; border-radius: 6px; padding: 5px; font-size: 10px; font-weight: 700; }
QPushButton#keycap[pressed="true"] { background: #176BCC; color: white; border: 1px solid #79BDFF; }
QLabel#shortcut_title { color: #F4F8FF; font-size: 14px; font-weight: 800; }
QScrollArea { border: none; background: transparent; }
QProgressBar { background: #0A1322; border: 1px solid #253A57; border-radius: 5px; height: 8px; text-align: center; }
QProgressBar::chunk { background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #168BFF, stop:1 #58C8FF); border-radius: 4px; }
QLineEdit, QComboBox, QListWidget { background: #0D192B; border: 1px solid #2A4568; border-radius: 8px; padding: 8px; selection-background-color: #216FC1; }
QTableWidget { background: #0E1A2C; alternate-background-color: #12233A; gridline-color: #263E5D; border: 1px solid #263E5D; border-radius: 10px; }
QHeaderView::section { background: #172B46; color: #AFC7E9; border: none; padding: 8px; font-weight: 700; }
QMessageBox { background: #101D31; }
QToolTip { background: #172B46; color: #FFFFFF; border: 1px solid #398CEB; padding: 5px; }
"""