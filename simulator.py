from combat import deal_damage
class Simulator:
    def play_card(self, state, card, target):
        # 檢查能量
        if state.energy < card.cost:
            return False

        # 消耗能量
        state.energy -= card.cost

        # 執行效果
        for effect in card.effects:
            if effect["type"] == "damage":
                deal_damage(target, effect["amount"])

            elif effect["type"] == "block":
                state.player.block += effect["amount"]
        state.hand.remove(card)
        return True