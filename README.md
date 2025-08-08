# Flight Reservation Desktop App (Tkinter + SQLite)

Simple flight reservation desktop application built with Tkinter (GUI) and SQLite (database).
This project was created to satisfy the SprintUP Graduation Project requirements.

## What is included
- `main.py` – Application entry point (starts the Tkinter GUI).
- `database.py` – SQLite connection and CRUD helpers (creates `flights.db` automatically).
- `home.py`, `booking.py`, `reservations.py`, `edit_reservation.py` – UI pages.
- `requirements.txt`
- `.gitignore`

## Run locally
1. Make sure you have Python 3.8+ installed.
2. (Optional) Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate   # macOS/Linux
   venv\Scripts\activate    # Windows
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the app:
   ```bash
   python main.py
   ```
The database file `flights.db` will be created automatically in the same folder.

## Build an .exe (Windows)
1. Install PyInstaller:
   ```bash
   pip install pyinstaller
   ```
2. Build a single-file windowed executable:
   ```bash
   pyinstaller --onefile --windowed --icon=icon.ico main.py
   ```
3. The executable will be in the `dist/` folder (`dist/main.exe`).

## Git & Submission
- Initialize a git repo:
  ```bash
  git init
  git add .
  git commit -m "Initial commit: flight reservation app"
  ```
- Create a GitHub repo and push:
  ```bash
  git remote add origin https://github.com/yourusername/flight-reservation-app.git
  git branch -M main
  git push -u origin main
  ```

## Notes & Next steps
- The date input is a plain text field; consider adding `tkcalendar` for a datepicker.
- You can include `flights.db` in your submission (the spec asks for it), or leave it to be generated when run.
- If you want me to add features (search, export CSV, login, or nicer UI), tell me which and I'll implement them.
