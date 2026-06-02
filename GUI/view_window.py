import tkinter as tk

class ViewWindow(tk.Toplevel):
    def __init__(self, enrolments):
        super().__init__()
        self.title("My Enrolments")
        self.geometry("350x250")
        self.resizable(False, False)
        self._build(enrolments)

    def _build(self, enrolments):
        if not enrolments:
            tk.Label(self, text="No subjects enrolled yet.").pack(pady=20)
        else:
            for sid, info in enrolments.items():
                tk.Label(
                    self,
                    text=f"ID: {sid} | Mark: {info['mark']} | Grade: {info['grade']}"
                ).pack(pady=3)
        tk.Button(self, text="Close", command=self.destroy).pack(pady=15)
