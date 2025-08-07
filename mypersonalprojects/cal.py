import tkinter as tk
from math import *

class ScientificCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Scientific Calculator")
        self.root.geometry("430x700")
        self.dark_mode = True

        self.create_widgets()
        self.apply_theme()

    def create_widgets(self):
        # Entry
        self.entry = tk.Entry(self.root, font="Consolas 22", bd=0, relief=tk.FLAT, justify='right')
        self.entry.pack(fill=tk.BOTH, ipadx=8, ipady=15, padx=10, pady=10)
        self.entry.bind("<Key>", self.key_input)

        # History
        self.history = tk.Listbox(self.root, font="Consolas 12", height=4)
        self.history.pack(fill=tk.BOTH, padx=10, pady=5)

        # Button Frame
        self.btn_frame = tk.Frame(self.root)
        self.btn_frame.pack(expand=True, fill="both")

        self.btn_widgets = []
        buttons = [
            ["7", "8", "9", "/"],
            ["4", "5", "6", "*"],
            ["1", "2", "3", "-"],
            [".", "0", "=", "+"],
            ["(", ")", "C", "sqrt"],
            ["sin", "cos", "tan", "log"],
            ["Hist", "Mode", "AC", "⌫"],
            ["Unit", "Currency"]
        ]

        for row in buttons:
            row_frame = tk.Frame(self.btn_frame)
            row_frame.pack(expand=True, fill="both")
            for label in row:
                btn = tk.Button(row_frame, text=label, font="Arial 16", relief="flat")
                btn.pack(side="left", expand=True, fill="both", padx=1, pady=1)
                btn.bind("<Button-1>", self.on_click)
                self.btn_widgets.append(btn)

    def on_click(self, event):
        text = event.widget.cget("text")
        if text == "=":
            self.calculate()
        elif text == "C":
            self.entry.delete(0, tk.END)
        elif text == "⌫":
            self.entry.delete(len(self.entry.get()) - 1, tk.END)
        elif text == "AC":
            self.entry.delete(0, tk.END)
            self.history.delete(0, tk.END)
        elif text == "Mode":
            self.toggle_theme()
        elif text == "Hist":
            self.toggle_history()
        elif text == "Unit":
            self.unit_converter()
        elif text == "Currency":
            self.currency_converter()
        else:
            self.entry.insert(tk.END, text)

    def key_input(self, event):
        if event.char in "0123456789+-*/().":
            self.entry.insert(tk.END, event.char)
        elif event.keysym == "Return":
            self.calculate()
        elif event.keysym == "BackSpace":
            self.entry.delete(len(self.entry.get()) - 1, tk.END)

    def calculate(self):
        try:
            expression = self.entry.get()
            result = str(eval(expression))
            self.history.insert(tk.END, f"{expression} = {result}")
            self.entry.delete(0, tk.END)
            self.entry.insert(tk.END, result)
        except:
            self.entry.delete(0, tk.END)
            self.entry.insert(tk.END, "Error")

    def toggle_history(self):
        if self.history.winfo_ismapped():
            self.history.pack_forget()
        else:
            self.history.pack(fill=tk.BOTH, padx=10, pady=5)

    def toggle_theme(self):
        self.dark_mode = not self.dark_mode
        self.apply_theme()

    def apply_theme(self):
        if self.dark_mode:
            bg = "#1e1e1e"
            fg = "#00ff00"
            btn_bg = "#333"
            active_bg = "#555"
        else:
            bg = "#ffffff"
            fg = "#000000"
            btn_bg = "#e0e0e0"
            active_bg = "#cccccc"

        self.root.config(bg=bg)
        self.entry.config(bg=bg, fg=fg, insertbackground=fg)
        self.history.config(bg=bg, fg=fg)

        for btn in self.btn_widgets:
            btn.config(bg=btn_bg, fg=fg, activebackground=active_bg)

    def unit_converter(self):
        win = tk.Toplevel(self.root)
        win.title("Unit Converter")
        win.geometry("300x250")

        tk.Label(win, text="Convert", font="Arial 12").pack(pady=5)
        val_entry = tk.Entry(win, font="Arial 14")
        val_entry.pack()

        tk.Label(win, text="From (cm/m/inch/ft):").pack()
        from_entry = tk.Entry(win)
        from_entry.pack()

        tk.Label(win, text="To (cm/m/inch/ft):").pack()
        to_entry = tk.Entry(win)
        to_entry.pack()

        result_label = tk.Label(win, font="Arial 14")
        result_label.pack(pady=10)

        def convert():
            try:
                value = float(val_entry.get())
                from_u = from_entry.get().lower()
                to_u = to_entry.get().lower()
                factor = {
                    "cm": 1,
                    "m": 100,
                    "inch": 2.54,
                    "ft": 30.48
                }
                if from_u in factor and to_u in factor:
                    result = value * factor[from_u] / factor[to_u]
                    result_label.config(text=f"Result: {result:.4f} {to_u}")
                else:
                    result_label.config(text="Invalid unit")
            except:
                result_label.config(text="Error")

        tk.Button(win, text="Convert", command=convert).pack(pady=10)

    def currency_converter(self):
        win = tk.Toplevel(self.root)
        win.title("Currency Converter")
        win.geometry("300x250")

        tk.Label(win, text="Amount", font="Arial 12").pack(pady=5)
        amount_entry = tk.Entry(win, font="Arial 14")
        amount_entry.pack()

        tk.Label(win, text="From (INR/USD/EUR/GBP):").pack()
        from_entry = tk.Entry(win)
        from_entry.pack()

        tk.Label(win, text="To (INR/USD/EUR/GBP):").pack()
        to_entry = tk.Entry(win)
        to_entry.pack()

        result_label = tk.Label(win, font="Arial 14")
        result_label.pack(pady=10)

        def convert():
            try:
                amount = float(amount_entry.get())
                from_c = from_entry.get().upper()
                to_c = to_entry.get().upper()
                rates = {
                    "INR": 1.0,
                    "USD": 83.0,
                    "EUR": 90.0,
                    "GBP": 105.0
                }
                if from_c in rates and to_c in rates:
                    result = amount * rates[from_c] / rates[to_c]
                    result_label.config(text=f"Result: {result:.2f} {to_c}")
                else:
                    result_label.config(text="Invalid currency")
            except:
                result_label.config(text="Error")

        tk.Button(win, text="Convert", command=convert).pack(pady=10)

# === Run App ===
if __name__ == "__main__":
    root = tk.Tk()
    app = ScientificCalculator(root)
    root.mainloop()
