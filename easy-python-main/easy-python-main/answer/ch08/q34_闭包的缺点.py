"""
第8章 函数进阶 - 练习34：闭包的缺点
知识点：演示闭包占用内存的问题
"""

import sys

# 1. 闭包持有大对象
print("=== 闭包占用内存 ===")

def make_processor():
    data = list(range(10000))

    def process():
        return sum(data)

    return process

processor = make_processor()
print(f"闭包结果: {processor()}")

# 2. data 仍在内存中
saved_data = processor.__closure__[0].cell_contents
print(f"data 仍在内存中，长度: {len(saved_data)}")

# 3. 对比：直接传参
print("=== 对比方案 ===")

def process_direct(data):
    return sum(data)

temp_data = list(range(10000))
print(f"直接传参结果: {process_direct(temp_data)}")

# 4. 使用建议
print("=== 使用建议 ===")
print("1. 闭包适合保存少量状态")
print("2. 避免在闭包中引用大对象")
print("3. 不再使用时可以 del 释放")
