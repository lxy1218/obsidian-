"""
第5章 函数入门 - 练习20：嵌套调用
知识点：函数可以在内部调用其他函数，实现功能的层层组合

题目描述：
用三个函数互相调用来计算圆柱体积：
1. 定义 circle_area(r)：
   - 计算并返回圆的面积（π × r²）
   - π 取 3.14159
2. 定义 cylinder_volume(r, h)：
   - 在内部调用 circle_area(r) 获取底面积
   - 返回圆柱体积（底面积 × 高）
3. 定义 print_cylinder_info(r, h)：
   - 在内部调用 cylinder_volume(r, h) 获取体积
   - 格式化打印圆柱的参数和计算结果

分别计算两个圆柱的体积：
  - 圆柱A：半径=3, 高=10
  - 圆柱B：半径=5, 高=8

预期输出示例：
📐 圆柱体信息：
  底面半径: 3
  高: 10
  底面积: 28.27
  体积: 282.74

📐 圆柱体信息：
  底面半径: 5
  高: 8
  底面积: 78.54
  体积: 628.32
"""

# TODO: 定义 circle_area(r) 函数

# TODO: 定义 cylinder_volume(r, h) 函数（内部调用 circle_area）

# TODO: 定义 print_cylinder_info(r, h) 函数（内部调用 cylinder_volume）

# TODO: 计算两个圆柱的体积
