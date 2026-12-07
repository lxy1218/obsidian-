"""
第9章 错误与异常 - 练习9：完整写法
知识点：try-except-else-finally 完整结构

题目描述：
    模拟"数据库连接"场景，写一个完整的 try-except-else-finally 结构。
"""

# 模拟数据库
databases = {
    "users": ["小明", "小红", "小刚"],
    "orders": ["订单001", "订单002"],
}


def query_database(db_name, sql):
    """模拟数据库查询 —— 展示完整的 try-except-else-finally"""
    print(f"🔗 正在连接数据库 {db_name}...")

    try:
        # try: 尝试执行可能出错的代码
        if db_name not in databases:
            raise KeyError(f'数据库 "{db_name}" 不存在！')
        data = databases[db_name]
        print(f"   执行查询: {sql}")

    except KeyError as e:
        # except: 出错时执行
        print(f"   ❌ 数据库错误: {e}")

    else:
        # else: 没有出错时才执行（注意：只有try没有异常才会走这里）
        print(f"   ✅ 查询成功！结果: {data}")

    finally:
        # finally: 无论是否出错，都会执行（适合做清理工作）
        print(f"   🔒 关闭数据库连接（finally 总会执行）")


print("=== 模拟数据库查询 ===\n")

# 测试1: 成功查询
print("查询 users 表...")
query_database("users", "SELECT *")
print()

# 测试2: 数据库不存在
print("查询 products 表...")
query_database("products", "SELECT *")
print()

# 总结
print("=" * 50)
print("💡 try-except-else-finally 执行流程：")
print()
print("  try:       尝试执行代码")
print("  except:    出错时执行（处理异常）")
print("  else:      没出错时才执行（可选）")
print("  finally:   无论如何都执行（清理资源）")
print()
print("  常见用途：")
print("  - try:     打开文件/连接数据库/网络请求")
print("  - except:  处理错误")
print("  - else:    处理成功结果")
print("  - finally: 关闭文件/断开连接/释放资源")
