# Expense Tracker: Kharcha Karo Rajj Ke 💸

A lightweight, beginner-friendly desktop Expense Tracker built in Python using **Tkinter**. Originally designed as a console-based Python script, this application features an interactive graphical user interface (GUI) to log, view, and total daily expenses effortlessly.

---

## ✨ Features

* **Add Expenses Easily:** Log expenses with a **Date**, **Category** (preset dropdown for *Food, Travel, Makeup, Books, Other*, or enter your own custom category), **Description**, and **Amount (₹)**.
* **Interactive Expense Table:** View all logged expenses in a clean, scrollable table (`ttk.Treeview`) with automatic entry numbering.
* **Live Total Calculation:** Automatically calculates and updates your **Total Kharcha** at the bottom of the window every time a new expense is added.
* **Input Validation & Alerts:** Prevents missing required fields or non-numeric amounts with user-friendly popup dialogs, and includes fun status messages when your expense list is empty.
* **Zero External Dependencies:** Built entirely with Python's standard library (`tkinter`).

---

## 🛠️ Tech Stack

* **Language:** Python 3.x
* **GUI Framework:** Tkinter (`tkinter`, `ttk`, `messagebox`)

---

## 🚀 Getting Started

### Prerequisites
Make sure you have **Python 3** installed on your system. Tkinter comes pre-installed with standard Python distributions on Windows and macOS.

*(Optional — Linux users)* If Tkinter is missing on Ubuntu/Debian, install it via:
```bash
sudo apt-get install python3-tk
```

### Installation & Running the App

1. **Clone or download** this repository to your local machine.
2. **Navigate** to the project directory:
   ```bash
   cd expense-tracker
   ```
3. **Run** the application:
   ```bash
   python main.py
   ```

---

## 📂 Project Structure

```text
expense-tracker/
│
├── main.py        # Main application script containing GUI and expense logic
└── README.md      # Project documentation
```

---

## 🖥️ How to Use

1. **Enter Details:** Fill in the **Date** (e.g., `15-12-2026`), select or type a **Category**, add an optional **Description**, and enter the **Amount**.
2. **Add Expense:** Click **1. Add Expense** to save the entry to the list and update the table.
3. **View All Expenses:** Click **2. View All Expenses** to refresh the table or check if any expenses have been recorded yet.
4. **Track Total:** Check the **TOTAL EXPENSE** bar at the bottom of the window for your real-time spending total.
5. **Exit:** Click **4. Exit** to close the application safely.

---

## 🔮 Future Enhancements

* [ ] Persistent storage using **CSV** or **JSON** files so expenses are saved between sessions
* [ ] **Delete** or **Edit** selected expenses directly from the table
* [ ] Category-wise spending filter and summary charts