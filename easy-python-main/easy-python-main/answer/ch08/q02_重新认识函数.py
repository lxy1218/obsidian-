"""
第8章 函数进阶 - 练习2：重新认识函数
知识点：函数是一等公民——可赋值、可存入容器、可作为参数
"""

# 1. 定义两个函数
def say_hello(name):
    return f"你好，{name}！"

def say_goodbye(name):
    return f"再见，{name}！"

# 2. 函数赋值给变量
print("=== 函数赋值给变量 ===")
greet = say_hello
print(greet("小明"))

# 3. 函数存入列表
print("=== 函数存入列表 ===")
func_list = [say_hello, say_goodbye]
for func in func_list:
    print(func("小红"))

# 4. 函数存入字典
print("=== 函数存入字典 ===")
func_dict = {"问好": say_hello, "告别": say_goodbye}
print(func_dict["问好"]("小刚"))
print(func_dict["告别"]("小刚"))
