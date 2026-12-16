import methodusok
import random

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
enemyELETERO = 0
kockazat = 0
sebzes = 2
nyert = False

<<<<<<< HEAD
enemyELETERO = random.randint(5, 7)

methodusok.nyomj_barmely_gombot("Nyomj egy gombot az életerő dobáshoz!")
doboKocka = methodusok.dobas(doboKocka)
eletero = doboKocka + 6
=======

# -------------------------
# KARAKTER TULAJDONSÁGOK
# -------------------------

# Életerő
input("Nyomj egy gombot az életerő dobáshoz!")
eletero = methodusok.dobas(doboKocka) + 6
>>>>>>> 3c5535af69cbb3b99e388d4029f9666e58c0a5bb
print("Az életerő dobás eredménye:", eletero)

<<<<<<< HEAD
methodusok.nyomj_barmely_gombot("Nyomj egy gombot az ügyesség dobáshoz!")
doboKocka = methodusok.dobas(doboKocka)
ugyesseg = doboKocka + 6
=======

# Ügyesség
input("\nNyomj egy gombot az ügyesség dobáshoz!")
ugyesseg = methodusok.dobas(doboKocka) + 6
>>>>>>> 3c5535af69cbb3b99e388d4029f9666e58c0a5bb
print("Az ügyesség dobás eredménye:", ugyesseg)

<<<<<<< HEAD
methodusok.nyomj_barmely_gombot("Nyomj egy gombot a szerencse dobáshoz!")
doboKocka = methodusok.dobas(doboKocka)
szerencse = doboKocka + 6
=======

# Szerencse
input("\nNyomj egy gombot a szerencse dobáshoz!")
szerencse = methodusok.dobas(doboKocka) + 6
>>>>>>> 3c5535af69cbb3b99e388d4029f9666e58c0a5bb
print("A szerencse dobás eredménye:", szerencse)

<<<<<<< HEAD
methodusok.nyomj_barmely_gombot("Nyomj egy gombot hogy két kockával a teremtmény nevében dobj támadó erőért!")
=======

# -------------------------
# TÁMADÓERŐ
# -------------------------

# Teremtmény támadóereje
input("\nNyomj egy gombot, hogy két kockával a teremtmény nevében dobj támadóerőért!")
>>>>>>> 3c5535af69cbb3b99e388d4029f9666e58c0a5bb
enemyTAMADOERO = methodusok.enemyTamadoero(enemyTAMADOERO)
print("A teremtmény támadóereje:", enemyTAMADOERO)

<<<<<<< HEAD
methodusok.nyomj_barmely_gombot("Nyomj egy gombot hogy két kockával a te nevedben dobj támadó erőért!")
tamadoero = methodusok.tamadoero(ugyesseg)
print("A te támadó erőd:", tamadoero)

if tamadoero > enemyTAMADOERO:
    print("Ügyes vagy, megsebezted a teremtményt!")
    nyert = True
elif tamadoero == enemyTAMADOERO:
    print("A teremtmény és te egyformán erősek vagytok, így egyikőtök sem sebezte meg a másikat ezért kezdd elölről!")
    doboKocka = 0
    ugyesseg = 0
    eletero = 0
    szerencse = 0
    enemyTAMADOERO = 0
    tamadoero = 0

    methodusok.nyomj_barmely_gombot("Nyomj egy gombot az életerő dobáshoz!")
    doboKocka = methodusok.dobas(doboKocka)
    eletero = doboKocka + 6
    print("Az életerő dobás eredménye:", eletero)
    doboKocka = 0

    methodusok.nyomj_barmely_gombot("Nyomj egy gombot az ügyesség dobáshoz!")
    doboKocka = methodusok.dobas(doboKocka)
    ugyesseg = doboKocka + 6
    print("Az ügyesség dobás eredménye:", ugyesseg)
    doboKocka = 0

    methodusok.nyomj_barmely_gombot("Nyomj egy gombot a szerencse dobáshoz!")
    doboKocka = methodusok.dobas(doboKocka)
    szerencse = doboKocka + 6
    print("A szerencse dobás eredménye:", szerencse)
    doboKocka = 0
elif tamadoero < enemyTAMADOERO:
    print("Sajnos a teremtmény erősebb volt, mint te, így megsebezett!")
    nyert = False

if nyert:
    print("Felhasználhatod a szerencséd hogy tovabbi sebeket ejts a teremtményen de ne feledd minden eggyes használat után csökken a szerencséd!")
    enemyELETERO -= sebzes
    valasz = methodusok.valassz_gombot("Nyomj 1-est ha szeretnél szerencsét próbálni és 2 kockával dobni, vagy 2-est ha nem!")
    kockazat = int(valasz) if valasz else 0
    if kockazat == 1:
        doboKocka += methodusok.dobas(doboKocka)
        doboKocka += methodusok.dobas(doboKocka)
        if doboKocka < szerencse:
            print("Szerencséd volt!")
            szerencse -= 1
            enemyELETERO -= sebzes * 2
        else:
            print("Sajnos nem volt szerencséd!")
            szerencse -= 1
            enemyELETERO -= 1
    elif kockazat == 2:
        print("Nem próbáltad meg a szerencséd!")
    else:
        print("Nem nyomtál 1-est vagy 2-est ezért nem próbáltad meg a szerencséd!")

    kockazat = 0
else:
    print("Sajnos a teremtmény erősebb volt, mint te, így megsebezett!")
    eletero -= sebzes
    print("Felhasználhatod a szerencséd hogy csökkentsd a támadást de lehet rosszul fog elsülni ne feledd minden eggyes használat utaán csökken a szerencséd!")
    valasz = methodusok.valassz_gombot("Nyomj 1-est ha szeretnél szerencsét próbálni és 2 kockával dobni, vagy 2-est ha nem!")
    kockazat = int(valasz) if valasz else 0
    if kockazat == 1:
        doboKocka += methodusok.dobas(doboKocka)
        doboKocka += methodusok.dobas(doboKocka)
        if doboKocka < szerencse:
            print("Szerencséd volt!")
            szerencse -= 1
            enemyELETERO -= sebzes * 2
        else:
            print("Sajnos nem volt szerencséd!")
            szerencse -= 1
            enemyELETERO -= 1
    elif kockazat == 2:
        print("Nem próbáltad meg a szerencséd!")
    else:
        print("Nem nyomtál 1-est vagy 2-est ezért nem próbáltad meg a szerencséd!")

    kockazat = 0

print("A teremtmény életereje:", enemyELETERO)
print("A te életerőd:", eletero)
print("A te szerencséd:", szerencse)
=======

# Saját támadóerő
input("\nNyomj egy gombot, hogy két kockával a te nevedben dobj támadóerőért!")
tamadoero = methodusok.tamadoero(ugyesseg)
print("A te támadóerőd:", tamadoero)
>>>>>>> 3c5535af69cbb3b99e388d4029f9666e58c0a5bb
