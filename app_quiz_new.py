from tkinter import *
from tkinter import messagebox
import mysql.connector

class QuizApp:
    def __init__(self):
        self.root = Tk()
        self.root.title("Quiz App")
        self.root.geometry("300x300")
        self.root.configure(bg="white")
        self.root.rowconfigure(0, weight=1)
        self.root.columnconfigure(0, weight=1)

        self.questions = [
            {"question": "Which keyword is used to define a function in Python?", "options": ["func", "define", "def", "function"], "answer": "def"},
            {"question": "Which data type stores True or False values?", "options": ["int", "bool", "float", "list"], "answer": "bool"},
            {"question": "Which symbol is used for comments in Python?", "options": ["//", "#", "/* */", "<!-- -->"], "answer": "#"},
            {"question": "Which keyword is used to create a class in Python?", "options": ["class", "object", "struct", "define"], "answer": "class"},
            {"question": "Which loop is used when the number of iterations is known?", "options": ["while", "for", "do while", "none"], "answer": "for"},
            {"question": "Which function is used to display output in Python?", "options": ["input()", "print()", "show()", "display()"], "answer": "print()"},
            {"question": "Which function is used to get user input in Python?", "options": ["read()", "scan()", "input()", "get()"], "answer": "input()"},
            {"question": "Which operator is used for equality comparison?", "options": ["=", "==", "!=", ">="], "answer": "=="},
            {"question": "Which collection stores key-value pairs in Python?", "options": ["List", "Tuple", "Dictionary", "Set"], "answer": "Dictionary"},
            {"question": "Which method adds an item to a list?", "options": ["append()", "add()", "insert()", "push()"], "answer": "append()"},
        ]

        self.signup_username_var = StringVar()
        self.signup_password_var = StringVar()
        self.signup_department_var = StringVar()
        self.signup_mobile_var = StringVar()
        self.score = 0
        self.question_index = 0
        self.option_buttons = []

        self.connect_database()
        self.create_login_screen()

    def connect_database(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="dheena",
            database="quiz_app"
        )
        self.cursor = self.conn.cursor()
        self.cursor.execute("CREATE DATABASE IF NOT EXISTS quiz_app")
        self.cursor.execute("USE quiz_app")
        self.cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS users_quizapp(
                username VARCHAR(30),
                password VARCHAR(30),
                department VARCHAR(30),
                mobile_no VARCHAR(15) 
            )
            """
        )

        self.conn.commit()

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def create_login_screen(self):
        self.clear_window()

        self.root.configure(bg="white")

        self.login_frame = Frame(self.root, bg="white")
        self.login_frame.place(relx=0.5, rely=0.5, anchor="center")

        Label(self.login_frame, text="Quiz App Login", bg="white", fg="black", font=("Arial 12 bold")).grid(row=0, column=0, columnspan=2, pady=10)
        Label(self.login_frame, text="Username", bg="white", fg="black", font=("Arial 12 bold")).grid(row=1, column=0, padx=8, pady=5)
        Entry(self.login_frame, textvariable=self.signup_username_var, fg="black").grid(row=1, column=1, padx=8, pady=5)
        Label(self.login_frame, text="Password", bg="white", fg="black", font=("Arial 12 bold")).grid(row=2, column=0, padx=8, pady=5)
        Entry(self.login_frame, textvariable=self.signup_password_var, show="*", fg="black").grid(row=2, column=1, padx=8, pady=5)

        Button(self.login_frame, text="Login", command=self.login, bg="white", fg="black", font=("Arial 12 bold")).grid(row=3, column=0, padx=8, pady=12)
        Button(self.login_frame, text="Sign Up", command=self.create_signup_screen, bg="white", fg="black", font=("Arial 12 bold")).grid(row=3, column=1, padx=8, pady=12)

    def create_signup_screen(self):
        self.clear_window()

        self.signup_frame = Frame(self.root, bg="white")
        self.signup_frame.place(relx=0.5, rely=0.5, anchor="center")

        Label(self.signup_frame, text="Sign Up", bg="white", fg="black", font=("Arial 12 bold")).grid(row=0, column=0, columnspan=2, pady=10)
        Label(self.signup_frame, text="Username", bg="white", fg="black", font=("Arial 12 bold")).grid(row=1, column=0, padx=8, pady=5)
        Entry(self.signup_frame, textvariable=self.signup_username_var, fg="black").grid(row=1, column=1, padx=8, pady=5)
        Label(self.signup_frame, text="Password", bg="white", fg="black", font=("Arial 12 bold")).grid(row=2, column=0, padx=8, pady=5)
        Entry(self.signup_frame, textvariable=self.signup_password_var, show="*", fg="black").grid(row=2, column=1, padx=8, pady=5)
        Label(self.signup_frame, text="Department", bg="white", fg="black", font=("Arial 12 bold")).grid(row=3, column=0, padx=8, pady=5)
        Entry(self.signup_frame, textvariable=self.signup_department_var, fg="black").grid(row=3, column=1, padx=8, pady=5)
        Label(self.signup_frame, text="Mobile No", bg="white", fg="black", font=("Arial 12 bold")).grid(row=4, column=0, padx=8, pady=5)
        Entry(self.signup_frame, textvariable=self.signup_mobile_var, fg="black").grid(row=4, column=1, padx=8, pady=5)

        Button(self.signup_frame, text="Register", command=self.signup, bg="white", fg="black", font=("Arial 12 bold")).grid(row=5, column=0, padx=8, pady=12)
        Button(self.signup_frame, text="Back", command=self.create_login_screen, bg="white", fg="black", font=("Arial 12 bold")).grid(row=5, column=1, padx=8, pady=12)

    def login(self):
        username = self.signup_username_var.get()
        password = self.signup_password_var.get()

        try:
            self.cursor.execute(
                "SELECT * FROM users_quizapp WHERE username = %s AND password = %s",
                (username, password)
            )
            user = self.cursor.fetchone()

            if user:
                messagebox.showinfo("Success", "Login Successful")
                self.create_quiz_screen()
            else:
                messagebox.showerror("Error", "Invalid Username or Password")
        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Database error: {err}")

    def signup(self):
        username = self.signup_username_var.get()
        password = self.signup_password_var.get()
        department = self.signup_department_var.get()
        mobile_no = self.signup_mobile_var.get()

        if username == "" or password == "" or department == "" or mobile_no == "":
            messagebox.showwarning("Warning", "Fields cannot be empty")
            return

        # mobile number validation: must start with 6, 7, 8, or 9 and be exactly 10 digits


        if not mobile_no.isdigit():
            messagebox.showwarning("Warning", "Mobile number must contain only digits")
            return

        if len(mobile_no) != 10:
            messagebox.showwarning("Warning", "Mobile number must be exactly 10 digits")
            return

        if mobile_no[0] not in "6789":
            messagebox.showwarning("Warning", "Mobile number must start with 6, 7, 8, or 9")
            return

        # password strength validation

        
        def is_strong_password(pw: str):
            import string
            if not pw:
                return False, "Password cannot be empty"
            # require more than 8 characters
            if len(pw) <= 8:
                return False, "Password must be more than 8 characters"
            if not any(c.islower() for c in pw):
                return False, "Password must include at least one lowercase letter"
            if not any(c.isupper() for c in pw):
                return False, "Password must include at least one uppercase letter"
            if not any(c.isdigit() for c in pw):
                return False, "Password must include at least one digit"
            if not any(c in string.punctuation for c in pw):
                return False, "Password must include at least one special character"
            return True, ""

        ok, msg = is_strong_password(password)
        if not ok:
            messagebox.showwarning("Weak password", msg)
            return

        try:
            self.cursor.execute(
                "INSERT INTO users_quizapp (username, password, department, mobile_no) VALUES (%s, %s, %s, %s)",
                (username, password, department, mobile_no)
            )
            self.conn.commit()
            messagebox.showinfo("Success", "Successfully registered")
            self.create_login_screen()
        except mysql.connector.Error as err:
            messagebox.showerror("Error", "Username already exists")
        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Database error: {err}")

    def create_quiz_screen(self):
        self.clear_window()
        self.score = 0
        self.question_index = 0
        self.option_buttons = []

        self.quiz_frame = Frame(self.root, bg="white")
        self.quiz_frame.grid(row=0, column=0, padx=20, pady=20)

        Label(self.quiz_frame, text="Quiz Application", bg="white", fg="black", font=("Arial", 12, "bold")).grid(row=0, column=0, pady=10)

        self.question_label = Label(self.quiz_frame, text="", bg="white", fg="black", font=("Arial", 12, "bold"))
        self.question_label.grid(row=1, column=0, pady=10)

        for i in range(4):
            btn = Button(self.quiz_frame, text="", bg="white", fg="black", font=("Arial", 12, "bold"), width=12, height=2)
            btn.grid(row=2 + i, column=0, pady=5)
            self.option_buttons.append(btn)

        self.load_question()

    def load_question(self):
        if self.question_index < len(self.questions):
            q = self.questions[self.question_index]
            self.question_label.config(text=f"Q{self.question_index + 1}. {q['question']}")

            for i in range(4):
                self.option_buttons[i].config(text=q["options"][i], command=lambda x=i: self.check_answer(x))
        else:
            self.show_result()

    def check_answer(self, option_index):
        selected = self.option_buttons[option_index].cget("text")
        correct = self.questions[self.question_index]["answer"]

        if selected == correct:
            self.score = self.score + 1 

        self.question_index = self.question_index + 1
        self.load_question()

    def show_result(self):
        self.clear_window()
        messagebox.showinfo("Quiz Result", f"Your Score: {self.score}/{len(self.questions)}")

        self.root.configure(bg="white")
        self.result_frame = Frame(self.root, bg="white")
        self.result_frame.grid(row=0, column=0, padx=20, pady=20)

        Label(self.result_frame, text=f"Final Score: {self.score}/{len(self.questions)}", bg="white", fg="black", font=("Arial", 12, "bold")).grid(row=0, column=0, pady=10)
        Button(self.result_frame, text="Exit", command=self.root.destroy, bg="white", fg="black", font=("Arial", 12, "bold")).grid(row=1, column=0, pady=10)

app = QuizApp()
try:
    app.root.mainloop()
except KeyboardInterrupt:
    try:
        app.root.destroy()
    except Exception:
        pass
