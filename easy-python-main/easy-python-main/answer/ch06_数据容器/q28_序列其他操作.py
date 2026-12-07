"""
第6章 数据容器 - 练习28：序列其他操作
知识点：in、not in、+、* 操作序列
"""


def check_password(pwd):
    """检查密码强度"""
    print(f"\n验证密码: {pwd}")

    has_length = len(pwd) >= 8
    has_lower = False
    has_upper = False
    has_digit = False
    has_space = " " in pwd

    for ch in pwd:
        if 'a' <= ch <= 'z':
            has_lower = True
        elif 'A' <= ch <= 'Z':
            has_upper = True
        elif '0' <= ch <= '9':
            has_digit = True

    # 打印检查结果
    if has_length:
        print(f"[✓] 长度达标（当前{len(pwd)}位）")
    else:
        print(f"[x] 长度不足8位（当前{len(pwd)}位）")

    print(f"[{'✓' if has_lower else 'x'}] {'包含' if has_lower else '不包含'}小写字母")
    print(f"[{'✓' if has_upper else 'x'}] {'包含' if has_upper else '不包含'}大写字母")
    print(f"[{'✓' if has_digit else 'x'}] {'包含' if has_digit else '不包含'}数字")
    print(f"[{'✓' if not has_space else 'x'}] {'不包含' if not has_space else '包含'}空格")

    if has_length and has_lower and has_upper and has_digit and not has_space:
        print("结果: 密码强度合格！")
    else:
        print("结果: 密码强度不够！")


# 用 * 生成分隔线
title = " 密码强度验证器 "
print("=" * 10 + title + "=" * 10)

# 测试多个密码
passwords = ["abc123", "Abc12345", "hello world", "MyP@ss99"]
for i, pwd in enumerate(passwords):
    check_password(pwd)
    if i < len(passwords) - 1:
        print("\n" + "-" * 10)
