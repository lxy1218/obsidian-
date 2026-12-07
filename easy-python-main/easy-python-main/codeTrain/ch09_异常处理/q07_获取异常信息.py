"""
第9章 错误与异常 - 练习7：获取异常信息
知识点：except ... as e，异常对象的属性和方法

题目描述：
    使用 as 关键字获取异常对象，并打印详细的错误信息。
    写一个函数 show_error_details(func)，接受一个无参函数，
    执行它并在出错时打印以下信息：
    1. 异常类型（type(e).__name__）
    2. 异常消息（str(e)）
    3. 异常的参数（e.args）

    用以下几个会出错的操作测试：
    - 1 / 0
    - int("hello")
    - [1, 2, 3][10]
    - {"a": 1}["b"]

预期输出示例：
    === 获取异常详细信息 ===

    执行: 除以零
    ⚠️ 异常类型: ZeroDivisionError
    ⚠️ 异常消息: division by zero
    ⚠️ 异常参数: ('division by zero',)

    执行: 无效转换
    ⚠️ 异常类型: ValueError
    ⚠️ 异常消息: invalid literal for int() with base 10: 'hello'
    ⚠️ 异常参数: ("invalid literal for int() with base 10: 'hello'",)
    ...
"""

# TODO: 你的代码写在这里
