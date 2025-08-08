import tkinter as tk
from tkinter import ttk, messagebox
import database


class ReservationsPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)

        self.controller = controller

        
        top = ttk.Frame(self)
        top.pack(fill="x", padx=10, pady=10)

        ttk.Label(top, text="Reservations", font=("TkDefaultFont", 16)).pack(side="left")

        btns = ttk.Frame(top)
        btns.pack(side="right")

        ttk.Button(btns, text="Refresh", command=self.refresh).pack(side="left", padx=6)
        ttk.Button(
            btns,
            text="New Booking",
            command=lambda: controller.show_frame("BookingPage")
        ).pack(side="left", padx=6)
        ttk.Button(
            btns,
            text="Home",
            command=lambda: controller.show_frame("HomePage")
        ).pack(side="left", padx=6)

      
        action = ttk.Frame(self)
        action.pack(pady=12)

        ttk.Button(
            action,
            text="✏️  Edit Selected",
            command=self.edit_selected,
            width=20
        ).pack(side="left", padx=10)

        ttk.Button(
            action,
            text="🗑️  Delete Selected",
            command=self.delete_selected,
            width=20
        ).pack(side="left", padx=10)

     
        columns = ("id", "name", "flight_number", "departure", "destination", "date", "seat_number")
        self.tree = ttk.Treeview(self, columns=columns, show="headings", selectmode="browse")

        for col in columns:
            self.tree.heading(col, text=col.replace('_', ' ').title())
            self.tree.column(col, anchor="center")

        self.tree.pack(fill="both", expand=True, padx=10, pady=8)

      
        self.refresh()

    def refresh(self):
        
        for i in self.tree.get_children():
            self.tree.delete(i)

        rows = database.get_all_reservations()
        for r in rows:
            self.tree.insert(
                "",
                "end",
                values=(r["id"], r["name"], r["flight_number"], r["departure"],
                        r["destination"], r["date"], r["seat_number"])
            )

    def get_selected_id(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showwarning("Select", "Please select a reservation first.")
            return None
        item = self.tree.item(sel[0])
        return item["values"][0]

    def edit_selected(self):
        rid = self.get_selected_id()
        if rid:
            self.controller.show_frame("EditReservationPage", reservation_id=rid)

    def delete_selected(self):
        rid = self.get_selected_id()
        if not rid:
            return

        if messagebox.askyesno("Confirm", "Are you sure you want to delete the selected reservation?"):
            database.delete_reservation(rid)
            messagebox.showinfo("Deleted", "Reservation deleted.")
            self.refresh()
