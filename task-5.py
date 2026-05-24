# ==========================================
# RULE-BASED CHATBOT USING PYTHON
# ==========================================

print("===================================")
print("      AI RULE-BASED CHATBOT")
print("===================================")

print("\nType 'bye' to exit chatbot.\n")


# ==========================================
# CHATBOT LOOP
# ==========================================

while True:

    user_input = input("You: ").lower()


    # ==========================================
    # GREETINGS
    # ==========================================

    if user_input in ["hello", "hi", "hey"]:

        print("Bot: Hello! How can I help you?")


    # ==========================================
    # ASKING NAME
    # ==========================================

    elif "your name" in user_input:

        print("Bot: I am an AI Chatbot created using Python.")


    # ==========================================
    # ASKING ABOUT AI
    # ==========================================

    elif "what is ai" in user_input:

        print("Bot: AI stands for Artificial Intelligence.")


    # ==========================================
    # ASKING TIME
    # ==========================================

    elif "time" in user_input:

        from datetime import datetime

        current_time = datetime.now().strftime("%H:%M:%S")

        print("Bot: Current Time is", current_time)


    # ==========================================
    # ASKING DATE
    # ==========================================

    elif "date" in user_input:

        from datetime import datetime

        current_date = datetime.now().strftime("%d-%m-%Y")

        print("Bot: Today's Date is", current_date)


    # ==========================================
    # THANK YOU
    # ==========================================

    elif "thank" in user_input:

        print("Bot: You're welcome!")


    # ==========================================
    # GOODBYE
    # ==========================================

    elif user_input == "bye":

        print("Bot: Goodbye! Have a great day.")

        break


    # ==========================================
    # DEFAULT RESPONSE
    # ==========================================

    else:

        print("Bot: Sorry, I don't understand that.")