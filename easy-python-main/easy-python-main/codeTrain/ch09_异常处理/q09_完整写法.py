"""
第9章 错误与异常 - 练习9：完整写法
知识点：try-except-else-finally 完整结构

题目描述：
    模拟一个"数据库连接"场景，写一个完整的 try-except-else-finally 结构。

    函数 query_database(db_name, sql)：
    - try: 模拟连接数据库并执行查询
      （用字典模拟数据库，db_name不在字典中就抛出异常）
    - except: 捕获连接失败的异常
    - else: 连接成功时，打印查询结果
    - finally: 无论成功失败，都打印"关闭数据库连接"

    模拟数据库：
    databases = {
        "users": ["小明", "小红", "小刚"],
        "orders": ["订单001", "订单002"],
    }

    测试：
    - query_database("users", "SELECT *")    → 成功
    - query_database("products", "SELECT *") → 失败
    - 无论成功失败，finally都会执行

预期输出示例：
    === 模拟数据库查询 ===

    查询 users 表...
    🔗 正在连接数据库 users...
    ✅ 查询成功！结果: ['小明', '小红', '小刚']
    🔒 关闭数据库连接（finally 总会执行）

    查询 products 表...
    🔗 正在连接数据库 products...
    ❌ 数据库错误: 数据库 "products" 不存在！
    🔒 关闭数据库连接（finally 总会执行）
"""

# TODO: 你的代码写在这里
