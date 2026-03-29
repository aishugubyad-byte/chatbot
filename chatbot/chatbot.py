def get_response(message):
    message = message.lower()
    if "hello" in message:
        return "Hi!"
    elif "how are you" in message:
        return "I'm fine, thanks!"
    elif "bye" in message:
        return "Goodbye!"
    else:
        return "I don't understand."

print("Chatbot: Hello! I'm a simple chatbot. Type 'bye' to exit.")
while True:
    user_input = input("You: ")
    response = get_response(user_input)
    print("Bot:", response)
    if "bye" in user_input.lower():
        break