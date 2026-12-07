"""
第13章 进程与线程 - 练习2：同步 vs 异步（参考答案）
"""

import time


def boil_water():
    print("🔥 开始烧水...")
    time.sleep(3)
    print("🔥 烧水完成！(耗时3秒)")


def toast_bread():
    print("🍞 开始烤面包...")
    time.sleep(2)
    print("🍞 烤面包完成！(耗时2秒)")


def fry_egg():
    print("🍳 开始煎蛋...")
    time.sleep(2)
    print("🍳 煎蛋完成！(耗时2秒)")


# 同步执行
print("=== 同步执行早餐任务 ===")
start = time.time()

boil_water()
toast_bread()
fry_egg()

total = time.time() - start
print(f"\n同步执行总耗时: {total:.2f}秒")
print("💡 如果异步执行，理论最短耗时: 3秒（取决于最慢的任务）")

# 思考：异步执行时三个任务同时开始，总耗时取决于最慢的那个任务（烧水3秒）
