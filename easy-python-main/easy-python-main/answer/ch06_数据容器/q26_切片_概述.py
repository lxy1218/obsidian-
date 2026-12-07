"""
第6章 数据容器 - 练习26：切片概述
知识点：字符串切片、提取子串
"""

# 1. 解析第一个邮箱
print("=== 邮箱解析 ===")
email1 = "zhangsan@gmail.com"
print(f"完整邮箱: {email1}")

at_pos = email1.find("@")
username = email1[:at_pos]
domain = email1[at_pos + 1:]
dot_pos = domain.rfind(".")
suffix = domain[dot_pos + 1:]

print(f"用户名: {username}")
print(f"域名: {domain}")
print(f"域名后缀: {suffix}")

# 2. 解析第二个邮箱
print("\n=== 第二个邮箱 ===")
email2 = "lisi@student.pku.edu.cn"
print(f"完整邮箱: {email2}")

at_pos = email2.find("@")
username = email2[:at_pos]
domain = email2[at_pos + 1:]
dot_pos = domain.rfind(".")
suffix = domain[dot_pos + 1:]

print(f"用户名: {username}")
print(f"域名: {domain}")
print(f"域名后缀: {suffix}")
