"""
第13章 进程与线程 - 练习6：Process的参数
知识点：target、args、kwargs、name参数

题目描述：
    创建进程时可以通过参数灵活控制进程的行为：
    - target: 进程要执行的函数
    - args: 传给函数的位置参数（元组）
    - kwargs: 传给函数的关键字参数（字典）
    - name: 给进程起个名字

    请创建一个"自我介绍"的进程，通过各种参数传递个人信息。

要求：
    1. 定义 introduce(name, age, hobby="编程") 函数
       在函数中打印：进程名、姓名、年龄、爱好
    2. 用args传递name和age，用kwargs传递hobby
    3. 用name参数给进程命名为"介绍员-1号"
    4. 再创建第二个进程"介绍员-2号"，传递不同的参数
    5. 在函数中用multiprocessing.current_process().name获取进程名

预期输出示例：
    === Process参数演示 ===
    [介绍员-1号] 大家好！我叫小明，今年18岁，爱好: 打篮球
    [介绍员-2号] 大家好！我叫小红，今年20岁，爱好: 编程
"""

import multiprocessing

# TODO: 定义 introduce(name, age, hobby="编程") 函数


if __name__ == '__main__':
    pass
    # TODO: 创建进程1，用args传(name, age)，kwargs传hobby，name传进程名
    # TODO: 创建进程2
    # TODO: 启动并等待两个进程
