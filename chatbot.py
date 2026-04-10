def simple_chatbot():
    print("Chatbot: Hello! I'm your first bot. Type 'bye' to exit.")
    
    while True:
        user_input = input("You: ").lower()
        
        if "hello" in user_input or "hi" in user_input:
            print("Chatbot: Hi there! How can I help you today?")
        elif "your name" in user_input:
            print("Chatbot: I'm a simple Python bot!")
        elif "how are you" in user_input:
            print("Chatbot: I'm just code, but I'm doing great!")
        elif "bye" in user_input:
            print("Chatbot: Goodbye! Have a nice day.")
            break
        else:
            print("Chatbot: I'm not sure how to respond to that yet.")

if __name__ == "__main__":
    simple_chatbot()
