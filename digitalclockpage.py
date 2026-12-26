import tkinter as tk
import time

def update_time():
    current_time = time.strftime("%I:%M:%S %p")
    clock_label.config(text=current_time)
    root.after(1000, update_time)

root = tk.Tk()
root.title("Digital Clock")

clock_label = tk.Label(root, font=("Arial", 50), fg="white",bg="black",bd=10,relief="ridge")
clock_label.pack(padx=20, pady=20)

update_time()

