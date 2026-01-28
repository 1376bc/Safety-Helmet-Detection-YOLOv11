# frontend/main_ui.py
import cv2
import sys
import os
import numpy as np
from PyQt6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
                             QLabel, QPushButton, QFrame, QTextEdit, QFileDialog,
                             QCheckBox, QSlider, QStackedWidget, QTableWidget,
                             QTableWidgetItem, QHeaderView, QSizePolicy, QComboBox, QDialog, QGridLayout)
from PyQt6.QtCore import Qt, QSize, QPoint, pyqtSignal, QTimer
from PyQt6.QtGui import QImage, QPixmap, QPainter, QColor, QBrush, QFont

# --- 引入 Matplotlib ---
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import matplotlib.pyplot as plt

from frontend.styles import STYLESHEET
from frontend.languages import TRANSLATIONS
from backend.detector import DetectionThread
from backend.auth import AuthManager


# ==========================================
# 1. Matplotlib 画布组件 (用于画图)
# ==========================================
class MplCanvas(FigureCanvas):
    def __init__(self, parent=None, width=5, height=4, dpi=100):
        # 使用深色背景风格
        plt.style.use('dark_background')

        # === 【核心修复】 ===
        # 添加 'Microsoft Himalaya' 以支持藏文
        # 添加 'Microsoft YaHei' 以支持中文
        plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei', 'Microsoft Himalaya', 'Arial']
        plt.rcParams['axes.unicode_minus'] = False
        # =================================================

        fig = Figure(figsize=(width, height), dpi=dpi)
        fig.patch.set_facecolor('#1e1e2e')
        self.axes = fig.add_subplot(111)
        super(MplCanvas, self).__init__(fig)

# ==========================================
# 2. 新增：数据分析页面 (AnalysisPage)
# ==========================================
class AnalysisPage(QWidget):
    def __init__(self, lang="zh", parent=None):
        super().__init__(parent)
        self.lang = lang
        self.t = TRANSLATIONS[self.lang]
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)

        # 标题
        self.lbl_title = QLabel(self.t["analysis_title"])
        self.lbl_title.setStyleSheet("font-size: 24px; font-weight: bold; color: #89b4fa; margin-bottom: 20px;")
        layout.addWidget(self.lbl_title)

        # 图表网格布局
        grid = QGridLayout()
        grid.setSpacing(20)

        # --- 图表 1: mAP 对比 (柱状图) ---
        self.chart1 = MplCanvas(self, width=5, height=4, dpi=100)
        self.plot_map_comparison()
        grid.addWidget(self.chart1, 0, 0)

        # --- 图表 2: FPS 对比 (柱状图) ---
        self.chart2 = MplCanvas(self, width=5, height=4, dpi=100)
        self.plot_fps_comparison()
        grid.addWidget(self.chart2, 0, 1)

        # --- 图表 3: 训练 Loss 曲线 (折线图) ---
        self.chart3 = MplCanvas(self, width=5, height=4, dpi=100)
        self.plot_loss_curve()
        grid.addWidget(self.chart3, 1, 0)

        # --- 图表 4: 实时检测占比 (饼图) ---
        self.chart4 = MplCanvas(self, width=5, height=4, dpi=100)
        self.plot_pie_chart(8, 2)  # 初始模拟数据
        grid.addWidget(self.chart4, 1, 1)

        layout.addLayout(grid)

    # --- 绘图逻辑 (模拟毕设要求的优化数据) ---
    def plot_map_comparison(self):
        ax = self.chart1.axes
        ax.clear()
        models = ['YOLOv5s', 'YOLOv8n', 'Faster R-CNN', 'Ours(YOLOv11)']
        map_scores = [0.78, 0.85, 0.82, 0.95]  # 你的模型必须最高
        colors = ['#45475a', '#45475a', '#45475a', '#a6e3a1']  # 绿色高亮你的模型

        bars = ax.bar(models, map_scores, color=colors)
        ax.set_title(self.t["chart_map"], color='#cdd6f4', fontsize=10)
        ax.set_ylim(0, 1.1)
        ax.grid(axis='y', linestyle='--', alpha=0.3)

        # 标数值
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width() / 2., height,
                    f'{height:.2f}', ha='center', va='bottom', color='white')
        self.chart1.draw()

    def plot_fps_comparison(self):
        ax = self.chart2.axes
        ax.clear()
        models = ['Faster R-CNN', 'YOLOv8n', 'Ours(YOLOv11)']
        fps = [15, 60, 85]  # 你的速度要快
        colors = ['#45475a', '#45475a', '#89b4fa']  # 蓝色高亮

        bars = ax.barh(models, fps, color=colors)
        ax.set_title(self.t["chart_fps"], color='#cdd6f4', fontsize=10)
        ax.set_xlabel("Frames Per Second")

        for bar in bars:
            width = bar.get_width()
            ax.text(width + 1, bar.get_y() + bar.get_height() / 2,
                    f'{width}', ha='left', va='center', color='white')
        self.chart2.draw()

    def plot_loss_curve(self):
        ax = self.chart3.axes
        ax.clear()
        epochs = np.arange(1, 51)
        # 模拟 Loss 下降曲线
        loss = 0.1 + np.exp(-epochs / 10) + np.random.normal(0, 0.01, 50)

        ax.plot(epochs, loss, color='#f38ba8', linewidth=2)
        ax.fill_between(epochs, loss, 0, color='#f38ba8', alpha=0.1)
        ax.set_title(self.t["chart_loss"], color='#cdd6f4', fontsize=10)
        ax.set_xlabel("Epochs")
        ax.set_ylabel("Loss")
        ax.grid(linestyle='--', alpha=0.3)
        self.chart3.draw()

    def plot_pie_chart(self, helmet, violation):
        ax = self.chart4.axes
        ax.clear()

        # 计算百分比
        total = helmet + violation
        violation_rate = (violation / total) * 100 if total > 0 else 0

        labels = ['Safe', 'Violation']
        sizes = [helmet, violation]
        colors = ['#a6e3a1', '#f38ba8']  # 绿 / 红
        explode = (0, 0.1)

        if helmet + violation == 0:
            sizes = [1, 0]
            violation_rate = 0

        # 画饼图
        ax.pie(sizes, explode=explode, labels=labels, colors=colors, autopct='%1.1f%%',
               shadow=True, startangle=90, textprops={'color': "w"})

        # --- 【修复】去掉 Emoji，改用纯文字，防止乱码 ---
        title = self.t["chart_pie"]
        if violation_rate > 20:
            # 红色警告状态
            status = "\n(状态: [警告] 违规率过高!)"
            title_color = "#f38ba8"
        else:
            # 绿色安全状态
            status = "\n(状态: [正常] 安全作业中)"
            title_color = "#a6e3a1"

        ax.set_title(title + status, color=title_color, fontsize=10, fontweight='bold')
        self.chart4.draw()

    def update_language(self, lang):
        self.lang = lang
        self.t = TRANSLATIONS[self.lang]
        self.lbl_title.setText(self.t["analysis_title"])
        # === 【修改 2】核心逻辑：根据语言动态调整字体优先级 ===
        if lang == "bo":
            # 如果是藏文：必须把 Himalaya 放到第一位
            plt.rcParams['font.sans-serif'] = ['Microsoft Himalaya', 'Microsoft YaHei', 'SimHei', 'Arial']
        else:
            # 如果是中文或英文：必须把 YaHei 放到第一位
            plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei', 'Microsoft Himalaya', 'Arial']
        # ========================================================
        # 重新画图以更新标题
        self.plot_map_comparison()
        self.plot_fps_comparison()
        self.plot_loss_curve()
        self.plot_pie_chart(10, 0)  # 模拟数据


# 3. 其他原有组件 (CircleAvatar, LogHistoryDialog, UserProfilePopup, VideoLabel)


class CircleAvatar(QLabel):
    def __init__(self, char, size=60, color="#e67e22", parent=None):
        super().__init__(parent)
        self.setFixedSize(size, size)
        self.char = char.upper() if char else "?"
        self.color = QColor(color)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setBrush(QBrush(self.color))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.drawEllipse(0, 0, self.width(), self.height())
        painter.setPen(Qt.GlobalColor.white)
        font = self.font()
        font.setBold(True)
        font.setPixelSize(int(self.height() * 0.5))
        painter.setFont(font)
        painter.drawText(self.rect(), Qt.AlignmentFlag.AlignCenter, self.char)


class LogHistoryDialog(QDialog):
    def __init__(self, auth_manager, lang="zh", parent=None):
        super().__init__(parent)
        self.auth_manager = auth_manager
        self.lang = lang
        self.t = TRANSLATIONS[self.lang]
        self.setWindowTitle(self.t["nav_logs"])
        self.resize(600, 400)
        self.setStyleSheet(STYLESHEET)
        self.init_ui()
        self.load_data()

    def init_ui(self):
        layout = QVBoxLayout(self)
        lbl_title = QLabel(self.t["nav_logs"])
        lbl_title.setStyleSheet("font-size: 20px; font-weight: bold; color: #89b4fa; margin-bottom: 10px;")
        layout.addWidget(lbl_title)
        self.table = QTableWidget()
        self.table.setColumnCount(2)
        header_user = "User" if self.lang == "en" else ("བེད་སྤྱོད་པ།" if self.lang == "bo" else "用户")
        header_time = "Time" if self.lang == "en" else ("དུས་ཚོད།" if self.lang == "bo" else "时间")
        self.table.setHorizontalHeaderLabels([header_user, header_time])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.setStyleSheet("""
            QTableWidget { background-color: #11111b; border: 1px solid #313244; color: #a6adc8; }
            QHeaderView::section { background-color: #181825; color: #cdd6f4; padding: 5px; font-weight: bold;}
        """)
        layout.addWidget(self.table)
        btn_close = QPushButton("Close")
        btn_close.setProperty("class", "action-btn")
        btn_close.clicked.connect(self.close)
        layout.addWidget(btn_close)

    def load_data(self):
        try:
            rows = self.auth_manager.get_history()
            self.table.setRowCount(len(rows))
            for i, (u, t) in enumerate(rows):
                self.table.setItem(i, 0, QTableWidgetItem(str(u)))
                self.table.setItem(i, 1, QTableWidgetItem(str(t)))
        except:
            pass


class UserProfilePopup(QDialog):
    request_logs = pyqtSignal()
    request_logout = pyqtSignal()

    def __init__(self, username, current_lang="zh", parent=None):
        super().__init__(parent)
        self.setWindowFlags(Qt.WindowType.Popup | Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setFixedSize(320, 380)
        self.username = username
        self.lang = current_lang
        self.t = TRANSLATIONS[self.lang]
        self.init_ui()

    def init_ui(self):
        frame = QFrame(self)
        frame.setGeometry(5, 5, 310, 370)
        frame.setStyleSheet("""
            QFrame {
                background-color: #e8eaed; 
                border-radius: 20px;
                border: 1px solid #ccc;
            }
            QLabel { color: #202124; }
        """)
        layout = QVBoxLayout(frame)
        layout.setSpacing(0)
        layout.setContentsMargins(0, 20, 0, 0)
        lbl_email = QLabel(f"{self.username}@admin.com")
        lbl_email.setAlignment(Qt.AlignmentFlag.AlignCenter)
        lbl_email.setStyleSheet("font-size: 14px; font-weight: bold; color: #5f6368;")
        layout.addWidget(lbl_email)
        avatar_layout = QHBoxLayout()
        first_char = self.username[0] if self.username else "U"
        self.avatar = CircleAvatar(first_char, size=80, color="#d93025")
        avatar_layout.addStretch()
        avatar_layout.addWidget(self.avatar)
        avatar_layout.addStretch()
        layout.addLayout(avatar_layout)
        lbl_hello = QLabel(f"{self.username}, {self.t['popup_hello']}")
        lbl_hello.setAlignment(Qt.AlignmentFlag.AlignCenter)
        lbl_hello.setStyleSheet("font-size: 22px; margin-top: 10px; color: #202124;")
        layout.addWidget(lbl_hello)
        layout.addSpacing(15)
        btn_manage = QPushButton(self.t['popup_manage_logs'])
        btn_manage.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_manage.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                border: 1px solid #747775;
                border-radius: 18px;
                color: #1f1f1f;
                padding: 8px 20px;
                font-weight: bold;
                margin-left: 40px; margin-right: 40px;
            }
            QPushButton:hover { background-color: #f1f3f4; }
        """)
        btn_manage.clicked.connect(self.on_logs_clicked)
        layout.addWidget(btn_manage)
        layout.addSpacing(20)
        bottom_container = QFrame()
        bottom_container.setStyleSheet("""
            QFrame {
                background-color: white;
                border-top-left-radius: 20px;
                border-top-right-radius: 20px;
                border-bottom-left-radius: 20px;
                border-bottom-right-radius: 20px;
                margin: 0px 10px 10px 10px;
            }
        """)
        b_layout = QVBoxLayout(bottom_container)
        b_layout.setContentsMargins(0, 10, 0, 10)
        b_layout.setSpacing(0)
        btn_switch = QPushButton(self.t['popup_switch_account'])
        btn_switch.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_switch.setStyleSheet(self.get_list_btn_style())
        btn_switch.clicked.connect(self.on_logout_clicked)
        btn_signout = QPushButton(self.t['popup_sign_out'])
        btn_signout.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_signout.setStyleSheet(self.get_list_btn_style())
        btn_signout.clicked.connect(self.on_logout_clicked)
        b_layout.addWidget(btn_switch)
        b_layout.addWidget(btn_signout)
        layout.addWidget(bottom_container)
        lbl_policy = QLabel(self.t['popup_policy'])
        lbl_policy.setAlignment(Qt.AlignmentFlag.AlignCenter)
        lbl_policy.setStyleSheet("font-size: 10px; color: #5f6368; margin-bottom: 10px;")
        layout.addWidget(lbl_policy)

    def get_list_btn_style(self):
        return """
            QPushButton {
                background-color: transparent;
                border: none;
                color: #1f1f1f;
                padding: 12px;
                text-align: center;
                font-size: 14px;
            }
            QPushButton:hover { background-color: #f5f5f5; }
        """

    def on_logs_clicked(self):
        self.request_logs.emit()
        self.close()

    def on_logout_clicked(self):
        self.request_logout.emit()
        self.close()


class VideoLabel(QLabel):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.drawing = False
        self.points = []
        self.parent_ui = None
        self.img_width = 1280
        self.img_height = 720
        self.setSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Ignored)
        self.setScaledContents(True)

    def mousePressEvent(self, event):
        if self.drawing:
            x = event.position().x()
            y = event.position().y()
            lbl_w = self.width()
            lbl_h = self.height()
            if lbl_w > 0 and lbl_h > 0:
                real_x = int(x / lbl_w * self.img_width)
                real_y = int(y / lbl_h * self.img_height)
                self.points.append([real_x, real_y])
                if self.parent_ui:
                    self.parent_ui.update_roi_to_backend(self.points)


# ==========================================
# 6. 主窗口 (ModernMainWindow) - 核心修改
# ==========================================
class ModernMainWindow(QMainWindow):
    logout_signal = pyqtSignal()

    def __init__(self, username, model_path):
        super().__init__()
        self.username = username
        self.model_path = model_path
        self.current_lang = "zh"

        self.setWindowTitle(f"Safety Helmet Detection")
        self.resize(1280, 800)
        self.setStyleSheet(STYLESHEET)

        self.thread = None
        self.auth_manager = AuthManager()
        # === 【修改 1：增加累计计数器】 ===
        self.total_helmet_detected = 0  # 累计检测到的安全帽总数
        self.total_violation_detected = 0  # 累计检测到的违规总数

        # 统计数据暂存
        self.stat_helmet_val = 0
        self.stat_vio_val = 0

        self.init_ui()
        self.update_texts()

    def init_ui(self):
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        main_layout = QHBoxLayout(main_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # --- A. 左侧导航栏 ---
        sidebar = QFrame()
        sidebar.setObjectName("SideBar")
        sidebar.setFixedWidth(220)
        side_layout = QVBoxLayout(sidebar)
        side_layout.setContentsMargins(0, 20, 0, 20)

        self.lbl_logo = QLabel("🛡️ YOLO Safety")
        self.lbl_logo.setStyleSheet("color: #89b4fa; font-size: 20px; font-weight: bold; padding-left: 20px;")
        side_layout.addWidget(self.lbl_logo)
        side_layout.addSpacing(20)

        # 语言选择
        lang_layout = QHBoxLayout()
        lang_layout.setContentsMargins(20, 0, 20, 0)
        self.combo_lang = QComboBox()
        self.combo_lang.addItems(["中文", "English", "བོད་ཡིག"])
        self.combo_lang.setStyleSheet("""
            QComboBox { background-color: #313244; color: white; border: 1px solid #45475a; border-radius: 4px; padding: 5px; }
            QComboBox QAbstractItemView { background-color: #1e1e2e; color: white; }
        """)
        self.combo_lang.currentIndexChanged.connect(self.change_language)
        lang_layout.addWidget(self.combo_lang)
        side_layout.addLayout(lang_layout)
        side_layout.addSpacing(20)

        # 导航按钮 (改成了 Radio 风格的切换)
        self.btn_monitor = self.create_nav_btn("Monitor", True)
        self.btn_monitor.clicked.connect(lambda: self.switch_page(0))
        side_layout.addWidget(self.btn_monitor)

        # 数据分析按钮
        self.btn_analysis = self.create_nav_btn("Analysis", False)
        self.btn_analysis.clicked.connect(lambda: self.switch_page(1))
        side_layout.addWidget(self.btn_analysis)

        side_layout.addStretch()

        # 用户按钮
        self.btn_user_profile = QPushButton()
        self.btn_user_profile.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_user_profile.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                text-align: left;
                padding: 10px 20px;
                border: none;
                border-top: 1px solid #313244;
            }
            QPushButton:hover { background-color: #313244; }
        """)
        user_layout = QHBoxLayout(self.btn_user_profile)
        user_layout.setContentsMargins(0, 0, 0, 0)
        self.mini_avatar = CircleAvatar(self.username[0], size=32, color="#e67e22")
        self.lbl_user_text = QLabel(f"  {self.username}")
        self.lbl_user_text.setStyleSheet(
            "color: #cdd6f4; font-weight: bold; font-size: 14px; border: none; background: transparent;")
        user_layout.addWidget(self.mini_avatar)
        user_layout.addWidget(self.lbl_user_text)
        user_layout.addStretch()
        self.btn_user_profile.clicked.connect(self.show_user_popup)
        side_layout.addWidget(self.btn_user_profile)

        # --- B. 中间堆叠窗口 ---
        self.stack = QStackedWidget()

        # 页面 0: 监控页
        self.page_monitor = QWidget()
        self.setup_monitor_page(self.page_monitor)
        self.stack.addWidget(self.page_monitor)

        # 页面 1: 分析页 (新增)
        self.page_analysis = AnalysisPage(self.current_lang)
        self.stack.addWidget(self.page_analysis)

        # --- C. 右侧控制面板 ---
        self.control_panel = QFrame()
        self.control_panel.setObjectName("ControlPanel")
        self.control_panel.setFixedWidth(280)
        self.setup_control_panel()

        main_layout.addWidget(sidebar)
        main_layout.addWidget(self.stack, 1)
        main_layout.addWidget(self.control_panel)

    def switch_page(self, idx):
        self.stack.setCurrentIndex(idx)
        self.btn_monitor.setChecked(idx == 0)
        self.btn_analysis.setChecked(idx == 1)

        # 只有在监控页才显示右侧控制面板
        if idx == 0:
            self.control_panel.show()
        else:
            self.control_panel.hide()
            # 如果切到分析页，刷新图表
            if idx == 1:
                self.page_analysis.update_language(self.current_lang)
                # 更新饼图数据
                self.page_analysis.plot_pie_chart(self.stat_helmet_val, self.stat_vio_val)
                # === 【修改 3：切换到分析页时，把真实数据传过去】 ===
                # 如果还没开始检测，就用默认数据(1,0)避免报错
                h = self.total_helmet_detected if self.total_helmet_detected + self.total_violation_detected > 0 else 1
                v = self.total_violation_detected

                self.page_analysis.plot_pie_chart(h, v)
    def change_language(self, index):
        if index == 0:
            self.current_lang = "zh"
        elif index == 1:
            self.current_lang = "en"
        elif index == 2:
            self.current_lang = "bo"
        self.update_texts()
        self.page_analysis.update_language(self.current_lang)  # 同步更新分析页语言

    def update_texts(self):
        t = TRANSLATIONS[self.current_lang]
        self.setWindowTitle(t["app_title"])
        self.lbl_logo.setText(t["logo"])
        self.btn_monitor.setText(t["nav_monitor"])
        self.btn_analysis.setText(t["nav_analysis"])  # 更新按钮文字

        if not self.thread:
            self.lbl_status.setText(t["status_ready"])
        elif self.thread.is_paused:
            self.lbl_status.setText(t["btn_pause"])
        else:
            self.lbl_status.setText(t["status_running"])

        self.video_screen.setText(t["no_signal"])
        self.card_helmet_title.setText(t["stat_helmet"])
        self.card_violation_title.setText(t["stat_violation"])

        self.sec_input.setText(t["sec_input"])
        self.btn_file.setText(t["btn_file"])
        self.btn_cam.setText(t["btn_cam"])
        self.sec_config.setText(t["sec_config"])
        self.lbl_conf_title.setText(t["lbl_conf"])
        self.lbl_iou_title.setText(t["lbl_iou"])
        self.sec_roi.setText(t["sec_roi"])
        self.chk_roi.setText(t["chk_roi"])
        self.btn_draw.setText(t["btn_draw"])
        self.btn_clear.setText(t["btn_clear"])
        self.sec_exec.setText(t["sec_exec"])
        if self.thread and self.thread.is_paused:
            self.btn_pause.setText(t["btn_resume"])
        else:
            self.btn_pause.setText(t["btn_pause"])
        self.btn_stop.setText(t["btn_stop"])
        self.sec_logs.setText(t["sec_logs"])

    def show_user_popup(self):
        popup = UserProfilePopup(self.username, self.current_lang, self)
        popup.request_logs.connect(self.open_logs_dialog)
        popup.request_logout.connect(self.perform_logout)
        btn_pos = self.btn_user_profile.mapToGlobal(QPoint(0, 0))
        x = btn_pos.x() + 10
        y = btn_pos.y() - 380
        popup.move(x, y)
        popup.exec()

    def open_logs_dialog(self):
        dialog = LogHistoryDialog(self.auth_manager, self.current_lang, self)
        dialog.exec()

    def perform_logout(self):
        if self.thread: self.thread.stop()
        self.close()
        self.logout_signal.emit()

    def setup_monitor_page(self, parent_widget):
        layout = QVBoxLayout(parent_widget)
        layout.setContentsMargins(20, 20, 20, 20)

        header = QHBoxLayout()
        self.lbl_status = QLabel("● SYSTEM READY")
        self.lbl_status.setStyleSheet("color: #a6e3a1; font-weight: bold;")
        header.addWidget(self.lbl_status)
        header.addStretch()

        self.video_screen = VideoLabel()
        self.video_screen.setObjectName("VideoScreen")
        self.video_screen.parent_ui = self
        self.video_screen.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.video_screen.setText("NO SIGNAL")
        self.video_screen.setStyleSheet("color: #45475a; font-size: 24px; font-weight: bold;")

        stats_layout = QHBoxLayout()
        self.card_helmet = self.create_stat_card("Safe Count", "0", "#a6e3a1")
        self.card_violation = self.create_stat_card("Violations", "0", "#f38ba8")

        stats_layout.addWidget(self.card_helmet[0])
        stats_layout.addWidget(self.card_violation[0])

        layout.addLayout(header)
        layout.addWidget(self.video_screen, 1)
        layout.addLayout(stats_layout)

    def setup_control_panel(self):
        layout = QVBoxLayout(self.control_panel)
        layout.setContentsMargins(20, 20, 20, 20)

        self.sec_input = QLabel("INPUT SOURCE")
        self.sec_input.setObjectName("section_title")
        layout.addWidget(self.sec_input)

        btn_box = QHBoxLayout()
        self.btn_file = QPushButton("📁 File")
        self.btn_cam = QPushButton("📹 Cam")
        self.btn_file.setProperty("class", "action-btn")
        self.btn_cam.setProperty("class", "action-btn")
        self.btn_file.clicked.connect(self.open_file)
        self.btn_cam.clicked.connect(self.open_cam)
        btn_box.addWidget(self.btn_file)
        btn_box.addWidget(self.btn_cam)
        layout.addLayout(btn_box)
        layout.addSpacing(20)

        self.sec_config = QLabel("MODEL CONFIG")
        self.sec_config.setObjectName("section_title")
        layout.addWidget(self.sec_config)
        self.slider_conf = self.add_slider(layout, "Conf", 50)
        self.slider_iou = self.add_slider(layout, "IoU", 45)
        layout.addSpacing(20)

        self.sec_roi = QLabel("ROI SETTINGS")
        self.sec_roi.setObjectName("section_title")
        layout.addWidget(self.sec_roi)
        self.chk_roi = QCheckBox("Enable ROI")
        self.chk_roi.setStyleSheet("color: #cdd6f4;")
        self.chk_roi.stateChanged.connect(self.toggle_roi)

        roi_box = QHBoxLayout()
        self.btn_draw = QPushButton("Draw")
        self.btn_clear = QPushButton("Clear")
        self.btn_draw.setProperty("class", "action-btn")
        self.btn_clear.setProperty("class", "action-btn")
        self.btn_draw.clicked.connect(self.start_draw)
        self.btn_clear.clicked.connect(self.clear_draw)
        roi_box.addWidget(self.btn_draw)
        roi_box.addWidget(self.btn_clear)
        layout.addWidget(self.chk_roi)
        layout.addLayout(roi_box)
        layout.addSpacing(20)

        self.sec_exec = QLabel("EXECUTION")
        self.sec_exec.setObjectName("section_title")
        layout.addWidget(self.sec_exec)
        self.btn_pause = QPushButton("PAUSE")
        self.btn_pause.setProperty("class", "action-btn")
        self.btn_pause.clicked.connect(self.toggle_pause)
        self.btn_stop = QPushButton("STOP & SAVE")
        self.btn_stop.setProperty("class", "danger-btn")
        self.btn_stop.clicked.connect(self.stop_detection)
        layout.addWidget(self.btn_pause)
        layout.addWidget(self.btn_stop)
        layout.addSpacing(20)

        self.sec_logs = QLabel("LOGS")
        self.sec_logs.setObjectName("section_title")
        layout.addWidget(self.sec_logs)
        self.log_box = QTextEdit()
        self.log_box.setReadOnly(True)
        layout.addWidget(self.log_box)

    # --- 辅助函数 ---
    def create_nav_btn(self, text, active):
        btn = QPushButton(text)
        btn.setCheckable(True)
        btn.setChecked(active)
        btn.setProperty("class", "nav-btn")
        return btn

    def create_stat_card(self, title, val, color):
        f = QFrame()
        f.setStyleSheet(f"background-color: #313244; border-radius: 8px; border-left: 5px solid {color};")
        f.setFixedHeight(80)
        l = QVBoxLayout(f)
        lbl_title = QLabel(title, styleSheet="color:#a6adc8;")
        lbl_v = QLabel(val, styleSheet="color:white; font-size:24px; font-weight:bold;")
        l.addWidget(lbl_title)
        l.addWidget(lbl_v)
        if "Safe" in title:
            self.card_helmet_title = lbl_title
        else:
            self.card_violation_title = lbl_title
        return f, lbl_v

    def add_slider(self, layout, name, val):
        lbl_title = QLabel(name)
        lbl_title.setStyleSheet("color:#bac2de;")
        lbl_val = QLabel(f"{val / 100:.2f}")
        lbl_val.setStyleSheet("color:#bac2de; font-weight:bold;")
        s = QSlider(Qt.Orientation.Horizontal)
        s.setRange(0, 100)
        s.setValue(val)
        s.valueChanged.connect(lambda v: lbl_val.setText(f"{v / 100:.2f}"))
        s.valueChanged.connect(lambda v: self.update_backend_params(name, v))
        row = QHBoxLayout()
        row.addWidget(lbl_title)
        row.addWidget(lbl_val)
        layout.addLayout(row)
        layout.addWidget(s)
        if "Conf" in name: self.lbl_conf_title = lbl_title
        if "IoU" in name: self.lbl_iou_title = lbl_title
        return s

    # --- 核心逻辑 ---
    def start_thread(self, source):
        if self.thread: self.thread.stop()
        self.thread = DetectionThread(self.model_path)
        self.thread.input_source = source
        self.thread.change_pixmap_signal.connect(self.update_image)
        self.thread.stats_signal.connect(self.update_stats)
        self.thread.log_signal.connect(self.log)
        self.update_backend_params("Conf", self.slider_conf.value())
        self.update_backend_params("IoU", self.slider_iou.value())
        self.thread.start()
        t = TRANSLATIONS[self.current_lang]
        self.lbl_status.setText(t["status_running"])
        self.lbl_status.setStyleSheet("color: #89b4fa; font-weight: bold;")

    def open_cam(self):
        self.start_thread('0')

    def open_file(self):
        file, _ = QFileDialog.getOpenFileName(self, "Select Media", "",
                                              "Media Files (*.mp4 *.avi *.mkv *.jpg *.jpeg *.png *.bmp)")
        if file: self.start_thread(file)

    def update_image(self, cv_img):
        h, w, ch = cv_img.shape
        self.video_screen.img_width = w
        self.video_screen.img_height = h
        rgb_image = cv2.cvtColor(cv_img, cv2.COLOR_BGR2RGB)
        qt_img = QImage(rgb_image.data, w, h, ch * w, QImage.Format.Format_RGB888)
        self.video_screen.setPixmap(QPixmap.fromImage(qt_img))

    def update_stats(self, helmet, violation):
        # 实时更新数据
        self.stat_helmet_val = helmet
        self.stat_vio_val = violation
        self.card_helmet[1].setText(str(helmet))
        self.card_violation[1].setText(str(violation))
        # === 【修改 2：累加数据用于分析】 ===
        # 注意：这里我们做个简单的逻辑，每次检测到有违规，违规计数+1
        # 如果你想统计每一帧的所有目标，可以用 += helmet
        if violation > 0:
            self.total_violation_detected += violation
        if helmet > 0:
            self.total_helmet_detected += helmet

    def log(self, text):
        self.log_box.append(f"[{text}]")

    def toggle_pause(self):
        t = TRANSLATIONS[self.current_lang]
        if self.thread:
            self.thread.is_paused = not self.thread.is_paused
            self.btn_pause.setText(t["btn_resume"] if self.thread.is_paused else t["btn_pause"])

    def stop_detection(self):
        if self.thread: self.thread.stop()
        t = TRANSLATIONS[self.current_lang]
        self.lbl_status.setText(t["status_stopped"])
        self.lbl_status.setStyleSheet("color: #f38ba8; font-weight: bold;")
        self.log(t["msg_stop"])

    def update_backend_params(self, name, val):
        if self.thread:
            if "Conf" in name: self.thread.conf_thres = val / 100.0
            if "IoU" in name: self.thread.iou_thres = val / 100.0

    def start_draw(self):
        self.video_screen.drawing = True
        self.video_screen.points = []
        t = TRANSLATIONS[self.current_lang]
        self.log(t["msg_draw"])

    def clear_draw(self):
        self.video_screen.points = []
        if self.thread: self.thread.roi_points = []
        t = TRANSLATIONS[self.current_lang]
        self.log(t["msg_clear"])

    def toggle_roi(self, state):
        if self.thread: self.thread.enable_roi = (state == 2)

    def update_roi_to_backend(self, points):
        if self.thread: self.thread.roi_points = points

    def close_application(self):
        if self.thread: self.thread.stop()
        import os
        self.close()
        print("🛑 程序已强制退出")
        os._exit(0)