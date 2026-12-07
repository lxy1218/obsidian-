"""
第6章 数据容器 - 练习45：综合题
知识点：列表+字典实现班级通讯录系统
"""

# ========== 初始化通讯录 ==========
contacts = [
    {"姓名": "张三", "年龄": 18, "手机": "13800001111", "城市": "北京"},
    {"姓名": "李四", "年龄": 20, "手机": "13800002222", "城市": "上海"},
    {"姓名": "王五", "年龄": 19, "手机": "13800003333", "城市": "北京"},
]


def show_all(contact_list):
    """显示所有联系人"""
    for person in contact_list:
        print(f"姓名: {person['姓名']}, 年龄: {person['年龄']}, "
              f"手机: {person['手机']}, 城市: {person['城市']}")


def find_by_name(contact_list, name):
    """按姓名查找"""
    for person in contact_list:
        if person["姓名"] == name:
            return person
    return None


def add_contact(contact_list, name, age, phone, city):
    """添加联系人"""
    contact_list.append({
        "姓名": name, "年龄": age, "手机": phone, "城市": city
    })
    print(f"添加成功: {name}")


def delete_contact(contact_list, name):
    """按姓名删除"""
    person = find_by_name(contact_list, name)
    if person:
        contact_list.remove(person)
        print(f"已删除: {name}")
    else:
        print(f"未找到: {name}")


def update_phone(contact_list, name, new_phone):
    """修改手机号"""
    person = find_by_name(contact_list, name)
    if person:
        person["手机"] = new_phone
        print(f"{name}的手机号已更新为: {new_phone}")
    else:
        print(f"未找到: {name}")


def sort_by_age(contact_list):
    """按年龄排序"""
    return sorted(contact_list, key=lambda x: x["年龄"])


def city_stats(contact_list):
    """统计各城市学生人数"""
    stats = {}
    for person in contact_list:
        city = person["城市"]
        stats[city] = stats.get(city, 0) + 1
    return stats


# ========== 测试各功能 ==========

# 显示初始通讯录
print("=== 初始通讯录 ===")
show_all(contacts)

# 添加学生
print("\n=== 添加学生 ===")
add_contact(contacts, "赵六", 19, "13800004444", "广州")

# 查询学生
print("\n=== 查询学生 ===")
result = find_by_name(contacts, "李四")
if result:
    print(f"找到: 姓名: {result['姓名']}, 年龄: {result['年龄']}, "
          f"手机: {result['手机']}, 城市: {result['城市']}")

# 修改手机号
print("\n=== 修改手机号 ===")
update_phone(contacts, "张三", "13900001111")

# 删除学生
print("\n=== 删除学生 ===")
delete_contact(contacts, "王五")

# 按年龄排序
print("\n=== 按年龄排序 ===")
sorted_contacts = sort_by_age(contacts)
display = " → ".join([f"{p['姓名']} ({p['年龄']}岁)" for p in sorted_contacts])
print(display)

# 城市统计
print("\n=== 城市统计 ===")
stats = city_stats(contacts)
for city, count in stats.items():
    print(f"{city}: {count}人")

# 最终通讯录
print("\n=== 最终通讯录 ===")
show_all(contacts)
