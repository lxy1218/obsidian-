"""
第11章 迭代器vs生成器 - 练习6：生成器几个细节（参考答案）
"""

def mood_tracker():
    """心情记录器 - 用send()发送心情，yield出回应"""
    responses = {
        "开心": "太棒了！继续保持好心情！😊",
        "难过": "别难过，明天会更好的！🤗",
        "生气": "深呼吸，冷静一下～🧘",
        "疲惫": "辛苦了，记得好好休息！😴",
        "焦虑": "一步一步来，你能行的！💪",
    }

    # 第一次yield：启动时返回欢迎语
    mood = yield "嗨！告诉我你的心情吧~"

    while True:
        if mood in responses:
            response = responses[mood]
        elif mood == "退出":
            print("再见！记得每天记录心情哦！👋")
            return  # 结束生成器
        else:
            response = f"收到'{mood}'，不管怎样，我都陪着你！❤️"

        # yield出回应，同时等待下一个心情
        mood = yield response


# 创建并启动生成器
tracker = mood_tracker()

# 第一次必须用 next() 或 send(None) 启动
welcome = next(tracker)   # 等价于 tracker.send(None)
print(f"记录器启动: {welcome}")

# 发送心情
response = tracker.send("开心")
print(f"收到回应: {response}")

response = tracker.send("难过")
print(f"收到回应: {response}")

response = tracker.send("生气")
print(f"收到回应: {response}")

response = tracker.send("疲惫")
print(f"收到回应: {response}")

response = tracker.send("无聊")
print(f"收到回应: {response}")

# 结束生成器
try:
    tracker.send("退出")
except StopIteration:
    pass

# 关于send()的几个细节
print("""
=== send() 的细节 ===
1. 第一次调用必须用 next(gen) 或 gen.send(None) 启动
2. send(value) 会把value发送给yield表达式，作为yield的返回值
3. send()同时也会推动生成器执行到下一个yield
4. 生成器还有 throw() 和 close() 方法用于异常处理
""")
