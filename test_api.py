import requests

url = "http://127.0.0.1:5000/predict"

data = {
    "hours_left": 5,
    "priority": "High",
    "difficulty": "Medium",
    "estimated_hours": 6,
    "completed_tasks": 2,
    "pending_tasks": 3,
    "study_hours_per_day": 4,
    "tasks": [
        "Study Java",
        "Complete DBMS Assignment",
        "Prepare Presentation"
    ]
}

try:
    response = requests.post(url, json=data, timeout=10)

    print("Status Code:", response.status_code)
    print("Response Text:")
    print(response.text)

except Exception as e:
    print("ERROR:", e)