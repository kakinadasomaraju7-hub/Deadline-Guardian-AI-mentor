# 📅 Deadline Guardian AI

> An AI-powered task management and deadline prediction system that helps students and professionals organize tasks, prioritize work, and improve productivity through machine learning.

---

## 📖 Overview

Deadline Guardian AI is an intelligent productivity application designed to help users manage assignments, projects, and daily tasks efficiently. The system predicts whether tasks are likely to be completed before their deadlines using a Machine Learning model and provides personalized planning support.

The application combines a modern web interface with a Flask-based ML backend, enabling users to monitor progress, visualize analytics, and make informed scheduling decisions.

---

## ✨ Features

- 🔐 User Authentication
- 📝 Task Creation and Management
- 🤖 AI-Based Deadline Prediction
- 📊 Analytics Dashboard
- 📅 Daily Study Planner
- 👤 User Profile Management
- 🔥 Firebase Authentication Integration
- 🌐 Responsive User Interface
- ⚡ Real-Time Task Tracking
- 📈 Progress Monitoring

---

## 🧠 Machine Learning

The prediction model is trained using task-related attributes such as:

- Hours Left
- Task Priority
- Difficulty Level
- Estimated Completion Hours
- Completed Tasks
- Pending Tasks
- Daily Study Hours

The model predicts whether a task is likely to be completed before its deadline, helping users plan their work more effectively.

---

## 🛠️ Technologies Used

### Frontend

- HTML5
- CSS3
- JavaScript

### Backend

- Node.js
- Express.js
- Flask (Python)

### Database & Authentication

- Firebase Authentication
- Firebase Firestore

### Machine Learning

- Python
- Scikit-learn
- Pandas
- NumPy
- Joblib

---

## 📂 Project Structure

```
DeadlineGuardian/
│
├── frontend/
│   ├── index.html
│   ├── login.html
│   ├── dashboard.html
│   ├── planner.html
│   ├── analytics.html
│   ├── profile.html
│   ├── css/
│   ├── js/
│   └── assets/
│
├── app.py
├── train.py
├── server.js
├── model.pkl
├── encoders.pkl
├── firebase.js
├── package.json
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🚀 Installation

### Clone Repository

```bash
git clone https://github.com/your-username/DeadlineGuardianAI.git
```

```bash
cd DeadlineGuardianAI
```

---

### Install Node Packages

```bash
npm install
```

---

### Install Python Packages

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Project

### Start Flask Server

```bash
python app.py
```

Expected Output

```
ML Model Loaded Successfully
Running on http://127.0.0.1:5000
```

---

### Start Node Server

```bash
node server.js
```

Expected Output

```
Server running on http://localhost:3000
```

---

### Open Browser

```
http://localhost:3000
```

---

## 📊 Workflow

```
User Login
      │
      ▼
Create / Manage Tasks
      │
      ▼
Enter Task Details
      │
      ▼
Machine Learning Prediction
      │
      ▼
Task Completion Prediction
      │
      ▼
Dashboard & Analytics
```

---

## 📷 Screenshots

Add screenshots here.

Example:

```
screenshots/
│
├── login.png
├── dashboard.png
├── planner.png
├── analytics.png
```

---

## 📈 Future Enhancements

- AI Study Schedule Generator
- Email Deadline Reminders
- Calendar Synchronization
- Mobile Application
- Team Collaboration
- Voice Assistant
- Smart Notifications
- Cloud Deployment

---

## 🤝 Contributing

Contributions are welcome.

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push your branch
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License.

---

## 👩‍💻 Author

**Varalakshmi**

Computer Science & Engineering Student

Interested in:

- Artificial Intelligence
- Machine Learning
- Web Development
- Full Stack Development
- Data Science

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.

It motivates future improvements and helps others discover the project.
