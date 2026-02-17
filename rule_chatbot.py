# rule_chatbot.py

def rule_based_response(user_input):
    """Return a response based on simple rules."""
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hi there! How can I help you today?"
    elif "how are you" in user_input:
        return "I'm just a bunch of code, but I'm functioning well! Thanks for asking."
    elif "your name" in user_input:
        return "I'm RuleBot, your simple rule-based assistant."
    elif "bye" in user_input or "goodbye" in user_input:
        return "Goodbye! Have a great day."
    else:
        return "I'm not sure how to respond to that. Can you rephrase?"

def main():
    print("RuleBot: Hello! I'm a simple rule-based chatbot. Type 'bye' to exit.")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["bye", "goodbye"]:
            print("RuleBot: Goodbye!")
            break
        response = rule_based_response(user_input)
        print(f"RuleBot: {response}")

if __name__ == "__main__":
    main()