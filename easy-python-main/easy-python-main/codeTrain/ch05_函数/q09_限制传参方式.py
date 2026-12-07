"""
第5章 函数入门 - 练习9：限制传参方式
知识点：用 / 限制仅位置参数，用 * 限制仅关键字参数

题目描述：
1. 定义函数 create_user(name, /, age, *, email)
   - name：只能按位置传（/ 之前）
   - age：既可以按位置也可以按关键字传
   - email：只能按关键字传（* 之后）
   函数打印用户信息。

2. 用以下方式分别调用，观察哪些能成功，哪些会报错：
   - create_user("张三", 25, email="zhangsan@qq.com")    ✓
   - create_user("李四", age=30, email="lisi@qq.com")     ✓
   - create_user(name="王五", age=28, email="w@qq.com")   ✗ 报错！
   - create_user("赵六", 22, "zhao@qq.com")               ✗ 报错！

预期输出示例：
用户: 张三, 年龄: 25, 邮箱: zhangsan@qq.com
用户: 李四, 年龄: 30, 邮箱: lisi@qq.com
"""

# TODO: 定义 create_user(name, /, age, *, email) 函数

# TODO: 用正确的方式调用

# TODO: 试试错误的调用方式（会报错的可以注释掉并写上注释说明为什么错）
