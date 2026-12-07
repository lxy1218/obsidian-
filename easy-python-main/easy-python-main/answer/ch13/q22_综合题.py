"""
第13章 进程与线程 - 练习22（综合题）：多线程文件下载器（参考答案）
"""

import time
from concurrent.futures import ThreadPoolExecutor, as_completed

# 文件列表
files = [
    {"name": "电影.mp4", "size": 3},
    {"name": "音乐.mp3", "size": 1},
    {"name": "课件.pptx", "size": 2},
    {"name": "照片.jpg", "size": 2},
    {"name": "游戏.exe", "size": 4},
    {"name": "文档.docx", "size": 1},
    {"name": "数据库.sql", "size": 3},
    {"name": "压缩包.zip", "size": 2},
]


def download_file(file_info):
    name = file_info["name"]
    size = file_info["size"]
    start = time.time()
    time.sleep(size)
    elapsed = time.time() - start
    return {"name": name, "time": elapsed}


print("=== 🚀 多线程文件下载器 ===\n")

# 顺序下载
print("--- 顺序下载模式 ---")
start = time.time()
for f in files:
    print(f"📥 下载: {f['name']} ({f['size']}秒)... ", end="")
    download_file(f)
    print("完成!")
seq_time = time.time() - start
print(f"顺序下载总耗时: {seq_time:.2f}秒\n")

# 并发下载
print("--- 并发下载模式(4线程) ---")
start = time.time()
completed = 0

with ThreadPoolExecutor(max_workers=4) as executor:
    futures = {executor.submit(download_file, f): f for f in files}
    for future in as_completed(futures):
        completed += 1
        result = future.result()
        print(f"📥 [{completed}/{len(files)}] {result['name']} 下载完成 ({result['time']:.2f}秒)")

pool_time = time.time() - start
print(f"并发下载总耗时: {pool_time:.2f}秒\n")

# 性能对比
print("=== 📊 性能对比 ===")
print(f"顺序下载: {seq_time:.2f}秒")
print(f"并发下载: {pool_time:.2f}秒")
print(f"🚀 加速比: {seq_time / pool_time:.2f}x")
