"""
第10章 模块与包 - 练习15：创建虚拟环境项目
知识点：venv虚拟环境的创建和使用

题目描述：
    虚拟环境是Python的"隔离沙箱"，每个项目可以有独立的包环境。
    请用 print 和注释完成以下说明：

    1. 虚拟环境的概念和好处
    2. 创建虚拟环境的步骤：
       - python -m venv myenv        创建虚拟环境
       - source myenv/bin/activate   激活（macOS/Linux）
       - myenv\Scripts\activate      激活（Windows）
       - deactivate                  退出虚拟环境
    3. 虚拟环境中安装包
    4. 用 sys 模块展示如何判断当前是否在虚拟环境中

预期输出示例：
    === 虚拟环境(venv) ===

    创建虚拟环境的步骤：
    1️⃣ python -m venv myenv          # 创建名为myenv的虚拟环境
    2️⃣ source myenv/bin/activate     # 激活（macOS/Linux）
    3️⃣ pip install requests          # 在虚拟环境中安装包
    4️⃣ deactivate                    # 退出虚拟环境

    当前是否在虚拟环境中: True/False
    Python路径: ...
"""

# TODO: 你的代码写在这里
