"""
第5章 函数入门 - 练习18：global关键字（参考答案）
"""

hp = 100  # 全局变量：生命值


def take_damage(amount):
    """受到伤害，减少生命值"""
    global hp
    hp -= amount
    if hp < 0:
        hp = 0
    print(f"⚔️ 受到 {amount} 点伤害！当前生命值: {hp}")


def heal(amount):
    """恢复生命值"""
    global hp
    hp += amount
    if hp > 100:
        hp = 100
    print(f"💊 恢复 {amount} 点生命！当前生命值: {hp}")


def show_status():
    """显示当前状态"""
    if hp == 100:
        status = "满血"
    elif hp > 30:
        status = "受伤"
    elif hp > 0:
        status = "濒死"
    else:
        status = "死亡"

    icon = "💀" if hp == 0 else "❤️"
    print(f"当前状态：{icon} HP = {hp} 【{status}】")


# 模拟战斗过程
print("🎮 游戏开始！")
show_status()
print()

take_damage(30)
take_damage(50)
show_status()
print()

heal(40)
take_damage(80)
show_status()
