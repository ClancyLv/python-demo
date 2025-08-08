"""
折线图示例
需安装pycharts包
"""
from pyecharts.charts import Line
from pyecharts.options import TitleOpts, LegendOpts, ToolboxOpts, VisualMapOpts

# 创建折线图对象
line = Line()
# 添加x轴数据
line.add_xaxis(["中国", "美国", "英国"])
# 添加y轴数据
line.add_yaxis("GDP", [30, 20, 10])
# 设置全局配置项
line.set_global_opts(
    # 标题选项
    title_opts=TitleOpts(title="GDP展示", pos_left="center", pos_bottom="bottom"),
    # 图例选型
    legend_opts=LegendOpts(),
    # 工具箱选型
    toolbox_opts=ToolboxOpts(),
    # 视觉映射选项
    visualmap_opts=VisualMapOpts()
)
# 生成折线图
line.render("line_demo.html")