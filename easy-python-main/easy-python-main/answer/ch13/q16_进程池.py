"""
第13章 进程与线程 - 练习16：进程池（参考答案）
"""

import os
import time
from concurrent.futures import ProcessPoolExecutor


def compute_square(n):
    result = n ** 2
    print(f"计算{n}² = {result}，进程ID: {os.getpid()}")
    return result


if __name__ == '__main__':
    print("=== 进程池批量计算 ===")

    start = time.time()
    with ProcessPoolExecutor(max_workers=3) as executor:
        results = list(executor.map(compute_square, range(1, 11)))
    pool_time = time.time() - start

    print(f"\n结果: {results}")
    print(f"进程池耗时: {pool_time:.2f}秒")
