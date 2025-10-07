
import random

responses = {
    "hello": ["Hello!", "Hi there!", "Hey!"],
    "how are you?": ["I'm good, thank you.", "I'm doing well, thanks for asking!"],
    "bye": ["Goodbye!", "See you later!", "Bye! Have a nice day!"],
    "default": ["Sorry, I don't understand.", "Could you please rephrase that?", "I'm not sure I follow."],
}

def get_response(message):
   
    message = message.lower()

  
    if message in responses:
        return random.choice(responses[message])
    else:
        return random.choice(responses["default"])


print("Welcome to the ChatBot!")
print("You can start chatting. Type 'bye' to exit.")

while True:
    user_input = input("You: ").strip()
    
    if user_input.lower() == 'bye':
        print("ChatBot: Goodbye!")
        break
    
    response = get_response(user_input)
    print("ChatBot:", response)
