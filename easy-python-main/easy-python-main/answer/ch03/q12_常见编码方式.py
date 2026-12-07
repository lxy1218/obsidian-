"""
第3章 Python核心基础 - 练习12：常见编码方式（参考答案）
"""

# 定义字符串
text = "你好Python"

print("===== 编码实验 =====")
print(f"原始字符串：{text}")

# 用UTF-8编码
utf8_bytes = text.encode('utf-8')
print("--- UTF-8编码 ---")
print(f"字节内容：{utf8_bytes}")
print(f"字节长度：{len(utf8_bytes)}字节")

# 用GBK编码
gbk_bytes = text.encode('gbk')
print("--- GBK编码 ---")
print(f"字节内容：{gbk_bytes}")
print(f"字节长度：{len(gbk_bytes)}字节")

# 对比中文和英文字符的编码字节数
print("--- 对比 ---")
cn_char = "你"
en_char = "P"
print(f"中文'{cn_char}'在UTF-8中占{len(cn_char.encode('utf-8'))}字节，在GBK中占{len(cn_char.encode('gbk'))}字节")
print(f"英文'{en_char}'在两种编码中都占{len(en_char.encode('utf-8'))}字节")

# 用decode还原字符串
print("--- 解码还原 ---")
print(f"UTF-8解码：{utf8_bytes.decode('utf-8')}")
print(f"GBK解码：{gbk_bytes.decode('gbk')}")
