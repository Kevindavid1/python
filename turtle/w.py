import tkinter as tk
from tkinter import messagebox

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List App")
        self.root.geometry("400x450")

        self.tasks = []

        self.title_label = tk.Label(root, text="My To-Do List", font=("Helvetica", 18, "bold"))
        self.title_label.pack(pady=10)

        self.task_entry = tk.Entry(root, font=("Helvetica", 14), width=26)
        self.task_entry.pack(pady=10)

        self.add_button = tk.Button(root, text="Add Task", command=self.add_task)
        self.add_button.pack(pady=5)

        self.tasks_listbox = tk.Listbox(root, selectmode=tk.SINGLE, font=("Helvetica", 12), width=40, height=10)
        self.tasks_listbox.pack(pady=10)

        self.complete_button = tk.Button(root, text="Mark as Complete", command=self.complete_task)
        self.complete_button.pack(pady=5)

        self.delete_button = tk.Button(root, text="Delete Task", command=self.delete_task)
        self.delete_button.pack(pady=5)

    def add_task(self):
        task = self.task_entry.get()
        if task != "":
            self.tasks_listbox.insert(tk.END, task)
            self.task_entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Input Error", "Please enter a task.")

    def complete_task(self):
        selected = self.tasks_listbox.curselection()
        if selected:
            task = self.tasks_listbox.get(selected)
            self.tasks_listbox.delete(selected)
            self.tasks_listbox.insert(tk.END, f"✔️ {task}")
        else:
            messagebox.showwarning("Selection Error", "Please select a task to mark as complete.")

    def delete_task(self):
        selected = self.tasks_listbox.curselection()
        if selected:
            self.tasks_listbox.delete(selected)
        else:
            messagebox.showwarning("Selection Error", "Please select a task to delete.")

if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()
