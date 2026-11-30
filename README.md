# Liberia eFootball Gaming Day

A beginner-friendly Python command-line (terminal) application built around the **Liberia eFootball Gaming Day** event. It lets users update and view upcoming matches, read event news, and calculate ticket totals in Liberian Dollars (LRD).

If you are just starting out with Python, this project is a practical example of how small building blocks—like functions, loops, `if/elif/else` menus, `try/except` error handling, and reading/writing files—come together in one script.

---

## What This App Focuses On

* **Match Fixtures (`matches.json`):** Stores tournament matchups (`home`, `away`, and `date`) in JSON format so you can update fixtures and display upcoming games cleanly.
* **Event News (`news.json` / news feed):** Prints event announcements and updates for attendees.
* **Ticket Calculator (LRD):** Lets users choose a ticket tier—**Other ($80 LRD)**, **VIP ($100 LRD)**, or **VVIP ($180 LRD)**—enter how many tickets they want, and see their total bill while safely catching non-number inputs.
* **Interactive Loop Menu:** Keeps running in the terminal until you choose to exit.

---

## Who This Is For

* **Beginners learning Python:** Easy-to-read functions and clear structure without heavy frameworks or complicated setup.
* **Builders making small real-world tools:** Shows how a simple CLI menu can manage event info and quick calculations.

---

## How to Run It (For Beginners)

1. **Make sure Python 3 is installed** on your computer.
2. **Download or clone this repository** and open the project folder in your terminal or code editor (such as VS Code).
3. **Run the app:**
   ```bash
   python app.py
