const statusEl = document.getElementById("status");
const metaEl = document.getElementById("meta");
const detailsEl = document.getElementById("details");

// -----------------------------
// Engagement timeline setup
// -----------------------------
const ctx = document.getElementById("timelineChart").getContext("2d");

const timelineData = {
    labels: [],
    datasets: [{
        label: "Engagement Score",
        data: [],
        tension: 0.3,
        borderWidth: 3,
        pointRadius: 2
    }]
};

const timelineChart = new Chart(ctx, {
    type: "line",
    data: timelineData,
    options: {
        responsive: true,
        scales: {
            y: {
                min: 0,
                max: 100,
                ticks: {
                    stepSize: 20
                }
            }
        },
        plugins: {
            legend: { display: false }
        }
    }
});

// -----------------------------
// WebSocket
// -----------------------------
const ws = new WebSocket(`ws://${location.host}/ws/teacher`);

ws.onopen = () => {
    console.log("Teacher WebSocket connected");
};

ws.onmessage = (event) => {
    const data = JSON.parse(event.data);

    // -----------------------------
    // Status card
    // -----------------------------
    statusEl.textContent = data.status;

    statusEl.className = "status-text " +
        (data.status === "PROCTOR_ALERT" ? "red" :
         data.status === "CONFUSED" ? "orange" : "green");

    metaEl.innerHTML = `
        Faces: <b>${data.faces}</b><br/>
        Gaze: <b>${data.gaze}</b><br/>
        Emotion: <b>${data.emotion}</b>
    `;

    // -----------------------------
    // Engagement score
    // -----------------------------
    const score =
        data.status === "PROCTOR_ALERT" ? 20 :
        data.status === "CONFUSED" ? 60 : 100;

    const now = new Date().toLocaleTimeString();

    timelineData.labels.push(now);
    timelineData.datasets[0].data.push(score);

    // Keep last ~10 minutes
    if (timelineData.labels.length > 120) {
        timelineData.labels.shift();
        timelineData.datasets[0].data.shift();
    }

    timelineChart.update();

    detailsEl.textContent = JSON.stringify(data, null, 2);
};

ws.onerror = (err) => {
    console.error("Teacher WS error", err);
};
