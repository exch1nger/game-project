"""Крестики-нолики против компьютера. Автор: Ястребов К.А."""
import random

def pole_vyvod(pole):
    for i in range(3):
        print(" | ".join(pole[i*3:(i+1)*3]))
        if i < 2:
            print("---------")

def pobeda(pole, znak):
    linii = [(0,1,2),(3,4,5),(6,7,8),
             (0,3,6),(1,4,7),(2,5,8),
             (0,4,8),(2,4,6)]
    return any(all(pole[k] == znak for k in l) for l in linii)

def hod_igroka(pole):
    while True:
        try:
            hod = int(input("Ваш ход (1-9): ")) - 1
            if 0 <= hod < 9 and pole[hod] == " ":
                return hod
        except ValueError:
            pass
        print("Неверный ход, попробуйте ещё раз")

def hod_kompyutera(pole):
    svobodnye = [i for i, k in enumerate(pole) if k == " "]
    return random.choice(svobodnye)

def igra():
    pole = [" "] * 9
    pole_vyvod(pole)
    for nomer_hoda in range(9):
        if nomer_hoda % 2 == 0:
            znak, kto = "X", "Игрок"
            pole[hod_igroka(pole)] = znak
        else:
            znak, kto = "O", "Компьютер"
            print("Ход компьютера...")
            pole[hod_kompyutera(pole)] = znak
        pole_vyvod(pole)
        if pobeda(pole, znak):
            print(kto + " победил!")
            return
    print("Ничья!")

if __name__ == "__main__":
    igra()
