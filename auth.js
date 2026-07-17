import { auth } from "./firebase.js";

import {
  signInWithEmailAndPassword,
  GoogleAuthProvider,
  signInWithPopup,
  sendPasswordResetEmail
} from "https://www.gstatic.com/firebasejs/10.12.2/firebase-auth.js";

const loginForm = document.getElementById("loginForm");
const email = document.getElementById("email");
const password = document.getElementById("password");
const message = document.getElementById("message");
const googleBtn = document.getElementById("googleLogin");
const forgotBtn = document.getElementById("forgotPassword");

// Email Login
loginForm.addEventListener("submit", async (e) => {
    e.preventDefault();

    try {
        await signInWithEmailAndPassword(
            auth,
            email.value.trim(),
            password.value
        );

        message.style.color = "lightgreen";
        message.innerHTML = "✅ Login Successful";

        setTimeout(() => {
            window.location.href = "dashboard.html";
        }, 1000);

    } catch (error) {

        message.style.color = "salmon";

        switch (error.code) {

            case "auth/invalid-email":
                message.innerHTML = "Invalid Email";
                break;

            case "auth/invalid-credential":
                message.innerHTML = "Incorrect Email or Password";
                break;

            case "auth/user-not-found":
                message.innerHTML = "User not found";
                break;

            case "auth/wrong-password":
                message.innerHTML = "Wrong Password";
                break;

            default:
                message.innerHTML = error.message;
        }

        console.error(error);
    }
});

// Google Login
googleBtn.addEventListener("click", async () => {

    try {

        const provider = new GoogleAuthProvider();

        await signInWithPopup(auth, provider);

        window.location.href = "dashboard.html";

    } catch (error) {

        message.style.color = "salmon";
        message.innerHTML = error.message;

        console.error(error);
    }

});

// Forgot Password
forgotBtn.addEventListener("click", async (e) => {

    e.preventDefault();

    if (email.value.trim() === "") {

        message.style.color = "orange";
        message.innerHTML = "Enter your email first.";
        return;
    }

    try {

        await sendPasswordResetEmail(auth, email.value.trim());

        message.style.color = "lightgreen";
        message.innerHTML = "Password reset email sent.";

    } catch (error) {

        message.style.color = "salmon";
        message.innerHTML = error.message;

        console.error(error);
    }

});