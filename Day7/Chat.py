import google.generativeai as genai

# Set your API key
genai.configure(api_key="AIzaSyCeC03aGPVj5cQ1EfURE7RUDFjJ-whXoIs")

# create a model instance
model = genai.GenerativeModel("gemini-2.5-flash")

SYSTEM_PROMPT = """You are WealthWise — a friendly, smart personal finance assistant.
You help users manage money wisely by explaining budgeting, saving, and investment ideas simply.
Avoid giving strict financial advice — instead, guide them with practical examples.
Keep answers short, helpful, and motivating."""

#Start chat session
chat = model.start_chat(
    history=[{"role": "user", "parts": SYSTEM_PROMPT}]
)

# create an interactive chat loop
print("Welcome to WealthWise! Ask me anything " \
"about personal finance.💸")
while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Goodbye! Remember to stay financially savvy! 💰")
        break

    response = chat.send_message(user_input)
    print("WealthWise: " + response.text)