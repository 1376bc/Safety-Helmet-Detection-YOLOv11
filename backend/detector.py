# backend/detector.py
import cv2
import time
import os
import datetime
import numpy as np
from PyQt6.QtCore import QThread, pyqtSignal
from ultralytics import YOLO


class DetectionThread(QThread):
    change_pixmap_signal = pyqtSignal(np.ndarray)
    stats_signal = pyqtSignal(int, int)
    log_signal = pyqtSignal(str)

    def __init__(self, model_path):
        super().__init__()
        self.model_path = model_path
        self._run_flag = True
        self.is_paused = False
        self.model = None

        self.input_source = '0'
        self.conf_thres = 0.5
        self.iou_thres = 0.45
        self.roi_points = []
        self.enable_roi = False

        self.save_dir = os.path.join("saved_data", "results")
        self.violation_dir = os.path.join("saved_data", "violations")
        os.makedirs(self.save_dir, exist_ok=True)
        os.makedirs(self.violation_dir, exist_ok=True)
        self.video_writer = None
        self.last_violation_time = 0

    def run(self):
        if self.model is None:
            try:
                self.log_signal.emit(f"Loading model: {self.model_path}...")
                self.model = YOLO(self.model_path)
                self.log_signal.emit("✅ Model loaded.")
            except Exception as e:
                self.log_signal.emit(f"❌ Failed to load model! {e}")
                return

        # 判断是否为图片
        is_image = False
        if isinstance(self.input_source, str) and self.input_source.lower().endswith(('.jpg', '.jpeg', '.png', '.bmp')):
            is_image = True
            self.log_signal.emit("📷 Image Mode")
            # 图片模式：读取一次
            frame_static = cv2.imread(self.input_source)
            if frame_static is None:
                self.log_signal.emit("❌ Failed to read image.")
                return
            cap = None
        else:
            # 视频/摄像头模式
            source = int(self.input_source) if self.input_source.isdigit() else self.input_source
            cap = cv2.VideoCapture(source)
            if not cap.isOpened():
                self.log_signal.emit(f"❌ Failed to open source: {source}")
                return

            # 准备录像
            w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
            h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
            fps = cap.get(cv2.CAP_PROP_FPS) or 25
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            save_path = os.path.join(self.save_dir, f"rec_{timestamp}.mp4")
            self.video_writer = cv2.VideoWriter(save_path, cv2.VideoWriter_fourcc(*'mp4v'), fps, (w, h))
            self.log_signal.emit(f"📼 Recording: {save_path}")

        while self._run_flag:
            if self.is_paused:
                self.msleep(100)
                continue

            # --- 获取帧 ---
            if is_image:
                # 图片模式：不断复制同一帧，允许实时调节参数
                frame = frame_static.copy()
                self.msleep(50)  # 降低CPU占用
            else:
                ret, frame = cap.read()
                if not ret:
                    self.log_signal.emit("End of stream.")
                    break

            # --- ROI 准备 ---
            pts = None
            if self.enable_roi and len(self.roi_points) > 2:
                pts = np.array(self.roi_points, np.int32).reshape((-1, 1, 2))
                cv2.polylines(frame, [pts], True, (0, 255, 255), 2)

            # --- 推理 ---
            try:
                results = self.model.predict(frame, conf=self.conf_thres, iou=self.iou_thres, classes=[0, 1],
                                             verbose=False)
            except:
                continue

            helmet_count = 0
            violation_count = 0
            is_violation_frame = False

            for box in results[0].boxes:
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                cls_id = int(box.cls[0])
                conf = float(box.conf[0])
                cx, cy = (x1 + x2) // 2, (y1 + y2) // 2

                if self.enable_roi and pts is not None:
                    if cv2.pointPolygonTest(pts, (cx, cy), False) < 0:
                        continue

                if cls_id == 1:
                    color = (0, 255, 0)
                    label = f"Helmet {conf:.2f}"
                    helmet_count += 1
                else:
                    color = (0, 0, 255)
                    label = f"NO HELMET {conf:.2f}"
                    violation_count += 1
                    is_violation_frame = True

                cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
                cv2.putText(frame, label, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)

            # --- 违规抓拍 (图片模式不抓拍，防止刷屏) ---
            if not is_image and is_violation_frame:
                curr_time = time.time()
                if curr_time - self.last_violation_time > 3.0:
                    v_name = os.path.join(self.violation_dir, f"vio_{int(curr_time)}.jpg")
                    try:
                        cv2.imwrite(v_name, frame)
                        self.log_signal.emit(f"⚠️ Captured: {v_name}")
                        self.last_violation_time = curr_time
                    except:
                        pass

            if self.video_writer:
                self.video_writer.write(frame)

            self.change_pixmap_signal.emit(frame)
            self.stats_signal.emit(helmet_count, violation_count)

        if cap: cap.release()
        if self.video_writer: self.video_writer.release()
        self.log_signal.emit("Stopped.")

    def stop(self):
        self._run_flag = False
        self.wait()