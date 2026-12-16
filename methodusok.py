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
    enemyUGYESSEG = random.randint(0, 10)
<<<<<<< HEAD
<<<<<<< HEAD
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
=======
    doboKocka = dobas(doboKocka)
=======
    doboKocka = dobas(0)
>>>>>>> 09739c82801d44f45a93c4b7bcb02fa70bd2b895
    enemyUGYESSEG += doboKocka
    doboKocka = dobas(0)
    enemyUGYESSEG += doboKocka
    enemyTAMADOERO += enemyUGYESSEG
    return enemyTAMADOERO

<<<<<<< HEAD
def tamadoero(playerTAMADOERO):
    input("Nyomj egy gombot a támadóerő dobáshoz két kockával!")
    doboKocka = dobas(doboKocka)
    playerTAMADOERO += doboKocka + ugyesseg
    doboKocka = dobas(doboKocka)
    playerTAMADOERO+=doboKocka

def dobas(doboKocka):
    doboKocka = random.randint(1, 6)
>>>>>>> 96915e66d17a69f710ad822ee4ba056fba9562ad
=======
>>>>>>> 09739c82801d44f45a93c4b7bcb02fa70bd2b895
