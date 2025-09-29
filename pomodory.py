import csv
import tkinter as tk
from tkinter import ttk
from datetime import datetime
from nava import play  # type: ignore

# -------- Globals -------- #
SECONDS = 3600   # zum Testen kürzer, später z. B. 3600
job = None     # Handle für after()
sound_played = False

# -------- App Class Declaration -------- #
class App(tk.Frame):
    def __init__(self, master=None):
        super().__init__(master)
        self.pack()

myapp = App()
myapp.master.title("Pomodoro Timer")
myapp.master.minsize(800, 300)
frm = ttk.Frame(myapp, padding=30)
frm.grid()

# -------- Export -------- #
def export_learning(topic, comment, filename="learning_log.csv"):
    with open(filename, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if file.tell() == 0:  # Kopfzeile nur, wenn Datei leer
            writer.writerow(["Datum", "Uhrzeit", "Thema", "Kommentar"])
        now = datetime.now()
        writer.writerow([now.date(), now.strftime("%H:%M"), topic, comment])
    print(f"Block gespeichert: {topic} – {comment}")

# -------- Kommentar-Fenster -------- #
def ask_for_comment(topic):
    popup = tk.Toplevel(myapp)
    popup.title("Kommentar eingeben")
    popup.geometry("400x200")

    tk.Label(popup, text=f"Kommentar zu: {topic}").pack(pady=10)
    comment_entry = tk.Entry(popup, width=40)
    comment_entry.pack(pady=10)

    def save_comment():
        comment = comment_entry.get()
        export_learning(topic, comment)
        popup.destroy()
        e1.delete(0, tk.END)
        timer_label.config(text="")  # Timer reset

    tk.Button(popup, text="Speichern", command=save_comment).pack(pady=10)

# -------- Timer -------- #
def start_timer(seconds=SECONDS):
    global job, sound_played
    sound_played = False

    def countdown(s):
        global job, sound_played
        if s >= 0:
            minutes = s // 60
            sec = s % 60
            pause = (SECONDS // 6)

            if s > pause:
                timer_label.config(font=("Arial", 50),
                                   text=f"{minutes:02d}:{sec:02d}")
                job = myapp.after(1000, countdown, s-1)
            elif s > 0:
                if not sound_played:
                    myapp.after(0, lambda: play('notification.mp3'))
                    sound_played = True
                timer_label.config(font=("Arial", 30),
                                   text=f"{minutes:02d}:{sec:02d} Minuten Pause")
                job = myapp.after(1000, countdown, s-1)
            else:
                timer_label.config(text="Fertig!")
                stop_timer(auto=True)

    countdown(seconds)

def stop_timer(auto=False):
    global job
    if job:
        myapp.after_cancel(job)
        job = None
    topic = e1.get()
    if topic:
        ask_for_comment(topic)
    elif auto:  # auch wenn nichts im Feld steht → Kommentar abfragen
        ask_for_comment("Unbenannt")

# -------- GUI -------- #
timer_label = tk.Label(myapp, text="")
timer_label.grid(column=1, row=0, pady=40, padx=4)

tk.Label(myapp, text="Was möchtest du heute lernen?").grid(row=1, padx=4, pady=20)
e1 = tk.Entry(myapp)
e1.grid(row=1, column=1, padx=4, pady=20)

# Buttons
tk.Button(myapp, text='Start', command=start_timer).grid(row=3, column=0, sticky="w", padx=4, pady=4)
tk.Button(myapp, text='Stopp', command=stop_timer).grid(row=3, column=1, sticky="w", padx=4, pady=4)
tk.Button(myapp, text='Quit', command=myapp.quit).grid(row=3, column=2, sticky="w", padx=4, pady=4)

myapp.mainloop()