import random

doboKocka = 0
ugyesseg = 0
enemyTAMADOERO = 0
playerTAMADOERO = 0

def tamadoero(playerTAMADOERO, ugyesseg=0):
    input("Nyomj egy gombot a támadóerő dobáshoz két kockával!")
    doboKocka = dobas(0)
    playerTAMADOERO += doboKocka + ugyesseg
    doboKocka = dobas(0)
    playerTAMADOERO += doboKocka
    return playerTAMADOERO

def dobas(doboKocka):
    doboKocka = random.randint(1, 6)
    return doboKocka

def enemyTamadoero(enemyTAMADOERO):
    enemyTAMADOERO = 0
    enemyUGYESSEG = random.randint(0, 10)
    doboKocka = dobas(0)
    enemyUGYESSEG += doboKocka
    doboKocka = dobas(0)
    enemyUGYESSEG += doboKocka
    enemyTAMADOERO += enemyUGYESSEG
    return enemyTAMADOERO

