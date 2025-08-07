import tkinter as tk
from tkinter import scrolledtext

# Simple chatbot logic
def get_response(user_input):
    user_input = user_input.lower()
    if "hello" in user_input or "hi" in user_input:
        return "Hello! How can I help you?"
    elif "how are you" in user_input:
        return "I'm just a bot, but I'm doing great! 😊"
    elif "bye" in user_input:
        return "Goodbye! Have a nice day!"
    else:
        return "I didn't understand that. Can you rephrase?"

# Function to handle sending messages
def send_message():
    user_input = entry.get()
    if user_input.strip() == "":
        return
    chat_window.insert(tk.END, "You: " + user_input + "\n", "user")
    response = get_response(user_input)
    chat_window.insert(tk.END, "Bot: " + response + "\n\n", "bot")
    entry.delete(0, tk.END)
    chat_window.yview(tk.END)

# Set up the GUI
root = tk.Tk()
root.title("Colorful Chatbot")
root.configure(bg="#e0f7fa")  # light blue background

# Chat window
chat_window = scrolledtext.ScrolledText(
    root, wrap=tk.WORD, width=50, height=20, font=("Arial", 12), bg="#ffffff", fg="#000000"
)
chat_window.pack(padx=10, pady=10)
chat_window.insert(tk.END, "Bot: Hello! Type something to start chatting.\n\n", "bot")

# Define text tag styles
chat_window.tag_config("user", foreground="#007acc", font=("Arial", 12, "bold"))
chat_window.tag_config("bot", foreground="#388e3c", font=("Arial", 12, "italic"))

# Entry box
entry = tk.Entry(root, width=40, font=("Arial", 12), bg="#f1f8e9", fg="#000000", insertbackground="#000000")
entry.pack(padx=10, pady=5, side=tk.LEFT, expand=True, fill=tk.X)

# Send button
send_button = tk.Button(root, text="Send", font=("Arial", 12, "bold"), bg="#4caf50", fg="white", command=send_message)
send_button.pack(padx=10, pady=5, side=tk.RIGHT)

# Focus on entry field
entry.focus()

# Start GUI loop
root.mainloop()
