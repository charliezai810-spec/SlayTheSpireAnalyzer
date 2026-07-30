def deal_damage(target, amount):
    if target.block >= amount:
        target.block -= amount
    else:
        remaining = amount - target.block
        target.block = 0
        target.hp -= remaining