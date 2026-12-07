"""
第8章 函数进阶 - 练习17：类型判断与对象
知识点：type/isinstance/id/dir/hasattr/getattr 探索对象
"""

# 1. type
print("=== type ===")
values = [42, "hello", [1, 2], (1, 2), {1, 2}, {"a": 1}]
for v in values:
    print(f"{v!r} 的类型: {type(v)}")

# 2. isinstance
print("=== isinstance ===")
print(f"42 是 int 吗？{isinstance(42, int)}")
print(f"'hello' 是 (int, str) 吗？{isinstance('hello', (int, str))}")

# 3. id 比较
print("=== id 比较 ===")
x = [1, 2, 3]
y = x
z = [1, 2, 3]
print(f"x 和 y 的 id 相同: {id(x) == id(y)}（是同一个对象）")
print(f"x 和 z 的 id 相同: {id(x) == id(z)}（不是同一个对象）")

# 4. dir（部分）
print("=== dir（部分） ===")
str_methods = [m for m in dir("hello") if not m.startswith("_")]
print(f"字符串的方法: {str_methods}")

# 5. hasattr/getattr
print("=== hasattr/getattr ===")
s = "hello"
print(f"字符串有 upper 方法吗？{hasattr(s, 'upper')}")
upper_func = getattr(s, "upper")
print(f"用 getattr 调用: {upper_func()}")
