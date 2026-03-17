import cv2 as cv
import numpy as np
import time
import os

# 1. 경로 설정
base_dir = os.path.dirname(os.path.abspath(__file__))
photo_save_path = os.path.join(base_dir, 'photo')
video_save_path = os.path.join(base_dir, 'output')

if not os.path.exists(photo_save_path): os.makedirs(photo_save_path)
if not os.path.exists(video_save_path): os.makedirs(video_save_path)

# 2. 카메라 설정
cap = cv.VideoCapture(0)
if not cap.isOpened():
    print("카메라를 열 수 없습니다.")
    exit()

# FPS 설정 (일반적으로 30이 가장 안정적입니다)
width = int(cap.get(cv.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv.CAP_PROP_FRAME_HEIGHT))
fps = cap.get(cv.CAP_PROP_FPS)
if fps == 0: fps = 30.0 

fourcc = cv.VideoWriter_fourcc(*'XVID')
out = None
is_recording = False
is_grayscale = False

is_counting_down = False
countdown_start_time = 0
shutter_effect_end_time = 0

print(f"저장 위치: {base_dir}")
print("제어: [Space] 녹화, [Enter] 사진(3초), [f] 흑백 필터, [ESC] 종료")

while True:
    ret, frame = cap.read()
    if not ret: break

    # --- 필터 적용 로직 분리 ---
    # 원본 frame은 녹화용으로 보존하고, display_img에 필터를 입힙니다.
    # 만약 녹화물도 흑백으로 만들고 싶다면 frame 자체를 변환하면 됩니다.
    display_img = frame.copy()
    
    if is_grayscale:
        # 02_image_editing.pdf 과정 적용
        gray = cv.cvtColor(display_img, cv.COLOR_BGR2GRAY)
        display_img = cv.cvtColor(gray, cv.COLOR_GRAY2BGR) # 다시 3채널로 변환하여 UI 색상 유지

    current_time = time.time()

    # --- 카운트다운 로직 ---
    if is_counting_down:
        elapsed = current_time - countdown_start_time
        remaining = 3 - int(elapsed)
        if remaining > 0:
            cv.putText(display_img, str(remaining), (width // 2 - 50, height // 2 + 50), 
                       cv.FONT_HERSHEY_DUPLEX, 5, (255, 255, 255), 10)
        else:
            is_counting_down = False
            # 사진 저장 (현재 필터가 적용된 display_img를 저장할지, 원본 frame을 저장할지 선택)
            file_name = os.path.join(photo_save_path, f"capture_{time.strftime('%Y%m%d_%H%M%S')}.jpg")
            cv.imwrite(file_name, display_img) 
            print(f"사진 저장 완료: {file_name}")
            shutter_effect_end_time = current_time + 0.1 

    # --- 셔터 효과 ---
    if current_time < shutter_effect_end_time:
        display_img = np.full((height, width, 3), 255, dtype=np.uint8)

    # --- 실시간 UI 및 녹화 ---
    if is_recording:
        cv.circle(display_img, (width - 40, 40), 15, (0, 0, 255), -1) 
        cv.putText(display_img, "RECORDING", (width - 200, 50), cv.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
        if out is not None:
            # 녹화는 필터가 적용된 이미지를 할지 원본을 할지 결정 (여기선 필터 적용본으로 설정)
            out.write(display_img if is_grayscale else frame)
    else:
        cv.circle(display_img, (width - 40, 40), 15, (0, 255, 0), -1)
        cv.putText(display_img, "STANDBY", (width - 160, 50), cv.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

    cv.imshow('Video Recorder', display_img)

    key = cv.waitKey(1) & 0xFF

    if key == 13: # Enter
        if not is_counting_down:
            is_counting_down = True
            countdown_start_time = time.time()
    elif key == ord(' '): # Space
        is_recording = not is_recording
        if is_recording:
            video_file = os.path.join(video_save_path, 'output.avi')
            out = cv.VideoWriter(video_file, fourcc, fps, (width, height))
        else:
            if out: out.release()
    elif key == ord('f') or key == ord('F'): # 대소문자 모두 대응
        is_grayscale = not is_grayscale
    elif key == 27: # ESC
        break

cap.release()
if out: out.release()
cv.destroyAllWindows()