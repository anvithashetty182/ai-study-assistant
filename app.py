import os
from google import genai
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

def get_ai_client():
    """Initializes the Gemini AI client. Requires GEMINI_API_KEY to be set."""
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("\n[WARNING]: GEMINI_API_KEY environment variable is not set.")
        print("The application will only be able to serve Mock Responses.")
        return None
        
    return genai.Client(api_key=api_key)

# Initialize model
ai_model = get_ai_client()

def generate_response(client, prompt: str) -> str:
    """Sends a prompt to the Gemini API and returns the response."""
    if not client:
        return None # Force fallback if no API key is available
        
    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt
        )
        return response.text
    except Exception as e:
        print(f"\n[API Error Detected (e.g. Quota Exceeded): {e}]")
        return None

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/submit", methods=["POST"])
def submit():
    data = request.json
    mode = data.get("mode", "ask")
    user_input = data.get("input", "").strip()
    
    if not user_input:
        return jsonify({"error": "Please enter some text."}), 400
        
    # Construct the appropriate prompt based on the dropdown mode
    if mode == "ask":
        prompt = f"Provide a clear and simple answer to this question: {user_input}"
    elif mode == "summarize":
        prompt = f"Summarize the following text in a concise and easy-to-understand way:\n\n{user_input}"
    elif mode == "quiz":
        prompt = f"Create a short, beginner-friendly 3-question multiple choice quiz on the topic of '{user_input}'. Include the answers at the very end."
    else:
        return jsonify({"error": "Invalid mode selected."}), 400

    # Fetch answer from AI
    result = generate_response(ai_model, prompt)
    
    # Handle Smart Fallbacks (API Failure or Missing Key)
    if result is None:
        if mode == "ask":
            result = (
                f"[SMART MOCK ANSWER]\n"
                f"Here is a simple explanation for '{user_input}':\n\n"
                f"In general terms, '{user_input}' refers to a foundational concept. "
                f"While my AI brain is currently resting due to quota limits, "
                f"you can think of '{user_input}' as an important idea that behaves "
                f"according to structured rules and principles. Studying its basics "
                f"is a great step forward!"
            )
        elif mode == "summarize":
            result = (
                "[SMART MOCK SUMMARY]\n"
                "This text discusses key concepts related to the given topic. "
                "It highlights the main points and provides a general overview "
                "without getting too heavy on specific details."
            )
        elif mode == "quiz":
            result = (
                f"[SMART MOCK QUIZ FOR: '{user_input}']\n"
                f"1. What is the core concept of {user_input}?\n"
                "   A) The Main Idea\n"
                "   B) The Secondary Idea\n"
                "   C) Unrelated Idea\n\n"
                "2. Which of the following is an example?\n"
                "   A) Example X\n"
                "   B) Example Y\n"
                "   C) Example Z\n\n"
                "3. Why is this important?\n"
                "   A) Reason A\n"
                "   B) Reason B\n"
                "   C) Reason C\n\n"
                "Answers: 1: A, 2: B, 3: A"
            )

    return jsonify({"result": result})

if __name__ == "__main__":
    app.run(debug=True)
