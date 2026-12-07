"""
第14章 协程 - 练习7：下载图片案例（参考答案）
"""

import asyncio
import time

# 图片列表
images = [
    {"name": "风景.jpg", "time": 2},
    {"name": "人像.png", "time": 3},
    {"name": "美食.jpg", "time": 1},
    {"name": "动物.png", "time": 2.5},
    {"name": "建筑.jpg", "time": 1.5},
]


async def download_image(name, download_time):
    print(f"📥 开始下载: {name}")
    await asyncio.sleep(download_time)
    print(f"✅ {name} 下载完成！({download_time}秒)")


async def main():
    print("=== 🖼️ 并发图片下载器 ===")
    start = time.time()

    # 用create_task并发下载所有图片
    tasks = [
        asyncio.create_task(download_image(img["name"], img["time"]))
        for img in images
    ]

    # 等待所有任务完成
    await asyncio.gather(*tasks)

    total = time.time() - start
    seq_time = sum(img["time"] for img in images)

    print(f"\n📊 下载统计：")
    print(f"并发下载耗时: {total:.2f}秒")
    print(f"顺序下载理论耗时: {seq_time:.2f}秒")
    print(f"🚀 加速比: {seq_time / total:.2f}x")


asyncio.run(main())
