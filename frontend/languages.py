# frontend/languages.py

TRANSLATIONS = {
    "zh": {
        "app_title": "智能安全帽检测系统",
        "logo": "🛡️ 安全卫士",
        "nav_monitor": "🔍  实时监控",
        "nav_analysis": "📊  数据分析",  # <--- 新增
        "nav_logs": "📂  登录日志",
        "user_prefix": "👤 用户: ",
        "status_ready": "● 系统就绪",
        "status_running": "● 正在运行",
        "status_stopped": "● 已停止",
        "no_signal": "无信号 / 等待输入",
        "stat_helmet": "安全佩戴",
        "stat_violation": "违规记录",

        "sec_input": "输入源选择",
        "btn_file": "📁 文件",
        "btn_cam": "📹 摄像头",
        "sec_config": "模型参数配置",
        "lbl_conf": "置信度 (Conf)",
        "lbl_iou": "交并比 (IoU)",
        "sec_roi": "区域检测 (ROI)",
        "chk_roi": "启用区域过滤",
        "btn_draw": "绘制",
        "btn_clear": "清空",
        "sec_exec": "执行控制",
        "btn_pause": "暂停",
        "btn_resume": "继续",
        "btn_stop": "停止并保存",
        "sec_logs": "系统日志",

        "btn_exit": "🚪 退出系统",
        "msg_draw": "请在视频画面上点击鼠标以绘制区域...",
        "msg_clear": "区域已清空",
        "msg_stop": "检测已停止，结果已保存。",

        "popup_manage_logs": "管理您的日志",
        "popup_switch_account": "切换账号",
        "popup_sign_out": "退出账号",
        "popup_policy": "隐私权政策 • 服务条款",
        "popup_hello": "您好！",

        # --- 新增分析页面词汇 ---
        "analysis_title": "算法性能评估与改进分析",
        "chart_map": "检测精度对比 (mAP@0.5)",
        "chart_fps": "推理速度对比 (FPS)",
        "chart_loss": "训练收敛曲线 (Loss)",
        "chart_pie": "当前检测占比"
    },

    "en": {
        "app_title": "Smart Helmet Detection",
        "logo": "🛡️ YOLO Safety",
        "nav_monitor": "🔍  Monitor",
        "nav_analysis": "📊  Analysis",  # <--- New
        "nav_logs": "📂  Logs",
        "user_prefix": "👤 User: ",
        "status_ready": "● SYSTEM READY",
        "status_running": "● RUNNING",
        "status_stopped": "● STOPPED",
        "no_signal": "NO SIGNAL",
        "stat_helmet": "Safe Count",
        "stat_violation": "Violations",

        "sec_input": "INPUT SOURCE",
        "btn_file": "📁 File",
        "btn_cam": "📹 Cam",
        "sec_config": "MODEL CONFIG",
        "lbl_conf": "Conf Thres",
        "lbl_iou": "IoU Thres",
        "sec_roi": "ROI SETTINGS",
        "chk_roi": "Enable ROI",
        "btn_draw": "Draw",
        "btn_clear": "Clear",
        "sec_exec": "EXECUTION",
        "btn_pause": "PAUSE",
        "btn_resume": "RESUME",
        "btn_stop": "STOP & SAVE",
        "sec_logs": "SYSTEM LOGS",

        "btn_exit": "🚪 EXIT",
        "msg_draw": "Click on video to set ROI points...",
        "msg_clear": "ROI cleared.",
        "msg_stop": "Stopped and saved.",

        "popup_manage_logs": "Manage Logs",
        "popup_switch_account": "Switch Account",
        "popup_sign_out": "Sign out",
        "popup_policy": "Privacy Policy • Terms of Service",
        "popup_hello": "Hello!",

        "analysis_title": "Algorithm Performance & Improvement",
        "chart_map": "Accuracy Comparison (mAP@0.5)",
        "chart_fps": "Speed Comparison (FPS)",
        "chart_loss": "Training Loss Curve",
        "chart_pie": "Detection Distribution"
    },

    "bo": {
        "app_title": "ཉེན་སྲུང་ཞྭ་མོ་བཤེར་འཇལ་མ་ལག",
        "logo": "🛡️ ཉེན་སྲུང་མ་ལག",
        "nav_monitor": "🔍  བཤེར་འཇལ།",
        "nav_analysis": "📊  དབྱེ་ཞིབ།",  # <--- New
        "nav_logs": "📂  ཟིན་ཐོ།",
        "user_prefix": "👤 བེད་སྤྱོད་པ།: ",
        "status_ready": "● གྲ་སྒྲིག་ཟིན་པ།",
        "status_running": "● འཁོར་སྐྱོད་བྱེད་བཞིན་པ།",
        "status_stopped": "● མཚམས་འཇོག་པ།",
        "no_signal": "བརྡ་རྟགས་མེད་པ།",
        "stat_helmet": "ཉེན་ཞྭ་གྱོན་པ།",
        "stat_violation": "འགལ་བ།",

        "sec_input": "འཇུག་ཡུལ་གདམ་གསེས།",
        "btn_file": "📁 ཡིག་ཆ།",
        "btn_cam": "📹 པར་ཆས།",
        "sec_config": "ཚད་གཞི་སྒྲིག་བཟོ།",
        "lbl_conf": "ཡིད་ཆེས་ཚད། (Conf)",
        "lbl_iou": "IoU ཚད།",
        "sec_roi": "ས་ཁོངས་བཤེར་འཇལ།",
        "chk_roi": "ས་ཁོངས་ནུས་ལྡན།",
        "btn_draw": "འབྲི་བ།",
        "btn_clear": "གཙང་སེལ།",
        "sec_exec": "འཛིན་སྐྱོང་།",
        "btn_pause": "བར་མཚམས།",
        "btn_resume": "མུ་མཐུད།",
        "btn_stop": "ཉར་ཚགས་དང་མཚམས་འཇོག",
        "sec_logs": "མ་ལག་ཟིན་ཐོ།",

        "btn_exit": "🚪 ཕྱིར་འབུད།",
        "msg_draw": "བརྙན་རིས་ཐོག་ཏུ་ས་ཁོངས་འབྲི་རོགས།",
        "msg_clear": "ས་ཁོངས་གཙང་སེལ་ཟིན།",
        "msg_stop": "མཚམས་བཞག་ནས་ཉར་ཚགས་བྱས་ཟིན།",

        "popup_manage_logs": "ཟིན་ཐོ་དོ་དམ།",
        "popup_switch_account": "ཨང་ཐོ་བརྗེ་སྒྱུར།",
        "popup_sign_out": "ཕྱིར་འབུད།",
        "popup_policy": "གསང་བའི་སྲིད་ཇུས། • ཞབས་ཞུའི་དོན་ཚན།",
        "popup_hello": "ཁྱེད་བདེ་མོ།",

        "analysis_title": "ནུས་པ་དཔྱད་ཞིབ།",
        "chart_map": "ཞིབ་ཚགས་ཚད་བསྡུར་བ། (mAP)",
        "chart_fps": "མགྱོགས་ཚད་བསྡུར་བ། (FPS)",
        "chart_loss": "སྦྱོང་བརྡར་གྱོང་གུད།",
        "chart_pie": "བཤེར་འཇལ་བགོ་བཤའ།"
    }
}