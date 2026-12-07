"""
第10章 模块与包 - 练习13：第三方包
知识点：pip install，第三方包的安装和使用

题目描述：
    第三方包是其他开发者编写的、通过 pip 安装的包。
    请完成以下任务：
    1. 用注释说明 pip 的常用命令：
       - pip install 包名        安装包
       - pip uninstall 包名      卸载包
       - pip list                列出已安装的包
       - pip freeze              以requirements格式列出
       - pip install -r requirements.txt  批量安装
    2. 尝试导入一个标准库模块（如 json），演示导入流程
    3. 用 try-except 尝试导入一个可能没安装的第三方包，
       如果导入失败则提示安装命令

预期输出示例：
    === 第三方包管理 ===

    pip 常用命令：
    pip install requests        # 安装requests包
    pip install requests==2.28  # 安装指定版本
    pip uninstall requests      # 卸载
    pip list                    # 查看已安装
    pip freeze > requirements.txt  # 导出依赖

    尝试导入 json（标准库）: ✅ 成功
    尝试导入 requests（第三方）: ❌ 未安装，请运行 pip install requests
"""

# TODO: 你的代码写在这里
