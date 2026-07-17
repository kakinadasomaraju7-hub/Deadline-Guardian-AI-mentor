from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
from datetime import datetime, timedelta

app = Flask(__name__)
CORS(app)

# ===============================
# Load ML Model
# ===============================
try:
    model = joblib.load("model.pkl")
    print("✅ ML Model Loaded Successfully")
except Exception as e:
    print("❌ Failed to load model:", e)
    model = None


# ===============================
# Test Route
# ===============================
@app.route("/")
def home():
    return "✅ Deadline Guardian AI Flask Server Running"


# ===============================
# Generate AI Schedule
# ===============================
def generate_schedule(tasks, risk):

    schedule = []

    current_time = datetime.now()

    if risk >= 80:
        duration = 2
    elif risk >= 50:
        duration = 1.5
    else:
        duration = 1

    for task in tasks:

        start = current_time.strftime("%I:%M %p")

        end_time = current_time + timedelta(hours=duration)

        end = end_time.strftime("%I:%M %p")

        schedule.append({
            "task": task,
            "time": f"{start} - {end}"
        })

        current_time = end_time + timedelta(minutes=15)

    return schedule


# ===============================
# Prediction API
# ===============================
@app.route("/predict", methods=["POST"])
def predict():

    print("\n========== NEW REQUEST ==========")

    if model is None:
        return jsonify({
            "error": "ML Model not loaded."
        }), 500

    try:

        data = request.get_json(force=True)

        print("Received Data:")
        print(data)

        priority_map = {
            "Low": 1,
            "Medium": 2,
            "High": 3
        }

        difficulty_map = {
            "Easy": 1,
            "Medium": 2,
            "Hard": 3
        }

        features = [[

            int(data.get("hours_left", 5)),

            priority_map.get(
                data.get("priority", "Medium"),
                2
            ),

            difficulty_map.get(
                data.get("difficulty", "Medium"),
                2
            ),

            int(data.get("estimated_hours", 4)),

            int(data.get("completed_tasks", 0)),

            int(data.get("pending_tasks", 0)),

            int(data.get("study_hours_per_day", 3))

        ]]

        print("Features:")
        print(features)

        prediction = int(model.predict(features)[0])

        print("Prediction:", prediction)

        if hasattr(model, "predict_proba"):

            probability = model.predict_proba(features)[0][1]

            risk = round(probability * 100)

        else:

            risk = 75 if prediction == 1 else 25

        if risk >= 80:

            message = (
                "🚨 Critical Risk\n"
                "Complete high priority tasks first.\n"
                "Increase study hours."
            )

        elif risk >= 50:

            message = (
                "⚠️ High Risk\n"
                "Focus on important tasks.\n"
                "Reduce pending workload."
            )

        else:

            message = (
                "✅ Low Risk\n"
                "Continue your current progress."
            )

        tasks = data.get("tasks", [])

        schedule = generate_schedule(tasks, risk)

        response = {

            "prediction": prediction,

            "risk": risk,

            "message": message,

            "schedule": schedule

        }

        print("Response Sent Successfully")

        return jsonify(response)

    except Exception as e:

        print("\n❌ ERROR OCCURRED")
        print(e)

        return jsonify({
            "error": str(e)
        }), 500


# ===============================
# Start Server
# ===============================
if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False,
        use_reloader=False
    )