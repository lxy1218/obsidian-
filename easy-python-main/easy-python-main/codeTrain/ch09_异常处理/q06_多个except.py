"""
第9章 错误与异常 - 练习6：多个except
知识点：使用多个except子句处理不同异常

题目描述：
    模拟一个"文件读取器"函数 read_file(filepath)，
    尝试打开并读取指定路径的文件内容。
    使用多个 except 分别处理以下异常：
    1. FileNotFoundError —— 文件不存在
    2. PermissionError —— 没有读取权限
    3. UnicodeDecodeError —— 编码错误（读取二进制文件时可能出现）
    4. Exception —— 兜底处理其他未知异常

    用以下路径测试：
    - "不存在的文件.txt"
    - "/etc/shadow"（Linux下无权限读取的文件，Windows可跳过）
    - 一个正常的可读文件

预期输出示例：
    === 文件读取器 ===
    读取"不存在的文件.txt":
    ❌ 文件不存在！请检查路径: 不存在的文件.txt

    读取"/etc/shadow":
    ❌ 没有权限读取该文件！

    读取成功的文件:
    ✅ 文件内容读取成功！共 XX 个字符
"""

# TODO: 你的代码写在这里
