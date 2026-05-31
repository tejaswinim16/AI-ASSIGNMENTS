# 🔺 Squid Game AI Memory Match 🔺

import tkinter as tk, random
from tkinter import messagebox

root = tk.Tk()
root.title("Squid Game Memory Match")
root.geometry("520x700")
root.config(bg="#0d0d0d")

symbols = ["🔺","🔵","🟥","☂️","⭐","🎭","🦑","💀"]
buttons, revealed, matched = [], [], []
player_score = ai_score = 0
player_turn = True
ai_memory = {}

# ---------------- GAME SETUP ---------------- #

def setup():
    global cards, player_score, ai_score, player_turn, ai_memory
    cards = symbols * 2
    random.shuffle(cards)
    revealed.clear()
    matched.clear()
    player_score = ai_score = 0
    player_turn = True
    ai_memory = {}
    score.config(text="PLAYER : 0     AI : 0")
    turn.config(text="YOUR TURN 🎮")

    for b in buttons:
        b.config(text="■", bg="#1f1f1f", fg="#00ffcc",
                 state="normal", relief="raised")

# ---------------- CARD FUNCTIONS ---------------- #

def reveal(i):
    buttons[i].config(text=cards[i], bg="white",
                      fg="#ff007f", font=("Arial Black",22),
                      state="disabled", relief="sunken")

def hide(i):
    buttons[i].config(text="■", bg="#1f1f1f",
                      fg="#00ffcc", font=("Arial Black",20),
                      state="normal", relief="raised")

# ---------------- WINNER ---------------- #

def winner():
    if len(matched) == 16:
        if player_score > ai_score:
            messagebox.showinfo("Game Over","🏆 YOU SURVIVED!")
        elif ai_score > player_score:
            messagebox.showinfo("Game Over","💀 AI WINS!")
        else:
            messagebox.showinfo("Game Over","🤝 DRAW!")

# ---------------- AI TURN ---------------- #

def ai_turn():
    global ai_score, player_turn

    turn.config(text="AI THINKING 🤖")
    c1 = c2 = None

    for p1 in ai_memory:
        for p2 in ai_memory:
            if p1 != p2 and ai_memory[p1] == ai_memory[p2] \
            and p1 not in matched and p2 not in matched:
                c1, c2 = p1, p2
                break
        if c1 != None:
            break

    if c1 == None:
        free = [i for i in range(16) if i not in matched]
        c1, c2 = random.sample(free, 2)

    reveal(c1)
    reveal(c2)

    ai_memory[c1], ai_memory[c2] = cards[c1], cards[c2]

    if cards[c1] == cards[c2]:
        matched.extend([c1,c2])
        ai_score += 1
        score.config(text=f"PLAYER : {player_score}     AI : {ai_score}")
    else:
        root.after(1000, lambda: hide(c1))
        root.after(1000, lambda: hide(c2))

    player_turn = True
    turn.config(text="YOUR TURN 🎮")
    winner()

# ---------------- PLAYER CLICK ---------------- #

def click(i):
    global player_score, player_turn

    if not player_turn or i in revealed or i in matched:
        return

    reveal(i)
    revealed.append(i)
    ai_memory[i] = cards[i]

    if len(revealed) == 2:

        a, b = revealed

        if cards[a] == cards[b]:
            matched.extend([a,b])
            player_score += 1
            score.config(text=f"PLAYER : {player_score}     AI : {ai_score}")
        else:
            root.after(1000, lambda: hide(a))
            root.after(1000, lambda: hide(b))

        root.after(1100, revealed.clear)

        winner()

        player_turn = False
        root.after(1500, ai_turn)

# ---------------- UI ---------------- #

tk.Label(root,text="🔺 SQUID GAME MEMORY MATCH 🔺",
         font=("Arial Black",18),
         bg="#0d0d0d",fg="#ff007f").pack(pady=10)

score = tk.Label(root,text="PLAYER : 0     AI : 0",
                 font=("Arial",14,"bold"),
                 bg="#0d0d0d",fg="white")
score.pack()

turn = tk.Label(root,text="YOUR TURN 🎮",
                font=("Arial",12,"bold"),
                bg="#0d0d0d",fg="#00ffcc")
turn.pack(pady=5)

frame = tk.Frame(root,bg="#0d0d0d")
frame.pack(pady=10)

for i in range(16):
    btn = tk.Button(frame,text="■",width=4,height=1,
                    bg="#1f1f1f",fg="#00ffcc",
                    font=("Arial Black",20),bd=4,
                    command=lambda i=i: click(i))
    btn.grid(row=i//4,column=i%4,padx=8,pady=8)
    buttons.append(btn)

tk.Button(root,text="🔄 REPLAY GAME",
          font=("Arial",12,"bold"),
          bg="#ff007f",fg="white",
          command=setup).pack(pady=15)

tk.Label(root,text="🔺 Beat the AI to survive 🔺",
         font=("Arial",10),
         bg="#0d0d0d",fg="gray").pack()

setup()
root.mainloop()