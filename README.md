# 🌍 AI Trip Planner

A simple end-to-end AI-powered trip planner that generates travel itineraries using FastAPI and Google Gemini, with a lightweight HTML frontend and SQLite-based caching.

This project is designed as a **learning project** to understand:

* Calling AI APIs
* Building REST APIs with FastAPI
* Caching responses in a database
* Connecting a frontend to a backend
* Deploying a full-stack app

---

## 🚀 Features

* Generate personalized trip plans based on:

  * City
  * Number of days
  * Food preference (Veg / Non-veg)
* AI-generated itinerary in clean Markdown format
* History of previous plans
* Delete past plans
* Dark mode UI
* Caching to avoid duplicate AI calls

---

## 🏗️ Architecture

```
Frontend (index.html)
        |
        |  REST API
        v
FastAPI Backend  →  SQLite (travel.db)
        |
        v
Google Gemini AI
```

---

## 🛠️ Tech Stack

**Frontend**

* HTML + CSS + Vanilla JavaScript
* Marked.js (for Markdown rendering)

**Backend**

* Python
* FastAPI
* SQLite
* Google Gemini AI

---

## ▶️ How to Run Locally

### 1️⃣ Clone the repo

```bash
git clone https://github.com/<your-username>/ai-trip-planner.git
cd ai-trip-planner
```

### 2️⃣ Create virtual environment

```bash
python -m venv venv
source venv/bin/activate   # Mac/Linux
# or
venv\Scripts\activate      # Windows
```

### 3️⃣ Install dependencies

```bash
pip install -r backend/requirements.txt
```

### 4️⃣ Set up environment variables

Create a file named `.env` inside `backend/`:

```
GEMINI_API_KEY=your_api_key_here
```

### 5️⃣ Run the backend

```bash
cd backend
uvicorn app:app --reload
```

Backend will run at:
👉 [http://127.0.0.1:8000](http://127.0.0.1:8000)

### 6️⃣ Open the frontend

Open `index.html` in your browser.

---

## 🌐 Deployment (if hosted)

**Frontend:** GitHub Pages
**Backend:** Render / Railway

Update this line in `index.html` after hosting:

```js
const API = "https://your-backend-url.onrender.com";
```

---

## 📁 Project Structure

```
ai-trip-planner/
│
├── backend/
│   ├── app.py
│   ├── requirements.txt
│   └── .env (not committed)
│
└── index.html
```

---

## ⚠️ Notes

* Do **not** commit `.env` or `travel.db`
* These are included in `.gitignore`
* Gemini calls are mocked during development to avoid API costs

---

## 🤝 Contributing

Feel free to fork this repo and improve:

* Better UI
* JSON-based AI responses
* User authentication
* Maps integration
* Export itinerary as PDF

---

## 👤 Author

Raghav

---

## ⭐ Acknowledgements

* FastAPI
* Google Gemini
* Marked.js
* GitHub Pages
* Render
