"""
第3章 Python核心基础 - 练习24：布尔类型（参考答案）
"""

print("===== 真假鉴定器 =====")

# 测试数字类
print("数字类：")
print(f"  0     → {bool(0)}")
print(f"  1     → {bool(1)}")
print(f"  -1    → {bool(-1)}")
print(f"  0.0   → {bool(0.0)}")
print(f"  0.1   → {bool(0.1)}")

# 测试字符串类
print("字符串类：")
print(f'  ""    → {bool("")}   ← 空字符串是False')
print(f'  " "   → {bool(" ")}    ← 空格不是空字符串！')
print(f'  "0"   → {bool("0")}    ← 字符串"0"不是数字0！')
print(f'  "False" → {bool("False")}  ← 这只是个普通字符串！')

# 测试其他类型
print("其他类型：")
print(f"  None  → {bool(None)}")
print(f"  []    → {bool([])}")
print(f"  [0]   → {bool([0])}")
print(f"  ()    → {bool(())}")
print(f"  (0,)  → {bool((0,))}")
print(f"  {{}}    → {bool({})}")
print(f"  {{0}}   → {bool({0})}")

# 用if验证
print("\n===== 用if验证 =====")
if "":
    print("空字符串进入了if")
else:
    print('空字符串""没有进入if → 确认是False')

if " ":
    print('空格字符串" "进入了if → 确认是True')

# 总结规律
print("\n===== 规律总结 =====")
print("以下值为 False：")
print("  数字0（包括0、0.0、0j）")
print("  空字符串 \"\"")
print("  空容器（[]、()、{}）")
print("  None")
print("其他所有值都是 True！")
