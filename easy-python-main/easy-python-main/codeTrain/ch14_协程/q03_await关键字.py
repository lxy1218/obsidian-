"""
第14章 协程 - 练习3：await关键字
知识点：await、异步等待、协程调用链

题目描述：
    做饭有好几个异步步骤：洗菜→切菜→炒菜→装盘。
    每一步都需要一些时间，用await asyncio.sleep()模拟等待。
    await的作用是「暂停当前协程，等待另一个协程完成」。

    请用await串联多个异步步骤，模拟一个完整的做饭流程。

要求：
    1. 用async def分别定义四个协程函数：
       - wash_vegetables()  洗菜(1秒)
       - cut_vegetables()   切菜(1秒)
       - stir_fry()         炒菜(2秒)
       - plate_up()         装盘(0.5秒)
    2. 定义一个 cook() 主协程，用await依次调用上面四个步骤
    3. 记录总耗时
    4. 用asyncio.run(cook())运行

预期输出示例：
    === 异步做饭流程 ===
    🥬 开始洗菜...
    🥬 洗菜完成！
    🔪 开始切菜...
    🔪 切菜完成！
    🍳 开始炒菜...
    🍳 炒菜完成！
    🍽️ 开始装盘...
    🍽️ 装盘完成！
    🎉 做饭完成！总耗时: 4.50秒
"""

import asyncio
import time

# TODO: 定义 wash_vegetables() 协程函数


# TODO: 定义 cut_vegetables() 协程函数


# TODO: 定义 stir_fry() 协程函数


# TODO: 定义 plate_up() 协程函数


# TODO: 定义 cook() 主协程，用await依次调用四个步骤


# TODO: 用asyncio.run()运行
