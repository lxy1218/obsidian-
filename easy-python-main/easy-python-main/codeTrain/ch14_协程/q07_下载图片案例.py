"""
第14章 协程 - 练习7：下载图片案例
知识点：模拟并发下载、asyncio.create_task、进度显示

题目描述：
    模拟一个「并发图片下载器」——同时下载多张图片！
    用asyncio.sleep()模拟下载耗时，体验协程并发的高效。

    请模拟并发下载5张图片，并显示下载进度。

要求：
    1. 准备一个图片列表，每张图片有名称和模拟下载时长：
       images = [
           {"name": "风景.jpg", "time": 2},
           {"name": "人像.png", "time": 3},
           {"name": "美食.jpg", "time": 1},
           {"name": "动物.png", "time": 2.5},
           {"name": "建筑.jpg", "time": 1.5},
       ]
    2. 定义 download_image(name, download_time) 异步函数
       打印开始下载→await模拟下载→打印完成
    3. 定义 main() 协程，用create_task并发下载所有图片
    4. 记录总耗时，对比顺序下载的理论耗时

预期输出示例：
    === 🖼️ 并发图片下载器 ===
    📥 开始下载: 风景.jpg
    📥 开始下载: 人像.png
    📥 开始下载: 美食.jpg
    📥 开始下载: 动物.png
    📥 开始下载: 建筑.jpg
    ✅ 美食.jpg 下载完成！(1.0秒)
    ✅ 建筑.jpg 下载完成！(1.5秒)
    ✅ 风景.jpg 下载完成！(2.0秒)
    ✅ 动物.png 下载完成！(2.5秒)
    ✅ 人像.png 下载完成！(3.0秒)

    📊 下载统计：
    并发下载耗时: 3.00秒
    顺序下载理论耗时: 10.00秒
    🚀 加速比: 3.33x
"""

import asyncio
import time

# TODO: 准备图片列表


# TODO: 定义 download_image(name, download_time) 异步函数


# TODO: 定义 main() 协程，并发下载所有图片并统计耗时


# TODO: 用asyncio.run()运行
