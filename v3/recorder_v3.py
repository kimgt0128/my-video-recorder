import cv2 as cv
import numpy as np
import time
import os

# 1. 저장 경로 설정: 현재 스크립트 파일이 있는 위치를 기준으로 'photo' 폴더 지정
# './photo'는 현재 디렉토리 아래의 photo 폴더를 의미하는 상대 경로입니다.
save_path = './photo'
if not os.path.exists(save_path):
    os.makedirs(save_path)

# 2. 카메라 설정
cap = cv.VideoCapture(0)
if not cap.isOpened():
    print("카메라를 열 수 없습니다.")
    exit()

width = int(cap.get(cv.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv.CAP_PROP_FRAME_HEIGHT))
fps = cap.get(cv.CAP_PROP_FPS)
if fps == 0: fps = 30.0

fourcc = cv.VideoWriter_fourcc(*'XVID')
out = None
is_recording = False
is_grayscale = False

# 카운트다운 및 셔터 관련 변수
is_counting_down = False
countdown_start_time = 0
shutter_effect_end_time = 0

print("제어: [Space] 녹화, [Enter] 사진(3초), [f] 흑백 필터, [ESC] 종료")

while True:
    ret, frame = cap.read()
    if not ret: break

    # 흑백 필터 적용
    if is_grayscale:
        gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
        frame = cv.cvtColor(gray, cv.COLOR_GRAY2BGR)

    display_img = frame.copy()
    current_time = time.time()

    # --- 카운트다운 로직 ---
    if is_counting_down:
        elapsed = current_time - countdown_start_time
        remaining = 3 - int(elapsed)
        
        if remaining > 0:
            # 화면 중앙에 카운트다운 표시
            cv.putText(display_img, str(remaining), (width // 2 - 50, height // 2 + 50), 
                       cv.FONT_HERSHEY_DUPLEX, 5, (255, 255, 255), 10)
        else:
            is_counting_down = False
            # 상대 경로를 사용하여 파일명 생성
            file_name = os.path.join(save_path, f"capture_{time.strftime('%Y%m%d_%H%M%S')}.jpg")
            cv.imwrite(file_name, frame) # 현재 프레임 저장
            print(f"사진 저장 완료: {file_name}")
            shutter_effect_end_time = current_time + 0.1 

    # --- 셔터 효과 ---
    if current_time < shutter_effect_end_time:
        display_img = np.full((height, width, 3), 255, dtype=np.uint8)

    # --- 실시간 UI 표시 ---
    if is_recording:
        cv.circle(display_img, (width - 40, 40), 15, (0, 0, 255), -1) #
        cv.putText(display_img, "RECORDING", (width - 200, 50), cv.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
        if out is not None: out.write(frame)
    else:
        cv.circle(display_img, (width - 40, 40), 15, (0, 255, 0), -1)
        cv.putText(display_img, "STANDBY", (width - 160, 50), cv.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

    cv.imshow('Video Recorder', display_img) #

    key = cv.waitKey(1) & 0xFF

    # Enter 키(13): 사진 촬영 시작
    if key == 13: 
        if not is_counting_down:
            is_counting_down = True
            countdown_start_time = time.time()

    # Space 키: 녹화 모드 전환
    elif key == ord(' '):
        is_recording = not is_recording
        if is_recording:
            # 녹화 파일도 상대 경로로 저장 가능
            out = cv.VideoWriter('./output.avi', fourcc, fps, (width, height))
        else:
            if out: out.release()

    elif key == ord('f'):
        is_grayscale = not is_grayscale

    elif key == 27: # ESC 종료
        break

cap.release()
if out: out.release()
cv.destroyAllWindows()