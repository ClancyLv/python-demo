"""
柱状图示例
需安装pycharts包
"""
from pyecharts.charts import Bar
from pyecharts.options import LabelOpts

# 柱状图对象
bar = Bar()
# 添加x轴数据
bar.add_xaxis(["中国", "美国", "英国"])
# 添加y轴数据，通过label_opts设置数字显示位置
bar.add_yaxis("GDP", [90, 80, 70], label_opts=LabelOpts(position="right"))
# 反转xy轴
bar.reversal_axis()
# 生成柱状图
bar.render("bar_demo.html")
