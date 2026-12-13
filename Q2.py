print("Simple College Chatbot")
print("Ask about admission, courses, fees, library or timings.")
while True:
    query = input("You: ").lower()
    if query == "exit":
        print("Bot: Thank you")
        break
    elif "admission" in query:
        print("Bot: Contact the college admission office for admission details.")
    elif "course" in query:
        print("Bot: The college offers undergraduate and postgraduate courses.")
    elif "fee" in query:
        print("Bot: Please contact the accounts section for fee details.")
    elif "library" in query:
        print("Bot: The library provides books and study materials.")
    elif "time" in query or "timing" in query:
        print("Bot: Contact the college office for working hours.")
    else:
        print("Bot: Sorry, I cannot understand your question.")
