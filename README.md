German Quiz

A small quiz I made in Python to practice my German. It runs in the terminal and asks multiple choice questions.

There are two modes:

Vocabulary: you get a German word and pick the right English meaning
Sentences: you get an English sentence and pick the German word that fills the blank

If you pick the wrong answer it just asks again until you get it right.

How to run it

You only need Python 3 installed. No extra libraries.

First clone the repo:

git clone https://github.com/nikhilsajeev60-design/german-quiz-python.git
cd german-quiz-python

(or just click the green Code button on GitHub and download the ZIP)

Then run it:

python german.py

Then type 1 or 2 to pick a mode, and answer with A, B, C or D.

Here's what a question looks like:

--------------------------------------------------
What does 'Danke' mean?
--------------------------------------------------
A. Please
B. Thank you
C. Goodbye
D. Sorry
Please enter your choice (A-D): B
Richtig! (Correct!)
Adding more words

The words and sentences are just lists at the top of the file, so you can add your own.

Vocabulary:

python
{"word": "Katze", "answer": "Cat", "wrong": ["Dog", "Bird", "Horse"]},

Sentences:

python
{"english": "I drink milk.", "german": "Ich trinke ___.", "answer": "Milch", "wrong": ["Brot", "Haus", "Buch"]},

Try to give 3 wrong answers each. Don't add more than 3, because only 4 options (A-D) are shown.

Things I want to add later
a score at the end
more words
