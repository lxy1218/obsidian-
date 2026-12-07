"""
第5章 函数入门 - 练习15：什么是作用域
知识点：变量的作用域——函数内部定义的变量外部访问不到

题目描述：
1. 在函数外部定义一个变量 message = "我是全局变量"
2. 定义一个函数 test_scope()：
   - 在函数内部定义变量 secret = "我是局部变量"
   - 在函数内部打印 message 和 secret
3. 调用函数后，在函数外部分别尝试打印 message 和 secret，
   观察哪个能打印、哪个会报错。

预期输出示例：
--- 函数内部 ---
message = 我是全局变量
secret = 我是局部变量
--- 函数外部 ---
message = 我是全局变量
尝试访问 secret → 报错！NameError: name 'secret' is not defined
"""

# TODO: 在外部定义变量 message

# TODO: 定义 test_scope() 函数，内部定义 secret 并打印两个变量

# TODO: 调用函数

# TODO: 在外部尝试访问 message 和 secret
