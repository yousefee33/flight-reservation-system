import tkinter as tk

#   grabbing the pages
from home import HomePage
from booking import BookingPage
from reservations import ReservationsPage
from edit_reservation import EditReservationPage

import database


class App(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Flight Reservation System")  
        self.geometry("900x550")   

        # make sure db exists first
        database.init_db()

        container = tk.Frame(self)
        container.pack(fill="both", expand=True)

        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        self.frames = {}

        # loop through the pages and make them ready
        for Page in (HomePage, BookingPage, ReservationsPage, EditReservationPage):
            name = Page.__name__
            frame = Page(parent=container, controller=self)
            self.frames[name] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        #   show home screen by default
        self.show_frame("HomePage")

    def show_frame(self, page_name, **kwargs):
        frame = self.frames[page_name]

        # if page has a refresh thing
        if hasattr(frame, "refresh"):
            frame.refresh()

        # if we pass a specific reservation id
        if "reservation_id" in kwargs and hasattr(frame, "load_reservation"):
            frame.load_reservation(kwargs["reservation_id"])

        frame.tkraise()   # bring it to the front


if __name__ == "__main__":
    app = App()
    app.mainloop()
