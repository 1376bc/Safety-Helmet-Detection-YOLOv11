# frontend/login_ui.py
from PyQt6.QtWidgets import (QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox, QHBoxLayout)
from PyQt6.QtCore import Qt, pyqtSignal
from backend.auth import AuthManager


# 【关键修改】这里必须继承 QDialog，而不是 QWidget
class ModernLogin(QDialog):
    # login_success_signal = pyqtSignal(str) # 不再需要信号，直接用 accept() 控制流程

    def __init__(self):
        super().__init__()
        self.auth = AuthManager()
        self.setWindowTitle("Access Control")
        self.setFixedSize(400, 500)

        # 移除问号按钮
        self.setWindowFlags(self.windowFlags() & ~Qt.WindowType.WindowContextHelpButtonHint)

        self.setStyleSheet("""
            QDialog { background-color: #1e1e2e; color: white; }
            QLabel#Title { font-size: 24px; font-weight: bold; color: #89b4fa; }
            QLineEdit { background-color: #313244; border: 1px solid #45475a; padding: 10px; border-radius: 5px; color: white; }
            QPushButton { background-color: #89b4fa; color: #1e1e2e; border-radius: 5px; font-weight: bold; font-size: 14px; padding: 10px;}
            QPushButton:hover { background-color: #b4befe; }
            QPushButton#FlatBtn { background-color: transparent; color: #a6adc8; border: none; }
            QPushButton#FlatBtn:hover { color: white; text-decoration: underline; }
        """)

        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(50, 50, 50, 50)
        layout.setSpacing(20)

        self.lbl_title = QLabel("Safety AI System")
        self.lbl_title.setObjectName("Title")
        self.lbl_title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.user = QLineEdit()
        self.user.setPlaceholderText("Username")
        self.pwd = QLineEdit()
        self.pwd.setPlaceholderText("Password")
        self.pwd.setEchoMode(QLineEdit.EchoMode.Password)

        self.btn_action = QPushButton("LOGIN")
        self.btn_action.clicked.connect(self.do_action)

        self.btn_switch = QPushButton("No account? Register")
        self.btn_switch.setObjectName("FlatBtn")
        self.btn_switch.clicked.connect(self.switch_mode)

        layout.addStretch()
        layout.addWidget(self.lbl_title)
        layout.addSpacing(30)
        layout.addWidget(self.user)
        layout.addWidget(self.pwd)
        layout.addSpacing(10)
        layout.addWidget(self.btn_action)
        layout.addWidget(self.btn_switch)
        layout.addStretch()
        self.setLayout(layout)

        self.is_register_mode = False

    def switch_mode(self):
        if not self.is_register_mode:
            self.is_register_mode = True
            self.lbl_title.setText("Create Account")
            self.btn_action.setText("REGISTER")
            self.btn_switch.setText("Back to Login")
        else:
            self.is_register_mode = False
            self.lbl_title.setText("Safety AI System")
            self.btn_action.setText("LOGIN")
            self.btn_switch.setText("No account? Register")

    def do_action(self):
        u = self.user.text()
        p = self.pwd.text()

        if self.is_register_mode:
            # --- 注册逻辑 ---
            success, msg = self.auth.register(u, p)
            if success:
                QMessageBox.information(self, "Success", msg)
                self.switch_mode()  # 注册成功后跳回登录页
            else:
                QMessageBox.warning(self, "Error", msg)
        else:
            # --- 登录逻辑 ---
            success, msg = self.auth.login(u, p)
            if success:
                # 【关键修改】登录成功，调用 accept()
                # 这会让 main.py 里的 exec() 返回 Accepted，从而进入主程序
                self.accept()
            else:
                QMessageBox.warning(self, "Error", msg)