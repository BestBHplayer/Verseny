
import tkinter as tk
from pathlib import Path
import methodusok


class Halallabirintus:

    def __init__(self, ablak):
        self.ablak = ablak
        self.ablak.title("Halállabirintus")
        self.ablak.resizable(False, False)

        self.kepek_mappaja = (
            Path(__file__).resolve().parent
            / "kepek-20261216T075237Z-1-001"
        )
        self.hatter_fajlok = {
            "menu": "menű 1.png",
            "1": "1. oldal.png",
            "56": "56.png",
            "66": "66.png",
            "215": "215.png",
            "270_1": "270_1.png",
            "270_2": "270_2.png",
            "293": "293.png",
            "373": "373.png",
            "387": "387.png",
            "kez": "kez.png",
            "kezKard": "kezKard.png",
            "vege": "vege.png",
        }
        self.oldal_szamok = {
            "menu": "",
            "1": "1. oldal",
            "56": "56. oldal",
            "66": "66. oldal",
            "215": "215. oldal",
            "270_1": "270. oldal",
            "270_2": "270. oldal",
            "293": "293. oldal",
            "373": "373. oldal",
            "387": "387. oldal",
            "kez": "387. oldal",
            "kezKard": "387. oldal",
            "vege": "387. oldal",
        }
        self.hatter_kepek = {
            oldal: tk.PhotoImage(
                file=str(self.kepek_mappaja / fajl)
            ).zoom(3, 3).subsample(2, 2)
            for oldal, fajl in self.hatter_fajlok.items()
        }
        oldal_kep = self.hatter_kepek["1"]
        self.ablak.geometry(
            f"{oldal_kep.width()}x{oldal_kep.height()}"
        )
        self.hatter = tk.Label(
            ablak,
            bg="#130d11",
            anchor="center",
            borderwidth=0,
            highlightthickness=0
        )
        self.hatter.place(x=0, y=0, relwidth=1, relheight=1)

        # Játék változói
        self.doboKocka = 0

        self.ugyesseg = 0
        self.eletero = 0
        self.szerencse = 0

        self.enemyTAMADOERO = 0
        self.tamadoero = 0
        self.enemyELETERO = 7
        self.arany = 0
        self.arany_osszeszedve = False
        self.kezdo_adatok = None

        self.kockazat = 0
        self.sebzes = 2
        self.nyert = False
        self.page215_pending = False

        # Felület
        self.oldal_cimke = tk.Label(
            ablak,
            text="",
            font=("Arial", 11, "bold"),
            bg="#211711",
            fg="#fff1d2"
        )
        self.oldal_cimke.pack(pady=(5, 0))

        self.cim = tk.Label(
            ablak,
            text="HALÁLLABIRINTUS",
            font=("Arial", 18, "bold"),
            bg="#211711",
            fg="#fff1d2"
        )
        self.cim.pack(pady=12)

        self.szoveg = tk.Label(
            ablak,
            text="",
            font=("Arial", 12),
            wraplength=350,
            justify="center",
            bg="#211711",
            fg="#fff1d2"
        )
        self.szoveg.pack(pady=18)

        self.gomb_frame = tk.Frame(ablak, bg="#211711")
        self.gomb_frame.pack(pady=10)

        self.allapot = tk.Label(
            ablak,
            text="",
            font=("Arial", 9),
            justify="left",
            bg="#211711",
            fg="#fff1d2"
        )
        self.allapot.pack(side="bottom", pady=8)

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

    def hatter_beallitasa(self, oldal, oldalszam=None):
        self.hatter.config(image=self.hatter_kepek[oldal])
        self.oldal_cimke.config(
            text=oldalszam if oldalszam is not None else self.oldal_szamok[oldal]
        )

    def gombok_torlese(self):
        for widget in self.gomb_frame.winfo_children():
            widget.destroy()

    def gomb(self, szoveg, funkcio):
        tk.Button(
            self.gomb_frame,
            text=szoveg,
            font=("Arial", 9),
            width=22,
            command=funkcio
        ).pack(pady=3)

    def allapot_frissites(self):
        self.allapot.config(
            text=(
                f"Életerő: {self.eletero}     "
                f"Ügyesség: {self.ugyesseg}     "
                f"Szerencse: {self.szerencse}     "
                f"Arany: {self.arany}\n"
                f"Teremtmény életereje: {self.enemyELETERO}"
            )
        )

    def osszehasonlito_sor(self, cimke, eredeti, mostani):
        kulonbseg = mostani - eredeti
        return f"{cimke}: {eredeti} → {mostani} ({kulonbseg:+})"

    def vegso_adatok_szoveg(self):
        adatok = self.kezdo_adatok or {
            "eletero": self.eletero,
            "ugyesseg": self.ugyesseg,
            "szerencse": self.szerencse,
            "tamadoero": self.tamadoero,
            "arany": 0,
            "enemyELETERO": self.enemyELETERO,
        }
        eredeti_tamadoero = adatok["tamadoero"]
        if eredeti_tamadoero is None:
            eredeti_tamadoero = self.tamadoero

        sorok = [
            "Végső adatok (eredeti → mostani; változás):",
            self.osszehasonlito_sor("Életerő", adatok["eletero"], self.eletero),
            self.osszehasonlito_sor("Ügyesség", adatok["ugyesseg"], self.ugyesseg),
            self.osszehasonlito_sor("Szerencse", adatok["szerencse"], self.szerencse),
            self.osszehasonlito_sor("Támadóerő", eredeti_tamadoero, self.tamadoero),
            self.osszehasonlito_sor("Arany", adatok["arany"], self.arany),
            self.osszehasonlito_sor(
                "Teremtmény életereje",
                adatok["enemyELETERO"],
                self.enemyELETERO,
            ),
            "Aranyat gyűjtöttél: " + ("igen" if self.arany > 0 else "nem"),
        ]
        return "\n".join(sorok)

    # ----------------------------------
    # BEVEZETŐ
    # ----------------------------------

    def bevezeto_valasztas(self):

        self.gombok_torlese()
        self.hatter_beallitasa("menu")

        self.szoveg_frissites(
            "Szeretnéd kihagyni a bevezetőt?"
        )

        self.gomb("Igen", self.doboz_valasztas)
        self.gomb("Nem", self.bevezeto_inditas)

    def bevezeto_inditas(self):

        self.hatter_beallitasa("1")
        self.bevezeto_index = 0
        self.bevezeto_kovetkezo()

    def bevezeto_kovetkezo(self):

        self.gombok_torlese()
        self.hatter_beallitasa("1")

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
        self.hatter_beallitasa("1")

        self.szoveg_frissites(
            "Ha ki akarod nyitni a dobozt, válaszd a 270-es oldalt.\n\n"
            "Ha tovább szeretnél haladni észak felé, válaszd a 66-os oldalt."
        )

        self.gomb("270. oldal", self.pg270)
        self.gomb("66. oldal", self.pg66)

    def pg270(self):

        if not self.arany_osszeszedve:
            self.arany += 2
            self.arany_osszeszedve = True
            self.allapot_frissites()

        self.hatter_beallitasa("270_1")
        self.tortenet_index = 0
        self.pg270_kovetkezo()

    def pg270_kovetkezo(self):

        self.gombok_torlese()
        self.hatter_beallitasa(
            "270_1" if self.tortenet_index == 0 else "270_2"
        )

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
        self.hatter_beallitasa("66")

        self.szoveg_frissites(
            "Néhány perc gyaloglás után egy elágazáshoz érsz az alagútban. "
            "A falra festett fehér nyíl nyugat felé mutat. A nedves lábnyomok "
            "közül három nyugat, egy pedig kelet felé vezet."
        )

        self.gomb("Nyugat – 293. oldal", self.pg293)
        self.gomb("Kelet – 56. oldal", self.pg56)

    def pg56(self):

        self.gombok_torlese()
        self.hatter_beallitasa("56")

        self.szoveg_frissites(
            "Az akadály egy széles, barna, sziklaszerű tárgy. Megérinted, "
            "és meglepve tapasztalod, hogy lágy, szivacsszerű.\n\n"
            "Ha átmásznál rajta, válaszd a 373. oldalt. "
            "Ha kettévágnád a kardoddal, válaszd a 215. oldalt."
        )

        self.gomb("Átmászok – 373. oldal", self.pg373)
        self.gomb("Kettévágom – 215. oldal", self.pg215)

    def pg293(self):

        self.gombok_torlese()
        self.hatter_beallitasa("293")

        self.szoveg_frissites(
            "A nedves lábnyomokat követve egy újabb elágazáshoz érsz.\n\n"
            "Ha nyugat felé mész tovább, válaszd a 137. oldalt. "
            "Ha észak felé indulsz, válaszd a 387. oldalt."
        )

        self.gomb("137. oldal", self.pg137)
        self.gomb("387. oldal", self.pg387)

    def pg137(self):

        self.gombok_torlese()
        self.hatter_beallitasa("66", "137. oldal")

        self.szoveg_frissites(
            "Ahogy végigmész az alagúton, csodálkozva látod, "
            "hogy egy jókora vasharang csüng alá a boltozatról."
        )

        self.gomb("Tovább", self.pg387)

    def pg215(self):

        self.gombok_torlese()
        self.hatter_beallitasa("215")
        self.page215_pending = True

        self.szoveg_frissites(
            "A 215. oldalra mész. A veszély miatt 2 életerő pontot veszítesz. "
            "Előbb dobd ki a karaktered értékeit, utána levonjuk a sebzést."
        )

        self.gomb("Tovább", self.pg387)

    def pg373(self):

        self.gombok_torlese()
        self.hatter_beallitasa("373")

        self.szoveg_frissites(
            "Fölmászol a lágy sziklára. Nehezen vergődsz át rajta, "
            "de végül újra szilárd talajra érsz, és kelet felé fordulsz."
        )

        self.gomb("Tovább", self.pg387)

    def pg387(self):

        self.gombok_torlese()
        self.hatter_beallitasa("387")

        self.szoveg_frissites(
            "A 387. oldalra érsz, ahol megkezdődik a harc."
        )

        self.gomb("Harc kezdete", self.karakter_dobasok)

    # ----------------------------------
    # KARAKTER DOBÁSOK
    # ----------------------------------

    def karakter_dobasok(self):

        self.gombok_torlese()
        self.hatter_beallitasa("387")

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

        if self.kezdo_adatok is None:
            self.kezdo_adatok = {
                "eletero": self.eletero,
                "ugyesseg": self.ugyesseg,
                "szerencse": self.szerencse,
                "tamadoero": None,
                "arany": 0,
                "enemyELETERO": self.enemyELETERO,
            }

        page215_damage = self.page215_pending
        if page215_damage:
            self.eletero -= 2
            self.page215_pending = False

        dobasi_szoveg = f"A szerencse dobás eredménye: {self.szerencse}"
        if page215_damage:
            dobasi_szoveg += "\n\nA 215. oldalon 2 életerő pontot veszítettél."

        self.szoveg_frissites(
            dobasi_szoveg
        )

        self.allapot_frissites()

        self.gombok_torlese()
        self.gomb("Tovább", self.enemy_dobas)

    # ----------------------------------
    # TÁMADÓERŐ DOBÁSOK
    # ----------------------------------

    def enemy_dobas(self):

        self.gombok_torlese()
        self.hatter_beallitasa("387")

        self.enemyTAMADOERO = methodusok.enemyTamadoero(0)

        self.szoveg_frissites(
            f"A teremtmény támadóereje: {self.enemyTAMADOERO}"
        )

        self.gomb("Tovább", self.player_dobas)

    def player_dobas(self):

        self.gombok_torlese()
        self.hatter_beallitasa("kezKard")

        self.tamadoero = methodusok.tamadoero(
            self.ugyesseg
        )

        if (
            self.kezdo_adatok is not None
            and self.kezdo_adatok["tamadoero"] is None
        ):
            self.kezdo_adatok["tamadoero"] = self.tamadoero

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
        self.hatter_beallitasa("kez" if self.nyert else "kezKard")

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
        if self.enemyELETERO <= 0 or self.eletero <= 0:
            self.hatter_beallitasa("vege")

        self.allapot_frissites()

        self.szoveg_frissites(
            self.vegso_adatok_szoveg()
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
        self.arany = 0
        self.arany_osszeszedve = False
        self.kezdo_adatok = None

        self.nyert = False
        self.page215_pending = False

        self.allapot_frissites()
        self.bevezeto_valasztas()


# ----------------------------------
# PROGRAM INDÍTÁSA
# ----------------------------------

ablak = tk.Tk()
jatek = Halallabirintus(ablak)
ablak.mainloop()
