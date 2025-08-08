import tkinter as tk
from tkinter import ttk, messagebox


class BookingPage(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)

        labels = ["Name", "Flight Number", "Departure", "Destination", "Date (YYYY-MM-DD)", "Seat Number"]
        self.entries = {}

        form = ttk.Frame(self)
        form.pack(padx=20, pady=20)

        for i, label in enumerate(labels):
            ttk.Label(form, text=label).grid(row=i, column=0, sticky="w", pady=6)
            entry = ttk.Entry(form)
            entry.grid(row=i, column=1, pady=6, padx=6)
            self.entries[label] = entry

        submit_btn = ttk.Button(self, text="Submit", command=self.submit)
        submit_btn.pack(pady=20)

    def submit(self):
        print("Submit called")
        values = {label: self.entries[label].get().strip() for label in self.entries}
        for field, value in values.items():
            if not value:
                messagebox.showwarning("Validation Error", f"{field} is required.")
                return
        messagebox.showinfo("Success", "All fields are filled.")


if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("400x400")
    BookingPage(root).pack(fill="both", expand=True)
    root.mainloop()
