"""
第6章 数据容器 - 练习24：字符串内置函数
知识点：len、ord、chr实现凯撒密码
"""

# 1. ASCII码演示
print("=== ASCII码演示 ===")
print(f"A 的ASCII码: {ord('A')}")
print(f"a 的ASCII码: {ord('a')}")
print(f"ASCII码 65 对应字符: {chr(65)}")


# 2. 凯撒密码加密函数
def caesar_encrypt(text, shift=3):
    result = ""
    for ch in text:
        if 'A' <= ch <= 'Z':
            result += chr((ord(ch) - ord('A') + shift) % 26 + ord('A'))
        elif 'a' <= ch <= 'z':
            result += chr((ord(ch) - ord('a') + shift) % 26 + ord('a'))
        else:
            result += ch
    return result


# 3. 凯撒密码解密函数
def caesar_decrypt(text, shift=3):
    return caesar_encrypt(text, -shift)


# 4. 测试
print("\n=== 凯撒密码加密 ===")
original = "Hello World 2024"
encrypted = caesar_encrypt(original)
print(f"原文: {original}")
print(f"密文: {encrypted}")

print("\n=== 凯撒密码解密 ===")
decrypted = caesar_decrypt(encrypted)
print(f"密文: {encrypted}")
print(f"解密: {decrypted}")

print(f"\n加密解密{'成功' if original == decrypted else '失败'}！")
