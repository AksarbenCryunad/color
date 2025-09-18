import cv2

def draw_shadow_text(img, x, y, text,):
    # Text
    cv2.putText(img, 
                text, 
                (x,y), 
                cv2.FONT_HERSHEY_SIMPLEX, 
                1, 
                (0,0,0), 
                3)
    cv2.putText(img, 
                text, 
                (x,y), 
                cv2.FONT_HERSHEY_SIMPLEX, 
                1, 
                (255,255,255), 
                1)
    