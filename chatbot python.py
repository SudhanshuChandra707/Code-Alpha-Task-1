"""
Task 4: Basic Chatbot
A simple rule-based chatbot using if-elif, functions, loops, and input/output.
Works with any Python 3 compiler/interpreter.
"""


def get_reply(user_input):
    """Return a predefined reply based on the user's input."""
    text = user_input.strip().lower()

    if text == "hello":
        return "Hi!"
    elif text == "how are you":
        return "I'm fine, thanks!"
    elif text == "bye":
        return "Goodbye!"
    else:
        return "Sorry, I don't understand that. Try 'hello', 'how are you' or 'bye'."


def main():
    print("Chatbot started! Type 'hello', 'how are you' or 'bye'.")

    while True:
        user_input = input("You: ")
        reply = get_reply(user_input)
        print("Bot:", reply)

        if user_input.strip().lower() == "bye":
            break


if __name__ == "__main__":
    main()
