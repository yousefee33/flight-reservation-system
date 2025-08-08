import tkinter as tk
from tkinter import ttk


class HomePage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)

        self.controller = controller

        #   title thing at top
        title = ttk.Label(self, text="✈️ Flight Reservation System", font=("TkDefaultFont", 20))
        title.pack(pady=20)

        
        desc = ttk.Label(
            self,
            text="Book Your Flights Now and Manage Your Reservations Easily.",
            wraplength=900
        )
        desc.pack(pady=6)

        # buttons row
        btn_frame = ttk.Frame(self)
        btn_frame.pack(pady=20)

        ttk.Button(
            btn_frame,
            text="Book Flight",
            command=lambda: controller.show_frame("BookingPage"),
            width=20
        ).grid(row=0, column=0, padx=8, pady=8)

        ttk.Button(
            btn_frame,
            text="View Reservations",
            command=lambda: controller.show_frame("ReservationsPage"),
            width=20
        ).grid(row=0, column=1, padx=8, pady=8)

        ttk.Button(
            btn_frame,
            text="Exit",
            command=controller.destroy,
            width=20
        ).grid(row=0, column=2, padx=8, pady=8)
