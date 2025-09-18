import cv2 
import sys
import numpy as np
from util import draw_shadow_text
from functools import partial

COLUMNS = 800
ROWS = 200
WINDOW_NAME = "Color display"
TB_RED_MIN = "R min"
TB_RED_MAX = "R max"
TB_GREEN_MIN = "G min"
TB_GREEN_MAX = "G max"
TB_BLUE_MIN = "B min"
TB_BLUE_MAX = "B max"

r_min = 0
r_max = 255
g_min = 0
g_max = 255
b_min = 0
b_max = 255

def update_color_value(x, color, is_min):
    global r_min, g_min, b_min, r_max, g_max, b_max
    match color:
        case "R":
            if is_min:
                r_min = x
            else:
                r_max = x
        case "G":
            if is_min:
                g_min = x
            else:
                g_max = x
        case "B":
            if is_min:
                b_min = x
            else:
                b_max = x
        case _:
            pass
        
    
cv2.namedWindow(WINDOW_NAME)
cv2.createTrackbar(TB_RED_MIN, WINDOW_NAME, 0, 255, partial(update_color_value, color = "R", is_min = True)) # trackbar에 red로 생성 RGB컬러를 8비트 256가지 
cv2.createTrackbar(TB_GREEN_MIN, WINDOW_NAME, 0, 255, partial(update_color_value, color = "G", is_min = True)) # trackbar에 red로 생성 RGB컬러를 8비트 256가지
cv2.createTrackbar(TB_BLUE_MIN, WINDOW_NAME, 0, 255, partial(update_color_value, color = "B", is_min = True )) # trackbar에 red로 생성 RGB컬러를 8비트 256가지
cv2.createTrackbar(TB_RED_MAX, WINDOW_NAME, 255, 255, partial(update_color_value, color = "R", is_min = False)) 
cv2.createTrackbar(TB_GREEN_MAX, WINDOW_NAME, 255, 255, partial(update_color_value, color = "G", is_min = False)) 
cv2.createTrackbar(TB_BLUE_MAX, WINDOW_NAME, 255, 255, partial(update_color_value, color = "B", is_min = False)) 

# TODO: Get image from a file
if len(sys.argv) < 2:
    print(f"USAGE: {sys.argv[0]} <input_file>")
    exit(1)
    
img = cv2.imread(sys.argv[1])


while True:
    # Filter in RGB space.
    lower = np.array([b_min, g_min, r_min])
    upper = np.array([b_max, g_max, r_max])
    mask = cv2.inRange(img, lower, upper)
    result = cv2.bitwise_and(img, img, mask= mask)
    
    combined = np.hstack((img,result))
    cv2.imshow("RGB filter result" , cv2.resize(combined, (1280,720)))
    
    if cv2.waitKey(1) & 0xff == 27: # 27: ESC key
        break
    
cv2.destroyAllWindows()