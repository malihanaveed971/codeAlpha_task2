# Function to determine the chatbot's response based on rules
def get_bot_response(user_input):
    # Convert input to lowercase to make matching flexible
    user_input = user_input.lower().strip()
    
    # Predefined rule-based matching
    if user_input == "hello":
        return "Hi!"
    elif user_input == "how are you":
        return "I'm fine, thanks!"
    elif user_input == "bye":
        return "Goodbye!"
    else:
        return "I'm sorry, I don't understand that phrase. Try saying 'hello', 'how are you', or 'bye'."

# Main program loop
def start_chatbot():
    print("🤖 Chatbot: Hello! I am a simple rule-based chatbot. Type 'bye' to exit.")
    
    while True:
        # Get basic console input
        user_message = input("You: ")
        
        # Get the bot's reaction from our function
        bot_reply = get_bot_response(user_message)
        
        # Print the bot's response
        print(f"🤖 Chatbot: {bot_reply}")
        
        # Break out of the loop if the user says bye
        if user_message.lower().strip() == "bye":
            break

# Run the chatbot application
if __name__ == "__main__":
    start_chatbot()