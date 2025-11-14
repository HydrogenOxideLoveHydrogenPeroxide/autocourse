"""
屏幕截图和识别模块
提供屏幕截图、OCR文字识别、图像识别等功能
"""
import os,cv2
if 'DISPLAY' not in os.environ:# 如果 DISPLAY 环境变量未设置，尝试设置默认值
    # 尝试常见的 DISPLAY 值
    os.environ['DISPLAY'] = ':0'
import pyautogui,random
from PIL import Image
import numpy as np
import logging
logging.basicConfig(level=logging.INFO,format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class PCImage:
    def __init__(self,path:str):
        self.path = path
    
    def cv_load(self):
        return cv2.imread(self.path, cv2.IMREAD_COLOR)

def cv_load(image):
    return cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)

def getScreen():
    screen=pyautogui.screenshot()
    screen.save('pic/screen.png')
    return screen

def isContain(screen,template,threshold=0.5):#检查图片包含
    """使用OpenCV模板匹配"""
    try:
        # 执行模板匹配
        result = cv2.matchTemplate(screen, template, cv2.TM_CCOEFF_NORMED)
        min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)
        
        # 设置匹配阈值
        return (max_val >= threshold, max_loc, min_loc, template.shape)
        
    except Exception as e:
        print(f"检测失败: {e}")
        return (False, 0, None, None, None)

def visualizeMatch(screen, template, match_result, save_path=None):
    """
    可视化模板匹配结果
    Args:
        screen: 屏幕图像
        template: 模板图像
        match_result: isContain返回的结果 (is_match, max_val, max_loc, min_loc, template_shape)
        save_path: 保存路径，如果为None则显示窗口
    """
    is_match, max_val, max_loc, min_loc, template_shape = match_result
    
    # 复制图像用于绘制
    vis_image = screen.copy()
    
    if is_match and max_loc is not None and template_shape is not None:
        # 获取模板尺寸
        h, w = template_shape[:2]
        
        # 在最佳匹配位置绘制矩形框
        top_left = max_loc
        bottom_right = (top_left[0] + w, top_left[1] + h)
        
        # 绘制绿色矩形框
        cv2.rectangle(vis_image, top_left, bottom_right, (0, 255, 0), 2)
        
        # 在矩形框上方显示匹配度
        label = f'Match: {max_val:.2%}'
        label_size, _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)
        label_x = top_left[0]
        label_y = top_left[1] - 10 if top_left[1] - 10 > 0 else top_left[1] + 30
        
        # 绘制文字背景
        cv2.rectangle(vis_image, 
                     (label_x, label_y - label_size[1] - 5),
                     (label_x + label_size[0], label_y + 5),
                     (0, 255, 0), -1)
        
        # 绘制文字
        cv2.putText(vis_image, label, (label_x, label_y),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 2)
        
        print(f"找到匹配！位置: {max_loc}, 匹配度: {max_val:.2%}")
    else:
        # 未找到匹配时显示提示
        h, w = screen.shape[:2]
        text = f'No Match (threshold: {max_val:.2%})'
        text_size, _ = cv2.getTextSize(text, cv2.FONT_HERSHEY_SIMPLEX, 1, 2)
        text_x = (w - text_size[0]) // 2
        text_y = h // 2
        cv2.putText(vis_image, text, (text_x, text_y),
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
        print(f"未找到匹配，当前最高匹配度: {max_val:.2%}")
    
    if save_path:
        cv2.imwrite(save_path, vis_image)
        print(f"可视化结果已保存到: {save_path}")
    else:
        # 显示窗口（如果DISPLAY可用）
        try:
            cv2.imshow('Match Result', vis_image)
            print("按任意键关闭窗口...")
            cv2.waitKey(0)
            cv2.destroyAllWindows()
        except Exception as e:
            print(f"无法显示窗口: {e}")
            print("尝试保存到 .tmp/visualization.png")
            cv2.imwrite('.tmp/visualization.png', vis_image)
            print("可视化结果已保存到: .tmp/visualization.png")
    
    return vis_image

def getButtonPosition(screen,template=None, visualize=False):
    """
    获取按钮位置
    Args:
        screen: 屏幕图像
        visualize: 是否可视化识别结果
    Returns:
        (is_match, max_loc, min_loc, template_shape)
    """
    if template is None:
        template = cv2.imread('.tmp/continue.png', cv2.IMREAD_COLOR)
    if template is None:
        print("错误: 无法加载模板图像 .tmp/continue.png")
        return (False, None, None, None)
    
    match_result = isContain(screen, template)
    
    # 可视化识别结果
    if visualize:
        visualizeMatch(screen, template, match_result)
    
    return match_result

def clickButton(screen,template=None):
    position = getButtonPosition(screen,template=template)
    result = position[0]
    max_loc = position[1]
    template_shape = position[3]
    h, w = template_shape[:2]
        
    # 在最佳匹配位置绘制矩形框
    top_left = max_loc
    center = (top_left[0] + w//2, top_left[1] + h//2)
    if result:
        logger.info(f'click button at {center},position:{position}')
        pyautogui.moveTo(center[0],center[1],duration=1.5)
        pyautogui.click()
        pyautogui.moveTo(random.randint(0,getScreenSize()[0]),random.randint(0,getScreenSize()[1]),duration=2)

def getScreenSize():
    return pyautogui.size()

if __name__=='__main__':
    print(getScreenSize())
    ScreenPic = PCImage('.tmp/screen.png').cv_load()
    print(f"ScreenPic的尺寸是：{ScreenPic.shape}")