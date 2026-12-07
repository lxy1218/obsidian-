"""
第5章 函数入门 - 练习11：可变参数
知识点：*args 接收任意数量的位置参数，**kwargs 接收任意数量的关键字参数

题目描述：
定义一个"点菜系统"函数 order_food(table_no, *dishes, **options)：
- table_no：桌号（普通参数）
- *dishes：可以点任意数量的菜名
- **options：可以传入额外配置，如 spicy="微辣", note="不要香菜"

函数打印点餐详情。

预期输出示例：
🍽️ 3号桌 点餐单：
  1. 宫保鸡丁
  2. 麻婆豆腐
  3. 清炒时蔬
📝 备注信息：
  - spicy: 中辣
  - note: 不要香菜

🍽️ 5号桌 点餐单：
  1. 红烧肉
  2. 酸菜鱼
📝 无额外备注
"""

# TODO: 定义 order_food(table_no, *dishes, **options) 函数

# TODO: 调用函数点菜（传不同数量的菜和配置）
