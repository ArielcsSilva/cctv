import sys
import cv2
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton, QVBoxLayout,
    QHBoxLayout, QFrame, QFileDialog
)
from PyQt6.QtGui import QPixmap, QImage
from PyQt6.QtCore import QTimer, Qt


class CCTVApp(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("CCTV Dashboard - Modelo A")
        self.setGeometry(200, 100, 1100, 650)

        self.setStyleSheet("""
            QWidget {
                background-color: #1e1e1e;
                color: white;
                font-family: Arial;
            }
            QPushButton {
                background-color: #2d2d2d;
                border: 1px solid #3c3c3c;
                padding: 10px;
                border-radius: 6px;
                font-size: 16px;
            }
            QPushButton:hover {
                background-color: #3a3a3a;
            }
            QFrame {
                background-color: #242424;
            }
        """)

        # --------- SIDEBAR ---------
        self.sidebar = QFrame()
        self.sidebar.setFixedWidth(200)

        self.btn_start = QPushButton("▶ Start")
        self.btn_stop = QPushButton("⏹ Stop")
        self.btn_load_file = QPushButton("📂 Abrir Vídeo")
        self.btn_config = QPushButton("⚙ Configurações")

        self.btn_start.clicked.connect(self.start_camera)
        self.btn_stop.clicked.connect(self.stop_camera)
        self.btn_load_file.clicked.connect(self.load_video_file)

        side_layout = QVBoxLayout()
        side_layout.addWidget(self.btn_start)
        side_layout.addWidget(self.btn_stop)
        side_layout.addSpacing(20)
        side_layout.addWidget(self.btn_load_file)
        side_layout.addSpacing(20)
        side_layout.addWidget(self.btn_config)
        side_layout.addStretch()

        self.sidebar.setLayout(side_layout)

        # --------- VIDEO AREA ---------
        self.video_label = QLabel("Feed da câmera aparecerá aqui")
        self.video_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.video_label.setStyleSheet("""
            QLabel {
                background-color: #000;
                border: 2px solid #3c3c3c;
            }
        """)

        # Layout principal
        main_layout = QHBoxLayout()
        main_layout.addWidget(self.sidebar)
        main_layout.addWidget(self.video_label, 1)

        self.setLayout(main_layout)

        # Timer para atualizar frames
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_frame)

        self.cap = None

    # -------------------------------
    #           FUNÇÕES
    # -------------------------------

    def start_camera(self):
        self.cap = cv2.VideoCapture(0)  # webcam
        self.timer.start(30)

    def stop_camera(self):
        if self.cap:
            self.cap.release()
        self.timer.stop()

    def load_video_file(self):
        file, _ = QFileDialog.getOpenFileName(self, "Escolher vídeo")
        if file:
            self.cap = cv2.VideoCapture(file)
            self.timer.start(30)

    def update_frame(self):
        if self.cap:
            ret, frame = self.cap.read()
            if ret:
                frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                h, w, ch = frame.shape
                img = QImage(frame.data, w, h, ch * w, QImage.Format.Format_RGB888)
                pix = QPixmap.fromImage(img)
                self.video_label.setPixmap(pix)
            else:
                self.timer.stop()

    # Ao fechar a janela
    def closeEvent(self, event):
        if self.cap:
            self.cap.release()
        event.accept()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = CCTVApp()
    window.show()
    sys.exit(app.exec())
