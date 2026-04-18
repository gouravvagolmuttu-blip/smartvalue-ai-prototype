import tkinter as tk
from tkinter import messagebox
import random

# Window
root = tk.Tk()
root.title("SmartValue AI Prototype")
root.geometry("600x500")
root.config(bg="#0b1320")

# Title
title = tk.Label(root, text="SMARTVALUE AI", font=("Arial", 24, "bold"),
                 fg="cyan", bg="#0b1320")
title.pack(pady=15)

subtitle = tk.Label(root, text="AI Powered Property Intelligence",
                    font=("Arial", 12),
                    fg="white", bg="#0b1320")
subtitle.pack()

# Input labels
tk.Label(root, text="Property Value (₹):", fg="white", bg="#0b1320").pack(pady=8)
entry_value = tk.Entry(root, width=30)
entry_value.pack()

tk.Label(root, text="Loan Amount Requested (₹):", fg="white", bg="#0b1320").pack(pady=8)
entry_loan = tk.Entry(root, width=30)
entry_loan.pack()

result_label = tk.Label(root, text="", font=("Arial", 12, "bold"),
                        fg="yellow", bg="#0b1320")
result_label.pack(pady=20)

def analyze():
    try:
        value = float(entry_value.get())
        loan = float(entry_loan.get())

        ratio = (loan / value) * 100

        fraud_score = random.randint(1, 100)

        if ratio <= 70:
            approval = "LOW RISK - APPROVED"
        elif ratio <= 85:
            approval = "MEDIUM RISK - REVIEW"
        else:
            approval = "HIGH RISK - REJECTED"

        result = f"""
Loan to Value Ratio: {ratio:.2f}%
Fraud Risk Score: {fraud_score}/100
Decision: {approval}
"""
        result_label.config(text=result)

    except:
        messagebox.showerror("Error", "Enter valid numbers")

# Button
btn = tk.Button(root, text="Analyze", font=("Arial", 14, "bold"),
                bg="cyan", fg="black", command=analyze)
btn.pack(pady=15)

root.mainloop()