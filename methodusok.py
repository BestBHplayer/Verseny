import random

doboKocka = 0

def harc():
    enemyUGYESSEG = random.randint(0, 10)
    dobas(doboKocka)
    enemyUGYESSEG += doboKocka
    dobas(doboKocka)
    enemyUGYESSEG += doboKocka



def dobas(doboKocka):
    doboKocka = random.randint(1, 6)
    return doboKocka

