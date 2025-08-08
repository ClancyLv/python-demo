"""
演示mysql基础操作
需安装pymysql包
"""
from pymysql import Connection

conn = None
try:
    # 构建Mysql数据库链接
    conn = Connection(
        # 主机名
        host="localhost",
        # 端口
        port=3306,
        # 使用的数据库
        database="clancy_core_dev",
        # 用户名
        user="root",
        # 密码
        password="123456",
        # 设置自动提交（在插入数据时不在需要通过conn.commit()进行确认）
        autocommit=True
    )

    # 打印mysql版本
    print(conn.get_server_info())

    # 获取游标对象
    cursor = conn.cursor()

    # 使用游标对象执行创建sql
    cursor.execute("create table test(id bigint primary key auto_increment comment '主键id', name varchar(16) not null comment '名称')")

    # 使用游标对象执行插入数据sql（注意：如果没有开启自动确认autocommit，则需要手动执行conn.commit()进行确认）
    cursor.execute("insert into test(name) values('张三'), ('李四')")

    # 使用游标对象执行查询sql
    cursor.execute("select * from test")
    # 获取查询执行结果
    results: tuple[tuple: int, str] = cursor.fetchall()
    for row in results:
        print(row)

except Exception as e:
    print(f"数据库链接异常：{e}")
finally:
    # 关闭链接
    if conn is not None:
        conn.close()

