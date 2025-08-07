from tkinter import *
from tkinter import messagebox
from tkinter import ttk  

# Global dictionary to store user data
user_data = {}

# Show a loading progress bar and run an action
def show_progress_and_run(parent_window, action_func, delay=1500):
    progress = ttk.Progressbar(parent_window, orient=HORIZONTAL, length=250, mode='indeterminate')
    progress.pack(pady=10)
    progress.start()

    def finish():
        progress.stop()
        progress.pack_forget()
        action_func()

    parent_window.after(delay, finish)


# Function to open password change window
def open_change_password_window(username):
    def update_password():
        new_password = new_password_var.get()
        if new_password:
            user_data[username]['password'] = new_password
            messagebox.showinfo("Success", "Password changed successfully.")
            change_pass_window.destroy()
        else:
            messagebox.showerror("Error", "Password cannot be empty.")

    change_pass_window = Toplevel(login_window)
    change_pass_window.title("Change Password")
    change_pass_window.geometry("300x300")

    Label(change_pass_window, text="Enter New Password:").pack(pady=10)
    new_password_var = StringVar()
    Entry(change_pass_window, textvariable=new_password_var, show="*").pack()
    Button(change_pass_window, text="Update Password", command=update_password, bg="blue", fg="white").pack(pady=20)


# Function to open username change window
def open_change_username_window():
    def update_username():
        old_username = old_username_var.get()
        new_username = new_username_var.get()

        if not old_username or not new_username:
            messagebox.showerror("Error", "All fields are required.")
        elif old_username not in user_data:
            messagebox.showerror("Error", "Old username does not exist.")
        elif new_username in user_data:
            messagebox.showerror("Error", "New username already exists.")
        else:
            user_data[new_username] = user_data.pop(old_username)
            messagebox.showinfo("Success", "Username changed successfully.")
            change_username_window.destroy()

    change_username_window = Toplevel(login_window)
    change_username_window.title("Change Username")
    change_username_window.geometry("350x250")

    Label(change_username_window, text="Old Username:").pack(pady=5)
    old_username_var = StringVar()
    Entry(change_username_window, textvariable=old_username_var).pack()

    Label(change_username_window, text="New Username:").pack(pady=5)
    new_username_var = StringVar()
    Entry(change_username_window, textvariable=new_username_var).pack()

    Button(change_username_window, text="Update Username", command=update_username, bg="blue", fg="white").pack(pady=20)


# Signup function
def signup():
    username = signup_user_var.get()
    password = signup_pass_var.get()
    email = signup_email_var.get()

    if username and password and email:
        if username in user_data:
            messagebox.showerror("Error", "User already exists.")
        else:
            user_data[username] = {'password': password, 'email': email}
            messagebox.showinfo("Success", "Sign up successful! Please log in.")
            signup_window.withdraw()
            login_window.deiconify()
    else:
        messagebox.showerror("Error", "All fields are required.")


# Login function
def login():
    username = login_user_var.get()
    password = login_pass_var.get()

    if username in user_data:
        if user_data[username]['password'] == password:
            messagebox.showinfo("Success", "Login Successful")
            login_window.withdraw()
            open_dashboard(username)
        else:
            response = messagebox.askyesno("Incorrect Password", "Incorrect password. Do you want to change it?")
            if response:
                open_change_password_window(username)
    else:
        response = messagebox.askyesno("User Not Found", "Username not found. Do you want to change your username?")
        if response:
            open_change_username_window()


# Navigation Functions
def open_signup():
    main_window.withdraw()
    signup_window.deiconify()

def open_login():
    main_window.withdraw()
    login_window.deiconify()

def open_dashboard(username):
    dashboard_window.deiconify()
    dashboard_label.config(text=f"Welcome {username} to your Dashboard!")
    dashboard_window.username = username

def view_profile():
    username = dashboard_window.username
    profile_info = f"Username: {username}\nEmail: {user_data[username]['email']}\nPassword: {user_data[username]['password']}"
    messagebox.showinfo("Profile", profile_info)


# Main choice window
main_window = Tk()
main_window.title("Welcome")
main_window.geometry("400x300")

Label(main_window, text="Choose an option", font=("Arial", 18, "bold")).pack(pady=30)
Button(main_window, text="Sign In", width=20, height=2, bg="blue", fg="white", command=open_signup).pack(pady=10)
Button(main_window, text="Log In", width=20, height=2, bg="green", fg="white", command=open_login).pack(pady=10)


# Sign Up Window
signup_window = Toplevel(main_window)
signup_window.title("Sign Up")
signup_window.geometry("400x400")
signup_window.withdraw()

signup_user_var = StringVar()
signup_pass_var = StringVar()
signup_email_var = StringVar()

Label(signup_window, text="Sign Up", font=("Arial", 18, "bold")).pack(pady=20)
Label(signup_window, text="Username").pack()
Entry(signup_window, textvariable=signup_user_var).pack()
Label(signup_window, text="Password").pack()
Entry(signup_window, textvariable=signup_pass_var, show="*").pack()
Label(signup_window, text="Email").pack()
Entry(signup_window, textvariable=signup_email_var).pack()
Button(signup_window, text="Sign Up", command=lambda: show_progress_and_run(signup_window, signup), bg="blue", fg="white").pack(pady=20)


# Login Window
login_window = Toplevel(main_window)
login_window.title("Login")
login_window.geometry("400x300")
login_window.withdraw()

login_user_var = StringVar()
login_pass_var = StringVar()

Label(login_window, text="Login", font=("Arial", 18, "bold")).pack(pady=20)
Label(login_window, text="Username").pack()
Entry(login_window, textvariable=login_user_var).pack()
Label(login_window, text="Password").pack()
Entry(login_window, textvariable=login_pass_var, show="*").pack()
Button(login_window, text="Login", command=lambda: show_progress_and_run(login_window, login), bg="green", fg="white").pack(pady=20)


# Dashboard Window
dashboard_window = Toplevel(main_window)
dashboard_window.title("Dashboard")
dashboard_window.geometry("400x500")
dashboard_window.withdraw()

dashboard_label = Label(dashboard_window, text="", font=("Arial", 16))
dashboard_label.pack(pady=20)

Button(dashboard_window, text="View Profile", command=view_profile, bg="purple", fg="white").pack(pady=10)


# Change Username
def open_dashboard_change_username():
    username = dashboard_window.username

    def update_username():
        new_username = new_username_var.get()
        if not new_username:
            messagebox.showerror("Error", "New username cannot be empty.")
        elif new_username in user_data:
            messagebox.showerror("Error", "Username already exists.")
        else:
            user_data[new_username] = user_data.pop(username)
            dashboard_window.username = new_username
            messagebox.showinfo("Success", "Username changed successfully.")
            change_username_window.destroy()
            dashboard_label.config(text=f"Welcome {new_username} to your Dashboard!")

    change_username_window = Toplevel(dashboard_window)
    change_username_window.title("Change Username")
    change_username_window.geometry("300x200")

    Label(change_username_window, text="Enter New Username:").pack(pady=10)
    new_username_var = StringVar()
    Entry(change_username_window, textvariable=new_username_var).pack()
    Button(change_username_window, text="Update Username", command=update_username, bg="orange", fg="white").pack(pady=20)

Button(dashboard_window, text="Change Username", command=open_dashboard_change_username, bg="orange", fg="white").pack(pady=10)


# Change Password
def open_dashboard_change_password():
    username = dashboard_window.username
    open_change_password_window(username)

Button(dashboard_window, text="Change Password", command=open_dashboard_change_password, bg="blue", fg="white").pack(pady=10)


# Change Email
def open_change_email_window():
    username = dashboard_window.username

    def update_email():
        new_email = new_email_var.get()
        if new_email:
            user_data[username]['email'] = new_email
            messagebox.showinfo("Success", "Email changed successfully.")
            change_email_window.destroy()
        else:
            messagebox.showerror("Error", "Email cannot be empty.")

    change_email_window = Toplevel(dashboard_window)
    change_email_window.title("Change Email")
    change_email_window.geometry("300x200")

    Label(change_email_window, text="Enter New Email:").pack(pady=10)
    new_email_var = StringVar()
    Entry(change_email_window, textvariable=new_email_var).pack()
    Button(change_email_window, text="Update Email", command=update_email, bg="green", fg="white").pack(pady=20)

Button(dashboard_window, text="Change Email", command=open_change_email_window, bg="green", fg="white").pack(pady=10)

# Logout
def logout():
    dashboard_window.withdraw()
    main_window.deiconify()

Button(dashboard_window, text="Logout", command=logout, bg="gray", fg="white").pack(pady=10)

# Delete Account
def delete_account():
    username = dashboard_window.username
    confirm = messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete account '{username}'?")
    if confirm:
        user_data.pop(username, None)
        messagebox.showinfo("Deleted", "Account deleted successfully.")
        dashboard_window.withdraw()
        main_window.deiconify()

Button(dashboard_window, text="Delete Account", command=delete_account, bg="red", fg="white").pack(pady=10)

main_window.mainloop()
