import json

from card import Card


def load_cards(path):
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    cards = {}

    for card_data in data:
        card = Card(
            name=card_data["name"],
            cost=card_data["cost"],
            card_type=card_data["type"],
            effects=card_data["effects"]
        )

        cards[card.name] = card

    return cards