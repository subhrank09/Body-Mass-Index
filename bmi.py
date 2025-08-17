#BEGINNER
# def get_float_input(prompt):
#     while True:
#         try:
#             value = float(input(prompt))
#             if value <= 0:
#                 print("Please enter a positive number.")
#                 continue
#             return value
#         except ValueError:
#             print("Invalid input. Please enter a numeric value.")

# def calculate_bmi(weight, height_in_meters):
#     return weight / (height_in_meters ** 2)

# def categorize_bmi(bmi):
#     if bmi < 18.5:
#         return "Underweight"
#     elif bmi < 25:
#         return "Normal weight"
#     elif bmi < 30:
#         return "Overweight"
#     else:
#         return "Obesity"

# def main():
#     print("Welcome to the BMI Calculator!\n")
#     weight = get_float_input("Enter your weight in kilograms (kg): ")
    
#     # Take height in centimeters
#     height_cm = get_float_input("Enter your height in centimeters (cm): ")
    
#     # Convert centimeters to meters for BMI calculation
#     height_m = height_cm / 100
    
#     bmi = calculate_bmi(weight, height_m)
#     category = categorize_bmi(bmi)

#     print(f"\nYour BMI is: {bmi:.2f}")
#     print(f"Based on your BMI, you are classified as: {category}")

# if __name__ == "__main__":
#     main()

#ADVANCED
import tkinter as tk
from tkinter import messagebox, ttk
import csv
import os
import matplotlib.pyplot as plt
from datetime import datetime

DATA_FILE = "bmi_data.csv"

def calculate_bmi(weight, height_cm):
    height_m = height_cm / 100
    return weight / (height_m ** 2)

def categorize_bmi(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal weight"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obesity"

def save_bmi_entry(username, weight, height_cm, bmi, category):
    new_entry = [username, weight, height_cm, f"{bmi:.2f}", category, datetime.now().strftime("%Y-%m-%d %H:%M:%S")]
    file_exists = os.path.isfile(DATA_FILE)
    # explicit UTF-8 encoding to handle all characters
    with open(DATA_FILE, "a", newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["Name", "Weight (kg)", "Height (cm)", "BMI", "Category", "Timestamp"])
        writer.writerow(new_entry)

def load_user_history(username):
    if not os.path.isfile(DATA_FILE):
        return []
    with open(DATA_FILE, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        return [row for row in reader if row['Name'] == username]

def load_all_history():
    if not os.path.isfile(DATA_FILE):
        return []
    with open(DATA_FILE, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        return list(reader)

def plot_bmi_trend(username):
    history = load_user_history(username)
    if not history:
        messagebox.showinfo("No Data", f"No history for '{username}'")
        return
    dates = [row['Timestamp'] for row in history]
    bmis = [float(row['BMI']) for row in history]
    plt.figure(figsize=(8, 4))
    plt.plot(dates, bmis, marker='o', linestyle='-', color='#007acc')
    plt.title(f"BMI Trend for {username}")
    plt.xlabel("Date")
    plt.ylabel("BMI")
    plt.xticks(rotation=45)
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.show()

class BMICalculatorApp:
    def __init__(self, master):
        self.master = master
        master.configure(bg="#f0f4f8")

        title_font = ("Helvetica", 18, "bold")
        label_font = ("Helvetica", 12)
        entry_font = ("Helvetica", 11)
        button_font = ("Helvetica", 12, "bold")
        highlight_color = "#007acc"

        # Header
        self.title_label = tk.Label(master, text="BMI Calculator", font=title_font, fg=highlight_color, bg="#f0f4f8")
        self.title_label.pack(pady=15)

        # Frame for user name input
        self.frame_user = tk.Frame(master, bg="white", bd=2, relief="groove", padx=15, pady=10)
        self.frame_user.pack(padx=20, pady=10, fill="x")
        tk.Label(self.frame_user, text="👤 User Name:", font=label_font, bg="white").grid(row=0, column=0, sticky="w")
        self.username_var = tk.StringVar()
        self.username_entry = tk.Entry(self.frame_user, textvariable=self.username_var, font=entry_font)
        self.username_entry.grid(row=0, column=1, padx=10, pady=5)
        self.username_entry.insert(0, "Enter your name")

        # Frame for inputs
        self.frame_inputs = tk.Frame(master, bg="white", bd=2, relief="groove", padx=15, pady=15)
        self.frame_inputs.pack(padx=20, pady=10, fill="x")

        tk.Label(self.frame_inputs, text="⚖️ Weight (kg):", font=label_font, bg="white").grid(row=0, column=0, sticky="w")
        self.weight_var = tk.StringVar()
        self.weight_entry = tk.Entry(self.frame_inputs, textvariable=self.weight_var, font=entry_font)
        self.weight_entry.grid(row=0, column=1, padx=10, pady=5)
        self.weight_entry.insert(0, "e.g. 70")

        tk.Label(self.frame_inputs, text="📏 Height (cm):", font=label_font, bg="white").grid(row=1, column=0, sticky="w")
        self.height_var = tk.StringVar()
        self.height_entry = tk.Entry(self.frame_inputs, textvariable=self.height_var, font=entry_font)
        self.height_entry.grid(row=1, column=1, padx=10, pady=5)
        self.height_entry.insert(0, "e.g. 175")

        # Frame for results
        self.frame_results = tk.Frame(master, bg="white", bd=2, relief="groove", padx=15, pady=20)
        self.frame_results.pack(padx=20, pady=15, fill="x")

        tk.Label(self.frame_results, text="Your BMI:", font=label_font, bg="white").grid(row=0, column=0, sticky="w")
        self.bmi_result_var = tk.StringVar(value="--")
        self.bmi_result_label = tk.Label(self.frame_results, textvariable=self.bmi_result_var, font=("Helvetica", 16, "bold"), fg=highlight_color, bg="white")
        self.bmi_result_label.grid(row=0, column=1, sticky="w")

        tk.Label(self.frame_results, text="Category:", font=label_font, bg="white").grid(row=1, column=0, sticky="w", pady=(10,0))
        self.bmi_category_var = tk.StringVar(value="--")
        self.bmi_category_label = tk.Label(self.frame_results, textvariable=self.bmi_category_var, font=("Helvetica", 14), fg="#3b6978", bg="white")
        self.bmi_category_label.grid(row=1, column=1, sticky="w", pady=(10,0))

        # Buttons Frame
        self.frame_buttons = tk.Frame(master, bg="#f0f4f8")
        self.frame_buttons.pack(pady=10)

        self.calc_button = tk.Button(self.frame_buttons, text="Calculate BMI", font=button_font, bg=highlight_color, fg="white",
                                     activebackground="#005f99", activeforeground="white", command=self.calculate_and_display)
        self.calc_button.grid(row=0, column=0, padx=10, ipadx=10)

        self.save_button = tk.Button(self.frame_buttons, text="💾 Save Entry", font=button_font, bg="#4CAF50", fg="white",
                                     activebackground="#357a38", activeforeground="white", command=self.save_entry)
        self.save_button.grid(row=0, column=1, padx=10, ipadx=10)

        self.clear_button = tk.Button(self.frame_buttons, text="Clear", font=button_font, bg="#f44336", fg="white",
                                      activebackground="#aa2e25", activeforeground="white", command=self.clear_fields)
        self.clear_button.grid(row=0, column=2, padx=10, ipadx=10)

        # More Options Frame
        self.frame_more = tk.Frame(master, bg="#f0f4f8")
        self.frame_more.pack(pady=5)

        self.history_button = tk.Button(self.frame_more, text="View My History", font=button_font, bg="#ff9800", fg="white",
                                        activebackground="#b26a00", activeforeground="white", command=self.show_history)
        self.history_button.grid(row=0, column=0, padx=10, ipadx=10)

        self.trend_button = tk.Button(self.frame_more, text="Show BMI Trend", font=button_font, bg="#9c27b0", fg="white",
                                      activebackground="#6a1b9a", activeforeground="white", command=self.show_trend)
        self.trend_button.grid(row=0, column=1, padx=10, ipadx=10)

        self.all_history_button = tk.Button(self.frame_more, text="Show All History", font=button_font, bg="#607d8b", fg="white",
                                            activebackground="#455a64", activeforeground="white", command=self.show_all_history)
        self.all_history_button.grid(row=0, column=2, padx=10, ipadx=10)

        # Add tooltip helper labels (simple)
        self.username_entry.bind("<FocusIn>", self.clear_username_placeholder)
        self.username_entry.bind("<FocusOut>", self.add_username_placeholder)
        self.weight_entry.bind("<FocusIn>", self.clear_weight_placeholder)
        self.weight_entry.bind("<FocusOut>", self.add_weight_placeholder)
        self.height_entry.bind("<FocusIn>", self.clear_height_placeholder)
        self.height_entry.bind("<FocusOut>", self.add_height_placeholder)

    # Placeholder behavior (for username)
    def clear_username_placeholder(self, event):
        if self.username_entry.get() == "Enter your name":
            self.username_entry.delete(0, tk.END)
            self.username_entry.config(fg="black")

    def add_username_placeholder(self, event):
        if not self.username_entry.get():
            self.username_entry.insert(0, "Enter your name")
            self.username_entry.config(fg="gray")

    # Placeholder behavior (weight)
    def clear_weight_placeholder(self, event):
        if self.weight_entry.get() == "e.g. 70":
            self.weight_entry.delete(0, tk.END)
            self.weight_entry.config(fg="black")

    def add_weight_placeholder(self, event):
        if not self.weight_entry.get():
            self.weight_entry.insert(0, "e.g. 70")
            self.weight_entry.config(fg="gray")

    # Placeholder behavior (height)
    def clear_height_placeholder(self, event):
        if self.height_entry.get() == "e.g. 175":
            self.height_entry.delete(0, tk.END)
            self.height_entry.config(fg="black")

    def add_height_placeholder(self, event):
        if not self.height_entry.get():
            self.height_entry.insert(0, "e.g. 175")
            self.height_entry.config(fg="gray")

    def calculate_and_display(self):
        # Validate inputs and calculate BMI
        try:
            weight = float(self.weight_var.get())
            height_cm = float(self.height_var.get())
            if weight <= 0 or height_cm <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter positive numeric values for weight and height.")
            return
        bmi = calculate_bmi(weight, height_cm)
        category = categorize_bmi(bmi)
        self.bmi_result_var.set(f"{bmi:.2f}")
        self.bmi_category_var.set(category)

    def save_entry(self):
        username = self.username_var.get().strip()
        try:
            weight = float(self.weight_var.get())
            height_cm = float(self.height_var.get())
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter valid weight and height.")
            return
        if not username or username.lower() == "enter your name":
            messagebox.showerror("Name required", "Please enter your user name.")
            return
        if not self.bmi_result_var.get() or self.bmi_result_var.get() == "--":
            messagebox.showerror("Missing BMI", "Calculate BMI before saving.")
            return
        save_bmi_entry(username, weight, height_cm, float(self.bmi_result_var.get()), self.bmi_category_var.get())
        messagebox.showinfo("Saved", "Your entry was saved!")

    def clear_fields(self):
        self.username_var.set("")
        self.weight_var.set("")
        self.height_var.set("")
        self.bmi_result_var.set("--")
        self.bmi_category_var.set("--")
        # Reset placeholders
        self.add_username_placeholder(None)
        self.add_weight_placeholder(None)
        self.add_height_placeholder(None)

    def show_history(self):
        username = self.username_var.get().strip()
        if not username or username.lower() == "enter your name":
            messagebox.showerror("Name required", "Enter your user name to view history.")
            return
        history = load_user_history(username)
        if not history:
            messagebox.showinfo("No Data", "No history found for this user.")
            return
        self.show_table(history, f"{username}'s BMI History")

    def show_all_history(self):
        data = load_all_history()
        if not data:
            messagebox.showinfo("No Data", "No entries found.")
            return
        self.show_table(data, "All Users' BMI History")

    def show_trend(self):
        username = self.username_var.get().strip()
        if not username or username.lower() == "enter your name":
            messagebox.showerror("Name required", "Enter your user name to view your trend.")
            return
        plot_bmi_trend(username)

    def show_table(self, data, title):
        win = tk.Toplevel(self.master)
        win.title(title)
        frame = tk.Frame(win)
        frame.pack(fill="both", expand=True)
        cols = list(data[0].keys())
        tree = ttk.Treeview(frame, columns=cols, show="headings")
        for col in cols:
            tree.heading(col, text=col)
            tree.column(col, width=110, anchor='center')
        for row in data:
            tree.insert("", "end", values=[row[col] for col in cols])
        tree.pack(fill="both", expand=True)

if __name__ == "__main__":
    # Set up root window, canvas, frame, and scrollbar for scrollable content
    root = tk.Tk()
    root.title("🌟 Advanced BMI Calculator 🌟")
    root.configure(bg="#f0f4f8")
    root.geometry("460x750")  # Sufficient height for all blocks
    root.minsize(400, 600)
    root.resizable(True, True)

    # Scrollable canvas
    main_canvas = tk.Canvas(root, bg="#f0f4f8", bd=0, highlightthickness=0)
    main_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

    scrollbar = tk.Scrollbar(root, command=main_canvas.yview)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    main_canvas.configure(yscrollcommand=scrollbar.set)

    # The frame inside canvas for holding all widgets
    frame = tk.Frame(main_canvas, bg="#f0f4f8")
    main_canvas.create_window((0, 0), window=frame, anchor="nw")

    def on_configure(event):
        main_canvas.configure(scrollregion=main_canvas.bbox("all"))
    frame.bind("<Configure>", on_configure)

    app = BMICalculatorApp(frame)
    root.mainloop()
