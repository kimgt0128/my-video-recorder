import cv2 as cv
import numpy as np

# 1. 카메라 설정
cap = cv.VideoCapture(0)

if not cap.isOpened():
    print("카메라를 열 수 없습니다.")
    exit()

# 2. 비디오 저장을 위한 기본 설정 값 가져오기
width = int(cap.get(cv.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv.CAP_PROP_FRAME_HEIGHT))
fps = cap.get(cv.CAP_PROP_FPS)
if fps == 0: fps = 30.0

# 3. 코덱 설정 [cite: 38]
fourcc = cv.VideoWriter_fourcc(*'XVID')
out = None
is_recording = False

print("프로그램 시작: [Space] 녹화 시작/중지, [ESC] 종료")

while True:
    ret, frame = cap.read()
    if not ret:
        print("프레임을 읽을 수 없습니다.")
        break
    
    display_img = frame.copy()

    # --- 시각적 피드백 로직 추가 ---
    if is_recording:
        # 녹화 중: 빨간색 원 + "Recording..." 문자열 
        cv.circle(display_img, (width - 40, 40), 15, (0, 0, 255), -1)
        cv.putText(display_img, "Recording...", (width - 220, 50), 
                   cv.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
        
        if out is not None:
            out.write(frame)
    else:
        # 대기 중: 초록색 원 + "Press SPACE to Record" 문자열 
        cv.circle(display_img, (width - 40, 40), 15, (0, 255, 0), -1)
        cv.putText(display_img, "Press SPACE to Record", (width - 360, 50), 
                   cv.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
    # ----------------------------

    cv.imshow('Video Recorder', display_img)

    key = cv.waitKey(1) & 0xFF

    # Space 키(32)로 녹화 제어
    if key == ord(' '):
        is_recording = not is_recording
        if is_recording:
            out = cv.VideoWriter('output.avi', fourcc, fps, (width, height))
            print("녹화 시작")
        else:
            if out is not None:
                out.release()
            print("녹화 중지")
            
    # ESC 키(27)로 종료
    elif key == 27:
        break
    
# 4. 자원 해제 [cite: 40, 38]
cap.release()
if out:
    out.release()
cv.destroyAllWindows()