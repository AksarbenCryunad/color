import os
import cv2 
import numpy as np
from util import draw_shadow_text
from functools import partial

COLUMNS = 800
ROWS = 200
WINDOW_NAME = "RGB color"
TB_HUE = "H"
TB_SATURATION = "S"
TB_VALUE = "V"
IMAGE_PATH = os.path.abspath("./data/thaad.jpg") 
hue = 0
saturation = 0
value = 0

def update_color_value(x, color):
    global hue, saturation, value
    print(f"현재 색상값 {color}은 {x} 입니다.")
    # TODO: update red_value, green_value, blue_value respectively
    if color == TB_HUE:
        hue = x
    elif color == TB_SATURATION:
        saturation = x
    elif color == TB_VALUE:
        value = x
    else:
        print(f"Unexpected value {color} with {x}")
        
img = np.zeros((ROWS, COLUMNS, 3), np.uint8)        
    
cv2.namedWindow(WINDOW_NAME,cv2.WINDOW_NORMAL)
cv2.resizeWindow(WINDOW_NAME, 800, 300)
cv2.createTrackbar(TB_HUE, WINDOW_NAME, 0, 179, 
                   partial(update_color_value, color = TB_HUE)) # trackbar에 red로 생성 RGB컬러를 8비트 256가지 
cv2.createTrackbar(TB_SATURATION, WINDOW_NAME, 0, 255, 
                   partial(update_color_value, color = TB_SATURATION)) # trackbar에 red로 생성 RGB컬러를 8비트 256가지
cv2.createTrackbar(TB_VALUE, WINDOW_NAME, 0, 255, 
                   partial(update_color_value, color = TB_VALUE)) # trackbar에 red로 생성 RGB컬러를 8비트 256가지

img_org = cv2.imread(IMAGE_PATH)
img = img_org.copy()

while True:
    # Convert RGB to HSV
    hsv_img = cv2.cvtColor(img_org, cv2.COLOR_BGR2HSV)
    h, s, v = cv2.split(hsv_img)
    
    h_new = (h + hue) % 179
    s_new = np.clip((s.astype(np.int16) + (saturation - 125)), 0 ,255)
    v_new = np.clip((v.astype(np.int16) + (value - 125)), 0 , 255)
    
    hsv_modified = cv2.merge(
        [h_new.astype(np.uint8), 
         s_new.astype(np.uint8), 
         v_new.astype(np.uint8)])
    
    img = cv2.cvtColor(hsv_modified, cv2.COLOR_HSV2BGR)
    # 텍스트 표시
    draw_shadow_text(img, 30, 60, f"HSV: ({hue}, {saturation}, {value})")
    
    
    cv2.imshow(WINDOW_NAME, img)
    
    if cv2.waitKey(1) & 0xff == 27: # 27: ESC key
        break
    
cv2.destroyAllWindows()

