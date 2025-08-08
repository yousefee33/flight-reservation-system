import tkinter as tk
from tkinter import ttk, messagebox
import database


class EditReservationPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)

        self.controller = controller
        self.current_id = None   # keep track of the one we’re editing

        #   title at the top
        header = ttk.Label(self, text="Edit Reservation", font=("TkDefaultFont", 16))
        header.pack(pady=10)

      
        form = ttk.Frame(self)
        form.pack(padx=20, pady=10, fill="x", expand=True)

        labels = [
            "Name",
            "Flight Number",
            "Departure",
            "Destination",
            "Date (YYYY-MM-DD)",
            "Seat Number"
        ]
        self.entries = {}

        # loop through labels and add input boxes
        for i, lab in enumerate(labels):
            ttk.Label(form, text=lab).grid(row=i, column=0, sticky="w", pady=6)
            entry = ttk.Entry(form)
            entry.grid(row=i, column=1, sticky="ew", pady=6, padx=6)
            form.grid_columnconfigure(1, weight=1)
            self.entries[lab] = entry

       
        btns = ttk.Frame(self)
        btns.pack(pady=12)

        ttk.Button(btns, text="Update", command=self.update).grid(row=0, column=0, padx=6)
        ttk.Button(btns, text="Delete", command=self.delete).grid(row=0, column=1, padx=6)
        ttk.Button(
            btns,
            text="Back",
            command=lambda: controller.show_frame("ReservationsPage")
        ).grid(row=0, column=2, padx=6)

    def load_reservation(self, reservation_id):
      
        row = database.get_reservation(reservation_id)
        if not row:
            messagebox.showerror("Not found", "Reservation not found.")
            self.controller.show_frame("ReservationsPage")
            return

        self.current_id = reservation_id

       
        self.entries["Name"].delete(0, "end"); self.entries["Name"].insert(0, row["name"])
        self.entries["Flight Number"].delete(0, "end"); self.entries["Flight Number"].insert(0, row["flight_number"])
        self.entries["Departure"].delete(0, "end"); self.entries["Departure"].insert(0, row["departure"])
        self.entries["Destination"].delete(0, "end"); self.entries["Destination"].insert(0, row["destination"])
        self.entries["Date (YYYY-MM-DD)"].delete(0, "end"); self.entries["Date (YYYY-MM-DD)"].insert(0, row["date"])
        self.entries["Seat Number"].delete(0, "end"); self.entries["Seat Number"].insert(0, row["seat_number"])

    def update(self):
        if not self.current_id:
            return

        name = self.entries["Name"].get().strip()
        if not name:
            messagebox.showwarning("Validation", "Name is required.")
            return

        flight_number = self.entries["Flight Number"].get().strip()
        departure = self.entries["Departure"].get().strip()
        destination = self.entries["Destination"].get().strip()
        date = self.entries["Date (YYYY-MM-DD)"].get().strip()
        seat_number = self.entries["Seat Number"].get().strip()

        database.update_reservation(
            self.current_id,
            name, flight_number, departure, destination, date, seat_number
        )
        messagebox.showinfo("Updated", "Reservation updated.")
        self.controller.show_frame("ReservationsPage")

    def delete(self):
        if not self.current_id:
            return

        if messagebox.askyesno("Confirm", "Delete this reservation?"):
            database.delete_reservation(self.current_id)
            messagebox.showinfo("Deleted", "Reservation deleted.")
            self.controller.show_frame("ReservationsPage")
