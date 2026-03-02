from app.agents.customer_support import CustomerSupportAgent

agent = CustomerSupportAgent()

print(agent.handle_user_input("What is your refund policy?"))
print(agent.handle_user_input("I want to speak to a manager."))