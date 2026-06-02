
import tkinter as tk
from tkinter import messagebox, simpledialog

from model.database import Database
from model.subject  import Subject
from utils          import MAX_SUBJECTS, PASSWORD_RE

class EnrollmentWindow(tk.Toplevel):
    def __init__(self, student_id, db=None):
        super().__init__()
        self.title("GUIUniApp – Enrolment")
        self.geometry("400x320")
        self.resizable(False, False)

        self.db = db or Database()
        self.student_id = student_id

        self._build()

    def _build(self):
        tk.Button(self, text="(C) Change Password", width=20,
                  command=self._change_password).pack(pady=5)
        tk.Button(self, text="(E) Enrol in Subject",   width=20,
                  command=self._enrol).pack(pady=5)
        tk.Button(self, text="(R) Remove Subject",    width=20,
                  command=self._remove).pack(pady=5)
        tk.Button(self, text="(S) Show Enrolled Subjects", width=20,
                  command=self._show).pack(pady=5)
        tk.Button(self, text="(X) Logout / Exit",     width=20,
                  command=self.destroy).pack(pady=20)

    def _enrol(self):
        students   = self.db.load()
        enrolments = students[self.student_id].get("enrolement_list", {})
        if len(enrolments) >= MAX_SUBJECTS:
            return messagebox.showwarning("Limit Reached",
                f"You may enrol in at most {MAX_SUBJECTS} subjects.")
        subject = Subject()
        if subject.id in enrolments:
            return messagebox.showinfo("Info", f"Already enrolled in {subject.id}.")
        enrolments[subject.id] = {
            "id":    subject.id,
            "mark":  subject.mark,
            "grade": subject.grade
        }
        # recalc average
        total = sum(s["mark"] for s in enrolments.values())
        avg   = round(total / len(enrolments), 2)
        students[self.student_id]['average_mark'] = avg
        students[self.student_id]['enrolement_list'] = enrolments
        self.db.save(students)
        messagebox.showinfo("Enrolled", f"Enrolled in {subject.id} successfully.")

    def _show(self):
        students   = self.db.load()
        enrolments = students[self.student_id].get("enrolement_list", {})
        if not enrolments:
            return messagebox.showinfo("Enrolments", "No subjects enrolled yet.")
        text = "\n".join(
            f"{sid}: mark={data['mark']}  grade={data['grade']}"
            for sid, data in enrolments.items()
        )
        messagebox.showinfo("Your Enrolments", text)

    def _remove(self):
        sid = simpledialog.askstring("Remove", "Enter Subject ID to remove:")
        if not sid:
            return
        students   = self.db.load()
        enrolments = students[self.student_id].get("enrolement_list", {})
        if sid in enrolments:
            del enrolments[sid]
            # recalc average
            if enrolments:
                total = sum(s["mark"] for s in enrolments.values())
                avg   = round(total / len(enrolments), 2)
            else:
                avg = 0.0
            students[self.student_id]['average_mark'] = avg
            students[self.student_id]['enrolement_list'] = enrolments
            self.db.save(students)
            messagebox.showinfo("Removed", f"Subject {sid} dropped.")
        else:
            messagebox.showerror("Error", f"Subject {sid} not in your enrolments.")

    def _change_password(self):
        newpw = simpledialog.askstring("Password", "Enter new password:", show="*")
        if not newpw:
            return
        if not PASSWORD_RE.match(newpw):
            return messagebox.showerror(
                "Error", "Password must start with uppercase, have 4+ letters and 3+ digits.")
        confirm = simpledialog.askstring("Confirm", "Confirm new password:", show="*")
        if newpw != confirm:
            return messagebox.showerror("Error", "Passwords do not match.")
        students = self.db.load()
        students[self.student_id]['password'] = newpw
        self.db.save(students)
        messagebox.showinfo("Success", "Password changed successfully.")
