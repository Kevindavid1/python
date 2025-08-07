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
            "bg": "#FFF8E7",
            "header_bg": "#FF6F61",
            "header_fg": "white",
            "btn_bg": "#FFB347",
            "btn_fg": "black",
            "entry_bg": "#ffffff",
            "listbox_bg": "#fff",
            "select_bg": "#FFDDC1"
        },
        "Dark": {
            "bg": "#2C3E50",
            "header_bg": "#1ABC9C",
            "header_fg": "#2C3E50",
            "btn_bg": "#34495E",
            "btn_fg": "white",
            "entry_bg": "#5D6D7E",
            "listbox_bg": "#566573",
            "select_bg": "#48C9B0"
        }
    }

    def __init__(self, root):
        self.root = root
        self.root.title("🌈 Stylish To-Do List App")
        self.root.geometry("650x750")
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
        self.header_label = tk.Label(self.header_frame, text="🗓️ My Task List", font=("Helvetica", 22, "bold"))
        self.header_label.pack(pady=10)

        # Entry + Date + Time
        entry_frame = tk.Frame(self.root)
        entry_frame.pack(pady=10)

        self.task_entry = tk.Entry(entry_frame, font=("Helvetica", 14), width=25, bd=2, relief="solid")
        self.task_entry.grid(row=0, column=0, padx=5)

        self.date_picker = DateEntry(entry_frame, font=("Helvetica", 12), width=12, date_pattern='yyyy-mm-dd')
        self.date_picker.grid(row=0, column=1, padx=5)

        self.hour_combo = ttk.Combobox(entry_frame, values=[f"{i:02}" for i in range(24)], width=3, state="readonly")
        self.hour_combo.set("09")
        self.hour_combo.grid(row=0, column=2)

        self.minute_combo = ttk.Combobox(entry_frame, values=[f"{i:02}" for i in range(0, 60)], width=3, state="readonly")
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
            ("Select All", self.select_all),
            ("Sort Tasks", self.sort_tasks),
            ("Save Tasks", self.save_tasks),
            ("Load Tasks", self.load_tasks),
            ("Export to Excel", self.export_to_excel)
        ]
        for i, (text, cmd) in enumerate(buttons):
            btn = tk.Button(btn_frame, text=text, command=cmd, width=20)
            btn.grid(row=i//2, column=i%2, padx=10, pady=5)

        # Listbox
        list_frame = tk.Frame(self.root)
        list_frame.pack(pady=10)
        self.task_listbox = tk.Listbox(list_frame, width=75, height=20, font=("Helvetica", 12), selectmode=tk.EXTENDED)
        self.task_listbox.pack(side=tk.LEFT)
        scrollbar = tk.Scrollbar(list_frame, command=self.task_listbox.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.task_listbox.config(yscrollcommand=scrollbar.set)

    def apply_theme(self, theme_name):
        theme = self.THEMES[theme_name]
        self.root.config(bg=theme["bg"])
        self.header_frame.config(bg=theme["header_bg"])
        self.header_label.config(bg=theme["header_bg"], fg=theme["header_fg"])
        self.task_entry.config(bg=theme["entry_bg"], fg="black" if theme_name=="Light" else "white")
        self.task_listbox.config(bg=theme["listbox_bg"], selectbackground=theme["select_bg"], fg="black" if theme_name=="Light" else "white")

    def on_theme_change(self, event):
        self.current_theme = self.theme_combo.get()
        self.apply_theme(self.current_theme)

    def add_task(self):
        task = self.task_entry.get().strip()
        due_date = self.date_picker.get_date()
        try:
            hour = int(self.hour_combo.get())
            minute = int(self.minute_combo.get())
        except:
            hour = 0
            minute = 0
        if not task:
            messagebox.showwarning("Input Error", "Enter a task name.")
            return
        due_datetime = datetime.combine(due_date, datetime.min.time()) + timedelta(hours=hour, minutes=minute)
        task_str = f"{task} | Due: {due_datetime.strftime('%Y-%m-%d %H:%M')}"
        self.task_listbox.insert(tk.END, task_str)
        self.tasks.append({'task': task, 'due': due_datetime, 'completed': False})
        self.task_entry.delete(0, tk.END)

    def edit_task(self):
        selected = self.task_listbox.curselection()
        if selected:
            task_str = self.task_listbox.get(selected[0])
            task_name = task_str.split(" | ")[0].replace("[✔] ", "")
            self.task_entry.delete(0, tk.END)
            self.task_entry.insert(0, task_name)
            self.task_listbox.delete(selected[0])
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

    def select_all(self):
        self.task_listbox.select_set(0, tk.END)

    def sort_tasks(self):
        self.tasks.sort(key=lambda x: x['task'].lower())
        self.update_task_listbox()

    def update_task_listbox(self):
        self.task_listbox.delete(0, tk.END)
        for t in self.tasks:
            prefix = "[✔] " if t['completed'] else ""
            self.task_listbox.insert(tk.END, f"{prefix}{t['task']} | Due: {t['due'].strftime('%Y-%m-%d %H:%M')}")

    def save_tasks(self):
        path = filedialog.asksaveasfilename(defaultextension=".txt")
        if path:
            with open(path, 'w') as f:
                for t in self.task_listbox.get(0, tk.END):
                    f.write(t + "\n")
            messagebox.showinfo("Saved", "Tasks saved successfully.")

    def load_tasks(self):
        path = filedialog.askopenfilename(filetypes=[("Text Files", "*.txt")])
        if path:
            with open(path, 'r') as f:
                lines = f.readlines()
            self.task_listbox.delete(0, tk.END)
            self.tasks.clear()
            for line in lines:
                line = line.strip()
                if not line:
                    continue
                self.task_listbox.insert(tk.END, line)
                if " | Due: " in line:
                    task_name, due_str = line.split(" | Due: ")
                    completed = "[✔]" in task_name
                    task_name = task_name.replace("[✔] ", "")
                    due_dt = datetime.strptime(due_str, "%Y-%m-%d %H:%M")
                    self.tasks.append({'task': task_name, 'due': due_dt, 'completed': completed})

    def export_to_excel(self):
        path = filedialog.asksaveasfilename(defaultextension=".xlsx")
        if path:
            df = pd.DataFrame([{
                "Task": t['task'],
                "Due DateTime": t['due'].strftime("%Y-%m-%d %H:%M"),
                "Completed": "Yes" if t['completed'] else "No"
            } for t in self.tasks])
            df.to_excel(path, index=False)
            messagebox.showinfo("Exported", "Tasks exported to Excel.")

    def notify_overdue_tasks(self):
        while True:
            time.sleep(60)
            now = datetime.now()
            for t in self.tasks:
                if t['completed']:
                    continue
                delta = (t['due'] - now).total_seconds()
                if -60 <= delta <= 0:  # Due now (within 1 min)
                    notification.notify(title="Task Due Now!", message=f"{t['task']} is due now.")
                elif -3600 <= delta < -60:  # Overdue within last hour
                    notification.notify(title="Overdue Task!", message=f"{t['task']} is overdue!")
                elif 0 < delta <= 86400:  # Due within next 24 hours
                    notification.notify(title="Upcoming Task", message=f"{t['task']} is due soon.")

    def start_notification_thread(self):
        threading.Thread(target=self.notify_overdue_tasks, daemon=True).start()

if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()
