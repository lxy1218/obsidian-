"""
第7章 面向对象 - 练习25：小练习
知识点：类的设计、组合关系、综合应用

题目描述：
    设计"图书馆系统"的类结构(Book/User/Library)。
"""

class Book:
    """图书"""
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.is_borrowed = False

    def __str__(self):
        status = "已借出" if self.is_borrowed else "可借"
        return f"《{self.title}》 - {self.author} [{status}]"


class User:
    """用户"""
    def __init__(self, name):
        self.name = name
        self.borrowed_books = []

    def borrow(self, book):
        """借书"""
        if book.is_borrowed:
            print(f"《{book.title}》已被借出，无法借阅")
            return
        book.is_borrowed = True
        self.borrowed_books.append(book)
        print(f"{self.name} 借了 《{book.title}》")

    def return_book(self, book):
        """还书"""
        if book in self.borrowed_books:
            book.is_borrowed = False
            self.borrowed_books.remove(book)
            print(f"{self.name} 归还了 《{book.title}》")
        else:
            print(f"{self.name} 没有借过 《{book.title}》")

    def show_borrowed(self):
        """显示借书记录"""
        if self.borrowed_books:
            names = ", ".join(b.title for b in self.borrowed_books)
            print(f"{self.name} 的借书记录: {names}")
        else:
            print(f"{self.name} 没有借书")


class Library:
    """图书馆"""
    def __init__(self, name):
        self.name = name
        self.books = []

    def add_book(self, book):
        """添加图书"""
        self.books.append(book)

    def show_available(self):
        """显示可借图书"""
        available = [b for b in self.books if not b.is_borrowed]
        if available:
            print("当前可借图书:")
            for book in available:
                print(f"  {book}")
        else:
            print("暂无可借图书")

    def show_all(self):
        """显示所有图书"""
        print(f"{self.name} 现有图书:")
        for book in self.books:
            print(f"  {book}")

    def lend(self, book, user):
        """把书借给用户"""
        if book in self.books:
            user.borrow(book)
        else:
            print(f"本馆没有 《{book.title}》")


# === 测试 ===
print("=== 图书馆系统 ===")

# 创建图书
b1 = Book("Python编程", "作者A", "ISBN-001")
b2 = Book("数据结构", "作者B", "ISBN-002")
b3 = Book("算法导论", "作者C", "ISBN-003")

# 创建图书馆并添加图书
lib = Library("城市图书馆")
lib.add_book(b1)
lib.add_book(b2)
lib.add_book(b3)
lib.show_all()

# 创建用户并借书
print()
user = User("张三")
lib.lend(b1, user)
lib.lend(b2, user)
user.show_borrowed()

# 查看当前可借
print()
lib.show_available()

# 还书
print()
user.return_book(b1)
lib.show_available()
