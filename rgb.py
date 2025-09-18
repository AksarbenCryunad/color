import cv2 
import numpy as np
from functools import partial

WINDOW_NAME = "RGB color"
TB_RED = "R"
TB_GREEN = "G"
TB_BLUE = "B"

red_value = 0
green_value = 0
blue_value = 0

def update_color_value(x, color):
    global red_value, green_value, blue_value
    print(f"현재 색상값 {color}은 {x} 입니다.")
    # TODO: update red_value, green_value, blue_value respectively
    if color == TB_RED:
        red_value = x
    elif color == TB_GREEN:
        green_value = x
    elif color == TB_BLUE:
        blue_value = x
    else:
        print(f"Unexpected value {color} with {x}")    
    
cv2.namedWindow(WINDOW_NAME)
cv2.createTrackbar(TB_RED, WINDOW_NAME, 0, 255, 
                   partial(update_color_value, color = TB_RED)) # trackbar에 red로 생성 RGB컬러를 8비트 256가지 
cv2.createTrackbar(TB_GREEN, WINDOW_NAME, 0, 255, 
                   partial(update_color_value, color = TB_GREEN)) # trackbar에 red로 생성 RGB컬러를 8비트 256가지
cv2.createTrackbar(TB_BLUE, WINDOW_NAME, 0, 255, 
                   partial(update_color_value, color = TB_BLUE)) # trackbar에 red로 생성 RGB컬러를 8비트 256가지


img = np.zeros((200, 800, 3), np.uint8)
while True:
    img[:,:,:] = [blue_value, green_value, red_value] # OpenCV는 BGR 순서
    
    # 텍스트 표시
    text_rgb = f"RGB: ({red_value}, {green_value}, {blue_value})"
    
    # 텍스트 배경 처리용 (검정테두리)
    cv2.putText(img, text_rgb, (30,60), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,0), 3)
    cv2.putText(img, text_rgb, (30,60), cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,255), 1)
        
    cv2.imshow(WINDOW_NAME, img)
    
    if cv2.waitKey(1) & 0xff == 27: # 27: ESC key
        break
    
cv2.destroyAllWindows()