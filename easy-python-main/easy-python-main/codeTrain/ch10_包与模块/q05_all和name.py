"""
第10章 模块与包 - 练习5：__all__和__name__
知识点：__all__控制导出，__name__=="__main__"判断运行方式

题目描述：
    1. 在同目录下创建一个 demo_module.py 模块：
       - 定义 public_func1()、public_func2()、_private_func() 三个函数
       - 定义 __all__ = ["public_func1", "public_func2"]
       - 使用 if __name__ == "__main__": 写测试代码

    2. 在本文件中：
       - 演示 from demo_module import * 只能导入 __all__ 中列出的函数
       - 打印本文件的 __name__，验证主程序的 __name__ 是 "__main__"

    知识点说明：
    - __all__: 控制 from xxx import * 时导出哪些名称
    - __name__: 当模块被直接运行时为"__main__"，被导入时为模块名

预期输出示例：
    === __all__ 和 __name__ ===

    本文件的 __name__ = __main__
    （当模块被直接运行时，__name__就是"__main__"）

    导入 demo_module 后：
    public_func1() 可以使用 ✅
    public_func2() 可以使用 ✅
    _private_func() 不在 __all__ 中，import * 无法导入
"""

# TODO: 先创建 demo_module.py，然后在这里导入并测试
