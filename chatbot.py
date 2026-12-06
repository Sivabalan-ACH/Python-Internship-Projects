def main():
    replies = {
        "hours": "We are open from 9 AM to 6 PM.",
        "product": "We offer electronics and accessories.",
        "return": "Returns are accepted within 7 days.",
        "delivery": "Delivery takes 3 to 5 working days."
    }
    print("Pocket Helpdesk: type exit to quit.")
    while True:
        question = input("You: ").lower().strip()
        if question == "exit":
            print("Bot: Goodbye!")
            break
        if question in ("hello", "hi"):
            print("Bot: How can I help?")
            continue
        for keyword, reply in replies.items():
            if keyword in question:
                print("Bot:", reply)
                break
        else:
            print("Bot: Ask about hours, products, returns or delivery.")

if __name__ == "__main__":
    main()
