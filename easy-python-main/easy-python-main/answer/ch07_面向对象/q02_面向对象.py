"""
第7章 面向对象 - 练习2：面向对象
知识点：面向过程 vs 面向对象的编程思想

题目描述：
    以"洗衣服"为例，对比两种编程思路。
"""

# ============ 面向过程 ============
def find_dirty_clothes():
    print("第1步：找到脏衣服")

def put_in_basin():
    print("第2步：放进盆里")

def add_water_and_soap():
    print("第3步：加水加洗衣液")

def scrub():
    print("第4步：搓洗")

def wring():
    print("第5步：拧干")


def hang_dry():
    print("第6步：晾晒")

print("=== 面向过程：洗衣服 ===")
find_dirty_clothes()
put_in_basin()
add_water_and_soap()
scrub()
wring()
hang_dry()

# ============ 面向对象 ============
class WashingMachine:
    """洗衣机类"""
    def __init__(self, brand):
        self.brand = brand

    def put_clothes(self):
        print("正在放入衣服...")

    def add_water(self):
        print("正在加水加洗衣液...")

    def wash(self):
        print("正在洗涤（转转转）...")

    def spin_dry(self):
        print("正在脱水...")

    def finish(self):
        print("洗完啦！请取出衣服晾晒~")

    def start(self):
        """一键洗衣"""
        print(f"\n{self.brand}洗衣机 开始工作！")
        self.put_clothes()
        self.add_water()
        self.wash()
        self.spin_dry()
        self.finish()

print("\n=== 面向对象：洗衣服 ===")
my_washer = WashingMachine("海尔")
my_washer.start()

print("\n💡 面向过程：关注步骤，亲力亲为")
print("💡 面向对象：找个对象（洗衣机），让它帮你干活！")
