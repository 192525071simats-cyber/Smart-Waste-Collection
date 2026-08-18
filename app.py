from flask import Flask, jsonify, render_template

app = Flask(__name__)

# -----------------------------
# SMART WASTE BIN DATA
# -----------------------------

bins = [
    {
        "bin_id": "B001",
        "location": "Anna Nagar",
        "fill_level": 45
    },
    {
        "bin_id": "B002",
        "location": "T. Nagar",
        "fill_level": 72
    },
    {
        "bin_id": "B003",
        "location": "Guindy Market",
        "fill_level": 91
    },
    {
        "bin_id": "B004",
        "location": "Marina Area",
        "fill_level": 83
    },
    {
        "bin_id": "B005",
        "location": "Railway Station",
        "fill_level": 55
    }
]


# -----------------------------
# STATUS
# -----------------------------

def get_status(level):

    if level >= 80:
        return "Critical"

    if level >= 60:
        return "Warning"

    return "Normal"


# -----------------------------
# OVERFLOW PREDICTION
# -----------------------------

def predict(level):

    predicted = min(level + 10, 100)

    if predicted >= 80:
        risk = "HIGH"
    elif predicted >= 60:
        risk = "MEDIUM"
    else:
        risk = "LOW"

    return predicted, risk


# -----------------------------
# HOME
# -----------------------------

@app.route("/")
def home():
    return render_template("index.html")


# -----------------------------
# BIN API
# -----------------------------

@app.route("/api/bins")
def get_bins():

    result = []

    for b in bins:

        result.append({
            "bin_id": b["bin_id"],
            "location": b["location"],
            "fill_level": b["fill_level"],
            "status": get_status(b["fill_level"])
        })

    return jsonify(result)


# -----------------------------
# STATISTICS
# -----------------------------

@app.route("/api/stats")
def stats():

    total = len(bins)

    normal = 0
    warning = 0
    critical = 0

    total_fill = 0

    for b in bins:

        level = b["fill_level"]

        total_fill += level

        status = get_status(level)

        if status == "Normal":
            normal += 1
        elif status == "Warning":
            warning += 1
        else:
            critical += 1

    return jsonify({
        "total": total,
        "normal": normal,
        "warning": warning,
        "critical": critical,
        "average": round(total_fill / total, 1)
    })


# -----------------------------
# OVERFLOW PREDICTION
# -----------------------------

@app.route("/api/predictions")
def predictions():

    result = []

    for b in bins:

        predicted, risk = predict(
            b["fill_level"]
        )

        result.append({
            "bin_id": b["bin_id"],
            "location": b["location"],
            "current": b["fill_level"],
            "predicted": predicted,
            "risk": risk
        })

    return jsonify(result)


# -----------------------------
# ROUTE OPTIMIZATION
# -----------------------------

@app.route("/api/routes")
def routes():

    critical_bins = [
        b["bin_id"]
        for b in bins
        if b["fill_level"] >= 80
    ]

    route = ["DEPOT"]

    route.extend(critical_bins)

    route.append("DEPOT")

    return jsonify({
        "route": route,
        "count": len(critical_bins)
    })


# -----------------------------
# NOTIFICATIONS
# -----------------------------

@app.route("/api/notifications")
def notifications():

    alerts = []

    for b in bins:

        if b["fill_level"] >= 80:

            alerts.append({
                "bin_id": b["bin_id"],
                "location": b["location"],
                "message": "Bin requires immediate collection",
                "priority": "HIGH"
            })

    return jsonify(alerts)


# -----------------------------
# ANALYTICS
# -----------------------------

@app.route("/api/analytics")
def analytics():

    critical = [
        b for b in bins
        if b["fill_level"] >= 80
    ]

    return jsonify({
        "average_fill": round(
            sum(b["fill_level"] for b in bins) / len(bins),
            1
        ),
        "critical_bins": len(critical),
        "collection_required": len(critical)
    })
#API HEALTH CHECK
@app.route("/api/health")
def health():
    return jsonify({
        "status": "success",
        "message": "Smart Waste Collection API is healthy"
    })

# -----------------------------
# RUN
# -----------------------------

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )