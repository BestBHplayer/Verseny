import random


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
