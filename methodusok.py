import random
import msvcrt
import sys
import time


doboKocka = 0
ugyesseg = 0
enemyTAMADOERO = 0
playerTAMADOERO = 0


def dobas(doboKocka):
    doboKocka = random.randint(1, 6)
    return doboKocka


def enemyTamadoero(enemyTAMADOERO=0):
    enemyUGYESSEG = random.randint(0, 10)
    enemyUGYESSEG += dobas(doboKocka)
    enemyUGYESSEG += dobas(doboKocka)
    enemyTAMADOERO += enemyUGYESSEG
    return enemyTAMADOERO


def tamadoero(ugyesseg=0):
    playerTAMADOERO = dobas(doboKocka) + ugyesseg
    playerTAMADOERO += dobas(doboKocka)
    return playerTAMADOERO

<<<<<<< HEAD
<<<<<<< HEAD
def pg1():
=======
<<<<<<< HEAD
=======
>>>>>>> 8ce6e8ba1f36e8ccb5a74fb5a2843de7a038146d

def nyomj_barmely_gombot(szoveg):
    print(szoveg)
    if sys.stdin.isatty():
        msvcrt.getch()
    else:
        input()


def valassz_gombot(szoveg):
    print(szoveg)
    if sys.stdin.isatty():
        gomb = msvcrt.getch()
        if gomb in (b"1", b"2"):
            return gomb.decode()
        return ""

    valasz = input()
    if valasz in ("1", "2"):
        return valasz
    return ""
def into():
>>>>>>> 9b79f188d9a4fb02782fd2fb3089940baa6c80d4
    print("\nEgy versenyre nevezel, aminek a lényege, hogy át kell kelni a halállabirintuson.")
    time.sleep(5)
    print("\nA labirintusban tárgyakat találhatsz és szörnyekkel kell harcoljál.")
    time.sleep(5)
    print("\nMiután öt percet haladtál lassan az alagútban, egy kőasztalhoz érsz, amely a bal oldali fal mellett áll.")
    time.sleep(6)
    print("\nHat doboz van rajta, egyikükre a te neved festették.")
    time.sleep(5)

def error1():
    print("\nRossz helyre lapoztál! A játék véget ért.")

def pg270():
    print("\nA doboz teteje könnyedén nyílik.")
    time.sleep(3)
    print("\nBenne két aranypénzt találsz, és egy üzenetet, amely egy kis pergamenen neked szól.")
    time.sleep(5)
    print("\nElőbb zsebre vágod az aranyakat, aztán elolvasod az üzenetet:")
    time.sleep(4)
    print("\n- „Jól tetted. Legalább volt annyi eszed, hogy megállj és elfogadd az ajándékot.")
    time.sleep(5)
    print("\nMost azt tanácsolom neked, hogy keress és használj különféle tárgyakat, ha sikerrel akarsz áthaladni Halállabirintusomon.”")
    time.sleep(7)
    print("\nAz aláírás Szukumvit.")
    time.sleep(2)
<<<<<<< HEAD
    print("\nMegjegyzed a tanácsot, apródarabokra téped a pergament, és tovább mész észak felé.")
    time.sleep(5)
=======
    print("\nMegjegyzed a tanácsot, apródarabokra téped a pergament, és tovább mészészak felé.")
    time.sleep(5)
<<<<<<< HEAD
>>>>>>> 3c5535af69cbb3b99e388d4029f9666e58c0a5bb
>>>>>>> 9b79f188d9a4fb02782fd2fb3089940baa6c80d4
=======
>>>>>>> 8ce6e8ba1f36e8ccb5a74fb5a2843de7a038146d
