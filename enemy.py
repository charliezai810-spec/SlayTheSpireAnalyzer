class Enemy:
    def __init__(self):
        self.hp = 50
        self.block = 0

        self.strength = 0

        self.intent = None

        self.buffs = []
        self.debuffs = []