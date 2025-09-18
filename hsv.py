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
    
cv2.namedWindow(WINDOW_NAME)
cv2.createTrackbar(TB_HUE, WINDOW_NAME, 0, 179, 
                   partial(update_color_value, color = TB_HUE)) # trackbar에 red로 생성 RGB컬러를 8비트 256가지 
cv2.createTrackbar(TB_SATURATION, WINDOW_NAME, 0, 255, 
                   partial(update_color_value, color = TB_SATURATION)) # trackbar에 red로 생성 RGB컬러를 8비트 256가지
cv2.createTrackbar(TB_VALUE, WINDOW_NAME, 0, 255, 
                   partial(update_color_value, color = TB_VALUE)) # trackbar에 red로 생성 RGB컬러를 8비트 256가지


while True:
    # Convert HSV to RGB
    hsv_color = np.uint8([[[hue, saturation, value]]])
    b, g, r =cv2.cvtColor(hsv_color, cv2.COLOR_HSV2BGR)[0][0]
    img[:] = [b,g,r] # OpenCV는 BGR 순서
    
    # 텍스트 표시
    draw_shadow_text(img, 30, 60, f"HSV: ({hue}, {saturation}, {value})")
    draw_shadow_text(img, 30, 100, f"RGB: ({r}, {g}, {b})")

    cv2.imshow(WINDOW_NAME, img)
    
    if cv2.waitKey(1) & 0xff == 27: # 27: ESC key
        break
    
cv2.destroyAllWindows()

