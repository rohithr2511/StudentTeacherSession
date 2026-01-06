from pydantic import BaseModel
from typing import Optional, Literal
from datetime import datetime


# -----------------------------
# Core Telemetry Schema
# -----------------------------
class StudentTelemetry(BaseModel):
    timestamp: datetime

    # Proctoring
    faces: int
    gaze: Literal["LEFT", "RIGHT", "UP", "DOWN", "center"]
    alert: Optional[
        Literal[
            "NO_FACE",
            "MULTIPLE_FACES",
            "LOOK_AWAY"
        ]
    ] = None

    # Engagement / Emotion
    emotion: Literal[
        "focused",
        "happy",
        "confused"
    ]

    # status
    status: Literal[
        "FOCUSED",
        "CONFUSED",
        "PROCTOR_ALERT"
    ]
