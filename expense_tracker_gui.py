import tkinter as tk
from tkinter import messagebox, ttk

# List of all expenses in the form of dictionaries
expenceslist = []


def add_expense():
    date = date_entry.get().strip()
    category = category_combo.get().strip()
    description = desc_entry.get().strip()
    amount_str = amount_entry.get().strip()

    # Basic validation
    if not date or not category or not amount_str:
        messagebox.showwarning(
            "Missing Info", "Please fill in Date, Category, and Amount!"
        )
        return

    try:
        amount = float(amount_str)
    except ValueError:
        messagebox.showerror("Invalid Input", "Amount must be a valid number!")
        return

    # Save to your dictionary list
    expence = {
        "date": date,
        "category": category,
        "description": description if description else "-",
        "amount": amount,
    }
    expenceslist.append(expence)

    # Clear input boxes
    date_entry.delete(0, tk.END)
    desc_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)

    # Refresh table and total
    refresh_table()
    messagebox.showinfo("Success", "Expense is added successfully!")


def refresh_table():
    # Clear existing rows in the GUI table
    for row in tree.get_children():
        tree.delete(row)

    # Re-populate from expenceslist and calculate total
    total = 0.0
    for count, eachkharcha in enumerate(expenceslist, start=1):
        tree.insert(
            "",
            tk.END,
            values=(
                count,
                eachkharcha["date"],
                eachkharcha["category"],
                eachkharcha["description"],
                f"₹{eachkharcha['amount']:.2f}",
            ),
        )
        total += eachkharcha["amount"]

    # Update total label
    total_label.config(text=f"TOTAL EXPENSE = ₹{total:.2f}")


def check_empty_status():
    if len(expenceslist) == 0:
        messagebox.showinfo(
            "Empty List", "No Expenses Added. Jao pehle kharcha karo!"
        )
    else:
        refresh_table()


def exit_app():
    if messagebox.askyesno(
        "Exit", "==== Thank You For Visiting ====\nDo you want to exit?"
    ):
        root.destroy()


# --- GUI SETUP ---
root = tk.Tk()
root.title("Expense Tracker: Kharcha karo rajj ke")
root.geometry("680x520")
root.configure(bg="#f4f6f9")

# Header Title
header_label = tk.Label(
    root,
    text="Welcome to Expense Tracker: Kharcha karo rajj ke",
    font=("Arial", 15, "bold"),
    bg="#2c3e50",
    fg="white",
    pady=12,
)
header_label.pack(fill=tk.X)

# Input Frame
input_frame = tk.LabelFrame(
    root,
    text=" Add New Expense ",
    font=("Arial", 10, "bold"),
    bg="#f4f6f9",
    padx=15,
    pady=10,
)
input_frame.pack(fill=tk.X, padx=15, pady=10)

# Date Input
tk.Label(input_frame, text="Date (DD-MM-YYYY):", bg="#f4f6f9").grid(
    row=0, column=0, sticky="w", pady=5
)
date_entry = tk.Entry(input_frame, width=22)
date_entry.grid(row=0, column=1, padx=10, pady=5)

# Category Input (Dropdown with custom typing allowed)
tk.Label(input_frame, text="Category:", bg="#f4f6f9").grid(
    row=0, column=2, sticky="w", pady=5
)
category_combo = ttk.Combobox(
    input_frame, values=["Food", "Travel", "Makeup", "Books", "Other"], width=20
)
category_combo.set("Food")
category_combo.grid(row=0, column=3, padx=10, pady=5)

# Description Input
tk.Label(input_frame, text="Description:", bg="#f4f6f9").grid(
    row=1, column=0, sticky="w", pady=5
)
desc_entry = tk.Entry(input_frame, width=22)
desc_entry.grid(row=1, column=1, padx=10, pady=5)

# Amount Input
tk.Label(input_frame, text="Amount (₹):", bg="#f4f6f9").grid(
    row=1, column=2, sticky="w", pady=5
)
amount_entry = tk.Entry(input_frame, width=23)
amount_entry.grid(row=1, column=3, padx=10, pady=5)

# Buttons Frame
btn_frame = tk.Frame(root, bg="#f4f6f9")
btn_frame.pack(pady=5)

add_btn = tk.Button(
    btn_frame,
    text="1. Add Expense",
    command=add_expense,
    bg="#27ae60",
    fg="white",
    font=("Arial", 10, "bold"),
    width=16,
    pady=5,
)
add_btn.grid(row=0, column=0, padx=8)

view_btn = tk.Button(
    btn_frame,
    text="2. View All Expenses",
    command=check_empty_status,
    bg="#2980b9",
    fg="white",
    font=("Arial", 10, "bold"),
    width=18,
    pady=5,
)
view_btn.grid(row=0, column=1, padx=8)

exit_btn = tk.Button(
    btn_frame,
    text="4. Exit",
    command=exit_app,
    bg="#c0392b",
    fg="white",
    font=("Arial", 10, "bold"),
    width=12,
    pady=5,
)
exit_btn.grid(row=0, column=2, padx=8)

# Table (Treeview) for Viewing Expenses
table_frame = tk.Frame(root)
table_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=10)

columns = ("no", "date", "category", "description", "amount")
tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=10)

tree.heading("no", text="No.")
tree.heading("date", text="Date")
tree.heading("category", text="Category")
tree.heading("description", text="Description")
tree.heading("amount", text="Amount")

tree.column("no", width=45, anchor="center")
tree.column("date", width=100, anchor="center")
tree.column("category", width=110, anchor="center")
tree.column("description", width=260, anchor="w")
tree.column("amount", width=100, anchor="e")

scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=tree.yview)
tree.configure(yscroll=scrollbar.set)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
tree.pack(fill=tk.BOTH, expand=True)

# Total Kharcha Footer
total_label = tk.Label(
    root,
    text="TOTAL EXPENSE = ₹0.00",
    font=("Arial", 13, "bold"),
    bg="#ecf0f1",
    fg="#2c3e50",
    pady=10,
)
total_label.pack(fill=tk.X, padx=15, pady=(0, 15))

root.mainloop()