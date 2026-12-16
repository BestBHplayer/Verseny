import random

doboKocka = 0
ugyesseg = 0
enemyTAMADOERO = 0

def enemyTamadoero(enemyTAMADOERO):
    enemyUGYESSEG = random.randint(0, 10)
    enemyUGYESSEG += dobas(doboKocka)
    enemyUGYESSEG += dobas(doboKocka)
    return enemyUGYESSEG

def tamadoero(ugyesseg):
    eredmeny = dobas(doboKocka) + ugyesseg
    eredmeny += dobas(doboKocka)
    return eredmeny

def dobas(doboKocka):
    doboKocka = random.randint(1, 6)
    return doboKocka

enemyTAMADOERO = enemyTamadoero(enemyTAMADOERO)
print("A teremtmény támadó ereje:", enemyTAMADOERO)