import cv2 
import sys
import numpy as np
from util import draw_shadow_text
from functools import partial

COLUMNS = 800
ROWS = 200
WINDOW_NAME = "Color display"
TB_L_MIN = "L min"
TB_L_MAX = "L max"
TB_A_MIN = "A min"
TB_A_MAX = "A max"
TB_B_MIN = "B min"
TB_B_MAX = "B max"

l_min = 0
l_max = 255
a_min = 0
a_max = 255
b_min = 0
b_max = 255

def update_color_value(x, color, is_min):
    global l_min, a_min, b_min, l_max, a_max, b_max
    match color:
        case "L":
            if is_min:
                l_min = x
            else:
                l_max = x
        case "A":
            if is_min:
                a_min = x
            else:
                a_max = x
        case "B":
            if is_min:
                b_min = x
            else:
                b_max = x
        case _:
            pass
        
        
img = np.zeros((ROWS, COLUMNS, 3), np.uint8)
    
cv2.namedWindow(WINDOW_NAME)
cv2.createTrackbar(TB_L_MIN, WINDOW_NAME, 0, 255, partial(update_color_value, color = "L", is_min = True)) # trackbar에 red로 생성 RGB컬러를 8비트 256가지 
cv2.createTrackbar(TB_L_MAX, WINDOW_NAME, 255, 255, partial(update_color_value, color = "L", is_min = False)) 
cv2.createTrackbar(TB_A_MIN, WINDOW_NAME, 0, 255, partial(update_color_value, color = "A", is_min = True)) # trackbar에 red로 생성 RGB컬러를 8비트 256가지
cv2.createTrackbar(TB_A_MAX, WINDOW_NAME, 255, 255, partial(update_color_value, color = "A", is_min = False)) 
cv2.createTrackbar(TB_B_MIN, WINDOW_NAME, 0, 255, partial(update_color_value, color = "B", is_min = True )) # trackbar에 red로 생성 RGB컬러를 8비트 256가지
cv2.createTrackbar(TB_B_MAX, WINDOW_NAME, 255, 255, partial(update_color_value, color = "B", is_min = False)) 

cap = cv2.VideoCapture(0)
while True:
    ret, frame = cap.read()
    if ret is None:
        break
    
    lab = cv2.cvtColor(frame, cv2.COLOR_BGR2LAB)
    
    # Filter in RGB space.
    lower = np.array([l_min, a_min, b_min])
    upper = np.array([l_max, a_max, b_max])
    mask = cv2.inRange(lab, lower, upper)
    # Without noise reduction
    result = cv2.bitwise_and(frame, frame, mask= mask)
    
    # Create 5x5 kernal for Morphological Operations
    kernal = np.ones((5,5), np.uint8)
    
    # Open Morphological Operations
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernal)
    result_open = cv2.bitwise_and(frame, frame, mask=mask)
    
    # Close Morphological Operations
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernal)    
    result_close = cv2.bitwise_and(frame, frame, mask=mask)
    
    cv2.imshow("LAB filter Result", cv2.resize(result, (640, 480)))
    cv2.imshow("LAB filter Result with open", cv2.resize(result_open, (640, 480)))
    cv2.imshow("LAB filter Result with close", cv2.resize(result_close, (640, 480)))
    
    combined = np.hstack((frame,result))
    cv2.imshow("LAB filter result" , cv2.resize(combined, (1280,720)))
    
    if cv2.waitKey(1) & 0xff == 27: # 27: ESC key
        break
    
cv2.destroyAllWindows()