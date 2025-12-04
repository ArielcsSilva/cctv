import cv2
import base64
import asyncio
import websockets

async def stream_rtsp(websocket):
    cap = cv2.VideoCapture("../assets/sample.mp4")


    if not cap.isOpened():
        print("Erro ao abrir câmera RTSP")
        return

    while True:
        ret, frame = cap.read()
        if not ret:
            continue

        _, buffer = cv2.imencode(".jpg", frame)
        jpg_as_text = base64.b64encode(buffer).decode()

        await websocket.send(jpg_as_text)
        await asyncio.sleep(0.03)  # 30 FPS

async def main():
    async with websockets.serve(stream_rtsp, "localhost", 8765):
        print("Servidor de vídeo iniciado em ws://localhost:8765")
        await asyncio.Future()

asyncio.run(main())
