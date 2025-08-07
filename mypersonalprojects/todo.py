
import tkinter as tk
from tkinter import messagebox, filedialog, ttk
from tkcalendar import DateEntry
from plyer import notification
from datetime import datetime, timedelta
import threading
import time
import pandas as pd


class TodoApp:
    THEMES = {
        "Light": {
            "bg": "#ffffff",
            "header_bg": "#3498db",
            "header_fg": "white",
            "btn_bg": "#2980b9",
            "btn_fg": "white",
            "entry_bg": "#ecf0f1",
            "listbox_bg": "#ffffff",
            "select_bg": "#d6eaf8"
        },
        "Dark": {
            "bg": "#2c3e50",
            "header_bg": "#1a252f",
            "header_fg": "white",
            "btn_bg": "#34495e",
            "btn_fg": "white",
            "entry_bg": "#95a5a6",
            "listbox_bg": "#2c3e50",
            "select_bg": "#5dade2"
        }
    }

    def __init__(self, root):
        self.root = root
        self.root.title("✅ To-Do List with Calendar & Time")
        self.root.geometry("600x750")
        self.root.resizable(False, False)

        self.tasks = []
        self.current_theme = "Light"

        self.create_widgets()
        self.apply_theme(self.current_theme)
        self.start_notification_thread()

    def create_widgets(self):
        # Theme selector
        theme_frame = tk.Frame(self.root)
        theme_frame.pack(fill=tk.X, pady=5)
        tk.Label(theme_frame, text="Theme:", font=("Helvetica", 10)).pack(side=tk.LEFT, padx=5)
        self.theme_combo = ttk.Combobox(theme_frame, values=list(self.THEMES.keys()), state="readonly", width=10)
        self.theme_combo.set(self.current_theme)
        self.theme_combo.pack(side=tk.LEFT)
        self.theme_combo.bind("<<ComboboxSelected>>", self.on_theme_change)

        # Header
        self.header_frame = tk.Frame(self.root, height=60)
        self.header_frame.pack(fill=tk.X)
        self.header_label = tk.Label(self.header_frame, text="🗓️ My Task List", font=("Helvetica", 20, "bold"))
        self.header_label.pack(pady=10)

        # Entry + Date + Time Picker
        entry_frame = tk.Frame(self.root)
        entry_frame.pack(pady=10)

        self.task_entry = tk.Entry(entry_frame, font=("Helvetica", 14), width=25, bd=2, relief="solid")
        self.task_entry.grid(row=0, column=0, padx=5)

        self.date_picker = DateEntry(entry_frame, font=("Helvetica", 12), width=12, date_pattern='yyyy-mm-dd')
        self.date_picker.grid(row=0, column=1, padx=5)

        self.hour_combo = ttk.Combobox(entry_frame, values=[f"{i:02d}" for i in range(24)], width=3, state="readonly")
        self.hour_combo.set("09")
        self.hour_combo.grid(row=0, column=2)

        self.minute_combo = ttk.Combobox(entry_frame, values=[f"{i:02d}" for i in range(60)], width=3, state="readonly")
        self.minute_combo.set("00")
        self.minute_combo.grid(row=0, column=3)

        # Buttons
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=10)
        buttons = [
            ("Add Task", self.add_task),
            ("Edit Task", self.edit_task),
            ("Delete Task", self.delete_task),
            ("Mark Completed", self.mark_completed),
            ("Sort Tasks", self.sort_tasks),
            ("Save Tasks", self.save_tasks),
            ("Load Tasks", self.load_tasks),
            ("Export to Excel", self.export_to_excel),
            ("Select All", self.select_all_tasks)
        ]
        self.button_widgets = []
        for i, (text, cmd) in enumerate(buttons):
            btn = tk.Button(btn_frame, text=text, command=cmd, width=18)
            btn.grid(row=i // 2, column=i % 2, padx=10, pady=5)
            self.button_widgets.append(btn)

        # Listbox
        list_frame = tk.Frame(self.root)
        list_frame.pack(pady=10)

        self.task_listbox = tk.Listbox(list_frame, width=65, height=20, font=("Helvetica", 12), selectmode=tk.EXTENDED)
        self.task_listbox.pack(side=tk.LEFT)

        scrollbar = tk.Scrollbar(list_frame, command=self.task_listbox.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.task_listbox.config(yscrollcommand=scrollbar.set)

    def apply_theme(self, theme_name):
        theme = self.THEMES[theme_name]
        self.root.config(bg=theme["bg"])
        self.header_frame.config(bg=theme["header_bg"])
        self.header_label.config(bg=theme["header_bg"], fg=theme["header_fg"])
        self.task_entry.config(bg=theme["entry_bg"])
        self.task_listbox.config(bg=theme["listbox_bg"], fg=theme["btn_fg"],
                                 selectbackground=theme["select_bg"])

        for btn in self.button_widgets:
            btn.config(bg=theme["btn_bg"], fg=theme["btn_fg"], activebackground=theme["select_bg"])

    def on_theme_change(self, event):
        self.apply_theme(self.theme_combo.get())

    def add_task(self):
        task = self.task_entry.get().strip()
        due_date = self.date_picker.get_date()
        try:
            hour = int(self.hour_combo.get())
            minute = int(self.minute_combo.get())
        except ValueError:
            messagebox.showwarning("Time Error", "Please select a valid time.")
            return

        if not task:
            messagebox.showwarning("Input Error", "Enter a task name.")
            return

        due_datetime = datetime.combine(due_date, datetime.min.time()) + timedelta(hours=hour, minutes=minute)
        task_str = f"{task} | Due: {due_datetime.strftime('%Y-%m-%d %H:%M')}"
        self.task_listbox.insert(tk.END, task_str)
        self.tasks.append({'task': task, 'due_datetime': due_datetime, 'completed': False})
        self.task_entry.delete(0, tk.END)

    def edit_task(self):
        selected = self.task_listbox.curselection()
        if selected:
            task_str = self.task_listbox.get(selected)
            task_name = task_str.split(" | ")[0].replace("[✔] ", "")
            self.task_entry.delete(0, tk.END)
            self.task_entry.insert(0, task_name)
            self.task_listbox.delete(selected)
            self.tasks = [t for t in self.tasks if t['task'] != task_name]

    def delete_task(self):
        selected = self.task_listbox.curselection()
        for i in reversed(selected):
            task_str = self.task_listbox.get(i)
            task_name = task_str.split(" | ")[0].replace("[✔] ", "")
            self.task_listbox.delete(i)
            self.tasks = [t for t in self.tasks if t['task'] != task_name]

    def mark_completed(self):
        selected = self.task_listbox.curselection()
        for i in selected:
            task_str = self.task_listbox.get(i)
            if "[✔]" in task_str:
                continue
            task_name = task_str.split(" | ")[0]
            for t in self.tasks:
                if t['task'] == task_name:
                    t['completed'] = True
            self.task_listbox.delete(i)
            self.task_listbox.insert(i, f"[✔] {task_str}")

    def sort_tasks(self):
        self.tasks.sort(key=lambda t: t['task'].lower())
        self.update_task_listbox()

    def update_task_listbox(self):
        self.task_listbox.delete(0, tk.END)
        for t in self.tasks:
            prefix = "[✔] " if t['completed'] else ""
            self.task_listbox.insert(tk.END, f"{prefix}{t['task']} | Due: {t['due_datetime'].strftime('%Y-%m-%d %H:%M')}")

    def save_tasks(self):
        filepath = filedialog.asksaveasfilename(defaultextension=".txt")
        if filepath:
            with open(filepath, 'w') as f:
                for task in self.task_listbox.get(0, tk.END):
                    f.write(task + "\n")
            messagebox.showinfo("Saved", "Tasks saved!")

    def load_tasks(self):
        filepath = filedialog.askopenfilename(filetypes=[("Text Files", "*.txt")])
        if filepath:
            with open(filepath, 'r') as f:
                lines = f.readlines()
            self.task_listbox.delete(0, tk.END)
            self.tasks.clear()
            for line in lines:
                line = line.strip()
                self.task_listbox.insert(tk.END, line)
                if " | Due: " in line:
                    task_name, due_str = line.split(" | Due: ")
                    completed = "[✔]" in task_name
                    task_name = task_name.replace("[✔] ", "")
                    due_datetime = datetime.strptime(due_str, "%Y-%m-%d %H:%M")
                    self.tasks.append({'task': task_name, 'due_datetime': due_datetime, 'completed': completed})

    def export_to_excel(self):
        filepath = filedialog.asksaveasfilename(defaultextension=".xlsx")
        if filepath:
            df = pd.DataFrame([{
                "Task": t['task'],
                "Due Date": t['due_datetime'].strftime("%Y-%m-%d %H:%M"),
                "Completed": "Yes" if t['completed'] else "No"
            } for t in self.tasks])
            df.to_excel(filepath, index=False)
            messagebox.showinfo("Exported", "Tasks exported to Excel.")

    def select_all_tasks(self):
        self.task_listbox.select_set(0, tk.END)

    def notify_overdue_tasks(self):
        while True:
            time.sleep(60)
            now = datetime.now()
            for task in self.tasks:
                if not task['completed']:
                    diff = (task['due_datetime'] - now).total_seconds()
                    if diff < 0:
                        notification.notify(title="Overdue Task!", message=f"{task['task']} is overdue!")
                    elif 0 <= diff < 3600:
                        notification.notify(title="Upcoming Task", message=f"{task['task']} is due soon!")

    def start_notification_thread(self):
        threading.Thread(target=self.notify_overdue_tasks, daemon=True).start()


if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()
