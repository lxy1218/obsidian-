"""
第9章 错误与异常 - 练习5：异常类继承关系
知识点：异常类的继承层次，issubclass()，__mro__

题目描述：
    Python的异常类是有继承关系的！所有异常都继承自 BaseException，
    大部分常用异常继承自 Exception。

    请用代码完成以下任务：
    1. 用 issubclass() 验证以下继承关系：
       - ValueError 是 Exception 的子类吗？
       - TypeError 是 Exception 的子类吗？
       - ZeroDivisionError 是 ArithmeticError 的子类吗？
       - FileNotFoundError 是 OSError 的子类吗？
       - KeyboardInterrupt 是 Exception 的子类吗？（注意这个！）

    2. 打印 ValueError 的 MRO（方法解析顺序），查看完整继承链

    3. 思考：为什么 except Exception 不能捕获 KeyboardInterrupt？

预期输出示例：
    === 异常类继承关系 ===
    ValueError 是 Exception 的子类吗？True
    TypeError 是 Exception 的子类吗？True
    ZeroDivisionError 是 ArithmeticError 的子类吗？True
    FileNotFoundError 是 OSError 的子类吗？True
    KeyboardInterrupt 是 Exception 的子类吗？False  ← 注意！

    ValueError 的继承链：
    ValueError -> Exception -> BaseException -> object
"""

# TODO: 你的代码写在这里
