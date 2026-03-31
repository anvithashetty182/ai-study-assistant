import os
import sys
from google import genai
import colorama
from colorama import Fore, Style, init

# Initialize colorama with autoreset so colors don't bleed into the next terminal line
init(autoreset=True)

def get_ai_client():
    """Initializes the Gemini AI client. Requires GEMINI_API_KEY to be set."""
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print(f"\n{Fore.RED}{Style.BRIGHT}Error: GEMINI_API_KEY environment variable is not set.")
        print(f"{Fore.RED}Please set it before running the application to use the AI.")
        sys.exit(1)
        
    return genai.Client(api_key=api_key)

def generate_response(client, prompt: str) -> str:
    """
    Sends a prompt to the Gemini API and returns the response.
    Returns None if an error occurs so the caller can provide a specific fallback.
    """
    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt
        )
        return response.text
    except Exception as e:
        print(f"\n{Fore.RED}[API Error Detected (e.g. Quota Exceeded): {e}]")
        return None

def ask_question(client):
    """Handles the flow for asking a general question."""
    print(f"\n{Style.BRIGHT}{Fore.MAGENTA}--- Ask a Question ---")
    topic = input(f"{Fore.CYAN}Enter your question: {Style.RESET_ALL}").strip()
    
    # Handle empty input
    if not topic:
        print(f"{Fore.RED}Please enter a valid question.")
        return
    
    prompt = f"Provide a clear and simple answer to this question: {topic}"
    print(f"\n{Fore.LIGHTBLACK_EX}Thinking...")
    
    # Fetch answer from AI
    answer = generate_response(client, prompt)
    
    if answer is None:
        print(f"{Fore.YELLOW}{Style.BRIGHT}Falling back to Smart Mock Response...{Style.RESET_ALL}")
        answer = (
            f"{Fore.YELLOW}[SMART MOCK ANSWER]\n"
            f"Here is a simple explanation for '{topic}':\n\n"
            f"In general terms, '{topic}' refers to a foundational concept. "
            f"While my AI brain is currently resting due to quota limits, "
            f"you can think of '{topic}' as an important idea that behaves "
            f"according to structured rules and principles. Studying its basics "
            f"is a great step forward!"
        )
        
    print(f"\n{Style.BRIGHT}{Fore.GREEN}Answer:\n{Style.RESET_ALL}{Fore.GREEN}{answer}")

def summarize_text(client):
    """Handles the flow for summarizing a long piece of text."""
    print(f"\n{Style.BRIGHT}{Fore.MAGENTA}--- Summarize Text ---")
    print(f"{Fore.CYAN}Enter the text you want to summarize (Press Enter twice to finish):{Style.RESET_ALL}")
    
    lines = []
    # Read multiple lines of text until an empty line is entered
    while True:
        line = input()
        if not line:
            break
        lines.append(line)
        
    text_to_summarize = "\n".join(lines).strip()
    
    # Handle the case where no text is submitted
    if not text_to_summarize:
        print(f"{Fore.RED}No text was entered.")
        return
        
    prompt = f"Summarize the following text in a concise and easy-to-understand way:\n\n{text_to_summarize}"
    print(f"\n{Fore.LIGHTBLACK_EX}Summarizing...")
    
    summary = generate_response(client, prompt)
    
    if summary is None:
        print(f"{Fore.YELLOW}{Style.BRIGHT}Falling back to Smart Mock Response...{Style.RESET_ALL}")
        summary = (
            f"{Fore.YELLOW}[SMART MOCK SUMMARY]\n"
            "This text discusses key concepts related to the given topic. "
            "It highlights the main points and provides a general overview "
            "without getting too heavy on specific details."
        )

    print(f"\n{Style.BRIGHT}{Fore.GREEN}Summary:\n{Style.RESET_ALL}{Fore.GREEN}{summary}")

def generate_quiz(client):
    """Handles the flow for generating a short quiz on a given topic."""
    print(f"\n{Style.BRIGHT}{Fore.MAGENTA}--- Generate a Quiz ---")
    topic = input(f"{Fore.CYAN}Enter a topic for your quiz: {Style.RESET_ALL}").strip()
    
    if not topic:
        print(f"{Fore.RED}Please enter a valid topic.")
        return
        
    prompt = f"Create a short, beginner-friendly 3-question multiple choice quiz on the topic of '{topic}'. Include the answers at the very end."
    print(f"\n{Fore.LIGHTBLACK_EX}Generating Quiz...")
    
    quiz = generate_response(client, prompt)
    
    if quiz is None:
        print(f"{Fore.YELLOW}{Style.BRIGHT}Falling back to Smart Mock Response...{Style.RESET_ALL}")
        quiz = (
            f"{Fore.YELLOW}[SMART MOCK QUIZ FOR: '{topic}']\n"
            f"1. What is the core concept of {topic}?\n"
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
        
    print(f"\n{Style.BRIGHT}{Fore.GREEN}Quiz:\n{Style.RESET_ALL}{Fore.GREEN}{quiz}")

def main():
    """Main application loop containing the interactive menu."""
    # Print a distinct header
    print(f"\n{Fore.BLUE}{Style.BRIGHT}{'='*40}")
    print(f"{Fore.CYAN}{Style.BRIGHT}      Welcome to AI Study Assistant!      ")
    print(f"{Fore.BLUE}{Style.BRIGHT}{'='*40}")
    
    # Initialize the client (will exit if no API key is found)
    client = get_ai_client()
    
    print(f"\n{Fore.GREEN}✔ Successfully connected to Gemini API.")
        
    # Main continuous loop for the terminal
    while True:
        print(f"\n{Fore.WHITE}{Style.DIM}{'-'*40}")
        print(f"{Style.BRIGHT}{Fore.YELLOW}Main Menu:")
        print(f"{Fore.WHITE}  1. Ask a Question")
        print(f"{Fore.WHITE}  2. Summarize Text")
        print(f"{Fore.WHITE}  3. Generate a Quiz")
        print(f"{Fore.WHITE}  4. Exit")
        print(f"{Fore.WHITE}{Style.DIM}{'-'*40}")
        
        # Capture user menu choice
        choice = input(f"\n{Fore.CYAN}Select an option (1-4): {Style.RESET_ALL}").strip()
        
        # Route choices to appropriate functions
        if choice == '1':
            ask_question(client)
        elif choice == '2':
            summarize_text(client)
        elif choice == '3':
            generate_quiz(client)
        elif choice == '4':
            print(f"\n{Fore.MAGENTA}Exiting AI Study Assistant. Goodbye!\n")
            break
        else:
            # Handle anything that isn't 1-4
            print(f"{Fore.RED}Invalid input! Please enter a number between 1 and 4.")

if __name__ == "__main__":
    main()
