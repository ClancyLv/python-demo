"""
文件处理相关工具
"""

# 打印文件内容函数
def print_file_info(file_name):
    f = None
    try:
        f = open(file_name, "r", encoding="UTF-8")
        print(f.read())
    except Exception as e:
        print(f"文件出现异常，原因是：{e}")
    finally:
        if f is None:
            return
        f.close()

# 追加文件内容函数
def append_to_file(file_name,data):
    f = open(file_name, "a", encoding="UTF-8")
    f.write(data)
    f.close()