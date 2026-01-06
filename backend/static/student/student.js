const video = document.getElementById("video");
const statusText = document.getElementById("status");
const tipText = document.getElementById("tip");

const ws = new WebSocket(`ws://${location.host}/ws/student`);

let socketReady = false;

ws.onopen = () => {
    socketReady = true;
    console.log("Student WebSocket connected");
};

ws.onerror = (err) => {
    console.error("Student WebSocket error", err);
};

navigator.mediaDevices.getUserMedia({ video: true })
    .then(stream => {
        video.srcObject = stream;
    })
    .catch(err => {
        statusText.textContent = "Camera Access Required";
        statusText.className = "status-text red";
        tipText.textContent = "Please allow camera access to continue the session.";
    });

const canvas = document.createElement("canvas");
const ctx = canvas.getContext("2d");

setInterval(() => {
    if (!socketReady) return;
    if (video.videoWidth === 0) return;

    canvas.width = video.videoWidth;
    canvas.height = video.videoHeight;
    ctx.drawImage(video, 0, 0);

    ws.send(canvas.toDataURL("image/jpeg"));
}, 300);

ws.onmessage = (event) => {
    const data = JSON.parse(event.data);

    if (data.status === "PROCTOR_ALERT") {
        statusText.textContent = "⚠ Please Look at the Screen";
        statusText.className = "status-text red";
        tipText.textContent =
            "It looks like you may be distracted. Please focus on the screen.";
    }
    else if (data.status === "CONFUSED") {
        statusText.textContent = "🤔 You Seem Confused";
        statusText.className = "status-text orange";
        tipText.textContent =
            "If something is unclear, your instructor will help shortly.";
    }
    else {
        statusText.textContent = "Focused";
        statusText.className = "status-text green";
        tipText.textContent =
            "You’re doing great. Keep focusing on the lesson.";
    }
};
