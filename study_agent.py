import os
import google.generativeai as genai
import sys

def get_api_key():
    """Retrieves the API key from environment variable or user input."""
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("Gemini API Key not found in environment variables.")
        api_key = input("Please enter your Gemini API Key: ").strip()
    return api_key

def main():
    print("--- AI Study Assistant ---")
    
    try:
        api_key = get_api_key()
        genai.configure(api_key=api_key)
        
        # Set up the model
        model = genai.GenerativeModel('gemini-pro')
        chat = model.start_chat(history=[])
        
        print("\nHello! I am your AI Study Assistant.")
        print("I can help you summarize topics, quiz you, or explain concepts.")
        print("Type 'quit' or 'exit' to stop.\n")

        while True:
            user_input = input("You: ")
            if user_input.lower() in ['quit', 'exit']:
                print("Goodbye! Happy studying!")
                break
            
            if not user_input.strip():
                continue

            # Simple prompt engineering for study context
            # We could make this more sophisticated later with specific modes
            response = chat.send_message(user_input)
            print(f"Agent: {response.text}\n")

    except Exception as e:
        print(f"\nAn error occurred: {e}")
        print("Please check your API key and internet connection.")

if __name__ == "__main__":
    main()
