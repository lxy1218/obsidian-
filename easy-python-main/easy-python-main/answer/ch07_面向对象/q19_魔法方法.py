"""
第7章 面向对象 - 练习19：魔法方法
知识点：__str__、__repr__、__len__、__eq__

题目描述：
    实现魔法方法，让自定义对象支持print/len/==等操作。
"""

class BookShelf:
    """书架类"""
    def __init__(self, name, books=None):
        self.name = name
        self.books = books if books is not None else []

    def __str__(self):
        """print()时调用，给用户看的"""
        return f"{self.name}（共{len(self.books)}本书）"

    def __repr__(self):
        """调试时调用，给程序员看的"""
        return f"BookShelf('{self.name}', {self.books})"

    def __len__(self):
        """len()时调用"""
        return len(self.books)

    def __eq__(self, other):
        """== 比较时调用"""
        if not isinstance(other, BookShelf):
            return False
        return sorted(self.books) == sorted(other.books)


# 测试
print("=== 魔法方法测试 ===")

shelf1 = BookShelf("我的书架", ["Python入门", "数据结构", "算法导论"])
shelf2 = BookShelf("你的书架", ["Python入门", "数据结构", "算法导论"])
shelf3 = BookShelf("他的书架", ["Java入门"])

# __str__: print() 自动调用
print(f"str:  {shelf1}")

# __repr__: 调试信息
print(f"repr: {repr(shelf1)}")

# __len__: len() 自动调用
print(f"len:  {len(shelf1)}")

# __eq__: == 自动调用
print(f"书架1 == 书架2? {shelf1 == shelf2}")
print(f"书架1 == 书架3? {shelf1 == shelf3}")
