
# ============================================
# ✨ TECHWARTS : MAGICAL REPAIR ASSISTANT ✨
# ============================================

import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk, ImageSequence
import json
import random
import pygame

# ================== SOUND ================== #
pygame.mixer.init()

# ================== WINDOW ================== #
root = tk.Tk()
root.title("Techwarts ⚡")
root.geometry("700x900")
root.configure(bg="#05020d")

# ================== LOAD DATA ================== #
with open("data.json", "r", encoding="utf-8") as file:
    chatbot_data = json.load(file)

# ================== COLORS ================== #
bg_color = "#05020d"
gold = "#d9a441"
bot_bg = "#2a102f"
user_bg = "#8b1e3f"
text_color = "#f5e6cc"

# ================== BACKGROUND ================== #
bg_frame = tk.Frame(root, bg=bg_color)
bg_frame.place(relwidth=1, relheight=1)

# ================== HEADER ================== #
header = tk.Frame(root, bg="#0b0615", height=90)
header.pack(fill="x")

title = tk.Label(
    header,
    text="⚡ TECHWARTS ⚡",
    fg=gold,
    bg="#0b0615",
    font=("Georgia", 28, "bold")
)
title.place(x=20, y=15)

subtitle = tk.Label(
    header,
    text="Magical Laptop Repair Assistant",
    fg="white",
    bg="#0b0615",
    font=("Arial", 12)
)
subtitle.place(x=25, y=60)

# ================== HELP LABEL ================== #
help_label = tk.Label(
    root,
    text=(
        "Ask about : Slow Laptop • WiFi • Battery • Heating • "
        "Storage • Sound • Virus • Keyboard • Screen • Camera"
    ),
    bg="#12081d",
    fg=gold,
    font=("Arial", 10, "bold"),
    pady=10,
    wraplength=680,
    justify="center"
)
help_label.pack(fill="x")

# ================== ANIMATION AREA ================== #
animation_frame = tk.Frame(root, bg="#05020d", height=220)
animation_frame.pack(fill="x")

canvas = tk.Canvas(
    animation_frame,
    width=700,
    height=220,
    bg="#05020d",
    highlightthickness=0
)
canvas.pack()

# ================== CHAT AREA ================== #
chat_frame = tk.Frame(root, bg=bg_color)
chat_frame.pack(fill="both", expand=True)

chat_canvas = tk.Canvas(
    chat_frame,
    bg=bg_color,
    highlightthickness=0
)

scrollbar = ttk.Scrollbar(
    chat_frame,
    orient="vertical",
    command=chat_canvas.yview
)

scrollable_frame = tk.Frame(chat_canvas, bg=bg_color)

scrollable_frame.bind(
    "<Configure>",
    lambda e: chat_canvas.configure(
        scrollregion=chat_canvas.bbox("all")
    )
)

chat_canvas.create_window(
    (0, 0),
    window=scrollable_frame,
    anchor="nw"
)

chat_canvas.configure(yscrollcommand=scrollbar.set)

chat_canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

# ================== MESSAGE FUNCTION ================== #
def add_message(text, sender="bot"):

    msg_frame = tk.Frame(scrollable_frame, bg=bg_color)
    msg_frame.pack(fill="x", pady=10, padx=10)

    if sender == "bot":

        bubble = tk.Label(
            msg_frame,
            text=text,
            bg=bot_bg,
            fg=text_color,
            wraplength=450,
            justify="left",
            padx=15,
            pady=12,
            font=("Arial", 13),
            bd=2,
            relief="groove"
        )

        bubble.pack(anchor="w")

    else:

        bubble = tk.Label(
            msg_frame,
            text=text,
            bg=user_bg,
            fg="white",
            wraplength=450,
            justify="left",
            padx=15,
            pady=12,
            font=("Arial", 13),
            bd=2,
            relief="groove"
        )

        bubble.pack(anchor="e")

    chat_canvas.update_idletasks()
    chat_canvas.yview_moveto(1.0)

# ================== MAGIC PARTICLES ================== #
particles = []

def create_particles(color):

    for _ in range(25):

        x = random.randint(50, 650)
        y = random.randint(50, 180)

        particle = canvas.create_oval(
            x, y, x+8, y+8,
            fill=color,
            outline=""
        )

        particles.append((particle, random.randint(-3, 3), random.randint(-5, -1)))

    animate_particles()

def animate_particles():

    for particle, dx, dy in particles:

        canvas.move(particle, dx, dy)

    root.after(50, animate_particles)

# ================== SPELL EFFECT ================== #
spell_text = canvas.create_text(
    350,
    100,
    text="",
    fill="gold",
    font=("Georgia", 28, "bold")
)

def show_spell(spell):

    canvas.itemconfig(spell_text, text=spell)

    root.after(
        2500,
        lambda: canvas.itemconfig(spell_text, text="")
    )

# ================== WAND ANIMATION ================== #
wand = canvas.create_line(
    100, 150, 180, 100,
    fill="white",
    width=6
)

def move_wand():

    for _ in range(20):

        canvas.move(wand, 5, -2)
        root.update()
        root.after(20)

    for _ in range(20):

        canvas.move(wand, -5, 2)
        root.update()
        root.after(20)

# ================== BACKGROUND CHANGE ================== #
def set_theme(issue):

    themes = {

        "heating": "#4b0f0f",
        "battery": "#4b420f",
        "wifi": "#0f2c4b",
        "virus": "#103b10",
        "slow": "#2d0f4b",
        "sound": "#1d1140"
    }

    color = themes.get(issue, "#05020d")

    canvas.configure(bg=color)
    animation_frame.configure(bg=color)

# ================== SOUND EFFECT ================== #
def play_magic_sound():

    try:
        pygame.mixer.music.load("magic.wav")
        pygame.mixer.music.play()

    except:
        pass

# ================== CHARACTER DIALOGUES ================== #
character_quotes = {

    "heating":
    "🔥 Snape: 'Your laptop is hotter than a cauldron disaster.'",

    "battery":
    "⚡ Dumbledore: 'Energy, like magic, must be preserved wisely.'",

    "wifi":
    "📶 Hermione: 'Honestly, reconnecting WiFi isn't difficult.'",

    "virus":
    "🧪 Moody: 'Constant vigilance! Your system has dark magic.'",

    "slow":
    "🐌 Ron: 'Blimey... this thing is slower than a sleeping troll.'"
}

# ================== TYPING EFFECT ================== #
def typing_animation(message):

    displayed = ""

    typing_label = tk.Label(
        scrollable_frame,
        text="",
        bg=bot_bg,
        fg=text_color,
        wraplength=450,
        justify="left",
        padx=15,
        pady=12,
        font=("Arial", 13),
        bd=2,
        relief="groove"
    )

    typing_label.pack(anchor="w", padx=10, pady=10)

    for char in message:

        displayed += char
        typing_label.config(text=displayed)

        root.update()
        root.after(15)

# ================== BOT REPLY ================== #
def bot_reply(user_text):

    text = user_text.lower()

    found = False

    for keyword in chatbot_data:

        if keyword in text:

            issue_name = chatbot_data[keyword]["issue"]
            solution_text = chatbot_data[keyword]["solution"]

            set_theme(keyword)

            play_magic_sound()

            move_wand()

            # ================= SPELLS ================= #
            spells = {

                "heating": "❄️ Cooling Charm Activated!",
                "battery": "⚡ Expecto Chargium!",
                "wifi": "📶 Reconnectus Maxima!",
                "virus": "🧪 Avada Bugavra!",
                "slow": "⚡ Velocity Enhancio!"
            }

            spell = spells.get(keyword, "✨ Reparo Technium!")

            show_spell(spell)

            colors = {

                "heating": "red",
                "battery": "yellow",
                "wifi": "cyan",
                "virus": "green",
                "slow": "purple"
            }

            create_particles(colors.get(keyword, "gold"))

            quote = character_quotes.get(
                keyword,
                "🪄 Hogwarts magic is repairing your device..."
            )

            final_reply = (
                f"✨ ISSUE DETECTED : {issue_name}\n\n"
                f"{quote}\n\n"
                f"{solution_text}"
            )

            root.after(
                500,
                lambda r=final_reply:
                typing_animation(r)
            )

            found = True

            break

    if not found:

        add_message(
            "🦉 Hogwarts archives could not identify that magical issue.\n\n"
            "✨ Try asking about:\n"
            "• Slow Laptop\n"
            "• WiFi\n"
            "• Battery\n"
            "• Heating\n"
            "• Virus",
            "bot"
        )

# ================== SEND MESSAGE ================== #
def send_message():

    user_text = entry.get()

    if user_text.strip() == "":
        return

    add_message(user_text, "user")

    entry.delete(0, tk.END)

    bot_reply(user_text)

# ================== INPUT AREA ================== #
bottom = tk.Frame(root, bg="#0b0615", height=90)
bottom.pack(fill="x", side="bottom")

entry = tk.Entry(
    bottom,
    font=("Arial", 14),
    bg="#1a1028",
    fg="white",
    insertbackground="white",
    relief="flat"
)

entry.place(x=20, y=20, width=500, height=45)

send_btn = tk.Button(
    bottom,
    text="⚡",
    font=("Arial", 18, "bold"),
    bg="#8b1e3f",
    fg="gold",
    activebackground="#a61f4b",
    activeforeground="gold",
    relief="flat",
    command=send_message
)

send_btn.place(x=550, y=18, width=100, height=50)

# ================== DEFAULT MESSAGE ================== #
add_message(
    "✨ Welcome to TECHWARTS ✨\n\n"
    "I am your magical repair assistant.\n"
    "Tell me what issue your laptop is facing today.",
    "bot"
)

# ================== ENTER KEY ================== #
root.bind("<Return>", lambda event: send_message())

# ================== RUN ================== #
root.mainloop()

