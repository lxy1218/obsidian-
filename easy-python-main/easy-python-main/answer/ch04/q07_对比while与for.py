"""
第4章 流程控制语句 - 练习7：对比while与for（参考答案）
"""

# ===== 第一部分：while 循环实现 =====
print("===== while 循环实现 =====")
num = 1
count = 0
results = []

while num <= 100:
    if num % 7 == 0:
        results.append(str(num))
        count += 1
    num += 1

print(" ".join(results))
print(f"共 {count} 个数能被7整除")

# ===== 第二部分：for 循环实现 =====
print("\n===== for 循环实现 =====")
count = 0
results = []

for num in range(1, 101):
    if num % 7 == 0:
        results.append(str(num))
        count += 1

print(" ".join(results))
print(f"共 {count} 个数能被7整除")
