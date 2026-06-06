import random

from services.sheets import get_prizes


def get_random_prize():

    prizes = get_prizes()

    if not prizes:
        return None

    names = []
    weights = []

    for prize in prizes:

        names.append(
            prize["Prize"]
        )

        weights.append(
            int(prize["Chance_%"])
        )

    winner = random.choices(
        names,
        weights=weights,
        k=1
    )[0]

    return winner