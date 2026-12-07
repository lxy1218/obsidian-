"""
第10章 模块与包 - 练习15：创建虚拟环境项目
知识点：venv虚拟环境的创建和使用步骤

题目描述：
    用注释和print说明venv虚拟环境的创建和使用步骤。
"""

import sys

print("=== 虚拟环境（venv） ===\n")

print("📌 什么是虚拟环境？")
print("   虚拟环境是一个独立的、隔离的 Python 环境。")
print("   每个项目可以有自己专属的虚拟环境和依赖包。")
print("   就像每个项目有自己独立的工具箱，互不干扰。")
print()

print("📝 使用步骤：\n")

print("1️⃣  创建虚拟环境")
print("    python -m venv myenv")
print("    # 推荐命名为 .venv 或 venv")
print("    python3 -m venv .venv")
print()

print("2️⃣  激活虚拟环境")
print("    macOS / Linux:")
print("      source myenv/bin/activate")
print("    Windows:")
print("      myenv\\Scripts\\activate")
print("    激活后终端提示符会变成: (myenv) $")
print()

print("3️⃣  安装项目依赖")
print("    pip install requests flask")
print("    pip install -r requirements.txt")
print()

print("4️⃣  导出依赖列表")
print("    pip freeze > requirements.txt")
print("    # 别人拿到你的项目后，一键安装所有依赖")
print()

print("5️⃣  退出虚拟环境")
print("    deactivate")
print()

# 虚拟环境目录结构
print("📂 虚拟环境目录结构：")
print("   myenv/")
print("   ├── bin/ (macOS/Linux) 或 Scripts/ (Windows)")
print("   │   ├── activate        ← 激活脚本")
print("   │   ├── python          ← Python解释器副本")
print("   │   └── pip             ← pip工具")
print("   ├── lib/")
print("   │   └── python3.x/")
print("   │       └── site-packages/  ← 第三方包安装在这里")
print("   ├── include/")
print("   └── pyvenv.cfg          ← 配置文件")
print()

# 检测当前环境
in_venv = sys.prefix != sys.base_prefix
print("💡 当前环境检测：")
print(f"   sys.prefix      = {sys.prefix}")
print(f"   sys.base_prefix = {sys.base_prefix}")
print(f"   是否在虚拟环境中: {'是 ✅' if in_venv else '否 ❌'}")
print()

print("⭐ 最佳实践：")
print("   1. 每个项目都创建独立的虚拟环境")
print("   2. 虚拟环境文件夹常命名为 .venv 或 venv")
print("   3. 将 .venv 加入 .gitignore，不要提交到 git")
print("   4. 用 requirements.txt 记录依赖，方便他人安装")
print("   5. 项目根目录运行: python -m venv .venv && source .venv/bin/activate")
