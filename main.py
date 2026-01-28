# main.py
import sys
import os
import traceback
from PyQt6.QtWidgets import QApplication, QMessageBox, QDialog
from frontend.login_ui import ModernLogin
from frontend.main_ui import ModernMainWindow

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.append(BASE_DIR)
MODEL_PATH = os.path.join(BASE_DIR, 'best.pt')


def main():
    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)  # 关键：防止切换窗口时退出

    while True:
        # 1. 启动登录窗口
        login_window = ModernLogin()

        # 使用 exec() 阻塞执行，等待结果
        if login_window.exec() == QDialog.DialogCode.Accepted:
            # 获取登录的用户名（假设 LoginDialog 有个 current_user 属性或通过信号传递）
            # 由于之前用信号，这里需要稍微调整 LoginDialog 或直接获取输入框内容
            # 简单起见，修改 login_ui 里的 accept 逻辑，或者这里重新从 login_window 获取
            username = login_window.user.text()

            # 2. 启动主窗口
            try:
                main_window = ModernMainWindow(username, MODEL_PATH)
                main_window.show()

                # 监听注销信号
                # 这是一个 Hack：利用事件循环，当主窗口触发 logout_signal 时，关闭主窗口并继续外层 while 循环
                # 如果主窗口直接被关闭（点X），则 app.exec() 结束，我们需要判断是注销还是退出

                # 为了实现“注销重启”，我们可以在 ModernMainWindow 里加一个标志位
                main_window.is_logout = False

                # 连接信号：当点击退出账号时，设置标志位并关闭窗口
                def on_logout():
                    main_window.is_logout = True
                    main_window.close()

                main_window.logout_signal.connect(on_logout)

                app.exec()  # 进入主窗口事件循环

                if main_window.is_logout:
                    continue  # 重新进入 while 循环 -> 显示登录窗口
                else:
                    break  # 用户直接关掉了主窗口 -> 结束程序

            except Exception as e:
                print(f"Error: {e}")
                break
        else:
            # 用户在登录界面点击了取消或关闭
            break

    sys.exit(0)


if __name__ == "__main__":
    main()
