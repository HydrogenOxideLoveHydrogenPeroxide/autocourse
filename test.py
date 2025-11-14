import os
if 'DISPLAY' not in os.environ:# 如果 DISPLAY 环境变量未设置，尝试设置默认值
    # 尝试常见的 DISPLAY 值
    os.environ['DISPLAY'] = ':0'
from main import nextClick
from screen import getScreen,cv_load
nextClick(cv_load(getScreen()))