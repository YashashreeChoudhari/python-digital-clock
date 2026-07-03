from tkinter import Tk, Label
import time


def update_time():
    current_time = time.strftime("%I:%M:%S %p")
    current_date = time.strftime("%A, %d %B %Y")

    time_label.config(text=current_time)
    date_label.config(text=current_date)

    root.after(200, update_time)


root = Tk()
root.title("Digital Clock")
root.configure(bg="black")

time_label = Label(
    root,
    font=("Arial", 70, "bold"),
    fg="white",
    bg="black"
)
time_label.pack(pady=(20, 0))

date_label = Label(
    root,
    font=("Arial", 20),
    fg="lightgray",
    bg="black"
)
date_label.pack(pady=(0, 20))

update_time()

root.mainloop()

