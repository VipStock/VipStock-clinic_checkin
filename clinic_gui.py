# Author: Elizabeth Stockbauer
# ClinicGUI: the Tkinter window. It only talks to ClinicManager.

import tkinter as tk
from tkinter import ttk, messagebox


class ClinicGUI:
    """Tkinter window for the Clinic Check-In Manager."""

    def __init__(self, root, manager):
        self.root = root
        self.manager = manager
        self.root.title("Clinic Check-In Manager")

        # ----- Input form -----
        form = ttk.Frame(root, padding=10)
        form.pack()

        labels = ["Patient ID (4 digits):", "Name:", "Age:", "Reason for visit:"]
        entries = []
        for row, text in enumerate(labels):
            ttk.Label(form, text=text).grid(row=row, column=0, sticky="e", pady=2)
            entry = ttk.Entry(form, width=30)
            entry.grid(row=row, column=1, pady=2, padx=5)
            entries.append(entry)
        self.id_entry, self.name_entry, self.age_entry, self.reason_entry = entries

        # ----- Buttons -----
        buttons = ttk.Frame(root, padding=5)
        buttons.pack()
        ttk.Button(buttons, text="Check In", command=self.on_check_in).grid(row=0, column=0, padx=3)
        ttk.Button(buttons, text="Call Next Patient", command=self.on_call_next).grid(row=0, column=1, padx=3)
        ttk.Button(buttons, text="Undo", command=self.on_undo).grid(row=0, column=2, padx=3)
        ttk.Button(buttons, text="Look Up ID", command=self.on_look_up).grid(row=0, column=3, padx=3)

        # ----- Sort choice -----
        sort_frame = ttk.Frame(root)
        sort_frame.pack()
        ttk.Label(sort_frame, text="Show waiting list by:").pack(side="left")
        self.sort_choice = tk.StringVar(value="Arrival order")
        sort_box = ttk.Combobox(sort_frame, textvariable=self.sort_choice,
                                values=["Arrival order", "Name", "Age", "ID"],
                                state="readonly", width=15)
        sort_box.pack(side="left", padx=5)
        sort_box.bind("<<ComboboxSelected>>", lambda event: self.refresh_list())

        # ----- Waiting list -----
        self.listbox = tk.Listbox(root, width=60, height=10)
        self.listbox.pack(padx=10, pady=8)

        # ----- Status message -----
        self.status = tk.StringVar(value="Ready.")
        ttk.Label(root, textvariable=self.status).pack(pady=(0, 8))

    def refresh_list(self):
        self.listbox.delete(0, tk.END)
        for patient in self.manager.get_waiting_list(self.sort_choice.get()):
            self.listbox.insert(tk.END, str(patient))

    def clear_form(self):
        for entry in (self.id_entry, self.name_entry, self.age_entry, self.reason_entry):
            entry.delete(0, tk.END)

    def on_check_in(self):
        try:
            patient = self.manager.check_in(self.id_entry.get(), self.name_entry.get(),
                                            self.age_entry.get(), self.reason_entry.get())
        except ValueError as error:
            messagebox.showerror("Invalid input", str(error))
            return
        self.clear_form()
        self.refresh_list()
        self.status.set(f"Checked in {patient.name}.")

    def on_call_next(self):
        try:
            patient = self.manager.call_next()
        except ValueError as error:
            messagebox.showinfo("Waiting room", str(error))
            return
        self.refresh_list()
        self.status.set(f"Now seeing: {patient.name} ({patient.reason})")

    def on_undo(self):
        try:
            action, patient = self.manager.undo_last_action()
        except ValueError as error:
            messagebox.showinfo("Undo", str(error))
            return
        self.refresh_list()
        self.status.set(f"Undid {action.replace('_', ' ')} for {patient.name}.")

    def on_look_up(self):
        try:
            patient = self.manager.look_up(self.id_entry.get())
        except ValueError as error:
            messagebox.showerror("Invalid input", str(error))
            return
        if patient is None:
            self.status.set("No patient found with that ID.")
        else:
            self.status.set(f"Found: {patient}")