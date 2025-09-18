import cv2 
import sys
import numpy as np
from util import draw_shadow_text
from functools import partial

COLUMNS = 800
ROWS = 200
WINDOW_NAME = "Color display"
TB_HUE_MIN = "H min"
TB_HUE_MAX = "H max"
TB_SATURATION_MIN = "S min"
TB_SATURATION_MAX = "S max"
TB_VALUE_MIN = "V min"
TB_VALUE_MAX = "V max"

h_min = 0
h_max = 255
s_min = 0
s_max = 255
v_min = 0
v_max = 255

def update_color_value(x, color, is_min):
    global h_min, s_min, v_min, h_max, s_max, v_max
    match color:
        case "H":
            if is_min:
                h_min = x
            else:
                h_max = x
        case "S":
            if is_min:
                s_min = x
            else:
                s_max = x
        case "V":
            if is_min:
                v_min = x
            else:
                v_max = x
        case _:
            pass
        
        
img = np.zeros((ROWS, COLUMNS, 3), np.uint8)
    
cv2.namedWindow(WINDOW_NAME)
cv2.createTrackbar(TB_HUE_MIN, WINDOW_NAME, 0, 179, partial(update_color_value, color = "H", is_min = True)) # trackbar에 red로 생성 RGB컬러를 8비트 256가지 
cv2.createTrackbar(TB_HUE_MAX, WINDOW_NAME, 179, 179, partial(update_color_value, color = "H", is_min = False)) 
cv2.createTrackbar(TB_SATURATION_MIN, WINDOW_NAME, 0, 255, partial(update_color_value, color = "S", is_min = True)) # trackbar에 red로 생성 RGB컬러를 8비트 256가지
cv2.createTrackbar(TB_SATURATION_MAX, WINDOW_NAME, 255, 255, partial(update_color_value, color = "S", is_min = False)) 
cv2.createTrackbar(TB_VALUE_MIN, WINDOW_NAME, 0, 255, partial(update_color_value, color = "V", is_min = True )) # trackbar에 red로 생성 RGB컬러를 8비트 256가지
cv2.createTrackbar(TB_VALUE_MAX, WINDOW_NAME, 255, 255, partial(update_color_value, color = "V", is_min = False)) 

# TODO: Get image from a file
if len(sys.argv) < 2:
    print(f"USAGE: {sys.argv[0]} <input_file>")
    exit(1)
    
img = cv2.imread(sys.argv[1])


while True:
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    
    # Filter in RGB space.
    lower = np.array([h_min, s_min, v_min])
    upper = np.array([h_max, s_max, v_max])
    mask = cv2.inRange(hsv, lower, upper)
    result = cv2.bitwise_and(img, img, mask= mask)
    
    combined = np.hstack((img,result))
    cv2.imshow("HSV filter result" , cv2.resize(combined, (1280,720)))
    
    if cv2.waitKey(1) & 0xff == 27: # 27: ESC key
        break
    
cv2.destroyAllWindows()