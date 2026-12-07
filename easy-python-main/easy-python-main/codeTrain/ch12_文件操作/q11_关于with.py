"""
第12章 文件操作 - 练习11：关于with
知识点：对比with和手动close的写法

题目描述：
with 语句是上下文管理器，能自动调用文件的 close() 方法。
即使中间发生异常，with 也能保证文件被关闭。

请完成以下任务：
1. 用"手动close"方式写入文件，演示忘记close的风险
2. 用"try-finally"方式确保close（改进版）
3. 用"with"方式写入文件（最佳方式）
4. 对比三种方式的代码量和安全性
5. 验证 with 块结束后文件确实已关闭（f.closed 属性）
6. 清理测试文件

预期输出示例：
=== 方式1：手动close ===
写入完成，文件已关闭: True

=== 方式2：try-finally ===
写入完成，文件已关闭: True

=== 方式3：with语句 ===
with块内，文件已关闭: False
with块外，文件已关闭: True
"""

import os

# TODO: 方式1 - 手动 close


# TODO: 方式2 - try-finally


# TODO: 方式3 - with 语句


# TODO: 验证 f.closed 属性


# TODO: 清理测试文件

