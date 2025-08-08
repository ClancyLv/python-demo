"""
字符串相关工具
"""

# 字符串反转函数
def str_reverse(s):
    return s[::-1]

# 字符串切片函数
def substr(s, x, y):
    return s[x:y]

if __name__ == "__main__":
    print(str_reverse("hello"))
    print(substr("hello", 1, 3))