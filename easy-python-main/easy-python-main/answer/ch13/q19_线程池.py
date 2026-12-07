"""
第13章 进程与线程 - 练习19：线程池（参考答案）
"""

import time
import random
from concurrent.futures import ThreadPoolExecutor, as_completed


def fetch_url(url):
    delay = random.uniform(1, 3)
    print(f"🔍 正在爬取: {url}")
    time.sleep(delay)
    print(f"✅ {url} 爬取完成 (耗时{delay:.1f}秒)")
    return f"{url} 的内容(共{random.randint(500, 5000)}字)", delay


# 准备URL列表
urls = [f"https://news.example.com/{i}" for i in range(1, 11)]

# 线程池执行
print("=== 线程池批量爬取 ===")
start = time.time()
total_delay = 0

with ThreadPoolExecutor(max_workers=4) as executor:
    futures = {executor.submit(fetch_url, url): url for url in urls}
    for future in as_completed(futures):
        content, delay = future.result()
        total_delay += delay

pool_time = time.time() - start

print(f"\n线程池总耗时: {pool_time:.2f}秒")
print(f"顺序执行预计耗时: {total_delay:.2f}秒")
print(f"🚀 加速比: {total_delay / pool_time:.2f}x")
