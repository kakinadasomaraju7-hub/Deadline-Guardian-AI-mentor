// Firebase App
import { initializeApp } from "https://www.gstatic.com/firebasejs/10.12.2/firebase-app.js";

// Firebase Authentication
import {
  getAuth,
  GoogleAuthProvider
} from "https://www.gstatic.com/firebasejs/10.12.2/firebase-auth.js";

// Firestore
import {
  getFirestore
} from "https://www.gstatic.com/firebasejs/10.12.2/firebase-firestore.js";

// Firebase Storage
import {
  getStorage
} from "https://www.gstatic.com/firebasejs/10.12.2/firebase-storage.js";

// ==========================
// Firebase Configuration
// ==========================

// For Firebase JS SDK v7.20.0 and later, measurementId is optional
const firebaseConfig = {
  apiKey: "AIzaSyDHq4c8tT5M3R6T26QXPucu1Mu0EWS9sZA",
  authDomain: "deadline-20df6.firebaseapp.com",
  databaseURL: "https://deadline-20df6-default-rtdb.firebaseio.com",
  projectId: "deadline-20df6",
  storageBucket: "deadline-20df6.firebasestorage.app",
  messagingSenderId: "1057218078917",
  appId: "1:1057218078917:web:3f4af6510f8fcc7f72a8ac",
  measurementId: "G-7F8FX15D46"
};

// ==========================
// Initialize Firebase
// ==========================

const app = initializeApp(firebaseConfig);

// Authentication
const auth = getAuth(app);

// Firestore Database
const db = getFirestore(app);

// Storage
const storage = getStorage(app);

// Google Authentication Provider
const googleProvider = new GoogleAuthProvider();

// ==========================
// Export Everything
// ==========================

export {
  app,
  auth,
  db,
  storage,
  googleProvider
};