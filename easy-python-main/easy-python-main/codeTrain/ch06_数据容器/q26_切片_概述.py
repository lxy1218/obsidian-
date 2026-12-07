"""
第6章 数据容器 - 练习26：切片概述
知识点：字符串切片、提取子串

题目描述：
    用切片从字符串中提取子串，实现邮箱解析：
    给定邮箱: "zhangsan@gmail.com"
    请完成以下操作：
    1. 用 find("@") 找到 @ 的位置
    2. 用切片提取用户名部分（@ 之前）
    3. 用切片提取域名部分（@ 之后）
    4. 用切片提取域名后缀（最后一个 . 之后）
    5. 再解析一个邮箱 "lisi@student.pku.edu.cn" 练习

预期输出示例：
    === 邮箱解析 ===
    完整邮箱: zhangsan@gmail.com
    用户名: zhangsan
    域名: gmail.com
    域名后缀: com

    === 第二个邮箱 ===
    完整邮箱: lisi@student.pku.edu.cn
    用户名: lisi
    域名: student.pku.edu.cn
    域名后缀: cn
"""

# TODO: 你的代码写在这里
