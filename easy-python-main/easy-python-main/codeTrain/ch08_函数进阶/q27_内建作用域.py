"""
第8章 函数进阶 - 练习27：内建作用域
知识点：重新定义 print 变量名遮蔽内建函数，理解 LEGB 规则

题目描述：
    Python 查找变量的顺序是 LEGB：
    Local → Enclosing → Global → Built-in

    1. 正常使用内建函数 print() 和 len()
    2. 演示变量名遮蔽：
       - 定义变量 print = "我是字符串，不是函数"
       - 尝试用 print() 调用（会报 TypeError）
       - 用 try-except 捕获错误
       - 用 del print 恢复
    3. 演示 LEGB 查找顺序：
       - 定义全局变量 x = "全局"
       - 定义 outer()，内部 x = "外层"
       - 定义 inner()，内部 x = "局部"
       - 在 inner 中打印 x，观察输出的是 "局部"
    4. 用 builtins 模块查看内建作用域中有哪些名字

预期输出示例：
    === 正常使用内建函数 ===
    Hello!
    长度: 5
    === 变量名遮蔽 ===
    print 被遮蔽了: TypeError!
    恢复后: print 又能用了!
    === LEGB 顺序 ===
    inner 中 x = 局部
    outer 中 x = 外层
    全局 x = 全局
    === 内建作用域 ===
    部分内建名字: ['print', 'len', 'range', 'int', 'str']
"""

# TODO: 你的代码写在这里
