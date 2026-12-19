APP_STYLESHEET = '''
* { font-family: 'Segoe UI'; }
QMainWindow, QWidget#root { background: #080D18; color: #EAF1FF; }
QWidget { color: #EAF1FF; }
QFrame#sidebar { background: #0D1525; border-right: 1px solid #1D2A40; }
QLabel#brand { font-size: 22px; font-weight: 800; letter-spacing: 1px; color: #FFFFFF; }
QLabel#brand_sub { color: #6F91C4; font-size: 10px; letter-spacing: 2px; }
QLabel#page_title { font-size: 25px; font-weight: 750; color: #F5F8FF; }
QLabel#muted { color: #8FA4C7; }
QPushButton#nav { text-align: left; padding: 12px 14px; border: 1px solid transparent; border-radius: 11px; color: #9FB2D1; background: transparent; font-size: 13px; }
QPushButton#nav:hover { background: #15243A; color: #FFFFFF; }
QPushButton#nav[active='true'] { background: #164C91; color: #FFFFFF; border: 1px solid #2876D7; }
QFrame#card { background: #142238; border: 1px solid #263B59; border-radius: 17px; }
QFrame#hero { background: #12345E; border: 1px solid #2D6DB4; border-radius: 20px; }
QLabel#metric_value { font-size: 23px; font-weight: 750; color: #FFFFFF; }
QLabel#metric_label { color: #93A9CC; font-size: 11px; }
QLabel#section_title { font-size: 15px; font-weight: 700; color: #EAF1FF; }
QLabel#chip { color: #7FE2B5; background: #12372F; border: 1px solid #24634E; border-radius: 9px; padding: 5px 9px; font-size: 10px; font-weight: 700; }
QPushButton#primary { background: #176BCC; border: 1px solid #4C9EFF; border-radius: 10px; padding: 10px 16px; color: white; font-weight: 700; }
QPushButton#primary:hover { background: #2B91FF; }
QScrollArea { border: none; background: transparent; }
QProgressBar { background: #0A1322; border: 1px solid #253A57; border-radius: 5px; height: 8px; text-align: center; }
QProgressBar::chunk { background: #24A1FF; border-radius: 4px; }
'''