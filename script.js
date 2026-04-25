let interval;

function startSimulation() {
    let n = document.getElementById("threads").value;
    let dashboard = document.getElementById("dashboard");
    dashboard.innerHTML = "";

    fetch("/start", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({threads: n})
    });

    interval = setInterval(updateStatus, 1000);
}

function updateStatus() {
    fetch("/status")
    .then(res => res.json())
    .then(data => {
        let dashboard = document.getElementById("dashboard");
        dashboard.innerHTML = "";

        data.forEach(thread => {
            let card = document.createElement("div");
            card.className = "thread-card";

            card.innerHTML = `
                <h3>${thread.name}</h3>
                <div class="progress">
                    <div class="progress-bar" style="width:${thread.progress}%"></div>
                </div>
                <div class="status">${thread.status}</div>
            `;

            dashboard.appendChild(card);
        });
    });
}

function resetSimulation() {
    fetch("/reset");
    clearInterval(interval);
    document.getElementById("dashboard").innerHTML = "";
}
