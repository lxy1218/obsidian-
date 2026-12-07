"""
第5章 函数入门 - 练习24：综合题（参考答案）
"""

# 全局列表存储联系人
contacts = []


def show_menu():
    """显示菜单"""
    print("=============================")
    print("    📒 迷你通讯录")
    print("=============================")
    print("  1. 添加联系人")
    print("  2. 搜索联系人")
    print("  3. 删除联系人")
    print("  4. 显示所有联系人")
    print("  5. 退出")
    print("=============================")


def add_contact(name, phone):
    """添加联系人"""
    contact = f"{name} - {phone}"
    contacts.append(contact)   # 列表的 append 不需要 global（没有重新赋值）
    print(f"✅ 已添加联系人：{contact}")


def search_contact(name):
    """按姓名搜索联系人"""
    found = []
    for contact in contacts:
        # 提取联系人姓名部分进行匹配
        contact_name = contact.split(" - ")[0]
        if name in contact_name:
            found.append(contact)

    if found:
        print(f"🔍 找到 {len(found)} 个匹配结果：")
        for i, contact in enumerate(found, 1):
            print(f"  {i}. {contact}")
    else:
        print(f"❌ 未找到包含 \"{name}\" 的联系人")


def delete_contact(name):
    """删除联系人"""
    for contact in contacts:
        contact_name = contact.split(" - ")[0]
        if contact_name == name:
            contacts.remove(contact)
            print(f"🗑️ 已删除联系人：{contact}")
            return
    print(f"❌ 未找到联系人：{name}")


def show_all():
    """显示所有联系人"""
    if not contacts:
        print("📋 通讯录为空，快去添加联系人吧！")
        return
    print(f"📋 所有联系人（共{len(contacts)}人）：")
    for i, contact in enumerate(contacts, 1):
        print(f"  {i}. {contact}")


def run():
    """主循环函数"""
    show_menu()
    while True:
        print()
        choice = input("请选择操作 (1-5): ")

        if choice == "1":
            name = input("请输入姓名: ")
            phone = input("请输入电话: ")
            add_contact(name, phone)

        elif choice == "2":
            name = input("请输入要搜索的姓名: ")
            search_contact(name)

        elif choice == "3":
            name = input("请输入要删除的姓名: ")
            delete_contact(name)

        elif choice == "4":
            show_all()

        elif choice == "5":
            print("👋 再见！")
            break

        else:
            print("⚠️ 无效选择，请输入 1-5")


# 启动程序
run()
