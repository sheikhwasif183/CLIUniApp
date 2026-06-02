import tkinter as tk
from tkinter import messagebox
from model.database import Database
from model.student  import Student
from utils         import EMAIL_RE, MAX_SUBJECTS

class LoginWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.db = Database()
        self.title("GUIUniApp – Student Login")
        self.geometry("300x180")
        self.resizable(False, False)
        self._build()
        self.mainloop()

    def _build(self):
        tk.Label(self, text="Email:").pack(pady=(20,5))
        self.email = tk.Entry(self); self.email.pack()
        tk.Label(self, text="Password:").pack(pady=5)
        self.pw = tk.Entry(self, show="*"); self.pw.pack()
        tk.Button(self, text="Login", width=12, command=self._attempt).pack(pady=15)

    def _attempt(self):
        e = self.email.get().strip()
        p = self.pw.get().strip()
        if not e or not p:
            return messagebox.showerror("Error", "Both fields are required.")
        if not EMAIL_RE.match(e):
            return messagebox.showerror("Error", "Invalid email format.")
        students = self.db.load()
        for sid, s in students.items():
            if s["email"] == e and s["password"] == p:
                self.destroy()
                from GUI.enrollment_window  import EnrollmentWindow
                EnrollmentWindow(sid, self.db)
                return
        messagebox.showerror("Error", "Invalid credentials.")
