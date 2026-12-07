"""
第9章 错误与异常 - 练习10：手动抛出异常
知识点：raise语句，主动抛出异常

题目描述：
    写一个注册函数，密码太短时手动raise ValueError。
"""


def register(username, password):
    """用户注册函数 —— 使用 raise 进行参数验证"""
    # 验证用户名
    if not username:
        raise ValueError("用户名不能为空")
    if len(username) < 3:
        raise ValueError("用户名至少3个字符")

    # 验证密码
    if len(password) < 6:
        raise ValueError("密码至少6个字符")
    if password.isdigit():
        raise ValueError("密码不能是纯数字，太容易被破解")
    if password == username:
        raise ValueError("密码不能和用户名相同")

    # 所有验证通过
    print(f"  ✅ 注册成功！欢迎 {username}")


print("=== 用户注册系统 ===\n")

# 测试用例
test_cases = [
    ("", "123456"),
    ("ab", "pass123"),
    ("admin", "123"),
    ("admin", "123456"),
    ("admin", "admin"),
    ("admin", "admin@2024"),
]

for username, password in test_cases:
    print(f'注册("{username}", "{password}"):')
    try:
        register(username, password)
    except ValueError as e:
        print(f"  ❌ 注册失败: {e}")
    print()
