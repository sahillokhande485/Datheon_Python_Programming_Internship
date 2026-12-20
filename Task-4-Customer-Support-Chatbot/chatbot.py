
# =====================================================
# DATHEON PYTHON PROGRAMMING INTERNSHIP
# Task 4: Rule-Based Customer Support Chatbot
# =====================================================

import json
import re
from pathlib import Path


class CustomerSupportChatbot:

    def __init__(self):
        self.faq_data = self.load_faq()
        self.state = "greeting"

    # Load the provided JSON dataset
    def load_faq(self):

        try:
            file_path = Path(__file__).parent / "faq.json"

            with open(file_path, "r", encoding="utf-8") as file:
                return json.load(file)

        except FileNotFoundError:
            print("Error: faq.json file not found.")
            raise SystemExit(1)

        except json.JSONDecodeError as error:
            print("Invalid JSON file:", error)
            raise SystemExit(1)

    # Normalize user input
    def normalize_input(self, text):

        text = text.lower().strip()
        text = re.sub(r"[^\w\s]", " ", text)
        text = re.sub(r"\s+", " ", text)

        return text

    # Check exit commands
    def check_exit(self, text):

        return bool(
            re.search(r"\b(bye|exit|quit)\b", text)
        )

    # Identify greetings
    def check_greeting(self, text):

        for greeting in self.faq_data["greetings"]:

            pattern = r"\b" + re.escape(greeting) + r"\b"

            if re.search(pattern, text):
                return True

        return False

    # Calculate keyword matching score
    def calculate_score(self, user_input, question):

        stop_words = {
            "what", "are", "your", "how", "do",
            "i", "when", "will", "my", "the",
            "a", "is", "to", "of", "and", "you"
        }

        user_words = set(self.normalize_input(user_input).split())
        question_words = set(self.normalize_input(question).split())

        user_words -= stop_words
        question_words -= stop_words

        if not question_words:
            return 0

        common_words = user_words.intersection(question_words)

        return len(common_words) / len(question_words)

    # Find matching FAQ answers
    def find_faq_answers(self, user_input):

        results = []

        for faq in self.faq_data["faqs"]:

            score = self.calculate_score(
                user_input,
                faq["question"]
            )

            if score >= 0.30:
                results.append((score, faq["answer"]))

        results.sort(key=lambda item: item[0], reverse=True)

        if not results:
            return []

        best_score = results[0][0]

        return [
            answer
            for score, answer in results
            if score >= max(0.30, best_score * 0.75)
        ]

    # Generate chatbot response
    def get_response(self, user_input):

        text = self.normalize_input(user_input)

        if not text:
            return "Please enter a valid message."

        # Exit intent
        if self.check_exit(text):
            self.state = "exit"
            return "Thank you for contacting Datheon. Goodbye!"

        # Greeting intent
        if self.check_greeting(text):
            self.state = "intent_identification"

            return (
                "Hello! Welcome to Datheon Customer Support.\n"
                "How can I help you today?"
            )

        # FAQ matching
        answers = self.find_faq_answers(text)

        if answers:
            self.state = "resolution"

            return "\n".join(
                f"{index}. {answer}"
                for index, answer in enumerate(answers, 1)
            )

        # Fallback response
        self.state = "fallback"

        return (
            "Sorry, I couldn't understand your question.\n"
            "You can ask about business hours, "
            "internship project submission, or certificates."
        )

    # Start chatbot conversation
    def start(self):

        print("=" * 55)
        print("       DATHEON CUSTOMER SUPPORT CHATBOT")
        print("=" * 55)

        print("Bot: Hello! Welcome to Datheon Customer Support.")
        print("Bot: Type 'bye', 'exit', or 'quit' to close.")

        self.state = "intent_identification"

        while self.state != "exit":

            try:
                user_input = input("\nYou: ")

                response = self.get_response(user_input)

                print("\nBot:", response)

            except (KeyboardInterrupt, EOFError):
                print("\nBot: Goodbye!")
                break


# Main program
if __name__ == "__main__":

    chatbot = CustomerSupportChatbot()
    chatbot.start()
