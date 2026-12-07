"""
第5章 函数入门 - 练习8：关键字参数（参考答案）
"""


def send_email(to, subject, body):
    """模拟发送邮件"""
    print("===== 邮件 =====")
    print(f"收件人: {to}")
    print(f"主  题: {subject}")
    print(f"正  文: {body}")
    print("================\n")


# 1. 位置参数方式
send_email("alice@example.com", "下午开会通知", "请大家3点到会议室集合")

# 2. 关键字参数方式（故意打乱顺序，照样正确！）
send_email(body="明天带上笔记本电脑", to="bob@example.com", subject="出差准备")

# 3. 混合方式（位置参数在前，关键字参数在后）
send_email("charlie@example.com", subject="周报提醒", body="请在周五前提交周报")
