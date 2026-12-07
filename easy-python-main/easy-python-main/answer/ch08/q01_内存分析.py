"""
第8章 函数进阶 - 练习1：内存分析
知识点：id()、可变对象与不可变对象的内存行为
"""

# 1. 不可变对象：整数
print("=== 不可变对象：整数 ===")
a = 100
print(f"修改前 a 的 id: {id(a)}")
a = a + 1
print(f"修改后 a 的 id: {id(a)}  ← id 改变了！")

# 2. 不可变对象：字符串
print("=== 不可变对象：字符串 ===")
s = "hello"
print(f"修改前 s 的 id: {id(s)}")
s = s + " world"
print(f"修改后 s 的 id: {id(s)}  ← id 改变了！")

# 3. 可变对象：列表
print("=== 可变对象：列表 ===")
lst = [1, 2, 3]
print(f"修改前 lst 的 id: {id(lst)}")
lst.append(4)
print(f"修改后 lst 的 id: {id(lst)}  ← id 没变！")

# 4. 可变对象：字典
print("=== 可变对象：字典 ===")
d = {"name": "小明"}
print(f"修改前 d 的 id: {id(d)}")
d["age"] = 18
print(f"修改后 d 的 id: {id(d)}  ← id 没变！")

# 总结：
# 不可变对象(int, str, tuple)：修改实际上是创建新对象，id 会改变
# 可变对象(list, dict, set)：修改是在原对象上操作，id 不会改变
