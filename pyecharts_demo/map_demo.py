"""
地图示例
需安装pycharts包
"""
from pyecharts.charts import Map
from pyecharts.options import VisualMapOpts, TitleOpts

# 地图对象
map = Map()
# 地图数据
data = [
    ("北京市", 99),
    ("上海市", 199),
    ("湖南省", 299),
    ("台湾省", 399),
    ("广东省", 499),
]
# 添加数据到地图
map.add("全国地图", data, "china")
# 设置全局选项
map.set_global_opts(
    # 标题选项
    title_opts=TitleOpts(title="全国地图展示", pos_left="center", pos_bottom="bottom"),
    # 地图选项
    visualmap_opts=VisualMapOpts(
        is_show=True,
        # 自定义分段
        is_piecewise=True,
        # 分段
        pieces=[
            {"min": 1, "max": 9, "label": "1-9", "color": "#CCFFFF"},
            {"min": 10, "max": 99, "label": "10-99", "color": "#FFFF99"},
            {"min": 100, "max": 999, "label": "100-999", "color": "#FF9966"},
            {"min": 1000, "max": 9999, "label": "1000-9999", "color": "#CC3333"},
        ]
    )
)
# 生成地图
map.render("map_demo.html")
