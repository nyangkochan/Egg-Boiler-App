import tkinter as tk
import pygame
import time
import threading
import os

# ---------------- Pygame Setup ----------------
pygame.mixer.init()
MUSIC_FILE = os.path.join(os.path.dirname(__file__), "cooking-childhood-cute-happy-song-289238.mp3")
alarm_playing = False
EGG_TIMES = {"soft": 3, "hard": 8*60}

# ---------------- Timer Functions ----------------
def start_timer(doneness):
    def countdown():
        global alarm_playing
        total = EGG_TIMES[doneness]
        for i in range(total, 0, -1):
            mins, secs = divmod(i, 60)
            status_label.config(text=f"{doneness.capitalize()} Egg: {mins:02d}:{secs:02d} remaining")
            time.sleep(1)
        status_label.config(text=f"{doneness.capitalize()} Egg is Ready! 🥚")
        play_music()
        alarm_playing = True
        stop_button_canvas.pack(pady=10)

    threading.Thread(target=countdown, daemon=True).start()

def play_music():
    if os.path.exists(MUSIC_FILE):
        pygame.mixer.music.load(MUSIC_FILE)
        pygame.mixer.music.play(-1)
    else:
        status_label.config(text="⚠️ Alarm file not found!")

def stop_music():
    global alarm_playing
    if alarm_playing:
        pygame.mixer.music.stop()
        alarm_playing = False
        status_label.config(text="⏹️ Alarm stopped")
        stop_button_canvas.pack_forget()

# ---------------- Rounded Button ----------------
def create_rounded_button(master, text, command, width=160, height=50, radius=12):
    canvas = tk.Canvas(master, width=width, height=height, bg="#FFDAB9", highlightthickness=0)
    x0, y0, x1, y1 = 5, 5, width-5, height-5
    # Draw rounded rectangle
    canvas.create_arc(x0, y0, x0+radius*2, y0+radius*2, start=90, extent=90, fill="#FFFFFF", outline="#ccc")
    canvas.create_arc(x1-radius*2, y0, x1, y0+radius*2, start=0, extent=90, fill="#FFFFFF", outline="#ccc")
    canvas.create_arc(x0, y1-radius*2, x0+radius*2, y1, start=180, extent=90, fill="#FFFFFF", outline="#ccc")
    canvas.create_arc(x1-radius*2, y1-radius*2, x1, y1, start=270, extent=90, fill="#FFFFFF", outline="#ccc")
    canvas.create_rectangle(x0+radius, y0, x1-radius, y1, fill="#FFFFFF", outline="#ccc")
    canvas.create_rectangle(x0, y0+radius, x1, y1-radius, fill="#FFFFFF", outline="#ccc")
    # Text
    canvas.create_text(width//2, height//2, text=text, font=("Arial Rounded MT Bold", 14, "bold"), fill="#4B3F72")
    canvas.bind("<Button-1>", lambda e: command())
    return canvas

# ---------------- GUI ----------------
root = tk.Tk()
root.title("🥚 Cute Egg Boiler 🥚")
root.geometry("400x300")
root.configure(bg="#FFDAB9")  # Peach background

# Title
title_label = tk.Label(
    root,
    text="🍳 Automatic Egg Boiler",
    font=("Arial Rounded MT Bold", 22, "bold"),
    bg="#FFDAB9",
    fg="#4B3F72"
)
title_label.pack(pady=15)

# Status label
status_label = tk.Label(
    root,
    text="Select your egg type",
    font=("Arial Rounded MT Bold", 14),
    bg="#FFDAB9",
    fg="#4B3F72"
)
status_label.pack(pady=10)

# Buttons
soft_button_canvas = create_rounded_button(root, "🥚 Soft-Boiled", lambda: start_timer("soft"))
soft_button_canvas.pack(pady=5)

hard_button_canvas = create_rounded_button(root, "🍳 Hard-Boiled", lambda: start_timer("hard"))
hard_button_canvas.pack(pady=5)

stop_button_canvas = create_rounded_button(root, "⏹️ Stop Alarm", stop_music)
stop_button_canvas.pack_forget()  # hidden until alarm plays

root.mainloop()
