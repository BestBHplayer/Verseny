import random
import msvcrt
import sys
import time
import tkinter as tk
from tkinter import messagebox as mb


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


def pg1(ablak):
    tk.Label(ablak, text="\nEgy versenyre nevezel, aminek a lényege, hogy át kell kelni a halállabirintuson.").pack()
    time.sleep(5)
    tk.Label(ablak, text="\nA labirintusban tárgyakat találhatsz és szörnyekkel kell harcoljál.").pack()
    time.sleep(5)
    tk.Label(ablak, text="\nMiután öt percet haladtál lassan az alagútban, egy kőasztalhoz érsz, amely a bal oldali fal mellett áll.").pack()
    time.sleep(6)
    tk.Label(ablak, text="\nHat doboz van rajta, egyikükre a te neved festették.").pack()
    time.sleep(5)

def error1():
    mb.showerror("Hiba", "\nRossz helyre lapoztál! A játék véget ért.")

def pg270(ablak):
    tk.Label(ablak, text="\nA doboz teteje könnyedén nyílik.").pack()
    time.sleep(3)
    tk.Label(ablak, text="\nBenne két aranypénzt találsz, és egy üzenetet, amely egy kis pergamenen neked szól.").pack()
    time.sleep(5)
    tk.Label(ablak, text="\nElőbb zsebre vágod az aranyakat, aztán elolvasod az üzenetet:").pack()
    time.sleep(4)
    tk.Label(ablak, text="\n- „Jól tetted. Legalább volt annyi eszed, hogy megállj és elfogadd az ajándékot.").pack()
    time.sleep(5)
    tk.Label(ablak, text="\nMost azt tanácsolom neked, hogy keress és használj különféle tárgyakat, ha sikerrel akarsz áthaladni Halállabirintusomon.”").pack()
    time.sleep(7)
    tk.Label(ablak, text="\nAz aláírás Szukumvit.").pack()
    time.sleep(2)
    tk.Label(ablak, text="\nMegjegyzed a tanácsot, apródarabokra téped a pergament, és tovább mész észak felé.").pack()
    time.sleep(5)