import cv2 
import sys
import json
import os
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
if (os.path.exists(
    os.path.abspath("./LAB-cal.json")
)):
    with open("LAB-cal.json", "r") as f:
        save_data=json.load(f)
        l_min=save_data["l_min"]
        l_max=save_data["l_max"]
        a_min=save_data["a_min"]
        a_max=save_data["a_max"]
        b_min=save_data["b_min"]
        b_max=save_data["b_max"]
    
cv2.namedWindow(WINDOW_NAME)
cv2.createTrackbar(TB_L_MIN, WINDOW_NAME, l_min, 255, partial(update_color_value, color = "L", is_min = True)) # trackbar에 red로 생성 RGB컬러를 8비트 256가지 
cv2.createTrackbar(TB_L_MAX, WINDOW_NAME, l_max, 255, partial(update_color_value, color = "L", is_min = False)) 
cv2.createTrackbar(TB_A_MIN, WINDOW_NAME, a_min, 255, partial(update_color_value, color = "A", is_min = True)) # trackbar에 red로 생성 RGB컬러를 8비트 256가지
cv2.createTrackbar(TB_A_MAX, WINDOW_NAME, a_max, 255, partial(update_color_value, color = "A", is_min = False)) 
cv2.createTrackbar(TB_B_MIN, WINDOW_NAME, b_min, 255, partial(update_color_value, color = "B", is_min = True )) # trackbar에 red로 생성 RGB컬러를 8비트 256가지
cv2.createTrackbar(TB_B_MAX, WINDOW_NAME, b_max, 255, partial(update_color_value, color = "B", is_min = False)) 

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
    
        
    
    cv2.imshow("LAB filter Result", cv2.resize(result, (640, 480)))
    
    key =cv2.waitKey(1) & 0xff 
    match key:
        case 27: # Esc key
            break
        case 115: # 's' key
            # Save current lab configuration.
            save_data = {
                # TODO: Fill out with 
                # l_min, l_max, 
                # a_min, a_max, 
                # b_min, b_max values respectively.
                "l_min": l_min,
                "l_max": l_max,
                "a_min": a_min,
                "a_max": a_max,
                "b_min": b_min,
                "b_max": b_max,
            }
            # Save the current L, A, B min-max valus to the file
            with open("LAB-cal.json", "w") as f:
            # TODO: dump the save_data to JSON.
                json.dump(save_data, f)
                print("LAB cal data was saved")
        
        case _:
            pass


cap.release()
cv2.destroyAllWindows()