responses = {
    "hello": "Hello! How can I help you?",
    "hi": "Hi! Nice to meet you.",
    "how are you": "I am fine, thank you!",
    "what is your name": "My name is SmartBot.",
    "who are you": "I am a rule-based AI chatbot.",

    "help": "Yes, I can help you. Ask me a basic question.",
    "help me": "Yes, I can help you. Ask me a basic question.",
    "can you help me": "Of course! How can I help you?",

    "whats the weather": "Sorry, I cannot check live weather yet.",
    "what is the weather": "Sorry, I cannot check live weather yet.",

    "thanks": "You are welcome!"
}

exit_commands = ["bye", "exit", "quit", "goodbye"]

print("Bot: Hello! I am SmartBot.")
print("Bot: Type 'exit' to close the chatbot.")

while True:
    user_input = input("You: ").lower().strip()

    if user_input in exit_commands:
        print("Bot: Goodbye! Have a nice day.")
        break

    response = responses.get(
        user_input,
        "Sorry, I do not understand your question."
    )

    print("Bot:", response)