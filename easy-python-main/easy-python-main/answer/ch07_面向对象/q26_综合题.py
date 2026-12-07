"""
第7章 面向对象 - 练习26：综合题
知识点：继承、多态、封装、抽象类、综合设计

题目描述：
    "RPG游戏角色系统"：角色基类，战士/法师/弓箭手子类，战斗方法。
"""
from abc import ABC, abstractmethod


class Character(ABC):
    """角色基类（抽象类）"""
    def __init__(self, name, hp, mp, attack_power):
        self.name = name
        self.hp = hp
        self.mp = mp
        self.attack_power = attack_power

    @abstractmethod
    def skill(self, target):
        """技能（子类必须实现）"""
        pass

    def attack(self, target):
        """普通攻击"""
        damage = self.attack_power
        target.hp -= damage
        print(f"{self.name} 对 {target.name} 发动普通攻击！造成 {damage} 点伤害")
        print(f"{target.name} 剩余HP: {max(target.hp, 0)}")

    def is_alive(self):
        """判断是否存活"""
        return self.hp > 0

    def __str__(self):
        return f"[{self.__class__.__name__}] {self.name} HP:{self.hp} MP:{self.mp} ATK:{self.attack_power}"


class Warrior(Character):
    """战士"""
    def __init__(self, name, hp=150, mp=50, attack_power=30, armor=20):
        super().__init__(name, hp, mp, attack_power)
        self.armor = armor

    def skill(self, target):
        """狂暴打击：消耗20MP，造成1.5倍攻击力伤害"""
        mp_cost = 20
        if self.mp < mp_cost:
            print(f"{self.name} MP不足，无法释放技能！")
            return
        self.mp -= mp_cost
        damage = int(self.attack_power * 1.5)
        target.hp -= damage
        print(f"{self.name} 释放 狂暴打击！消耗{mp_cost}MP，造成 {damage} 点伤害")
        print(f"{target.name} 剩余HP: {max(target.hp, 0)}")

    def __str__(self):
        return f"[战士] {self.name} HP:{self.hp} MP:{self.mp} ATK:{self.attack_power} 护甲:{self.armor}"


class Mage(Character):
    """法师"""
    def __init__(self, name, hp=80, mp=120, attack_power=10, spell_power=60):
        super().__init__(name, hp, mp, attack_power)
        self.spell_power = spell_power

    def skill(self, target):
        """火球术：消耗30MP，造成法术强度的伤害"""
        mp_cost = 30
        if self.mp < mp_cost:
            print(f"{self.name} MP不足，无法释放技能！")
            return
        self.mp -= mp_cost
        damage = self.spell_power
        target.hp -= damage
        print(f"{self.name} 释放 火球术！消耗{mp_cost}MP，造成 {damage} 点伤害")
        print(f"{target.name} 剩余HP: {max(target.hp, 0)}")

    def __str__(self):
        return f"[法师] {self.name} HP:{self.hp} MP:{self.mp} ATK:{self.attack_power} 法强:{self.spell_power}"


class Archer(Character):
    """弓箭手"""
    def __init__(self, name, hp=100, mp=80, attack_power=25, agility=30):
        super().__init__(name, hp, mp, attack_power)
        self.agility = agility

    def skill(self, target):
        """连射：消耗15MP，攻击2次，每次0.8倍攻击力"""
        mp_cost = 15
        if self.mp < mp_cost:
            print(f"{self.name} MP不足，无法释放技能！")
            return
        self.mp -= mp_cost
        single_damage = int(self.attack_power * 0.8)
        total_damage = single_damage * 2
        target.hp -= total_damage
        print(f"{self.name} 释放 连射！消耗{mp_cost}MP，攻击2次，共造成 {total_damage} 点伤害")
        print(f"{target.name} 剩余HP: {max(target.hp, 0)}")

    def __str__(self):
        return f"[弓箭手] {self.name} HP:{self.hp} MP:{self.mp} ATK:{self.attack_power} 敏捷:{self.agility}"


# === 创建角色 ===
print("=== RPG角色系统 ===")

warrior = Warrior("亚瑟")
mage = Mage("梅林")
archer = Archer("罗宾汉")

# 展示角色信息
characters = [warrior, mage, archer]
for c in characters:
    print(c)

# === 模拟战斗 ===
print("\n=== 战斗开始 ===")

# 战士普通攻击法师
warrior.attack(mage)

# 法师用技能反击战士
print()
mage.skill(warrior)

# 弓箭手用技能攻击战士
print()
archer.skill(warrior)

# === 战斗状态 ===
print("\n=== 战斗状态 ===")
for c in characters:
    status = "存活 ✅" if c.is_alive() else "阵亡 ❌"
    print(f"{c.name}: HP={max(c.hp, 0)} {status}")

# 多态展示：统一调用技能
print("\n=== 多态展示：所有人同时释放技能 ===")
# 重新创建一个靶子
dummy = Warrior("训练假人", hp=999, mp=0, attack_power=0, armor=0)
for c in characters:
    if c.is_alive():
        c.skill(dummy)
