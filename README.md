# 🤖 AI Chatbot (Streamlit + Google Gemini API)

A simple, beginner-friendly AI Chatbot built using Python, Streamlit, and Google's Gemini API (`gemini-3.6-flash`). This project is designed as a college mini project demonstrating basic AI chat functionality.

---

## 📌 Project Overview

- **Interactive Chat Interface**: Send prompts and receive real-time AI responses.
- **Conversation Memory**: Remembers past messages during the session using `st.session_state`.
- **Sidebar Options**: Includes buttons for starting a New Chat, Clearing Chat History, and an About section.
- **Dark Theme UI**: Clean styling using custom CSS.

---

## 🛠️ Required Libraries

- `streamlit`: For creating the web application UI.
- `google-genai`: The official Google GenAI Python SDK.
- `python-dotenv`: For loading API keys securely from a `.env` file.

---

## 🚀 Installation & Setup Guide

### Step 1: Install Python
Make sure Python 3.9 or higher is installed on your computer.

### Step 2: Install Required Dependencies
Open your terminal/command prompt, navigate to the project directory, and run:

```bash
pip install -r requirements.txt
```

---

## 🔑 How to Create & Configure the `.env` File

1. Get a free Gemini API key from [Google AI Studio](https://aistudio.google.com/).
2. In the project root directory, create a file named `.env` (or update the existing `.env` file).
3. Add your Gemini API key inside `.env`:

```env
GEMINI_API_KEY=your_actual_api_key_here
```

> **Note:** Never commit or share your `.env` file publicly.

---

## ▶️ How to Run the App

Open your terminal in the project directory and run:

```bash
python -m streamlit run app.py
```

*(Or `streamlit run app.py` if python scripts are added to your system PATH).*

The application will open automatically in your default browser at `http://localhost:8501`.

---

## 📁 Project Structure

```text
AI_Chatbot/
│
├── app.py           # Main Streamlit application code
├── requirements.txt # Python package dependencies
├── .env             # Environment file storing the Gemini API key
└── README.md        # Project documentation and setup guide
```
