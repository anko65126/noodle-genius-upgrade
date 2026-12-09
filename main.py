"""One upgrade that turns a packet of instant noodles into a feast."""

import os

GARLIC_CLOVES = 2
PACKET_PRICE_CENTS = 30
SHOP_PRICE_YEN = 900


def upgrade_line():
    # Crisp edges on the garlic are the whole point: soft garlic reads as soup.
    fry = f"Fry {GARLIC_CLOVES} garlic cloves in sesame oil until golden and crisp"
    toss = "toss the noodles through with half the seasoning"
    payoff = (
        f"and a {PACKET_PRICE_CENTS}-cent pack smells like a bowl "
        f"a ramen shop charges {SHOP_PRICE_YEN} yen for."
    )
    return fry + ", " + toss + ", " + payoff


def produce():
    line = upgrade_line()
    assert 1 <= len(line) <= 180, len(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    produce()
