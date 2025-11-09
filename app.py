import tkinter as tk
from tkinter import messagebox
from time import strftime
import datetime
import threading
import time
import pygame


root = tk.Tk()
root.title("🕒 Digital Clock with Sound Alarm")
root.geometry("450x350")
root.config(bg="#1E1E1E")
root.resizable(False, False)


pygame.mixer.init()

alarm_time = None
alarm_active = False
is_24_hour = False
alarm_file = "alarm.mp3"    

def update_time():
    global is_24_hour
    if is_24_hour:
        time_string = strftime("%H:%M:%S")
    else:
        time_string = strftime("%I:%M:%S %p")

    day_string = strftime("%A")
    date_string = strftime("%d %B %Y")

    time_label.config(text=time_string)
    day_label.config(text=day_string)
    date_label.config(text=date_string)

    root.after(1000, update_time)


def set_alarm():
    global alarm_time, alarm_active
    alarm_time = alarm_entry.get().strip()
    if alarm_time:
        alarm_active = True
        messagebox.showinfo("Alarm Set", f"✅ Alarm set for {alarm_time}")
    else:
        messagebox.showwarning("Error", "Please enter a valid time (HH:MM)")


def play_alarm_sound():
    """Play alarm sound using pygame"""
    try:
        pygame.mixer.music.load(alarm_file)
        pygame.mixer.music.play(-1)  
    except Exception as e:
        print(f"Could not play sound: {e}")

def check_alarm():
    global alarm_active
    while True:
        if alarm_active and alarm_time:
            current_time = datetime.datetime.now().strftime("%H:%M")
            if current_time == alarm_time:
                alarm_active = False
                try:
                    # Play sound in background
                    threading.Thread(target=play_alarm_sound, daemon=True).start()
                except Exception as e:
                    messagebox.showerror("Sound Error", f"Could not play sound: {e}")
                messagebox.showinfo("⏰ Alarm!", "Wake up! It's time! 🔔")
        time.sleep(10)


def toggle_format():
    global is_24_hour
    is_24_hour = not is_24_hour
    format_btn.config(text="Switch to 24-Hour" if not is_24_hour else "Switch to 12-Hour")


thread = threading.Thread(target=check_alarm, daemon=True)
thread.start()


title_label = tk.Label(root, text="🕒 DIGITAL CLOCK", font=("Arial", 20, "bold"), bg="#1E1E1E", fg="#00FFAA")
title_label.pack(pady=10)

time_label = tk.Label(root, font=("Digital-7", 40, "bold"), bg="#1E1E1E", fg="#39FF14")
time_label.pack()

day_label = tk.Label(root, font=("Arial", 14), bg="#1E1E1E", fg="#FFA500")
day_label.pack(pady=5)

date_label = tk.Label(root, font=("Arial", 14), bg="#1E1E1E", fg="#FF6347")
date_label.pack()


alarm_frame = tk.Frame(root, bg="#1E1E1E")
alarm_frame.pack(pady=20)

alarm_label = tk.Label(alarm_frame, text="⏰ Set Alarm (HH:MM):", font=("Arial", 12), bg="#1E1E1E", fg="white")
alarm_label.grid(row=0, column=0, padx=5)

alarm_entry = tk.Entry(alarm_frame, font=("Arial", 12), width=10, justify="center")
alarm_entry.grid(row=0, column=1, padx=5)

set_btn = tk.Button(alarm_frame, text="Set Alarm", font=("Arial", 12, "bold"), bg="#FFB300", fg="white", command=set_alarm)
set_btn.grid(row=0, column=2, padx=5)

format_btn = tk.Button(root, text="Switch to 24-Hour", font=("Arial", 10, "bold"), bg="#009688", fg="white", command=toggle_format)
format_btn.pack(pady=10)


update_time()


root.mainloop()
