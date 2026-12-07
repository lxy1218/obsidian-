"""
第7章 面向对象 - 练习25：小练习
知识点：类的设计、组合关系、综合应用

题目描述：
    设计一个简单的"图书馆系统"，包含以下类：

    1. Book（图书）类：
       - 属性：title（书名）、author（作者）、isbn（编号）、is_borrowed（是否借出）
       - 方法：__str__ 返回图书信息

    2. User（用户）类：
       - 属性：name（姓名）、borrowed_books（已借图书列表）
       - 方法：borrow(book) 借书、return_book(book) 还书

    3. Library（图书馆）类：
       - 属性：name（馆名）、books（所有图书列表）
       - 方法：add_book(book) 添加图书、show_available() 显示可借图书
       - 方法：lend(book, user) 把书借给用户

预期输出示例：
    === 图书馆系统 ===
    城市图书馆 现有图书:
      《Python编程》 - 作者A [可借]
      《数据结构》 - 作者B [可借]
      《算法导论》 - 作者C [可借]

    张三 借了 《Python编程》
    张三 借了 《数据结构》
    张三 的借书记录: Python编程, 数据结构

    当前可借图书:
      《算法导论》 - 作者C [可借]

    张三 归还了 《Python编程》
    当前可借图书:
      《Python编程》 - 作者A [可借]
      《算法导论》 - 作者C [可借]
"""

# TODO: 你的代码写在这里
