knowledge_base = {
    "greeting": [
        "hello", "hi", "hey", "good morning",
        "yo", "sup", "good evening", "hiya"
    ],

    "how_are_you": [
        "how are you", "how's it going",
        "how are things", "how do you feel"
    ],

    "name": [
        "what is your name",
        "who are you",
        "tell me your name",
        "your age",
        "how old are you"
    ],

    "help": [
        "help",
        "what can you do",
        "commands",
        "options"
    ],

    "thanks": [
        "thank you",
        "thanks",
        "thx",
        "appreciate it"
    ],

    "joke": [
        "joke",
        "make me laugh",
        "say something funny"
    ],

    "bye": [
        "bye",
        "goodbye",
        "exit",
        "quit",
        "see you"
    ]
}

responses = {
    "greeting": "Good day! I am delighted to assist you.",

    "how_are_you": "I am functioning perfectly, thank you for asking.",

    "name": "I am ButlerBot, your formal rule-based assistant.",

    "age": "As a computer program, I do not have an age, but I was created quite recently.",

    "help": "I can answer questions about my name, tell jokes, respond to greetings, and assist with basic conversation.",

    "thanks": "You are most welcome. It is my pleasure to assist you.",

    "joke": "Why do programmers prefer dark mode? Because light attracts bugs.",

    "bye": "Farewell. I wish you a wonderful day ahead."
}

print("ButlerBot: Greetings! Type 'bye' to exit.")

while True:
    user_input = input("You: ")
    user_input = user_input.lower().strip()

    matched_intent = None

    for intent, keywords in knowledge_base.items():
        for keyword in keywords:
            if keyword in user_input:
                matched_intent = intent
                break

        if matched_intent:
            break

    # Nested condition inside the "name" intent
    if matched_intent == "name":

        if "your age" in user_input or "how old are you" in user_input:
            print("ButlerBot:", responses["age"])

        else:
            print("ButlerBot:", responses["name"])

    elif matched_intent == "bye":
        print("ButlerBot:", responses["bye"])
        break

    elif matched_intent:
        print("ButlerBot:", responses[matched_intent])

    else:
        print("ButlerBot: I beg your pardon, but I did not understand that request.")