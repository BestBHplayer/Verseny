import random

doboKocka = 0
ugyesseg = 0
enemyTAMADOERO = 0
playerTAMADOERO = 0

def enemyTamadoero(enemyTAMADOERO):
    enemyTAMADOERO = 0
    enemyUGYESSEG = random.randint(0, 10)
    doboKocka = dobas(doboKocka)
    enemyUGYESSEG += doboKocka
    doboKocka = dobas(doboKocka)
    enemyUGYESSEG += doboKocka
    enemyTAMADOERO += enemyUGYESSEG

def tamadoero(playerTAMADOERO):
    input("Nyomj egy gombot a támadóerő dobáshoz két kockával!")
    doboKocka = dobas(doboKocka)
    playerTAMADOERO += doboKocka + ugyesseg
    doboKocka = dobas(doboKocka)
    playerTAMADOERO+=doboKocka

def dobas(doboKocka):
    doboKocka = random.randint(1, 6)