from fastapi import FastAPI, WebSocket
import cv2, base64, numpy as np
from datetime import datetime
import asyncio
from fastapi.staticfiles import StaticFiles
from vision_engine import VisionEngine
from schemas import StudentTelemetry

app = FastAPI()
app.mount("/student", StaticFiles(directory="static/student", html=True), name="student")
app.mount("/teacher", StaticFiles(directory="static/teacher", html=True), name="teacher")
engine = VisionEngine()

teacher_clients = []

@app.get("/")
def health():
    return {"status": "SuperVision backend running"}

# -------------------------------
# Teacher WebSocket
# -------------------------------
@app.websocket("/ws/teacher")
async def teacher_ws(ws: WebSocket):
    await ws.accept()
    teacher_clients.append(ws)
    print("Teacher connected | total:", len(teacher_clients))

    try:
        while True:
            await asyncio.sleep(60)
    except Exception as e:
        print("Teacher disconnected", e)
        teacher_clients.remove(ws)

# -------------------------------
# Student WebSocket
# -------------------------------
@app.websocket("/ws/student")
async def student_ws(ws: WebSocket):
    await ws.accept()
    print("🎓 Student connected")

    try:
        while True:
            data = await ws.receive_text()
            print("Frame received from student")

            img_bytes = base64.b64decode(data.split(",")[1])
            frame = cv2.imdecode(
                np.frombuffer(img_bytes, np.uint8),
                cv2.IMREAD_COLOR
            )

            raw = engine.analyze(frame)
            print("Vision analyzed:", raw)

            status = (
                "PROCTOR_ALERT" if raw["alert"]
                else "CONFUSED" if raw["emotion"] == "confused"
                else "FOCUSED"
            )

            telemetry = StudentTelemetry(
                timestamp=datetime.utcnow(),
                faces=raw["faces"],
                gaze=raw["gaze"],
                alert=raw["alert"],
                emotion=raw["emotion"],
                status=status
            )

            print("Broadcasting to teachers:", len(teacher_clients))

            for teacher in teacher_clients:
                await teacher.send_json(telemetry.model_dump(mode="json"))

    except Exception as e:
        print("🎓 Student disconnected", e)
