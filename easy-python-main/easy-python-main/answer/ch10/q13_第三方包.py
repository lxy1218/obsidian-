"""
第10章 模块与包 - 练习13：第三方包
知识点：pip install，第三方包的安装和使用

题目描述：
    用代码注释说明pip install的使用方法，并尝试导入一个标准库演示流程。
"""

print("=== 第三方包管理 ===\n")

# ==================== pip 常用命令 ====================
print("📦 pip 常用命令：")
print("   pip install requests          # 安装最新版")
print("   pip install requests==2.28    # 安装指定版本")
print("   pip install requests>=2.0     # 安装最低版本")
print("   pip install --upgrade requests # 升级已安装的包")
print("   pip uninstall requests        # 卸载包")
print("   pip list                      # 查看已安装的所有包")
print("   pip show requests             # 查看某个包的详细信息")
print("   pip freeze                    # 以 requirements 格式列出")
print("   pip freeze > requirements.txt # 导出依赖到文件")
print("   pip install -r requirements.txt  # 从文件批量安装")
print()

# ==================== 常用第三方包推荐 ====================
print("🌟 常用第三方包：")
packages = [
    ("requests", "HTTP请求库，最友好的网络请求工具"),
    ("flask", "轻量级Web框架"),
    ("django", "全功能Web框架"),
    ("numpy", "数值计算，科学计算基础"),
    ("pandas", "数据分析利器"),
    ("matplotlib", "数据可视化、画图"),
    ("pillow", "图像处理"),
    ("pytest", "单元测试框架"),
]
for name, desc in packages:
    print(f"   {name:15s} - {desc}")
print()

# ==================== 演示导入流程 ====================
print("💡 演示：导入标准库模块 json")
import json
data = {"name": "小明", "age": 18, "hobby": "编程"}
json_str = json.dumps(data, ensure_ascii=False, indent=2)
print(f"   json.dumps() 结果:\n{json_str}")
print()

# 尝试导入第三方包
print("💡 尝试导入第三方包：")

third_party_packages = ["requests", "numpy", "flask"]
for pkg_name in third_party_packages:
    try:
        pkg = __import__(pkg_name)
        version = getattr(pkg, "__version__", "未知")
        print(f"   import {pkg_name}: ✅ 已安装（版本 {version}）")
    except ImportError:
        print(f"   import {pkg_name}: ❌ 未安装 → pip install {pkg_name}")

print()
print("💡 完整的安装使用流程：")
print("   1. 在终端运行: pip install requests")
print("   2. 在代码中: import requests")
print("   3. 使用: r = requests.get('https://api.github.com')")
print("   4. 查看结果: print(r.status_code)  # 200")
