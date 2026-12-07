"""
第9章 错误与异常 - 练习8：一个except捕获多种异常
知识点：用元组在一个except中捕获多种异常类型

题目描述：
    有时候多种异常需要做相同的处理，可以用元组把它们放在一个 except 中。
    写一个函数 safe_convert(value, target_type)，将值转换为目标类型。
    用一个 except 同时捕获 ValueError 和 TypeError，给出统一提示。

    测试用例：
    - safe_convert("123", int)      → 成功：123
    - safe_convert("hello", int)    → 失败（ValueError）
    - safe_convert("3.14", float)   → 成功：3.14
    - safe_convert(None, int)       → 失败（TypeError）
    - safe_convert([1,2], str)      → 成功："[1, 2]"
    - safe_convert("abc", float)    → 失败（ValueError）

预期输出示例：
    === 安全类型转换器 ===
    转换 "123" → int : ✅ 成功！结果 = 123
    转换 "hello" → int : ❌ 转换失败！invalid literal for int() with base 10: 'hello'
    转换 "3.14" → float : ✅ 成功！结果 = 3.14
    转换 None → int : ❌ 转换失败！int() argument must be a string, ...
    转换 [1, 2] → str : ✅ 成功！结果 = [1, 2]
    转换 "abc" → float : ❌ 转换失败！could not convert string to float: 'abc'
"""

# TODO: 你的代码写在这里
