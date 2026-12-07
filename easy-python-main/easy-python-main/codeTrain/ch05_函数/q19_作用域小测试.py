"""
第5章 函数入门 - 练习19：作用域小测试
知识点：综合理解局部变量、全局变量和 global 关键字的作用域规则

题目描述：
下面有4段代码片段，请先不要运行，用注释写下你预测的输出结果。
然后取消注释运行，对比你的预测是否正确。

片段1：
x = 10
def foo():
    x = 20
    print(x)
foo()
print(x)
# 预测输出：???

片段2：
y = 10
def bar():
    global y
    y = 20
    print(y)
bar()
print(y)
# 预测输出：???

片段3：
def outer():
    a = 1
    def inner():
        a = 2
        print(f"inner: {a}")
    inner()
    print(f"outer: {a}")
outer()
# 预测输出：???

片段4：
count = 0
def add():
    global count
    count += 1
def show():
    print(f"count = {count}")
add()
add()
add()
show()
# 预测输出：???

请在每段代码上方用注释写下你的预测，然后运行验证。

预期输出示例：
=== 片段1 ===
20
10
=== 片段2 ===
20
20
=== 片段3 ===
inner: 2
outer: 1
=== 片段4 ===
count = 3
"""

# TODO: 片段1 - 先写下你的预测，再运行验证
# 你的预测：???


# TODO: 片段2 - 先写下你的预测，再运行验证
# 你的预测：???


# TODO: 片段3 - 先写下你的预测，再运行验证
# 你的预测：???


# TODO: 片段4 - 先写下你的预测，再运行验证
# 你的预测：???
