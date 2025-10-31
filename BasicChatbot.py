import datetime

print("")
print("--------------------------------------")
print("Welcome to the Basic Chatbot")
print("--------------------------------------")
print("")

def chatbot():
    while True:
        user = input("You: ").lower().strip()

        if user == "hello" or user == "hi":
            print("Bot: Hi there!")
        elif user == "how are you":
            print("Bot: I'm fine, thanks for asking!")
        elif user == "what is your name":
            print("Bot: I'm your simple Python chatbot.")
        elif user == "who created you":
            print("Bot: I was created by a Python developer.")
        elif user == "what can you do":
            print("Bot: I can chat with you and answer simple questions!")
        elif user == "tell me a joke":
            print("Bot: Why did the computer get cold? Because it left its Windows open! 😂")
        elif user == "what is the time":
            current_time = datetime.datetime.now().strftime("%H:%M:%S")
            print(f"Bot: The current time is {current_time}")
        elif user == "what is the date":
            current_date = datetime.date.today()
            print(f"Bot: Today's date is {current_date}")
        elif user == "where are you from":
            print("Bot: I live inside your computer!")
        elif user == "what is my name":
            print("Bot: You didn’t tell me your name yet!")
        elif user == "bye":
            print("Bot: Goodbye! Have a nice day!")
            break
        else:
            print("Bot: Sorry, I don't understand that.")

print("Type 'bye' to exit the chat.")
print("")
chatbot()
print("")
print("Chat ended.")
