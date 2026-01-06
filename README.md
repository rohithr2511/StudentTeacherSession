# 🎓 SuperVision – AI-Powered Student Engagement & Proctoring System

SuperVision is a **real-time, AI-powered education monitoring platform** designed to empower teachers with actionable insights while remaining **non-invasive and student-friendly**.

Instead of just policing students, SuperVision helps instructors **understand engagement, confusion, and integrity signals** during live sessions so they can intervene at the right moment.

---

## 🚀 Key Features

### 👨‍🎓 Student Portal

* Live webcam capture
* Calm, professional UI (student-friendly)
* Real-time feedback:

  * ✅ Focused
  * 🤔 Confused
  * ⚠️ Proctor Alert (look-away, no face, multiple faces)
* Non-intrusive guidance messages

### 👩‍🏫 Teacher Dashboard

* Live status monitoring (color-coded)
* Engagement timeline (last 5–10 minutes)
* Real-time telemetry stream
* Visual alert prioritization
* Clean, professional dashboard UI

### 🧠 AI / Computer Vision Engine

* Face detection
* Gaze tracking (Left / Right / Center)
* Continuous look-away detection (>4 seconds)
* Multi-face detection
* Emotion inference:

  * Focused / Neutral
  * Happy / Engaged
  * Confused (brow + mouth heuristics)

---

## 🏗️ System Architecture

```
FastAPI (Single Origin)
│
├── /student        → Student Portal (UI)
├── /teacher        → Teacher Dashboard (UI)
├── /ws/student     → Student → Backend (video frames)
└── /ws/teacher     → Backend → Teacher (telemetry)
```

* **Same-origin architecture** ensures reliable WebSocket communication
* Real-time updates using **WebSockets** (no polling)

---

## 🛠️ Tech Stack

### Backend

* **Python**
* **FastAPI** (WebSockets + API)
* **MediaPipe** (Face Mesh)
* **OpenCV**
* **Uvicorn** (with WebSocket support)

### Frontend

* HTML5 / CSS3
* Vanilla JavaScript
* Chart.js (engagement timeline)

---

## 📁 Project Structure

```
smart/
├── backend/
│   ├── main.py              # FastAPI app + WebSockets
│   ├── vision_engine.py     # AI / CV pipeline
│   ├── schemas.py           # Pydantic telemetry schema
│   └── static/
│       ├── student/
│       │   ├── index.html
│       │   └── student.js
│       └── teacher/
│           ├── index.html
│           └── dashboard.js
```

---

## ⚙️ Installation & Setup

### 2️⃣ Create Virtual Environment (Recommended)

```bash
python -m venv env
env\Scripts\activate   # Windows
# source env/bin/activate  # macOS/Linux
```

### 3️⃣ Install Dependencies

```bash
pip install fastapi opencv-python mediapipe numpy "uvicorn[standard]"
```

---

## ▶️ Running the Application

### Start Backend (Includes Frontend)

```bash
uvicorn main:app --reload
```

### Open in Browser

* **Student Portal:**
  [http://127.0.0.1:8000/student/](http://127.0.0.1:8000/student/)

* **Teacher Dashboard:**
  [http://127.0.0.1:8000/teacher/](http://127.0.0.1:8000/teacher/)

---

## 📊 Engagement Timeline Logic

| Status        | Engagement Score |
| ------------- | ---------------- |
| FOCUSED       | 100              |
| CONFUSED      | 60               |
| PROCTOR_ALERT | 20               |

The teacher dashboard displays a **rolling time-series chart** of engagement over the last ~10 minutes.

---

## 🔒 Privacy & Ethics

* No video is stored
* No biometric identity recognition
* Only **behavioral signals** are analyzed
* Designed to assist teaching, not punish students

---

## 🎯 Use Cases

* Online classrooms
* Remote exams
* Corporate training
* Interview proctoring
* EdTech platforms

---

## 🌱 Future Enhancements

* Multi-student classroom view
* Attention score (0–100)
* Confusion confidence %
* Session reports (CSV / PDF)
* Authentication & roles
* Cloud deployment (AWS / GCP)

