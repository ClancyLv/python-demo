"""
带有时间线的柱状图示例
需安装pycharts包
"""
from pyecharts.charts import Bar, Timeline
from pyecharts.globals import ThemeType
from pyecharts.options import LabelOpts

# 柱状图对象
bar1 = Bar()
# 添加x轴数据
bar1.add_xaxis(["中国", "美国", "英国"])
# 添加y轴数据，通过label_opts设置数字显示位置
bar1.add_yaxis("GDP", [10, 50, 40], label_opts=LabelOpts(position="right"))
# 反转xy轴
bar1.reversal_axis()

# 柱状图对象
bar2 = Bar()
# 添加x轴数据
bar2.add_xaxis(["中国", "美国", "英国"])
# 添加y轴数据，通过label_opts设置数字显示位置
bar2.add_yaxis("GDP", [50, 60, 45], label_opts=LabelOpts(position="right"))
# 反转xy轴
bar2.reversal_axis()

# 柱状图对象
bar3 = Bar()
# 添加x轴数据
bar3.add_xaxis(["中国", "美国", "英国"])
# 添加y轴数据，通过label_opts设置数字显示位置
bar3.add_yaxis("GDP", [80, 65, 50], label_opts=LabelOpts(position="right"))
# 反转xy轴
bar3.reversal_axis()

# 时间线对象
timeline = Timeline()
# 设置主题
timeline.theme = ThemeType.LIGHT
# 在时间线内添加柱状图对象
timeline.add(bar1, "2023年")
timeline.add(bar2, "2024年")
timeline.add(bar3, "2025年")
# 设置自动播放
timeline.add_schema(
    # 自动播放时间间隔 单位：毫秒
    play_interval=1000,
    # 是否自动播放
    is_auto_play=True,
    # 是否循环自动播放
    is_loop_play=True,
    # 是否在自动播放时显示时间线
    is_timeline_show=True
)

# 生成时间线柱状图
timeline.render("bar_timeline_demo.html")