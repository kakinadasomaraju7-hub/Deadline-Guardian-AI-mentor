import express from "express";
import cors from "cors";
import dotenv from "dotenv";
import fetch from "node-fetch";

dotenv.config();

const app = express();
const PORT = process.env.PORT || 3000;

app.use(cors());
app.use(express.json());

// Test Route
app.get("/", (req, res) => {
    res.json({
        success: true,
        message: "Deadline Guardian AI ML Server Running 🚀"
    });
});

// ML Prediction Route
app.post("/predict", async (req, res) => {
    try {
        const response = await fetch("http://127.0.0.1:5000/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(req.body)
        });

        if (!response.ok) {
            return res.status(response.status).json({
                success: false,
                error: `Flask server returned ${response.status}`
            });
        }

        const data = await response.json();

        res.json(data);

    } catch (error) {
        console.error("Prediction Error:", error);

        res.status(500).json({
            success: false,
            error: "Unable to connect to the Flask ML server.",
            details: error.message
        });
    }
});

// Start Server
app.listen(PORT, () => {
    console.log(`✅ Node ML Server running at http://localhost:${PORT}`);
});