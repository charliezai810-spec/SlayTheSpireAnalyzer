from player import Player
from enemy import Enemy
class GameState:
    def __init__(self):
        self.player = Player()
        self.enemies = [Enemy()]
        self.hand = []
        self.energy = 3