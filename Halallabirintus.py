
import tkinter as tk
from tkinter import messagebox
import methodusok


class Halallabirintus:

    def __init__(self, ablak):
        self.ablak = ablak
        self.ablak.title("Halállabirintus")
        self.ablak.geometry("800x600")
        self.ablak.resizable(False, False)

        # Játék változói
        self.doboKocka = 0

        self.ugyesseg = 0
        self.eletero = 0
        self.szerencse = 0

        self.enemyTAMADOERO = 0
        self.tamadoero = 0
        self.enemyELETERO = 7

        self.kockazat = 0
        self.sebzes = 2
        self.nyert = False

        # Felület
        self.cim = tk.Label(
            ablak,
            text="HALÁLLABIRINTUS",
            font=("Arial", 24, "bold")
        )
        self.cim.pack(pady=25)

        self.szoveg = tk.Label(
            ablak,
            text="",
            font=("Arial", 13),
            wraplength=700,
            justify="center"
        )
        self.szoveg.pack(pady=40)

        self.gomb_frame = tk.Frame(ablak)
        self.gomb_frame.pack(pady=20)

        self.allapot = tk.Label(
            ablak,
            text="",
            font=("Arial", 11),
            justify="left"
        )
        self.allapot.pack(side="bottom", pady=20)

        self.bevezeto_index = 0

        self.bevezeto = [
            "Egy versenyre nevezel, aminek a lényege, hogy át kell kelni a halállabirintuson.",
            "A labirintusban tárgyakat találhatsz és szörnyekkel kell harcoljál.",
            "Miután öt percet haladtál lassan az alagútban, egy kőasztalhoz érsz, amely a bal oldali fal mellett áll.",
            "Hat doboz van rajta, egyikükre a te neved festették."
        ]

        self.doboz_tortenet = [
            "A doboz teteje könnyedén nyílik.",
            "Benne két aranypénzt találsz, és egy üzenetet, amely egy kis pergamenen neked szól.",
            "Előbb zsebre vágod az aranyakat, aztán elolvasod az üzenetet:",
            "„Jól tetted. Legalább volt annyi eszed, hogy megállj és elfogadd az ajándékot.",
            "Most azt tanácsolom neked, hogy keress és használj különféle tárgyakat, ha sikerrel akarsz áthaladni Halállabirintusomon.”",
            "Az aláírás Szukumvit.",
            "Megjegyzed a tanácsot, apródarabokra téped a pergament, és tovább mész észak felé."
        ]

        self.tortenet_index = 0

        self.bevezeto_valasztas()

    # ----------------------------------
    # SEGÉDFÜGGVÉNYEK
    # ----------------------------------

    def szoveg_frissites(self, szoveg):
        self.szoveg.config(text=szoveg)

    def gombok_torlese(self):
        for widget in self.gomb_frame.winfo_children():
            widget.destroy()

    def gomb(self, szoveg, funkcio):
        tk.Button(
            self.gomb_frame,
            text=szoveg,
            font=("Arial", 11),
            width=25,
            command=funkcio
        ).pack(pady=6)

    def allapot_frissites(self):
        self.allapot.config(
            text=(
                f"Életerő: {self.eletero}     "
                f"Ügyesség: {self.ugyesseg}     "
                f"Szerencse: {self.szerencse}\n"
                f"Teremtmény életereje: {self.enemyELETERO}"
            )
        )

    # ----------------------------------
    # BEVEZETŐ
    # ----------------------------------

    def bevezeto_valasztas(self):

        self.gombok_torlese()

        self.szoveg_frissites(
            "Szeretnéd kihagyni a bevezetőt?"
        )

        self.gomb("Igen", self.doboz_valasztas)
        self.gomb("Nem", self.bevezeto_inditas)

    def bevezeto_inditas(self):

        self.bevezeto_index = 0
        self.bevezeto_kovetkezo()

    def bevezeto_kovetkezo(self):

        self.gombok_torlese()

        if self.bevezeto_index < len(self.bevezeto):

            self.szoveg_frissites(
                self.bevezeto[self.bevezeto_index]
            )

            self.bevezeto_index += 1

            self.gomb("Tovább", self.bevezeto_kovetkezo)

        else:
            self.doboz_valasztas()

    # ----------------------------------
    # DOBOZ VÁLASZTÁS
    # ----------------------------------

    def doboz_valasztas(self):

        self.gombok_torlese()

        self.szoveg_frissites(
            "Ha ki akarod nyitni a dobozt, válaszd a 270-es oldalt.\n\n"
            "Ha tovább szeretnél haladni észak felé, válaszd a 66-os oldalt."
        )

        self.gomb("270. oldal", self.pg270)
        self.gomb("66. oldal", self.pg66)

    def pg270(self):

        self.tortenet_index = 0
        self.pg270_kovetkezo()

    def pg270_kovetkezo(self):

        self.gombok_torlese()

        if self.tortenet_index < len(self.doboz_tortenet):

            self.szoveg_frissites(
                self.doboz_tortenet[self.tortenet_index]
            )

            self.tortenet_index += 1

            self.gomb("Tovább", self.pg270_kovetkezo)

        else:
            self.pg66()

    # ----------------------------------
    # 66. OLDAL
    # ----------------------------------

    def pg66(self):

        self.gombok_torlese()

        self.szoveg_frissites(
            "Tovább haladsz észak felé.\n\n"
            "Egy teremtmény állja utadat."
        )

        self.gomb("Tovább", self.karakter_dobasok)

    # ----------------------------------
    # KARAKTER DOBÁSOK
    # ----------------------------------

    def karakter_dobasok(self):

        self.gombok_torlese()

        self.eletero = 0
        self.ugyesseg = 0
        self.szerencse = 0

        self.dobas_index = 0

        self.dobas_kovetkezo()

    def dobas_kovetkezo(self):

        self.gombok_torlese()

        if self.dobas_index == 0:

            self.szoveg_frissites(
                "Dobj egy kockával az életerőd meghatározásához!"
            )

            self.gomb("Dobás", self.eletero_dobas)

        elif self.dobas_index == 1:

            self.szoveg_frissites(
                "Dobj egy kockával az ügyességed meghatározásához!"
            )

            self.gomb("Dobás", self.ugyesseg_dobas)

        elif self.dobas_index == 2:

            self.szoveg_frissites(
                "Dobj egy kockával a szerencséd meghatározásához!"
            )

            self.gomb("Dobás", self.szerencse_dobas)

    def eletero_dobas(self):

        self.eletero = methodusok.dobas(0) + 6

        self.szoveg_frissites(
            f"Az életerő dobás eredménye: {self.eletero}"
        )

        self.dobas_index = 1

        self.gombok_torlese()
        self.gomb("Tovább", self.dobas_kovetkezo)

        self.allapot_frissites()

    def ugyesseg_dobas(self):

        self.ugyesseg = methodusok.dobas(0) + 6

        self.szoveg_frissites(
            f"Az ügyesség dobás eredménye: {self.ugyesseg}"
        )

        self.dobas_index = 2

        self.gombok_torlese()
        self.gomb("Tovább", self.dobas_kovetkezo)

        self.allapot_frissites()

    def szerencse_dobas(self):

        self.szerencse = methodusok.dobas(0) + 6

        self.szoveg_frissites(
            f"A szerencse dobás eredménye: {self.szerencse}"
        )

        self.allapot_frissites()

        self.gombok_torlese()
        self.gomb("Tovább", self.enemy_dobas)

    # ----------------------------------
    # TÁMADÓERŐ DOBÁSOK
    # ----------------------------------

    def enemy_dobas(self):

        self.gombok_torlese()

        self.enemyTAMADOERO = methodusok.enemyTamadoero(0)

        self.szoveg_frissites(
            f"A teremtmény támadóereje: {self.enemyTAMADOERO}"
        )

        self.gomb("Tovább", self.player_dobas)

    def player_dobas(self):

        self.gombok_torlese()

        self.tamadoero = methodusok.tamadoero(
            self.ugyesseg
        )

        self.szoveg_frissites(
            f"A te támadóerőd: {self.tamadoero}"
        )

        self.gomb("Tovább", self.harceredmeny)

    # ----------------------------------
    # HARC EREDMÉNYE
    # ----------------------------------

    def harceredmeny(self):

        self.gombok_torlese()

        if self.tamadoero > self.enemyTAMADOERO:

            self.nyert = True

            self.szoveg_frissites(
                "Ügyes vagy, megsebezted a teremtményt!"
            )

        elif self.tamadoero == self.enemyTAMADOERO:

            self.szoveg_frissites(
                "A teremtmény és te egyformán erősek vagytok.\n"
                "Egyikőtök sem sebezte meg a másikat.\n\n"
                "Kezdd elölről!"
            )

            self.gomb("Újradobás", self.karakter_dobasok)
            return

        else:

            self.nyert = False

            self.szoveg_frissites(
                "Sajnos a teremtmény erősebb volt nálad, "
                "így megsebezett!"
            )

        self.gomb("Tovább", self.szerencse_valasztas)

    # ----------------------------------
    # SZERENCSEPRÓBA
    # ----------------------------------

    def szerencse_valasztas(self):

        self.gombok_torlese()

        if self.nyert:

            self.enemyELETERO -= self.sebzes

            self.szoveg_frissites(
                "Felhasználhatod a szerencsédet, hogy további sebeket "
                "ejts a teremtményen.\n\n"
                "Minden szerencsepróba után csökken a szerencséd.\n\n"
                "Szeretnél szerencsét próbálni?"
            )

        else:

            self.eletero -= self.sebzes

            self.szoveg_frissites(
                "A teremtmény megsebezett!\n\n"
                "Felhasználhatod a szerencsédet a támadás "
                "hatásának csökkentésére.\n\n"
                "Szeretnél szerencsét próbálni?"
            )

        self.allapot_frissites()

        self.gomb("Igen", self.szerencse_proba)
        self.gomb("Nem", self.harci_vegeredmeny)

    def szerencse_proba(self):

        self.gombok_torlese()

        if self.szerencse <= 0:

            self.szoveg_frissites(
                "Nincs elegendő szerencséd a próbához!"
            )

            self.gomb("Tovább", self.harci_vegeredmeny)
            return

        dobas_ertek = (
            methodusok.dobas(0) +
            methodusok.dobas(0)
        )

        if dobas_ertek < self.szerencse:

            self.szoveg_frissites(
                f"Szerencséd volt!\n\n"
                f"A dobás eredménye: {dobas_ertek}"
            )

            if self.nyert:
                self.enemyELETERO -= self.sebzes * 2
            else:
                self.eletero += self.sebzes

        else:

            self.szoveg_frissites(
                f"Sajnos nem volt szerencséd!\n\n"
                f"A dobás eredménye: {dobas_ertek}"
            )

            if self.nyert:
                self.enemyELETERO -= 1
            else:
                self.eletero -= 1

        self.szerencse -= 1

        self.allapot_frissites()

        self.gomb("Tovább", self.harci_vegeredmeny)

    # ----------------------------------
    # HARC VÉGEREDMÉNYE
    # ----------------------------------

    def harci_vegeredmeny(self):

        self.gombok_torlese()

        self.allapot_frissites()

        self.szoveg_frissites(
            f"A teremtmény életereje: {self.enemyELETERO}\n\n"
            f"A te életerőd: {self.eletero}\n\n"
            f"A te szerencséd: {self.szerencse}"
        )

        self.gomb(
            "Új támadóerő dobása",
            self.uj_tamadoero
        )

    # ----------------------------------
    # ÚJ TÁMADÓERŐ
    # ----------------------------------

    def uj_tamadoero(self):

        self.gombok_torlese()

        self.tamadoero = methodusok.tamadoero(
            self.ugyesseg
        )

        self.szoveg_frissites(
            f"Az új támadóerőd: {self.tamadoero}"
        )

        self.gomb("Új játék", self.uj_jatek)

    # ----------------------------------
    # ÚJ JÁTÉK
    # ----------------------------------

    def uj_jatek(self):

        self.ugyesseg = 0
        self.eletero = 0
        self.szerencse = 0

        self.enemyTAMADOERO = 0
        self.tamadoero = 0
        self.enemyELETERO = 7

        self.nyert = False

        self.allapot_frissites()
        self.bevezeto_valasztas()


# ----------------------------------
# PROGRAM INDÍTÁSA
# ----------------------------------

ablak = tk.Tk()
jatek = Halallabirintus(ablak)
ablak.mainloop()
