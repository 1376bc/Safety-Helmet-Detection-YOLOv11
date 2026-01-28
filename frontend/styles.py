# frontend/styles.py

STYLESHEET = """
/* 全局背景 */
QMainWindow, QDialog {
    background-color: #1e1e2e;
    color: #cdd6f4;
}
QWidget {
    font-family: 'Segoe UI', 'Microsoft YaHei', sans-serif;
    font-size: 14px;
}

/* 左侧导航栏 */
QFrame#SideBar {
    background-color: #181825;
    border-right: 1px solid #313244;
}
QPushButton.nav-btn {
    background-color: transparent;
    border: none;
    color: #a6adc8;
    text-align: left;
    padding: 15px 20px;
    font-weight: bold;
    font-size: 16px;
}
QPushButton.nav-btn:hover {
    background-color: #313244;
    color: #89b4fa;
    border-left: 4px solid #89b4fa;
}
QPushButton.nav-btn:checked {
    background-color: #313244;
    color: #89b4fa;
    border-left: 4px solid #89b4fa;
}

/* 右侧控制面板卡片 */
QFrame#ControlPanel {
    background-color: #1e1e2e;
    border-left: 1px solid #313244;
}
QLabel#section_title {
    color: #89b4fa;
    font-weight: bold;
    font-size: 14px;
    margin-top: 10px;
    margin-bottom: 5px;
}

/* 按钮样式 */
QPushButton.action-btn {
    background-color: #313244;
    color: #cdd6f4;
    border-radius: 6px;
    padding: 8px;
    border: 1px solid #45475a;
    font-weight: bold;
}
QPushButton.action-btn:hover {
    background-color: #45475a;
    border-color: #585b70;
}
QPushButton.danger-btn {
    background-color: #f38ba8;
    color: #1e1e2e;
    border-radius: 6px;
    padding: 8px;
    font-weight: bold;
}
QPushButton.danger-btn:hover {
    background-color: #eba0ac;
}

/* 滑动条 */
QSlider::groove:horizontal {
    border: 1px solid #45475a;
    height: 6px;
    background: #313244;
    margin: 2px 0;
    border-radius: 3px;
}
QSlider::handle:horizontal {
    background: #89b4fa;
    border: 1px solid #89b4fa;
    width: 14px;
    height: 14px;
    margin: -5px 0;
    border-radius: 7px;
}

/* 文本框与输入框 */
QTextEdit, QLineEdit {
    background-color: #11111b;
    border: 1px solid #313244;
    color: #a6adc8;
    border-radius: 4px;
    padding: 8px;
}

/* 视频区域 */
QLabel#VideoScreen {
    background-color: #000000;
    border: 2px solid #313244;
    border-radius: 8px;
}
"""