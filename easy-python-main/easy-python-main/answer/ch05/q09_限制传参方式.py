"""
第5章 函数入门 - 练习9：限制传参方式（参考答案）
"""


def create_user(name, /, age, *, email):
    """
    创建用户信息
    name: 仅位置参数（/ 之前）
    age: 普通参数（位置或关键字均可）
    email: 仅关键字参数（* 之后）
    """
    print(f"用户: {name}, 年龄: {age}, 邮箱: {email}")


# ✓ 正确调用
create_user("张三", 25, email="zhangsan@qq.com")
create_user("李四", age=30, email="lisi@qq.com")

# ✗ 以下调用会报错（取消注释可验证）
# create_user(name="王五", age=28, email="w@qq.com")  # TypeError: name 不能用关键字传
# create_user("赵六", 22, "zhao@qq.com")               # TypeError: email 必须用关键字传
