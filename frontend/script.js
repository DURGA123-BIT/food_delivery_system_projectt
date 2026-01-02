const API_BASE = "http://127.0.0.1:8000";

// 🚚 Average Delivery Time
fetch(`${API_BASE}/avg-delivery-time`)
    .then(res => res.json())
    .then(data => {
        document.getElementById("avg-time").innerText =
            data.avg_delivery_time_minutes + " minutes";
    })
    .catch(() => {
        document.getElementById("avg-time").innerText = "Error loading data";
    });

// ⏰ Peak Order Hours
fetch(`${API_BASE}/analytics/peak-hours`)
    .then(res => res.json())
    .then(data => {
        const table = document.getElementById("peak-hours");
        data.forEach(row => {
            const tr = document.createElement("tr");
            tr.innerHTML = `
                <td>${row.hour}</td>
                <td>${row.total_orders}</td>
            `;
            table.appendChild(tr);
        });
    });

// 🍽️ Top Restaurants
fetch(`${API_BASE}/analytics/top-restaurants`)
    .then(res => res.json())
    .then(data => {
        const table = document.getElementById("top-restaurants");
        data.forEach(row => {
            const tr = document.createElement("tr");
            tr.innerHTML = `
                <td>${row.restaurant}</td>
                <td>${row.avg_rating}</td>
                <td>${row.total_orders}</td>
            `;
            table.appendChild(tr);
        });
    });
