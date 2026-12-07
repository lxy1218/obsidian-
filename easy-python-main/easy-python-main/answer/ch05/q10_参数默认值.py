"""
第5章 函数入门 - 练习10：参数默认值（参考答案）
"""


def repeat_text(text, times=1):
    """将文字重复打印指定次数，默认打印1次"""
    for _ in range(times):
        print(text)


print("--- 默认1次 ---")
repeat_text("加油！")

print("--- 重复3次 ---")
repeat_text("加油！", 3)

print("--- 重复5次 ---")
repeat_text("冲冲冲！", 5)
