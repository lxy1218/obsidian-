"""
第4章 流程控制语句 - 练习5：ATM取款机（参考答案）
"""

# 初始余额
balance = 1000.0

# ATM 主循环
while True:
    print("\n===== ATM取款机 =====")
    print("1. 查询余额")
    print("2. 取款")
    print("3. 退出")

    choice = input("请选择操作：")

    if choice == "1":
        # 查询余额
        print(f"💰 当前余额：{balance:.2f} 元")

    elif choice == "2":
        # 取款
        amount = float(input("请输入取款金额："))
        if amount <= 0:
            print("❌ 取款金额必须大于0！")
        elif amount > balance:
            print(f"❌ 余额不足！当前余额：{balance:.2f} 元")
        else:
            balance -= amount
            print(f"✅ 取款成功！取出 {amount:.2f} 元")
            print(f"💰 剩余余额：{balance:.2f} 元")

    elif choice == "3":
        # 退出
        print("👋 感谢使用，再见！")
        break

    else:
        print("❌ 无效选择，请重新输入！")
