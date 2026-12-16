import random

doboKocka = 0
ugyesseg = 0

class enemy:
    def UGYESSEG():
        ugyesseg = random.randint(0, 10)

def harc():
    enemy.UGYESSEG()
    dobas(doboKocka)
    enemyUGYESSEG += doboKocka
    dobas(doboKocka)
    enemyUGYESSEG += doboKocka

def tamadoero():
    input("Nyomj egy gombot a támadóerő dobáshoz két kockával!")
    dobas(doboKocka)
    tamadoero+= doboKocka+ugyesseg
    dobas(doboKocka)
    tamadoero+=doboKocka

def dobas(doboKocka):
    doboKocka = random.randint(1, 6)
    return doboKocka

