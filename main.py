from game_state import GameState
from card_loader import load_cards
from simulator import Simulator

# 載入卡牌
cards = load_cards("data/cards.json")

# 建立遊戲狀態
state = GameState()

state.enemies[0].hp = 50
state.enemies[0].block = 4
# 手牌
state.hand = [
    cards["Strike"],
    cards["Strike"],
    cards["Defend"],
    cards["Bash"],
    cards["Pommel Strike"]
]

# 建立 Simulator
sim = Simulator()

print("Before")
print("Enemy HP:", state.enemies[0].hp)
print("Enemy Block:", state.enemies[0].block)
print("Energy:", state.energy)

sim.play_card(
    state,
    state.hand[0],
    state.enemies[0]
)

print()
print("After")
print("Enemy HP:", state.enemies[0].hp)
print("Enemy Block:", state.enemies[0].block)
print("Energy:", state.energy)

print()

print("Hand:")
for c in state.hand:
    print("-", c.name)