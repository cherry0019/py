import tkinter as tk
from tkinter import messagebox
import time
import threading

class WaterReminder:
    def __init__(self, root):
        self.root = root
        self.root.title("💧 Water Reminder")
        self.root.geometry("300x200")

        self.interval = 30  # reminder interval in minutes
        self.glasses_drank = 0

        self.label = tk.Label(root, text="Stay Hydrated!", font=("Arial", 16))
        self.label.pack(pady=20)

        self.count_label = tk.Label(root, text="Glasses Drank: 0", font=("Arial", 12))
        self.count_label.pack()

        self.drink_button = tk.Button(root, text="I Drank Water 💧", command=self.drink_water)
        self.drink_button.pack(pady=10)

        threading.Thread(target=self.reminder_loop, daemon=True).start()

    def drink_water(self):
        self.glasses_drank += 1
        self.count_label.config(text=f"Glasses Drank: {self.glasses_drank}")

    def reminder_loop(self):
        while True:
            time.sleep(self.interval * 60)
            messagebox.showinfo("Water Reminder", "Time to drink water! 💧")

if __name__ == "__main__":
    root = tk.Tk()
    app = WaterReminder(root)
    root.mainloop()
