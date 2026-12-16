import methodusok
import random


doboKocka = 0
ugyesseg = 0
eletero = 0
szerencse = 0
enemyTAMADOERO = 0
tamadoero = 0

input("Nyomj egy gombot az életerő dobáshoz!")
doboKocka = methodusok.dobas(int(doboKocka))
eletero = doboKocka + 6
print("Az életerő dobás eredménye:", eletero)
doboKocka = 0

input("Nyomj egy gombot az ügyesség dobáshoz!")
doboKocka = methodusok.dobas(doboKocka)
ugyesseg = doboKocka + 6
print("Az ügyesség dobás eredménye:", ugyesseg)
doboKocka = 0

input("Nyomj egy gombot a szerencse dobáshoz!")
doboKocka = methodusok.dobas(doboKocka)
szerencse = doboKocka + 6
print("A szerencse dobás eredménye:", szerencse)
doboKocka = 0

input("Nyomj egy gombot hogy két kockával a teremtmény nevében dobj támadó erőért!")
enemyTAMADOERO = methodusok.enemyTamadoero(enemyTAMADOERO)
enemyTAMADOERO = methodusok.enemyTamadoero(enemyTAMADOERO)
print("A teremtmény támadó ereje:", enemyTAMADOERO)

input("Nyomj egy gombot hogy két kockával a te nevedben dobj támadó erőért!")
tamadoero = methodusok.tamadoero(ugyesseg)
print("A te támadó erőd:", tamadoero)