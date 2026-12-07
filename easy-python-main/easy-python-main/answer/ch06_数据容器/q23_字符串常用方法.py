"""
第6章 数据容器 - 练习23：字符串常用方法
知识点：split、join、replace、strip、upper、lower、find
"""

# 原始数据
raw = "  张三,  男 , 18 ,  beijing  , zhangsan@Email.COM  "
print("=== 原始数据 ===")
print(raw)

# 清洗过程
print("\n=== 清洗过程 ===")

# 1. 去除首尾空格
stripped = raw.strip()
print(f"去除首尾空格: {stripped}")

# 2. 按逗号分割
parts = stripped.split(",")

# 3. 对每个字段strip
parts = [p.strip() for p in parts]
print(f"分割后: {parts}")

# 4. 邮箱转小写
parts[4] = parts[4].lower()
print(f"邮箱小写: {parts[4]}")

# 5. 城市转大写
parts[3] = parts[3].upper()
print(f"城市大写: {parts[3]}")

# 6. 性别替换
parts[1] = parts[1].replace("男", "Male")
print(f"性别替换: {parts[1]}")

# 7. 查找@位置
at_pos = parts[4].find("@")
print(f"@的位置: {at_pos}")

# 8. 用 | 连接
result = " | ".join(parts)
print(f"\n=== 清洗结果 ===")
print(result)
