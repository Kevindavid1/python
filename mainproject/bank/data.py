import mysql.connector
class Database:

    def __init__(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",           # default in XAMPP
            password="",           # default is blank
            database="class"
        )
        self.cursor = self.conn.cursor(dictionary=True)

    def get_user(self, username):
        self.cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
        return self.cursor.fetchone()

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