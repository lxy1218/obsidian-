"""
第9章 错误与异常 - 练习6：多个except
知识点：使用多个except子句处理不同异常

题目描述：
    模拟"文件读取"场景，用多个except处理不同异常。
"""
import os


def read_file(filepath):
    """读取文件内容，处理各种可能的异常"""
    print(f'读取 "{filepath}":')
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
        print(f"  ✅ 文件内容读取成功！共 {len(content)} 个字符")
        return content
    except FileNotFoundError:
        print(f"  ❌ 文件不存在！请检查路径: {filepath}")
    except PermissionError:
        print(f"  ❌ 没有权限读取该文件！")
    except UnicodeDecodeError as e:
        print(f"  ❌ 编码错误！文件不是UTF-8编码: {e.reason}")
    except Exception as e:
        print(f"  ❌ 未知错误: {type(e).__name__}: {e}")
    return None


print("=== 文件读取器 ===\n")

# 测试1: 文件不存在
read_file("不存在的文件.txt")
print()

# 测试2: 没有权限的文件（Linux/macOS 下 /etc/shadow）
if os.path.exists("/etc/shadow"):
    read_file("/etc/shadow")
else:
    print('读取 "/etc/shadow":')
    print("  ⚠️ 当前系统无 /etc/shadow，跳过权限测试")
print()

# 测试3: 创建一个临时文件来测试成功读取
temp_file = "__test_temp_file.txt"
with open(temp_file, "w", encoding="utf-8") as f:
    f.write("这是测试文件的内容，用来验证正常读取功能！")

read_file(temp_file)
os.remove(temp_file)  # 清理临时文件
