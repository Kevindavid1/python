import tkinter as tk
from tkinter import messagebox

# Programming quiz questions
questions = [
    {
        "question": "Which language is known as the backbone of web development?",
        "options": ["Python", "JavaScript", "C++", "Java"],
        "answer": "JavaScript"
    },
    {
        "question": "Which language is best for system programming?",
        "options": ["C", "HTML", "JavaScript", "CSS"],
        "answer": "C"
    },
    {
        "question": "What does OOP stand for?",
        "options": ["Object Oriented Program", "Open Original Process", "Object Oriented Programming", "None"],
        "answer": "Object Oriented Programming"
    },
    {
        "question": "Which keyword is used to define a constant in C++?",
        "options": ["const", "#define", "static", "immutable"],
        "answer": "const"
    },
    {
        "question": "Which one is not a programming language?",
        "options": ["HTML", "Python", "C#", "Java"],
        "answer": "HTML"
    },
    {
        "question": "What symbol is used to end a statement in C++?",
        "options": [":", ".", ";", "\\"],
        "answer": ";"
    },
    {
        "question": "Which of the following is a loop structure?",
        "options": ["if", "switch", "for", "break"],
        "answer": "for"
    },
    {
        "question": "Which language is used for developing Android Apps?",
        "options": ["Kotlin", "Swift", "Python", "PHP"],
        "answer": "Kotlin"
    },
    {
        "question": "Who developed the C programming language?",
        "options": ["Bjarne Stroustrup", "Dennis Ritchie", "James Gosling", "Guido van Rossum"],
        "answer": "Dennis Ritchie"
    },
    {
        "question": "Which operator is used for comparison?",
        "options": ["=", ":", "==", "!"],
        "answer": "=="
    }
]

class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🌟 Programming Quiz App")
        self.root.geometry("550x550")
        self.root.configure(bg="#f0f8ff")
        self.user_data = {}
        self.current_q = 0
        self.user_answers = []

        self.show_signup()

    def show_signup(self):
        self.clear()
        tk.Label(self.root, text="📘 Student Sign Up", font=("Helvetica", 18, "bold"), bg="#f0f8ff", fg="#333").pack(pady=15)

        tk.Label(self.root, text="Name", bg="#f0f8ff").pack()
        self.name_entry = tk.Entry(self.root, width=30)
        self.name_entry.pack()

        tk.Label(self.root, text="Age", bg="#f0f8ff").pack()
        self.age_entry = tk.Entry(self.root, width=30)
        self.age_entry.pack()

        tk.Label(self.root, text="Date of Birth (DD/MM/YYYY)", bg="#f0f8ff").pack()
        self.dob_entry = tk.Entry(self.root, width=30)
        self.dob_entry.pack()

        tk.Button(self.root, text="Start Quiz", command=self.start_quiz, bg="#4CAF50", fg="white", font=("Arial", 12)).pack(pady=15)

    def start_quiz(self):
        name = self.name_entry.get()
        age = self.age_entry.get()
        dob = self.dob_entry.get()

        if not (name and age and dob):
            messagebox.showerror("Error", "Please fill all fields.")
            return

        self.user_data = {"name": name, "age": age, "dob": dob}
        self.show_question()

    def show_question(self):
        self.clear()
        question = questions[self.current_q]

        tk.Label(self.root, text=f"Q{self.current_q+1}: {question['question']}",
                 wraplength=500, font=("Arial", 13, "bold"), bg="#f0f8ff", fg="#1f2937").pack(pady=10)

        self.selected_option = tk.StringVar()
        self.selected_option.set(None)

        for option in question["options"]:
            tk.Radiobutton(self.root, text=option, variable=self.selected_option, value=option,
                           bg="#f0f8ff", anchor="w", font=("Arial", 11)).pack(fill="x", padx=20)

        if self.current_q < len(questions) - 1:
            tk.Button(self.root, text="Next", command=self.next_question,
                      bg="#2196F3", fg="white", font=("Arial", 12)).pack(pady=15)
        else:
            tk.Button(self.root, text="Finish", command=self.finish_quiz,
                      bg="#ff5722", fg="white", font=("Arial", 12)).pack(pady=15)

    def next_question(self):
        selected = self.selected_option.get()
        if not selected:
            messagebox.showwarning("No Selection", "Please select an option.")
            return
        self.user_answers.append(selected)
        self.current_q += 1
        self.show_question()

    def finish_quiz(self):
        selected = self.selected_option.get()
        if not selected:
            messagebox.showwarning("No Selection", "Please select an option.")
            return
        self.user_answers.append(selected)
        self.show_results()

    def show_results(self):
        self.clear()
        tk.Label(self.root, text=f"🎉 Results for {self.user_data['name']}", font=("Helvetica", 16, "bold"),
                 bg="#f0f8ff", fg="#333").pack(pady=10)

        # Scrollable frame
        canvas = tk.Canvas(self.root, height=330, bg="#eaf4ff", bd=0, highlightthickness=0)
        scrollbar = tk.Scrollbar(self.root, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg="#eaf4ff")

        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(
                scrollregion=canvas.bbox("all")
            )
        )

        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True, padx=10)
        scrollbar.pack(side="right", fill="y")

        score = 0
        for i, q in enumerate(questions):
            user_ans = self.user_answers[i]
            correct_ans = q['answer']
            is_correct = user_ans == correct_ans

            result_text = f"Q{i+1}: {q['question']}\n" \
                          f"Your Answer: {user_ans}\n" \
                          f"Correct Answer: {correct_ans}\n" \
                          f"{'✅ Correct' if is_correct else '❌ Incorrect'}\n"

            color = "#388e3c" if is_correct else "#d32f2f"
            tk.Label(scrollable_frame, text=result_text, justify="left", wraplength=480,
                     bg="#eaf4ff", fg=color, font=("Arial", 10)).pack(pady=5, anchor="w")

            if is_correct:
                score += 1

        # Score display and Retry Button
        tk.Label(self.root, text=f"🎯 Total Score: {score} / {len(questions)}",
                 font=("Arial", 15, "bold"), fg="#0d47a1", bg="#f0f8ff").pack(pady=10)

        tk.Button(self.root, text="🔄 Retry Quiz", command=self.retry_quiz,
                  bg="#ff9800", fg="white", font=("Arial", 12)).pack(pady=5)

    def retry_quiz(self):
        self.user_answers = []
        self.current_q = 0
        self.show_signup()

    def clear(self):
        for widget in self.root.winfo_children():
            widget.destroy()

# Run the app
root = tk.Tk()
app = QuizApp(root)
root.mainloop()
