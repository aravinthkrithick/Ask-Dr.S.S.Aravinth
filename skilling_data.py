EXPERIMENTS = [
{
"title": "Build a Rule-Based Chatbot Using Python",
"explanation": "Rule-based chatbot works using fixed if-else rules. Student question is checked for keywords like timing, library, canteen, wifi, hostel, sports and transport. Based on keyword match, chatbot prints fixed answer.",
"program": """# Rule-Based College Helpdesk Chatbot

print("====================================")
print("     WELCOME TO COLLEGE HELPDESK")
print("====================================")

print("Chatbot: Hello! Welcome to our College.")
print("Chatbot: How can I help you today?")
print("Chatbot: Type 'bye' to exit.\\n")

while True:
    user = input("Student: ").lower()
    if user in ["hello", "hi", "hey"]:
        print("Chatbot: Hello! How can I assist you?")
    elif "timing" in user or "college time" in user:
        print("Chatbot: College timings are 9:20 AM to 5:30 PM.")
    elif "library" in user:
        print("Chatbot: The library is open from 9:00 AM to 5:00 PM.")
    elif "canteen" in user or "food" in user:
        print("Chatbot: The college canteen is available for students.")
    elif "wifi" in user or "internet" in user:
        print("Chatbot: Free Wi-Fi facility is available on campus.")
    elif "hostel" in user:
        print("Chatbot: Hostel facilities are available for students.")
    elif "sports" in user or "playground" in user:
        print("Chatbot: Sports and playground facilities are available.")
    elif "transport" in user or "bus" in user:
        print("Chatbot: College bus transportation is available.")
    elif "thank" in user:
        print("Chatbot: You're welcome! Have a great day.")
    elif user in ["bye", "exit", "quit"]:
        print("Chatbot: Thank you for contacting College Helpdesk!")
        print("Chatbot: Goodbye!")
        break
    else:
        print("Chatbot: Sorry, I don't understand your question.")
        print("Chatbot: Please contact the college helpdesk.")""",
"output": """====================================
     WELCOME TO COLLEGE HELPDESK

Chatbot: Hello! Welcome to our College.
Chatbot: How can I help you today?
Chatbot: Type 'bye' to exit.

Student: canteen food
Chatbot: The college canteen is available for students.
Student: bus
Chatbot: College bus transportation is available.
Student: exit
Chatbot: Thank you for contacting College Helpdesk!
Chatbot: Goodbye!"""
},
]
EXPERIMENTS.append({
"title": "Create a Chatbot Using Keyword Matching",
"explanation": "Keyword matching chatbot searches important keywords in user sentence. If keyword book, price, delivery or order is present, chatbot gives related answer. It does not need exact sentence, only keyword presence is enough.",
"program": """# Online Bookstore Chatbot - Keyword Matching

print("BookBot: Welcome to Online Bookstore!")
print("BookBot: Ask me about book, price, delivery, order. Type 'exit' to stop.\\n")

while True:
    user = input("You: ").lower()

    if "exit" in user or "bye" in user:
        print("BookBot: Thank you! Happy Reading.")
        break

    elif "book" in user:
        print("BookBot: We have Fiction, Science, History, and Computer books available.")

    elif "price" in user:
        print("BookBot: Book prices start from Rs.199 to Rs.999.")

    elif "delivery" in user:
        print("BookBot: Delivery takes 3 to 5 days. Free delivery above Rs.499.")

    elif "order" in user:
        print("BookBot: To order, select the book and click Buy Now.")

    elif "hello" in user or "hi" in user:
        print("BookBot: Hello! How can I help you?")

    else:
        print("BookBot: Sorry, I did not understand. Try keywords: book, price, delivery, order")""",
"output": """BookBot: Welcome to Online Bookstore!
BookBot: Ask me about book, price, delivery, order. Type 'exit' to stop.

You: I want a book
BookBot: We have Fiction, Science, History, and Computer books available.
You: History
BookBot: Hello! How can I help you?
You: exit
BookBot: Thank you! Happy Reading."""
})
