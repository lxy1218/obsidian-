"""
第10章 模块与包 - 练习16：综合题
知识点：创建完整的工具包项目

题目描述：
    创建一个完整的"工具包"项目 toolkit，包含以下结构：

    toolkit/
    ├── __init__.py           # 统一导出所有工具
    ├── string_utils.py       # 字符串工具
    │   - capitalize_words(s): 每个单词首字母大写
    │   - snake_to_camel(s): 下划线命名转驼峰（hello_world → helloWorld）
    │   - truncate(s, length): 截断字符串，超出部分用...代替
    ├── math_utils.py         # 数学工具
    │   - clamp(value, min_val, max_val): 限制数值在范围内
    │   - average(numbers): 计算平均值
    │   - gcd(a, b): 求最大公约数
    └── date_utils.py         # 日期工具
        - days_between(date1, date2): 计算两个日期之间的天数
        - is_weekend(date): 判断是否是周末
        - format_date(date, fmt): 格式化日期

    要求：
    1. 创建上述所有文件
    2. __init__.py 统一导出所有工具函数
    3. 编写主程序，导入 toolkit 包并调用所有工具函数进行测试

预期输出示例：
    === 工具包 Toolkit 测试 ===

    📝 字符串工具:
    capitalize_words("hello world") = Hello World
    snake_to_camel("hello_world") = helloWorld
    truncate("这是一段很长的文字", 6) = 这是一段很长...

    🔢 数学工具:
    clamp(15, 0, 10) = 10
    average([1,2,3,4,5]) = 3.0
    gcd(12, 8) = 4

    📅 日期工具:
    days_between("2024-01-01", "2024-12-31") = 365
    is_weekend(date) = True/False
    format_date(today) = 2024年xx月xx日
"""

# TODO: 先创建 toolkit 包的所有文件，然后在这里编写主程序测试
