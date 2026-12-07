"""
第13章 进程与线程 - 练习17：Thread创建线程
知识点：threading.Thread、多线程并发

题目描述：
    模拟同时下载3个文件！
    线程比进程更轻量，适合IO密集型任务（如下载文件、读写文件）。

    请用threading.Thread创建多个线程模拟并发下载。

要求：
    1. 定义 download(filename, seconds) 函数
       打印开始下载→sleep模拟下载→打印下载完成
    2. 创建3个线程，分别"下载"：
       - "Python教程.pdf"(3秒)
       - "机器学习.mp4"(5秒)
       - "数据分析.xlsx"(2秒)
    3. 同时启动3个线程
    4. 等待所有线程完成
    5. 记录总耗时，验证是并发执行

预期输出示例：
    === 多线程下载模拟 ===
    📥 开始下载: Python教程.pdf
    📥 开始下载: 机器学习.mp4
    📥 开始下载: 数据分析.xlsx
    ✅ 数据分析.xlsx 下载完成！(耗时2秒)
    ✅ Python教程.pdf 下载完成！(耗时3秒)
    ✅ 机器学习.mp4 下载完成！(耗时5秒)
    全部下载完成！总耗时: 5.01秒
"""

import time
import threading

# TODO: 定义 download(filename, seconds) 函数


# TODO: 创建3个线程
# TODO: 启动所有线程
# TODO: 等待所有线程完成
# TODO: 打印总耗时
