import cv2
import tkinter as tk
from tkinter import Label, Button
from PIL import Image, ImageTk
import threading

class CCTVApp:
    def __init__(self, root):
        self.root = root
        self.root.title("CCTV Software")
        self.root.geometry("800x600")
        self.root.configure(bg="#1e1e1e")

        self.running = False
        self.cap = None

        # Label para exibir o vídeo
        self.video_label = Label(self.root, bg="#000")
        self.video_label.pack(pady=20)

        # Botões
        self.start_button = Button(self.root, text="Start Camera", font=("Arial", 14),
                                   command=self.start_camera, bg="#2ecc71", fg="white")
        self.start_button.pack(pady=10)

        self.stop_button = Button(self.root, text="Stop Camera", font=("Arial", 14),
                                  command=self.stop_camera, bg="#e74c3c", fg="white")
        self.stop_button.pack(pady=10)

    # Iniciar vídeo
    def start_camera(self):
        if not self.running:
            self.running = True
            # Aqui você troca para RTSP depois
            self.cap = cv2.VideoCapture("sample.mp4")

            threading.Thread(target=self.update_frame).start()

    # Parar vídeo
    def stop_camera(self):
        self.running = False
        if self.cap:
            self.cap.release()

    # Atualizar imagem na interface
    def update_frame(self):
        while self.running:
            ret, frame = self.cap.read()
            if not ret:
                break

            frame = cv2.resize(frame, (640, 360))
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

            img = ImageTk.PhotoImage(Image.fromarray(frame))
            self.video_label.configure(image=img)
            self.video_label.image = img

        self.cap.release()

# Rodar interface
root = tk.Tk()
app = CCTVApp(root)
root.mainloop()
