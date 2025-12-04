import cv2
import time
from os import mkdir
import win32gui
import win32con

# ===============================================================
try:
    mkdir('footages')
except FileExistsError:
    pass

# ============= função minimizar ===============================
def minimizeWindow():
    window = win32gui.GetForegroundWindow()
    win32gui.ShowWindow(window, win32con.SW_MINIMIZE)

# ============= função principal ===============================
def cctv():
    # 1) Em vez de usar webcam ou RTSP, vamos usar um vídeo
    video = cv2.VideoCapture("sample.mp4")  # coloque seu vídeo aqui

    if not video.isOpened():
        print("Erro: não consegui abrir o arquivo sample.mp4")
        return

    # Pega resolução do vídeo
    width = int(video.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(video.get(cv2.CAP_PROP_FRAME_HEIGHT))

    print("Video resolution is set to:", width, "X", height)
    print("--Help:  1. press ESC to exit\n2. press M to minimize window.")

    # Criar gravação
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    date_time = time.strftime("recording %H-%M -%d %m %y")
    output = cv2.VideoWriter('footages/' + date_time + '.mp4', fourcc, 20.0, (width, height))

    while True:
        check, frame = video.read()

        if not check:
            print("Vídeo terminou.")
            break

        # Adiciona informações na tela
        t = time.ctime()
        cv2.putText(frame, "Camera Simulada", (20, 20),
                    cv2.FONT_HERSHEY_DUPLEX, 0.6, (0, 0, 0), 2)
        cv2.putText(frame, t, (20, height - 20),
                    cv2.FONT_HERSHEY_DUPLEX, 0.5, (255, 255, 255), 1)

        cv2.imshow('CCTV simulated camera', frame)
        output.write(frame)

        key = cv2.waitKey(25)

        if key == 27:  # ESC
            print("Saindo e salvando vídeo.")
            break
        elif key == ord('m'):
            minimizeWindow()

    video.release()
    output.release()
    cv2.destroyAllWindows()


# ===================== início ===========================
print("*" * 80)
print(" " * 30 + "Welcome to CCTV software")
print("*" * 80)

ask = input("Do you want to start CCTV simulation?\n1. Yes\n2. No\n>>> ")

if ask == "1":
    cctv()
else:
    print("Bye!")
