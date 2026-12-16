import methodusok
import random
import tkinter as tk

ablak = tk.Tk()
ablak.title("Halállabirintus")
ablak.geometry("800x600")

doboKocka = 0

ugyesseg = 0
eletero = 0
szerencse = 0

enemyTAMADOERO = 0
tamadoero = 0
enemyELETERO = 7
kockazat = 0
sebzes = 2
nyert = False

skip = input("Szeretnéd kihanyni a bevezetőt? (i/n): ")

if skip != "i" and skip != "n":
    methodusok.error1()
    exit()

elif skip == "n":
    methodusok.pg1(ablak)

lapozas = int(input("\nHa kiakarod nyitni a dobozt, lapozz a 270-re. Ha inkább tovább haladsz észak felé, lapozz a 66-ra. "))

if lapozas != 270 and lapozas != 66:
    methodusok.error1()
    exit()

elif lapozas == 270:
    methodusok.pg270(ablak)
    lapozas = int(input("\nLapozz a 66-ra. "))

methodusok.nyomj_barmely_gombot("Nyomj egy gombot az életerő dobáshoz!")
doboKocka = methodusok.dobas(doboKocka)
eletero = doboKocka + 6
print("Az életerő dobás eredménye:", eletero)

methodusok.nyomj_barmely_gombot("Nyomj egy gombot az ügyesség dobáshoz!")
doboKocka = methodusok.dobas(doboKocka)
ugyesseg = doboKocka + 6
print("Az ügyesség dobás eredménye:", ugyesseg)

methodusok.nyomj_barmely_gombot("Nyomj egy gombot a szerencse dobáshoz!")
doboKocka = methodusok.dobas(doboKocka)
szerencse = doboKocka + 6
print("A szerencse dobás eredménye:", szerencse)

methodusok.nyomj_barmely_gombot("Nyomj egy gombot hogy két kockával a teremtmény nevében dobj támadó erőért!")


enemyTAMADOERO = methodusok.enemyTamadoero(enemyTAMADOERO)
print("A teremtmény támadóereje:", enemyTAMADOERO)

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
    valasz = methodusok.kerdez_igen_nem("Szeretnél szerencsét próbálni? Írd be: igen vagy nem: ")
    if valasz == "igen":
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
    elif valasz == "nem":
        print("Nem próbáltad meg a szerencséd!")

    kockazat = 0
else:
    print("Sajnos a teremtmény erősebb volt, mint te, így megsebezett!")
    eletero -= sebzes
    print("Felhasználhatod a szerencséd hogy csökkentsd a támadást de lehet rosszul fog elsülni ne feledd minden eggyes használat utaán csökken a szerencséd!")
    valasz = methodusok.kerdez_igen_nem("Szeretnél szerencsét próbálni? Írd be: igen vagy nem: ")
    if valasz == "igen":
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
    elif valasz == "nem":
        print("Nem próbáltad meg a szerencséd!")

    kockazat = 0

print("A teremtmény életereje:", enemyELETERO)
print("A te életerőd:", eletero)
print("A te szerencséd:", szerencse)


input("\nNyomj egy gombot, hogy két kockával a te nevedben dobj támadóerőért!")
tamadoero = methodusok.tamadoero(ugyesseg)
print("A te támadóerőd:", tamadoero)

tk.mainloop()
