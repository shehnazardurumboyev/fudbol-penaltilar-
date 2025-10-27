import tkinter as tk
import random

# Dastlabki ballar
userScore = 0
compScore = 0
komp_zarba = 0
b = ['chap', "o'rta", "o'ng"]

# Funksiyalar
def tepish(tomon):
    global userScore, compScore, komp_zarba
    if komp_zarba >= 5 and userScore != compScore:
        return  # O‘yin tugagan
    natija["text"] = "Siz zarba berdingiz..."
    root.after(1000, lambda: zarba_natija(tomon))


def zarba_natija(tomon):
    global userScore, compScore, komp_zarba
    c = random.choice(b)
    if tomon == c:
        matn = f"Kompyuter {c} tomonga sakradi.\nSeyv! Kompyuter qaytardi."
    else:
        userScore += 1
        matn = f"Kompyuter {c} tomonga sakradi.\nGool! Siz gol urdingiz!"

    natija["text"] = matn
    hisob["text"] = f"Hisob: Siz {userScore} - {compScore} Kompyuter"
    root.after(1500, komp_zarba_qismi)


def komp_zarba_qismi():
    global komp_zarba
    komp_zarba += 1
    if komp_zarba >= 5 and userScore != compScore:
        root.after(1000, tugatish)
    else:
        natija["text"] = "Endi to‘sing! Qaysi tarafga sakraysiz?"
        chap_btn.config(command=lambda: tosish('chap'))
        orta_btn.config(command=lambda: tosish("o'rta"))
        ong_btn.config(command=lambda: tosish("o'ng"))


def tosish(tomon):
    global userScore, compScore, komp_zarba
    cd = random.choice(b)
    if tomon == cd:
        matn = f"Kompyuter {cd} tomonga zarba berdi.\nSeyv! Siz qaytardingiz!"
    else:
        compScore += 1
        matn = f"Kompyuter {cd} tomonga zarba berdi.\nGool! Kompyuter gol urdi!"

    natija["text"] = matn
    hisob["text"] = f"Hisob: Siz {userScore} - {compScore} Kompyuter"

    if komp_zarba >= 5:
        if userScore == compScore:
            root.after(1000, extra_round)
        else:
            root.after(1000, tugatish)
    else:
        root.after(1500, player_turn)


def player_turn():
    natija["text"] = "Qaysi tarafga tepasiz?"
    chap_btn.config(command=lambda: tepish('chap'))
    orta_btn.config(command=lambda: tepish("o'rta"))
    ong_btn.config(command=lambda: tepish("o'ng"))


def extra_round():
    global komp_zarba
    komp_zarba = 0  # Qo‘shimcha raundni yangidan boshlaymiz
    natija["text"] = "Hisob teng! Qo‘shimcha zarbalar!"
    root.after(1500, player_turn)


def tugatish():
    if userScore > compScore:
        natija["text"] = f"O‘yin tugadi!\n Siz yutdingiz!\nYakuniy hisob: {userScore} - {compScore}"
    elif userScore < compScore:
        natija["text"] = f"O‘yin tugadi!\n💻 Kompyuter yutdi.\nYakuniy hisob: {userScore} - {compScore}"
    else:
        natija["text"] = f"O‘yin durang!\nHisob: {userScore} - {compScore}"

    chap_btn.config(state="disabled")
    orta_btn.config(state="disabled")
    ong_btn.config(state="disabled")


# Oyna sozlamalari
root = tk.Tk()
root.title(" Penalti o‘yini")
root.geometry("400x320")
root.config(bg="#f0f0f0")

sarlavha = tk.Label(root, text=" Penalti o‘yini", font=("Arial", 16, "bold"), bg="#f0f0f0")
sarlavha.pack(pady=10)

hisob = tk.Label(root, text="Hisob: Siz 0 - 0 Kompyuter", font=("Arial", 12), bg="#f0f0f0")
hisob.pack()

natija = tk.Label(root, text="Qaysi tarafga tepasiz?", font=("Arial", 12), bg="#f0f0f0", wraplength=350, justify="center")
natija.pack(pady=20)

# Tugmalar
frame = tk.Frame(root, bg="#f0f0f0")
frame.pack()

chap_btn = tk.Button(frame, text="Chap", width=10, command=lambda: tepish('chap'))
chap_btn.grid(row=0, column=0, padx=5)

orta_btn = tk.Button(frame, text="O'rta", width=10, command=lambda: tepish("o'rta"))
orta_btn.grid(row=0, column=1, padx=5)

ong_btn = tk.Button(frame, text="O'ng", width=10, command=lambda: tepish("o'ng"))
ong_btn.grid(row=0, column=2, padx=5)

root.mainloop()

