"""
第3章 Python核心基础 - 练习15：整型（参考答案）
"""

print("===== 秒数转换器 =====")

# 定义要转换的秒数列表
seconds_list = [10000, 3661, 86400, 45]

for total_seconds in seconds_list:
    # 计算小时数
    hours = total_seconds // 3600
    # 计算剩余秒数
    remaining = total_seconds % 3600
    # 计算分钟数
    minutes = remaining // 60
    # 计算最终剩余秒数
    seconds = remaining % 60
    # 格式化输出
    print(f"{total_seconds}秒 = {hours}小时{minutes}分{seconds}秒")
