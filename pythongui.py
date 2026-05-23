import random
import tkinter as tk
from tkinter import messagebox

# List of sentences to scramble
sentences = [
    "The sun is setting.",
    "Cats love to nap.",
    "Dogs bark at strangers.",
    "The music is playing.",
    "Teachers inspire young minds.",
    "The car is moving fast.",
    "The wall is painted.",
    "Flowers bloom in spring.",
    "They are reading novels.",
    "Birds sing in morning.",
    "The bag is behind the chair.",
    "Kamlesh is playing cricket.",
    "The door is open.",
    "The book is on the table.",
    "Floors need to be cleaned.",
    "Walls can tell stories.",
    "The chair is broken.",
    "The house is big.",
    "The cat is sleeping.",
]

class SentenceScrambleGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Sentence Scramble Game")

        # Set background color
        self.root.config(bg="#f0f8ff")  # Light blue background

        self.score = 0
        self.num_questions = 0
        self.current_question = 0
        self.remaining_time = 60  # Set initial timer for each question to 60 seconds

        # Title label
        self.label = tk.Label(root, text="How many questions do you want to play?", bg="#f0f8ff", font=("Arial", 16), fg="#333")
        self.label.pack(pady=10)

        # Entry for number of questions
        self.entry = tk.Entry(root, font=("Arial", 14))
        self.entry.pack(pady=10)

        # Start button
        self.start_button = tk.Button(root, text="Start Game", command=self.start_game, bg="#4CAF50", fg="white", font=("Arial", 12))
        self.start_button.pack(pady=10)

        # Question label
        self.question_label = tk.Label(root, text="", font=("Arial", 14), bg="#f0f8ff", fg="#333")
        self.question_label.pack(pady=10)

        # Answer entry
        self.answer_entry = tk.Entry(root, font=("Arial", 14))
        self.answer_entry.pack(pady=10)

        # Submit button
        self.submit_button = tk.Button(root, text="Submit Answer", command=self.submit_answer, bg="#2196F3", fg="white", font=("Arial", 12))
        self.submit_button.pack(pady=10)

        # Score label
        self.score_label = tk.Label(root, text="", font=("Arial", 12), bg="#f0f8ff", fg="#333")
        self.score_label.pack(pady=10)

        # Timer label
        self.timer_label = tk.Label(root, text="Time left: 60", font=("Arial", 12), bg="#f0f8ff", fg="#333")
        self.timer_label.pack(pady=10)

        self.timer_running = False  # Flag to check if the timer is currently running

    def scramble_word(self, word):
        word_list = list(word)
        random.shuffle(word_list)
        return ''.join(word_list)

    def scramble_sentence(self, sentence):
        words = sentence.split()
        scrambled_words = [self.scramble_word(word) for word in words]
        return ' '.join(scrambled_words)

    def generate_random_sentence(self):
        return random.choice(sentences)

    def start_game(self):
        self.num_questions = int(self.entry.get())
        self.score = 0
        self.current_question = 0
        self.remaining_time = 60  # Reset timer for each question to 60 seconds
        self.timer_label.config(text="Time left: 60")
        self.next_question()

    def next_question(self):
        if self.current_question < self.num_questions:
            self.random_sentence = self.generate_random_sentence()
            scrambled_sentence = self.scramble_sentence(self.random_sentence)
            self.question_label.config(text=f"Unscramble the sentence: {scrambled_sentence}")
            self.answer_entry.delete(0, tk.END)
            self.remaining_time = 60  # Reset to 60 seconds for the next question
            self.timer_running = True  # Start timer

            self.countdown()  # Start the countdown for the next question
        else:
            messagebox.showinfo("Game Over", f"Your final score is {self.score} out of {self.num_questions}")
            self.root.quit()

    def countdown(self):
        if self.remaining_time > 0 and self.timer_running:
            self.timer_label.config(text=f"Time left: {self.remaining_time}")
            self.remaining_time -= 1
            self.root.after(1000, self.countdown)  # Call countdown every second
        elif self.remaining_time == 0:
            self.timer_running = False  # Stop the timer when time's up
            messagebox.showwarning("Time's up!", "You took too long to answer.")
            self.current_question += 1
            self.score_label.config(text=f"Current score: {self.score} out of {self.num_questions}")
            self.next_question()

    def submit_answer(self):
        user_answer = self.answer_entry.get().strip()
        self.timer_running = False  # Stop the timer when the answer is submitted

        if user_answer.lower() == self.random_sentence.lower():
            self.score += 1
            messagebox.showinfo("Correct!", "Your answer is correct!")
        else:
            messagebox.showerror("Incorrect", f"Sorry, the correct answer is: {self.random_sentence}")

        self.current_question += 1
        self.remaining_time = 60  # Reset the timer for the next question
        self.score_label.config(text=f"Current score: {self.score} out of {self.num_questions}")
        self.next_question()

if __name__ == "__main__":
    root = tk.Tk()
    game = SentenceScrambleGame(root)
    root.mainloop()