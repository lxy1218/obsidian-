"""
第10章 模块与包 - 练习9：包的分类
知识点：普通包（Regular Package）和命名空间包（Namespace Package）

题目描述：
    Python中有两种包：
    1. 普通包（Regular Package）：有 __init__.py 文件
       - 这是最常用的包类型
       - __init__.py 在包被导入时自动执行
       - 可以在 __init__.py 中定义包级别的变量和导入

    2. 命名空间包（Namespace Package）：没有 __init__.py（Python 3.3+）
       - 允许包分散在多个目录中
       - 较少使用，一般用于大型项目

    请用 print 和注释详细说明两种包的区别，
    并创建一个简单的普通包来演示 __init__.py 的作用。

预期输出示例：
    === 包的分类 ===

    1. 普通包（Regular Package）
       ✅ 有 __init__.py
       ✅ 导入包时自动执行 __init__.py
       ✅ 最常用的包类型

    2. 命名空间包（Namespace Package）
       ❌ 没有 __init__.py
       ✅ Python 3.3+ 支持
       ⚠️ 较少使用
"""

# TODO: 你的代码写在这里
