"""
第5章 函数入门 - 练习23：函数综合案例（参考答案）
"""


def check_password(password):
    """
    检测密码强度
    返回 (分数, 强度描述)
    """
    score = 0
    special_chars = "!@#$%^&*"

    # 逐项检测
    has_length = len(password) >= 8
    has_upper = False
    has_lower = False
    has_digit = False
    has_special = False

    for char in password:
        if char.isupper():
            has_upper = True
        elif char.islower():
            has_lower = True
        elif char.isdigit():
            has_digit = True
        elif char in special_chars:
            has_special = True

    # 计算得分
    if has_length:
        score += 1
    if has_upper:
        score += 1
    if has_lower:
        score += 1
    if has_digit:
        score += 1
    if has_special:
        score += 1

    # 判断强度
    if score <= 1:
        strength = "❌ 弱"
    elif score <= 3:
        strength = "⚠️ 中等"
    elif score == 4:
        strength = "✅ 强"
    else:
        strength = "🔒 非常强"

    # 打印检测报告
    print(f"🔍 密码检测报告：{password}")
    print(f"  [✓] 长度≥8：{'是' if has_length else '否'}")
    print(f"  [✓] 包含大写字母：{'是' if has_upper else '否'}")
    print(f"  [✓] 包含小写字母：{'是' if has_lower else '否'}")
    print(f"  [✓] 包含数字：{'是' if has_digit else '否'}")
    print(f"  [✓] 包含特殊字符：{'是' if has_special else '否'}")
    print(f"  综合评分：{score}/5 → {strength}")
    print("  ──────────────────")

    return score, strength


# 测试多个密码
test_passwords = ["123456", "abcdefgh", "Abc12345", "Abc@1234"]

for pwd in test_passwords:
    check_password(pwd)
    print()
