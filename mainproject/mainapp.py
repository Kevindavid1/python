import tkinter as tk
from tkinter import messagebox
import mysql.connector
from tkinter import ttk  
import time  

################################ "to create database ####################################################################################
class Database:
    def __init__(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",           
            password="",           
            database="class"
        )
        self.cursor = self.conn.cursor(dictionary=True)

    def get_user(self, username):
        self.cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
        return self.cursor.fetchone()
############################### to insert in xampp #############################################################3
    def insert_user(self, username, email, password,phone):
        try:
            self.cursor.execute(
                "INSERT INTO users (username, email,phone,password) VALUES (%s, %s, %s, %s)",
                (username, email,phone, password)
            )
            self.conn.commit()
            return True
        except mysql.connector.IntegrityError:
            return False
################################################### "to update" #############################################################

    def update_username(self, old_username, new_username):
        try:
            self.cursor.execute("UPDATE users SET username = %s WHERE username = %s", (new_username, old_username))
            self.conn.commit()
            return True
        except mysql.connector.IntegrityError:
            return False


    def update_password(self, username, new_password):
        self.cursor.execute("UPDATE users SET password = %s WHERE username = %s", (new_password, username))
        self.conn.commit()

    def update_profile(self, username, new_email, new_password, new_phone):
        self.cursor.execute("UPDATE users SET email = %s, password = %s, phone = %s WHERE username = %s",
                            (new_email, new_password, new_phone, username))
        self.conn.commit()

    def update_balance(self, username, new_balance):
        self.cursor.execute("UPDATE users SET balance = %s WHERE username = %s", (new_balance, username))
        self.conn.commit()

    def get_balance(self, username):
        self.cursor.execute("SELECT balance FROM users WHERE username = %s", (username,))
        result = self.cursor.fetchone()
        return result['balance'] if result else 0

    def delete_user(self, username):
        self.cursor.execute("DELETE FROM users WHERE username = %s", (username,))
        self.conn.commit()
######################################3################ " the app structure" ####################################################################################################################
class AccountApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Bank Account App")
        self.root.geometry("350x400")
        self.db = Database()  # Initialize the Database class
        self.current_user = None

        self.main_menu()
##################################################### "MENU" ###########################################################################################
    def main_menu(self):
        self.clear_screen()
        self.root.configure(bg="#ffffff")
        tk.Label(self.root, text="Welcome to Bank App", font=("Helvetica", 18, "bold"), fg="#2C3E50", bg="#ffffff").pack(pady=30)

        tk.Button(self.root, text="Login", width=15, command=self.login_screen, bg="#4B8B8C", fg="white", font=("Helvetica", 12, "bold")).pack(pady=10)
        tk.Button(self.root, text="Sign Up", width=15, command=self.sign_up_screen, bg="#8E44AD", fg="white", font=("Helvetica", 12, "bold")).pack(pady=10)
####################################################### "LOADING BAR" ################################################################################    
    def show_loading_bar(self, text="Loading...", duration=1500, callback=None):
        self.clear_screen()
        self.root.configure(bg="#F9F9F9")

        tk.Label(self.root, text=text, font=("Helvetica", 14), bg="#F9F9F9").pack(pady=20)

        progress = ttk.Progressbar(self.root, orient="horizontal", length=250, mode="indeterminate")
        progress.pack(pady=10)
        progress.start(10)  # Loading animation speed

        self.root.update_idletasks()

        # Delay execution of callback
        self.root.after(duration, lambda: self._after_loading(progress, callback))

    def _after_loading(self, progress, callback):
        progress.stop()
        if callback:
            callback()
################################################# "LOGIN SCREEN" ##############################################################################################
    def login_screen(self):
        self.clear_screen()
        self.root.configure(bg="#F9F9F9")
        tk.Label(self.root, text="Login", font=("Helvetica", 16, "bold"), fg="#8E44AD", bg="#F9F9F9").pack(pady=10)

        tk.Label(self.root, text="Username:", bg="#F9F9F9").pack()
        self.username_entry = tk.Entry(self.root)
        self.username_entry.pack(pady=5)

        tk.Label(self.root, text="Password:", bg="#F9F9F9").pack()
        self.password_entry = tk.Entry(self.root, show="*")
        self.password_entry.pack(pady=5)

        tk.Button(self.root, text="Login", command=self.login, bg="#4B8B8C", fg="white", font=("Helvetica", 12, "bold")).pack(pady=10)
        tk.Button(self.root, text="Back", command=self.main_menu, bg="#E74C3C", fg="white", font=("Helvetica", 12, "bold")).pack()
############################################### "SIGN IN SCREEN" ########################################################################################3
    def sign_up_screen(self):
        self.clear_screen()
        self.root.configure(bg="#F9F9F9")
        tk.Label(self.root, text="Sign Up", font=("Helvetica", 16, "bold"), fg="#8E44AD", bg="#F9F9F9").pack(pady=10)

        self.signup_username_entry = self.labeled_entry("Username:")
        self.signup_email_entry = self.labeled_entry("Email:")
        self.signup_password_entry = self.labeled_entry("Password:", show="*")
        self.signup_phone_entry = self.labeled_entry("Phone:")

        tk.Button(self.root, text="Create Account", command=self.sign_up, bg="#8E44AD", fg="white", font=("Helvetica", 12, "bold")).pack(pady=10)
        tk.Button(self.root, text="Back", command=self.main_menu, bg="#E74C3C", fg="white", font=("Helvetica", 12, "bold")).pack()
#################################################### "USER ACCOUNT SCREEN" ####################################################################################
    def main_account_screen(self):
        self.clear_screen()
        self.root.configure(bg="#EAEDED")
        tk.Label(self.root, text=f"Welcome, {self.current_user}!", font=("Helvetica", 14), bg="#EAEDED").pack(pady=10)

        self.amount_entry = self.labeled_entry("Enter Amount:")

        tk.Button(self.root, text="Deposit", command=self.deposit, bg="#16A085", fg="white", font=("Helvetica", 12, "bold")).pack(pady=5)
        tk.Button(self.root, text="Withdraw", command=self.withdraw, bg="#E74C3C", fg="white", font=("Helvetica", 12, "bold")).pack(pady=5)
        tk.Button(self.root, text="Show Balance", command=self.total, bg="#F39C12", fg="white", font=("Helvetica", 12, "bold")).pack(pady=5)
        tk.Button(self.root, text="View Profile", command=self.view_profile_screen, bg="#2980B9", fg="white", font=("Helvetica", 12, "bold")).pack(pady=5)
        tk.Button(self.root, text="Delete Account", command=self.delete_account_prompt, bg="#C0392B", fg="white", font=("Helvetica", 12, "bold")).pack(pady=5)
        tk.Button(self.root, text="Logout", command=self.logout, bg="#4B8B8C", fg="white", font=("Helvetica", 12, "bold")).pack(pady=10)
######################################################## "USER PROFILE" #######################################################################################3
    def view_profile_screen(self):
        self.clear_screen()
        self.root.configure(bg="#F9F9F9")
        print(f"[DEBUG] Looking up user: {self.current_user}")
        user = self.db.get_user(self.current_user)

        if not user:
            messagebox.showerror("Error", "User not found in database.")
            self.logout()  # Return to login or main screen
            return

        tk.Label(self.root, text="User Profile", font=("Helvetica", 16, "bold"), bg="#F9F9F9").pack(pady=10)
        tk.Label(self.root, text=f"Username: {self.current_user}", bg="#F9F9F9").pack(pady=5)
        tk.Label(self.root, text=f"Phone: {user.get('phone', 'N/A')}", bg="#F9F9F9").pack(pady=5)
        tk.Label(self.root, text=f"Email: {user['email']}", bg="#F9F9F9").pack(pady=5)
        tk.Label(self.root, text=f"Password: {'*' * len(user['password'])}", bg="#F9F9F9").pack(pady=5)
        tk.Label(self.root, text=f"Balance: ${user['balance']:.2f}", bg="#F9F9F9").pack(pady=5)

        tk.Button(self.root, text="Edit Profile", command=self.edit_profile_screen, bg="#8E44AD", fg="white", font=("Helvetica", 12, "bold")).pack(pady=5)
        tk.Button(self.root, text="Back", command=self.main_account_screen, bg="#4B8B8C", fg="white", font=("Helvetica", 12, "bold")).pack(pady=10)
################################################################ "TO EDIT PROFILE" ###################################################################################

    def edit_profile_screen(self):
        self.clear_screen()
        self.root.configure(bg="#F9F9F9")
        user = self.db.get_user(self.current_user)

        tk.Label(self.root, text="Edit Profile", font=("Helvetica", 16, "bold"), bg="#F9F9F9").pack(pady=10)

        self.edit_email_entry = self.labeled_entry("New Email:")
        self.edit_email_entry.insert(0, user['email'])

        self.edit_password_entry = self.labeled_entry("New Password:", show="*")
        self.edit_password_entry.insert(0, user['password'])

        self.edit_phone_entry = self.labeled_entry("New Phone:")
        self.edit_phone_entry.insert(0, user.get('phone', ''))

        tk.Button(self.root, text="Save Changes", command=self.save_profile_changes, bg="#27AE60", fg="white", font=("Helvetica", 12, "bold")).pack(pady=5)
        tk.Button(self.root, text="Back", command=self.view_profile_screen, bg="#E74C3C", fg="white", font=("Helvetica", 12, "bold")).pack()
########################################################## "TO SAVE PROFILE CHANGES" #####################################################################################################################
    def save_profile_changes(self):
        email = self.edit_email_entry.get()   
        password = self.edit_password_entry.get()
        phone=self.edit_phone_entry.get()
        if not email or not password or not phone:
            messagebox.showerror("Error", "All fields are required.")
        else:
            self.db.update_profile(self.current_user, email, password,phone)
            messagebox.showinfo("Updated", "Profile updated successfully.")
            self.view_profile_screen()
#################################################### "TO LOGIN" #################################################################################   
    def login(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get()

        # Validate inputs first
        if not username or not password:
            messagebox.showwarning("Input Error", "Username and password are required.")
            return

        try:
            user = self.db.get_user(username)
        except Exception as e:
            messagebox.showerror("Database Error", f"An error occurred while accessing the database.\n{e}")
            return

        if user:
            # Password match check
            if user["password"] == password:
                self.current_user = username
                self.show_loading_bar("Logging in...", callback=self.main_account_screen)
            else:
                # Offer password reset if incorrect
                if messagebox.askyesno("Incorrect Password", "Password is incorrect. Do you want to change it?"):
                    self.change_password_screen(username)
                else:
                    messagebox.showerror("Login Failed", "Incorrect password.")
        else:
            # Username not found, just notify and allow retry
            messagebox.showerror("Username Not Found", "The username you entered does not exist. Please try again.")
            self.username_entry.delete(0, tk.END)

     
######################################### "TO CHANGE PASSWORD" ########################################################################################
    def change_password_screen(self, username):
        self.clear_screen()
        self.root.configure(bg="#F9F9F9")

        tk.Label(self.root, text=f"Change Password for {username}", font=("Helvetica", 16, "bold"), bg="#F9F9F9").pack(pady=10)

        tk.Label(self.root, text="New Password:", bg="#F9F9F9").pack()
        self.new_password_entry = tk.Entry(self.root, show="*")
        self.new_password_entry.pack(pady=5)

        tk.Button(self.root, text="Save Password", command=lambda: self.save_new_password(username), bg="#27AE60", fg="white", font=("Helvetica", 12, "bold")).pack(pady=10)
        tk.Button(self.root, text="Cancel", command=self.login_screen, bg="#E74C3C", fg="white", font=("Helvetica", 12, "bold")).pack()

    def save_new_password(self, username):
        new_pass = self.new_password_entry.get()
        if new_pass:
            self.db.update_password(username, new_pass)
            messagebox.showinfo("Success", "Password updated successfully.")
            self.login_screen()
        else:
            messagebox.showwarning("Error", "Password cannot be empty.")
##################################### "TO REWRITE THE USERNAME IF USER GIVE INCORRECT USERNAME" ##################################################################################
    def change_username_screen(self):
        self.clear_screen()
        self.root.configure(bg="#F9F9F9")

        tk.Label(self.root, text="Change Username", font=("Helvetica", 16, "bold"), bg="#F9F9F9").pack(pady=10)
        tk.Label(self.root, text="Enter New Username:", bg="#F9F9F9").pack()

        self.new_username_entry = tk.Entry(self.root)
        self.new_username_entry.pack(pady=5)

        tk.Button(self.root, text="Submit", command=self.create_new_username, bg="#8E44AD", fg="white", font=("Helvetica", 12, "bold")).pack(pady=10)
        tk.Button(self.root, text="Back", command=self.login_screen, bg="#E74C3C", fg="white", font=("Helvetica", 12, "bold")).pack()
    
######################################### "TO SIGN IN" #################################################################################################    
   
    def sign_up(self):
        username = self.signup_username_entry.get()
        email = self.signup_email_entry.get()
        password = self.signup_password_entry.get()
        phone = self.signup_phone_entry.get()

        if not username or not email or not password or not phone:
            messagebox.showwarning("Input Error", "All fields are required.")
        elif self.db.get_user(username):
            messagebox.showerror("Error", "Username already exists.")
        else:
            self.db.insert_user(username, email, password, phone)
            messagebox.showinfo("Success", "Account created! Please log in.")
            self.login_screen()

 ########################################### "TO DEPOSIT" ########################################################################################     

    def deposit(self):
        try:
            amount = float(self.amount_entry.get())
            current_balance = self.db.get_balance(self.current_user)
            new_balance = current_balance + amount
            self.db.update_balance(self.current_user, new_balance)
            messagebox.showinfo("Deposited", f"Deposited ${amount:.2f}")
            self.amount_entry.delete(0, tk.END)
        except ValueError:
            messagebox.showerror("Error", "Enter a valid number.")
############################################## "TO WITHDRAW" ####################################################################################
    def withdraw(self):
        try:
            amount = float(self.amount_entry.get())
            current_balance = self.db.get_balance(self.current_user)
            if current_balance >= amount:
                new_balance = current_balance - amount
                self.db.update_balance(self.current_user, new_balance)
                messagebox.showinfo("Withdrew", f"Withdrew ${amount:.2f}")
            else:
                messagebox.showwarning("Warning", "Insufficient balance.")
            self.amount_entry.delete(0, tk.END)
        except ValueError:
            messagebox.showerror("Error", "Enter a valid number.")
########################################## "BALANCE" ##################################################################################################
    def total(self):
        balance = self.db.get_balance(self.current_user)
        messagebox.showinfo("Balance", f"Current Balance: ${balance:.2f}")
########################################### "TO LOGOUT USER ACCOUNT" ###################################################################################
    def logout(self):
        def after_logout():
            self.current_user = None
            self.main_menu()

        self.show_loading_bar("Logging out...", callback=after_logout)
############################################# " TO DELETE USER ACCOUNT" ######################################################################################################
    def delete_account_prompt(self):
        if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete your account? This action cannot be undone."):
            self.db.delete_user(self.current_user)
            messagebox.showinfo("Deleted", "Your account has been deleted.")
            self.current_user = None
            self.main_menu()

    def labeled_entry(self, label_text, show=None):
        tk.Label(self.root, text=label_text, bg="#F9F9F9").pack()
        entry = tk.Entry(self.root, show=show)
        entry.pack(pady=5)
        return entry

    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

################################################# "Run the GUI" ########################################################################333
if __name__ == "__main__":
    root = tk.Tk()
    app = AccountApp(root)
    root.mainloop()

