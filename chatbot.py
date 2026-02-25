def start_chatbot():
    print("Chatbot: Hello! I'm PyBot. I run on pure logic.")
    print("Chatbot: (Type 'quit' or 'bye' to exit the conversation)")

    while True:
        # 1. Take user input and normalize it (lowercase)
        user_input = input("You: ").lower().strip()

        # 2. Simple if-elif-else logic for responses
        if user_input in ["hi", "hello", "hey"]:
            print("Chatbot: Hello there! How can I help you today?")
        
        elif "your name" in user_input:
            print("Chatbot: My name is PyBot. I'm a simple Python script!")

        elif "weather" in user_input:
            print("Chatbot: I don't have a window, but it looks like 1s and 0s from here.")

        elif "how are you" in user_input:
            print("Chatbot: I'm functioning within normal parameters. Thank you for asking!")

        elif user_input in ["bye", "quit", "exit"]:
            print("Chatbot: Goodbye! Have a great day.")
            break # Breaks the loop to end the program

        else:
            # Default response if the bot doesn't recognize the input
            print("Chatbot: I'm not sure I understand that. Could you try asking something else?")

if __name__ == "__main__":
    start_chatbot()