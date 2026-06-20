"""Simple Tkinter app that accepts a password and shows its strength
based on length.

Usage: run this file with Python 3 and enter a password to see feedback.
"""
import tkinter as tk
from tkinter import ttk


def evaluate_strength(pw: str):
	"""Return a tuple (label, percent, color) based on password length."""
	length = len(pw)
	if length == 0:
		return ("", 0, "#000000")
	if length < 6:
		return ("Weak", 25, "#ff4d4d")
	if length < 9:
		return ("Moderate", 50, "#ffb84d")
	if length < 13:
		return ("Strong", 75, "#4cd964")
	return ("Very Strong", 100, "#007f5c")


class PasswordStrengthApp(tk.Tk):
	def __init__(self):
		super().__init__()
		self.title("Password Strength Checker")
		self.resizable(False, False)
		self._build_ui()

	def _build_ui(self):
		frm = ttk.Frame(self, padding=12)
		frm.grid(row=0, column=0, sticky="NSEW")

		ttk.Label(frm, text="Enter password:").grid(row=0, column=0, sticky="w")

		self.pw_var = tk.StringVar()
		self.entry = ttk.Entry(frm, textvariable=self.pw_var, show="*", width=30)
		self.entry.grid(row=1, column=0, pady=(6, 6), sticky="w")
		self.entry.focus()

		# Show/hide checkbox
		self.show_var = tk.BooleanVar(value=False)
		chk = ttk.Checkbutton(frm, text="Show password", variable=self.show_var, command=self._toggle_show)
		chk.grid(row=1, column=1, padx=(8, 0), sticky="w")

		# Progress bar + label
		self.style = ttk.Style(self)
		try:
			self.style.theme_use('default')
		except Exception:
			pass
		self.style.configure("Custom.Horizontal.TProgressbar", troughcolor="#eeeeee", background="#4cd964")
		self.progress = ttk.Progressbar(frm, orient="horizontal", length=220, mode="determinate", style="Custom.Horizontal.TProgressbar")
		self.progress.grid(row=2, column=0, pady=(6, 2), sticky="w")

		self.result_label = ttk.Label(frm, text="", font=(None, 10, "bold"))
		self.result_label.grid(row=3, column=0, sticky="w")

		# Button to explicitly check (also update on typing)
		btn = ttk.Button(frm, text="Check Strength", command=self.update_strength)
		btn.grid(row=4, column=0, pady=(8, 0), sticky="w")

		# Live update as user types
		self.pw_var.trace_add("write", lambda *_: self.update_strength())

	def _toggle_show(self):
		if self.show_var.get():
			self.entry.config(show="")
		else:
			self.entry.config(show="*")

	def update_strength(self):
		pw = self.pw_var.get()
		label, percent, color = evaluate_strength(pw)
		# update label
		if label:
			self.result_label.config(text=f"Strength: {label}", foreground=color)
		else:
			self.result_label.config(text="", foreground="#000000")
		# update progressbar style background color dynamically
		try:
			self.style.configure("Custom.Horizontal.TProgressbar", background=color)
		except Exception:
			pass
		self.progress['value'] = percent


if __name__ == "__main__":
	app = PasswordStrengthApp()
	app.mainloop()

