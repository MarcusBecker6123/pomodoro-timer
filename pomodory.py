# -------- Imports -------- #
import tkinter as tk
import time
import threading
from tkinter import *
from tkinter import ttk
from nava import play # type: ignore


# -------- Globals -------- #
SECONDS=3600

# -------- App Class Declaration -------- #
class App(tk.Frame):
    def __init__(self, master=None):
        super().__init__(master)
        self.pack() 
        
# -------- Frame -------- #
myapp=App()
myapp.master.title("Pomodoro Timer")
myapp.master.minsize(1000, 400)
frm = ttk.Frame(myapp, padding=30)
frm.grid()

# -------- Timer function -------- #
se = SECONDS
def start_timer(seconds=se):
    sound_played = False
    # timer formatieren mm:ss, pro 60 sekunden 1 minute t%60
    def countdown(s):
        nonlocal sound_played
        if s >= 0:
            minutes = s // 60
            seconds = s % 60
            pause = (se/6)
            if s > pause:
                myapp.after(1000, countdown, s-1)
                timer_label.config(font=("Arial", 50),text=f"{minutes:02d}:{seconds:02d}")
            elif s > 0:
                if not sound_played:
                    myapp.after(0, lambda: play('notification.mp3'))
                    sound_played = True
                timer_label.config(font=("Arial", 30),text=f"{minutes:02d}:{seconds:02d} minuten Pause")
                myapp.after(1000, countdown, s-1)
            else:
                timer_label.config(text="Fertig!")
                myapp.after_cancel(countdown)
    countdown(seconds)
    
# -------- Label -------- #‚
timer_label = Label(myapp, text="")
timer_label.grid(column=1, row=0, pady=40, padx=4)
Label(myapp, text="Was möchtest du heute lernen?").grid(row=1, padx=4, pady=20)

# -------- Input -------- #
e1 = Entry(myapp)
e1.grid(row=1, column=1, padx=4, pady=20)

# -------- define List -------- #
learning = []

# -------- show List in frame -------- #
def show_entry_fields():
    text=e1.get()
    if text:
        learning.append(text)
        # new label per entry
        Label(myapp, text=text).grid(row=len(learning)+1, column=3, sticky="w", padx=4, pady=2)
        e1.delete(0, END)   # empty entry
        print(learning)

# -------- Buttons -------- #
Button(myapp, text='Add', command=show_entry_fields).grid(row=3, column=0, sticky=W, pady=4, padx=4)
Button(myapp, text='Start', command=start_timer).grid(row=3, column=1, sticky=W, pady=4, padx=4)
Button(myapp, text='Quit', command=myapp.quit).grid(row=3, column=2, sticky=W, pady=4, padx=4)



myapp.mainloop()
