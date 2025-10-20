import random

userScore = 0
compScore = 0
komp_zarba = 0

while komp_zarba != 5:
    a = input("Qaysi tarafga tepasiz: \nchap, o'rta , o'ng\n")
    b = ['chap', "o'rta", "o'ng"]
    c = random.choice(b)
    print("Zarbaa!")
    print("Kompyuter " + c + " ga otildi")
    if a == c:
        print("Seyff!")
        print("User:", userScore, "\nKomp:", compScore)
    elif a not in b:
        print("O'yinchi noto'g'ri zarba berdi")
    else:
        print("Gooll!")
        userScore += 1
        print("User:", userScore, "\nKomp:", compScore)
    ot = input("Qaysi tarafga to'sasiz: \nchap, o'rta , o'ng\n")
    cd = random.choice(b)
    komp_zarba += 1
    print("Kompyuter " + cd + " ga tepdi")

    if ot == cd:
        print("Seyff!")
        print("User:", userScore, "\nKomp:", compScore)
    else:
        print("Gooll!")
        compScore += 1
        print("User:", userScore, "\nKomp:", compScore)
print("O'yin tugadi")
if userScore > compScore:
    print("Siz yutdingiz!")
elif compScore > userScore:
    print("Kompyuter yutdi, siz yutqazdingiz.")
else:
    print("Durrang!")
    