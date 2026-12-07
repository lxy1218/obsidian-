"""
第11章 迭代器vs生成器 - 练习2：迭代器（参考答案）
"""

# 创建水果列表
fruits = ["🍎苹果", "🍌香蕉", "🍊橘子", "🍇葡萄"]

# ---- 方式1：手动逐个next() ----
print("=== 手动next()逐个获取 ===")
it = iter(fruits)
print(f"第1个水果: {next(it)}")
print(f"第2个水果: {next(it)}")
print(f"第3个水果: {next(it)}")
print(f"第4个水果: {next(it)}")

# 再来一次会怎样？
try:
    next(it)
except StopIteration:
    print("迭代结束！没有更多水果了。\n")

# ---- 方式2：while循环 + try-except ----
print("=== while循环自动迭代 ===")
it2 = iter(fruits)   # 需要重新获取迭代器！
count = 0
while True:
    try:
        fruit = next(it2)
        count += 1
        print(f"第{count}个水果: {fruit}")
    except StopIteration:
        print(f"一共吃了{count}个水果，满足了！\n")
        break

# ---- 关于for循环的本质 ----
print("=== for循环的本质 ===")
print("for循环其实就是自动做了以下事情：")
print("1. 调用 iter() 获取迭代器")
print("2. 反复调用 next() 获取元素")
print("3. 自动捕获 StopIteration 异常并结束循环")
print()
for fruit in fruits:
    print(f"  吃了 {fruit}")
