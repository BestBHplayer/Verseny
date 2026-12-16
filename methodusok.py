import random

doboKocka = 0
ugyesseg = 0
enemyTAMADOERO = 0

def enemyTamadoero(enemyTAMADOERO):
    enemyTAMADOERO = 0
    enemyUGYESSEG = random.randint(0, 10)
    dobas(doboKocka)
    enemyUGYESSEG += doboKocka
    dobas(doboKocka)
    enemyUGYESSEG += doboKocka
    enemyTAMADOERO += enemyUGYESSEG

def tamadoero():
    input("Nyomj egy gombot a támadóerő dobáshoz két kockával!")
    dobas(doboKocka)
    tamadoero+= doboKocka+ugyesseg
    dobas(doboKocka)
    tamadoero+=doboKocka

def dobas(doboKocka):
    doboKocka = random.randint(1, 6)
    return doboKocka

