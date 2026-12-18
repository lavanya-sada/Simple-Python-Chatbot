
def chatbot_response(user_input):
    user_input = user_input.lower().strip()

    if user_input in ["hi", "hello", "hey"]:
        return "Hello! How are you?"

    elif "how are you" in user_input:
        return "I am fine! Thank you."

    elif "your name" in user_input:
        return "I am your Python Chatbot."

    elif "good morning" in user_input:
        return "Good Morning! Have a nice day."

    elif "good afternoon" in user_input:
        return "Good Afternoon!"

    elif "thank" in user_input:
        return "You're welcome!"

    elif user_input in ["bye", "exit", "quit"]:
        return "Goodbye! Have a nice day."

    elif user_input == "":
        return "Please enter something."

    else:
        return "Sorry, I don't understand that."


print("Welcome to AI Chatbot!")

name = input("Please enter your name: ")
print("Chatbot: Hello", name + "! How can I help you?")

while True:
    user = input("You: ")
    response = chatbot_response(user)
    print("Chatbot:", response)

    if user.lower().strip() in ["bye", "exit", "quit"]:
        break
