## 一、Python 基础
1.# 数据类型和变量
	r'等转义字符记录
2.# 字符串和编码
	计算字符串使用多少长度使用len()方法
3.格式化
(1)字符串格式化:
(2)format方法:
```
print('Hello, {0}, 成绩提升了 {1:.1f}%'.format('小明', 17.125))#{0}代表占据的{0}号位.{1}代表占据的{1}号位置,使用:分割.并且f也是代表几位
```

(3)### f-string方法
```
小明的成绩从去年的72分提升到了今年的85分，请计算小明成绩提升的百分点，并用字符串格式化显示出`'xx.x%'`，只保留小数点后1位：
last_year_score=72  
this_year_score=85  
percent_point = (this_year_score-last_year_score)/last_year_score *100  
print(f'{percent_point:.1f}%')
```

4.# 使用list和tuple
```
list是一种有序的集合，可以随时添加和删除其中的元素。
list是一个可变的有序表，所以，可以往list中追加元素到末尾：可以使用append、insert、pop等各自的方法
```
5.#使用tuple元祖
记住一些元祖的使用技巧
6.#if 和else 等条件语句//
记住 if else判断语句与 elif/else等等 也注意pass 的语句//模式匹配
```
score = 'B'

match score:
    case 'A':
        print('score is A.')
    case 'B':
        print('score is B.')
    case 'C':
        print('score is C.')
    case _: # _表示匹配到其他任何情况
        print('score is ???.')

```
7.循环
(1)循环分为for 循环和while 循环
	注意使用方式与方法
8.使用dict和set
	✅ 不可变对象：int、float、bool、str、tuple、frozenset
	✅ 可变对象：list、dict、set
元组 tuple 本身不可变，**但元组里面如果存放可变对象，内部可变对象可以修改**。
9.函数:
（1）调用函数
（2）定义函数
	默认参数、可变参数、关键字参数
```
	def power(x, n):  
    return x ** n  
print(power(3,2))#定义的参数
```
```
def power(x, n=2):  
    return x ** n  
print(power(3))#这里n定义了默认参数2 

``` **parameter 接受的永远是字典
 