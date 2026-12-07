"""
第6章 数据容器 - 练习41：字典总结
知识点：字典实现投票统计系统
"""

# 候选人和投票记录
candidates = ["张三", "李四", "王五"]
votes = ["张三", "李四", "张三", "王五", "张三", "李四",
         "王五", "张三", "李四", "李四", "王五", "张三"]

# 1. 统计得票数
vote_count = {}
for name in votes:
    vote_count[name] = vote_count.get(name, 0) + 1

total = len(votes)
print("=== 投票统计 ===")
print(f"共 {total} 票\n")

# 2. 按得票数从高到低排序
sorted_result = sorted(vote_count.items(), key=lambda x: x[1], reverse=True)

# 3. 打印得票率
for name, count in sorted_result:
    rate = count / total * 100
    print(f"{name}: {count}票 ({rate:.2f}%)")

# 4. 柱状图可视化
print("\n=== 投票结果柱状图 ===")
max_votes = sorted_result[0][1]
for name, count in sorted_result:
    bar = "*" * count
    print(f"{name} | {bar:<{max_votes}} | {count}票")

# 5. 最终结果
winner, winner_votes = sorted_result[0]
print(f"\n=== 最终结果 ===")
print(f"🎉 {winner} 以 {winner_votes} 票当选！")
