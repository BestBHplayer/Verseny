import methodusok
import random


doboKocka = 0
ugyesseg = 0
eletero = 0
szerencse = 0

input("Nyomj egy gombot az életerő dobáshoz!")
methodusok.dobas(doboKocka)
eletero = doboKocka + 6
print("Az életerő dobás eredménye:", eletero)

doboKocka = 0
input("Nyomj egy gombot az ügyesség dobáshoz!")
methodusok.dobas(doboKocka)
ugyesseg = doboKocka + 6
print("Az ügyesség dobás eredménye:", ugyesseg)

doboKocka = 0
input("Nyomj egy gombot a szerencse dobáshoz!")
methodusok.dobas(doboKocka)
szerencse = doboKocka + 6
print("A szerencse dobás eredménye:", szerencse)

doboKocka = 0