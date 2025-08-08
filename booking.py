import tkinter as tk
from tkinter import ttk, messagebox
import database


class BookingPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)

        self.controller = controller

        header = ttk.Label(self, text="Book a Flight", font=("TkDefaultFont", 16))
        header.pack(pady=10)

        
        form = ttk.Frame(self)
        form.pack(padx=20, pady=10, fill="x", expand=True)

        # the labels we want in the form
        labels = [
            "Name",
            "Flight Number",
            "Departure",
            "Destination",
            "Date (YYYY-MM-DD)",
            "Seat Number"
        ]

        self.entries = {}

        for i, lab in enumerate(labels):
            ttk.Label(form, text=lab).grid(row=i, column=0, sticky="w", pady=6)
            entry = ttk.Entry(form)
            entry.grid(row=i, column=1, sticky="ew", pady=6, padx=6)
            form.grid_columnconfigure(1, weight=1)
            self.entries[lab] = entry

        #   buttons under the form
        btn_frame = ttk.Frame(self)
        btn_frame.pack(pady=12)

        ttk.Button(btn_frame, text="Submit", command=self.submit).grid(row=0, column=0, padx=6)
        ttk.Button(btn_frame, text="Clear", command=self.clear).grid(row=0, column=1, padx=6)
        ttk.Button(
            btn_frame,
            text="Back to Home",
            command=lambda: controller.show_frame("HomePage")
        ).grid(row=0, column=2, padx=6)
        ttk.Button(
            btn_frame,
            text="View Reservations",
            command=lambda: controller.show_frame("ReservationsPage")
        ).grid(row=0, column=3, padx=6)

    def submit(self):
      
        name = self.entries["Name"].get().strip()
        if not name:
            messagebox.showwarning("Validation", "Name is required.")
            return

        
        flight_number = self.entries["Flight Number"].get().strip()
        departure = self.entries["Departure"].get().strip()
        destination = self.entries["Destination"].get().strip()
        date = self.entries["Date (YYYY-MM-DD)"].get().strip()
        seat_number = self.entries["Seat Number"].get().strip()

       
        database.add_reservation(
            name, flight_number, departure, destination, date, seat_number
        )

        messagebox.showinfo("Saved", "Reservation has been saved.")
        self.clear()
        self.controller.show_frame("ReservationsPage")

    def clear(self):
        for e in self.entries.values():
            e.delete(0, "end")
