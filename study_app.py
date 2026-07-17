from flask import Flask, request, jsonify
from flask_cors import CORS

import pandas as pd
import joblib

from sklearn.metrics.pairwise import cosine_similarity

# ======================================
# Flask App
# ======================================

app = Flask(__name__)
CORS(app)

# ======================================
# Load Dataset
# ======================================

data = pd.read_csv("study_dataset.csv")

print("Study Dataset Loaded Successfully!")

# ======================================
# Load Trained Files
# ======================================

vectorizer = joblib.load("vectorizer.pkl")

question_vectors = joblib.load("question_vectors.pkl")

print("Model Loaded Successfully!")

# ======================================
# Home Route
# ======================================

@app.route("/")
def home():

    return "Study Assistant API is Running"

# ======================================
# Ask Question
# ======================================

@app.route("/ask", methods=["POST"])
def ask():

    try:

        user_question = request.json["question"]

        # Convert question into vector
        query_vector = vectorizer.transform([user_question])

        # Calculate similarity
        similarity = cosine_similarity(
            query_vector,
            question_vectors
        )

        # Best matching question
        best_index = similarity.argmax()

        score = similarity[0][best_index]

        # Optional confidence threshold
        if score < 0.20:

            return jsonify({

                "answer": "Sorry, I couldn't find a suitable answer. Please ask another study-related question."

            })

        answer = data.iloc[best_index]["answer"]

        return jsonify({

            "answer": answer,
            "confidence": round(float(score), 2)

        })

    except Exception as e:

        return jsonify({

            "error": str(e)

        })

# ======================================
# Run
# ======================================

if __name__ == "__main__":

    app.run(debug=True)