
import random


def dobas():
    """Egy hatoldalú kockával dob."""
    return random.randint(1, 6)


def enemyTamadoero():
    """A teremtmény támadóereje: 0–10 + két kocka."""
    enemy_ugyesseg = random.randint(0, 10)
    return enemy_ugyesseg + dobas() + dobas()


def tamadoero(ugyesseg=0):
    """A játékos támadóereje: ügyesség + két kocka."""
    return ugyesseg + dobas() + dobas()


def szerencseproba(szerencse):
    """Két kockával szerencsepróbát végez."""
    dobas_ertek = dobas() + dobas()

    sikeres = dobas_ertek < szerencse

    return sikeres, dobas_ertek
