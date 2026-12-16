import methodusok

skip = input("Szeretnéd kihanyni a bevezetőt? (i/n): ")

if skip != "i" and skip != "n":
    methodusok.error1()
    exit()

elif skip == "n":
    methodusok.pg1()

lapozas = int(input("\nHa kiakarod nyitni a dobozt, lapozz a 270-re. Ha inkább tovább haladsz észak felé, lapozz a 66-ra. "))

if lapozas != 270 and lapozas != 66:
    methodusok.error1()
    exit()

if lapozas == 270:
    methodusok.pg270()
    lapozas = int(input("\nLapozz a 66-ra. "))


    

# Változók
doboKocka = 0

ugyesseg = 0
eletero = 0
szerencse = 0

enemyTAMADOERO = 0
tamadoero = 0


# -------------------------
# KARAKTER TULAJDONSÁGOK
# -------------------------

# Életerő
input("Nyomj egy gombot az életerő dobáshoz!")
eletero = methodusok.dobas(doboKocka) + 6
print("Az életerő dobás eredménye:", eletero)


# Ügyesség
input("\nNyomj egy gombot az ügyesség dobáshoz!")
ugyesseg = methodusok.dobas(doboKocka) + 6
print("Az ügyesség dobás eredménye:", ugyesseg)


# Szerencse
input("\nNyomj egy gombot a szerencse dobáshoz!")
szerencse = methodusok.dobas(doboKocka) + 6
print("A szerencse dobás eredménye:", szerencse)


# -------------------------
# TÁMADÓERŐ
# -------------------------

# Teremtmény támadóereje
input("\nNyomj egy gombot, hogy két kockával a teremtmény nevében dobj támadóerőért!")
enemyTAMADOERO = methodusok.enemyTamadoero(enemyTAMADOERO)
print("A teremtmény támadóereje:", enemyTAMADOERO)


# Saját támadóerő
input("\nNyomj egy gombot, hogy két kockával a te nevedben dobj támadóerőért!")
tamadoero = methodusok.tamadoero(ugyesseg)
print("A te támadóerőd:", tamadoero)