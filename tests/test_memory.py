from app.memory.conversation import ConversationMemory

memory = ConversationMemory("You are a helpful assistant.")

memory.add_user_message("Hi")
memory.add_assistant_message("Hello!")
memory.add_user_message("I need help with refund.")
memory.add_assistant_message("Sure, I can help.")

print(memory.get_messages())