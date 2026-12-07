"""
第7章 面向对象 - 练习17：三种访问权限
知识点：公有属性、保护属性(_)、私有属性(__)

题目描述：
    定义公有/保护/私有属性，从外部访问测试效果。
"""

class Employee:
    """员工类"""
    def __init__(self, name, salary, id_card):
        self.name = name           # 公有属性
        self._salary = salary      # 保护属性（约定）
        self.__id_card = id_card   # 私有属性（名称改编）

    def show_id(self):
        """类内部可以正常访问私有属性"""
        print(f"身份证号（内部访问）: {self.__id_card}")


# 创建员工
emp = Employee("张三", 10000, "110101199001011234")

print("=== 访问权限测试 ===")

# 1. 公有属性：正常访问
print(f"公有属性 name: {emp.name}（正常访问）")

# 2. 保护属性：能访问，但不建议
print(f"保护属性 _salary: {emp._salary}（能访问，但不建议）")

# 3. 私有属性：直接访问会报错
try:
    print(emp.__id_card)
except AttributeError:
    print("私有属性 __id_card: 访问失败！AttributeError")

# 4. 类内部可以正常访问私有属性
emp.show_id()

# 5. 名称改编(Name Mangling)：Python把 __xxx 改成了 _类名__xxx
print(f"强行访问私有属性: {emp._Employee__id_card}（名称改编后的访问方式）")
print("\n💡 提示：私有属性不是绝对安全的，只是"君子协定"")
