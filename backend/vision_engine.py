import cv2
import mediapipe as mp
import numpy as np
import time

mp_face_mesh = mp.solutions.face_mesh

class VisionEngine:
    def __init__(self):
        self.face_mesh = mp_face_mesh.FaceMesh(refine_landmarks=True)
        self.look_away_start = None

    def analyze(self, frame):
        h, w, _ = frame.shape
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        result = self.face_mesh.process(rgb)

        telemetry = {
            "faces": 0,
            "gaze": "center",
            "emotion": "focused",
            "alert": None
        }

        if not result.multi_face_landmarks:
            telemetry["alert"] = "NO_FACE"
            return telemetry

        telemetry["faces"] = len(result.multi_face_landmarks)
        if telemetry["faces"] > 1:
            telemetry["alert"] = "MULTIPLE_FACES"
            return telemetry

        face = result.multi_face_landmarks[0]

        left_eye = face.landmark[33]
        right_eye = face.landmark[263]
        nose = face.landmark[1]
        brow = face.landmark[70]
        mouth = face.landmark[13]

        eye_center_x = (left_eye.x + right_eye.x) / 2

        if eye_center_x < 0.45:
            telemetry["gaze"] = "LEFT"
        elif eye_center_x > 0.55:
            telemetry["gaze"] = "RIGHT"

        # Look away > 4 sec
        if telemetry["gaze"] != "center":
            if not self.look_away_start:
                self.look_away_start = time.time()
            elif time.time() - self.look_away_start > 4:
                telemetry["alert"] = "LOOK_AWAY"
        else:
            self.look_away_start = None

        # Emotion inference (heuristic)
        brow_dist = abs(brow.y - nose.y)
        mouth_dist = abs(mouth.y - nose.y)

        if brow_dist < 0.03 and mouth_dist < 0.04:
            telemetry["emotion"] = "confused"
        elif mouth_dist > 0.06:
            telemetry["emotion"] = "happy"
        else:
            telemetry["emotion"] = "focused"

        return telemetry
