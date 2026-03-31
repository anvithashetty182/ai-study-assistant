# AI Study Assistant

A beginner-friendly Python application that uses Google's Gemini AI to answer questions, summarize long texts, and generate study quizzes! 

It includes two different interfaces you can use:
1. **Flask Web App** (`app.py`): A visually vibrant web interface to interact with your AI.
2. **Terminal App** (`study_assistant.py`): A classic, clean command-line menu interface.

## Features
- **Ask a Question**: Get simple, beginner-friendly explanations of complex topics.
- **Summarize Text**: Quickly paste in long paragraphs to get the main points.
- **Generate a Quiz**: Create a quick 3-question multiple choice test on any subject.
- **Smart Mock Fallbacks**: Automatically falls back to dummy responses if you run out of Google API quota limit!

---

## 🚀 Setup Instructions

### 1. Install Dependencies
Open your terminal (make sure you have Python 3 installed) and run this command inside the project folder to install everything you need:
```bash
pip install -r requirements.txt
```

### 2. Get your free AI Key
To use the real AI, you need a free key:
1. Go to [Google AI Studio](https://aistudio.google.com/app/apikey).
2. Click **Create API Key**.
3. Copy it.

### 3. Add your Key
In your terminal, add your API key to your environment variables. 
**On Windows PowerShell:**
```powershell
$env:GEMINI_API_KEY="paste_your_key_here"
```

*(If you don't do this or hit a quota limit, the app will continue to run in "Smart Mock Mode" so it never crashes!)*

---

## 🏃 Running the Application

### Option A: Open the Web App (Recommended)
This gives you a beautiful, styled website interface.
```bash
python app.py
```
After running this, open your web browser and go to `http://127.0.0.1:5000`.

### Option B: Open the Terminal Menu
This gives you a colorized, interactive menu directly in your command prompt.
```bash
python study_assistant.py
```
