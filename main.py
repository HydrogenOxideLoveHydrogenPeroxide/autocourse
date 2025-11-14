from screen import getScreen,isContain,PCImage,cv_load,getButtonPosition,clickButton,getScreenSize
import time,cv2,pyautogui,random
import logging
logging.basicConfig(level=logging.DEBUG,format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

INTERVAL = 5

def isPause(screen):#暂停
    return isContain(screen,PCImage('.tmp/pause.png').cv_load(),0.9)[0]

def isEnd(screen):#结束了
    return isContain(screen,PCImage('.tmp/end.png').cv_load(),0.9)[0]

def isStart(screen):#开始了
    return isContain(screen,PCImage('.tmp/start.png').cv_load(),0.9)[0]

def nextClick(screen):
    #获取子图
    template = cv2.imread('.tmp/red.png', cv2.IMREAD_COLOR)
    position = getButtonPosition(screen,template=template,visualize=False)
    x = position[1][0]
    y = position[1][1]
    w = 50
    h = 48
    pyautogui.moveTo(x+w,y+h,duration=1.5)
    pyautogui.click()
    pyautogui.moveTo(random.randint(0,getScreenSize()[0]),random.randint(0,getScreenSize()[1]),duration=2)

def main():
    count=0
    mod=12
    while True:
        screen = cv_load(getScreen())
        if isPause(screen):
            logger.info('pause occurred,continue...')
            clickButton(screen)
        elif isEnd(screen):
            logger.info('end occurred,next...')
            template = cv2.imread('.tmp/know.png', cv2.IMREAD_COLOR)
            clickButton(screen,template=template)
            nextClick(screen)
        elif isStart(screen):
            logger.info('new lesson occurred,start...')
            template = cv2.imread('.tmp/know.png', cv2.IMREAD_COLOR)
            clickButton(screen,template=template)
        else:
            if count%mod==0:
                logger.info(f'no pause occurred,waiting...')
        time.sleep(INTERVAL)

if __name__=='__main__':
    main()