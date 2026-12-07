"""
第6章 数据容器 - 练习23：字符串常用方法
知识点：split、join、replace、strip、upper、lower、find

题目描述：
    用字符串方法处理"脏数据"：
    原始数据: "  张三,  男 , 18 ,  beijing  , zhangsan@Email.COM  "
    请完成以下清洗操作：
    1. strip()：去除首尾空格
    2. split(",")：按逗号分割成列表
    3. 对每个字段再 strip() 去除多余空格
    4. lower()：将邮箱转为小写
    5. upper()：将城市转为大写
    6. replace()：将"男"替换为"Male"
    7. find()：查找"@"在邮箱中的位置
    8. join()：将清洗后的数据用" | "连接

预期输出示例：
    === 原始数据 ===
      张三,  男 , 18 ,  beijing  , zhangsan@Email.COM

    === 清洗过程 ===
    去除首尾空格: 张三,  男 , 18 ,  beijing  , zhangsan@Email.COM
    分割后: ['张三', '男', '18', 'beijing', 'zhangsan@email.com']
    城市大写: BEIJING
    性别替换: Male
    @的位置: 8

    === 清洗结果 ===
    张三 | Male | 18 | BEIJING | zhangsan@email.com
"""

# TODO: 你的代码写在这里
