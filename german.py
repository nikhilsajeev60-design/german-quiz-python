import random




vocab = [
    {"word": "Danke", "answer": "Thank you", "wrong": ["Please", "Sorry", "Goodbye"]},
    {"word": "Bitte", "answer": "Please", "wrong": ["Hello", "Water", "Night"]},
    {"word": "Guten Morgen", "answer": "Good morning", "wrong": ["Good night", "Good evening", "See you"]},
    {"word": "Wasser", "answer": "Water", "wrong": ["Bread", "Milk", "Tea"]},
    {"word": "Entschuldigung", "answer": "Excuse me", "wrong": ["Thanks", "Welcome", "Please"]},
    {"word": "Tschüss", "answer": "Bye", "wrong": ["Hello", "Yes", "No"]},
    {"word": "Brot", "answer": "Bread", "wrong": ["Water", "House", "Book"]},
    {"word": "Milch", "answer": "Milk", "wrong": ["Bread", "Friend", "Book"]},
    {"word": "Haus", "answer": "House", "wrong": ["Book", "Milk", "Friend"]},
    {"word": "Buch", "answer": "Book", "wrong": ["House", "Water", "Bread"]},
    {"word": "Freund", "answer": "Friend", "wrong": ["Milk", "House", "Yes"]},
    {"word": "Ja", "answer": "Yes", "wrong": ["No", "Please", "Bye"]},
]

sentences = [
    {"english": "I drink water.", "german": "Ich trinke ___.", "answer": "Wasser", "wrong": ["Brot", "Haus", "Buch"]},
    {"english": "I eat bread.", "german": "Ich esse ___.", "answer": "Brot", "wrong": ["Wasser", "Haus", "Freund"]},
    {"english": "I have a book.", "german": "Ich habe ein ___.", "answer": "Buch", "wrong": ["Wasser", "Brot", "Milch"]},
    {"english": "Good morning, my friend.", "german": "Guten Morgen, mein ___.", "answer": "Freund", "wrong": ["Haus", "Brot", "Buch"]},
    {"english": "Thank you very much.", "german": "___ schön.", "answer": "Danke", "wrong": ["Bitte", "Tschüss", "Ja"]},
    {"english": "I am from India.", "german": "Ich komme aus ___.", "answer": "Indien", "wrong": ["Wasser", "Brot", "Haus"]},
]

LETTERS = ["A", "B", "C", "D"]




def ask(prompt_lines, answer, wrong):
    """Ask one question. Repeats until the correct option is typed."""
    options = wrong + [answer]
    random.shuffle(options)

    print("-" * 50)
    for line in prompt_lines:
        print(line)
    print("-" * 50)

    for letter, option in zip(LETTERS, options):
        print(f"{letter}. {option}")


    while True:
        choice = input("Please enter your choice (A-D): ").strip().upper()

        if choice in LETTERS and options[LETTERS.index(choice)] == answer:
            print("Richtig! (Correct!)")
            return

        print("Wrong! Try again.")


def vocab_prompt(item):
    return [f"What does '{item['word']}' mean?"]


def sentence_prompt(item):
    return ["Translate this sentence into German:",
            f"English: {item['english']}",
            f"German:  {item['german']}"]


def run_quiz(items, make_prompt):
    random.shuffle(items)
    for item in items:
        ask(make_prompt(item), item["answer"], item["wrong"])


def main():
    print("=== German Quiz ===")
    print("1. Vocabulary quiz")
    print("2. Sentence quiz")
    mode = input("Choose 1 or 2: ").strip()
    while mode not in ("1", "2"):
        mode = input("Please enter 1 or 2: ").strip()

    if mode == "1":
        run_quiz(vocab, vocab_prompt)
    else:
        run_quiz(sentences, sentence_prompt)

    print("-" * 50)
    print("Quiz finished. Gut gemacht!")


main()