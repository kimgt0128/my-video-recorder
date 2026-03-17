import cv2 as cv
import numpy as np

# 1. 카메라 설정
cap = cv.VideoCapture(0) # 0번 카메라 사용

if not cap.isOpened():
    print("카메라를 열 수 없습니다.")
    exit()

# 2. 비디오 저장을 위한 기본 설정 값 가져옥
width = int(cap.get(cv.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv.CAP_PROP_FRAME_HEIGHT))
fps = cap.get(cv.CAP_PROP_FPS)

# 3. 코덱 설정
fourcc = cv.VideoWriter_fourcc(*'XVID') # 코덱 설정 (예: XVID)
out = None
is_recording = False

print("프로그램 시작: [Space] 녹화 시작/중지, [q] 종료")

while True:
    # 프레임 읽기
    ret, frame = cap.read()
    if not ret:
        print("프레임을 읽을 수 없습니다.")
        break
    
    # 화면 표시용 복사본 생성
    display_img = frame.copy()

    # 모드별 로직 처리
    if is_recording:
        # 녹화 중인 경우 화면 모드에 빨간색 점 표시
        cv.circle(display_img, (width - 40, 40), 15, (0, 0, 255), -1)
        out.write(frame)
    
    # 화면 출력
    cv.imshow('Video Recorder', display_img)

    # 키 이벤트 처리
    key = cv.waitKey(1) & 0xFF

    # Space 키로 녹화 시작/중지
    if key == ord(' '):
        if not is_recording:
            out = cv.VideoWriter('output.avi', fourcc, fps, (width, height))
            print("녹화 시작")
        else:
            out.release()
            print("녹화 중지")
        is_recording = not is_recording
    # ESC 키로 종료
    elif key == 27: # ESC 키
        print("프로그램 종료")
        break
    
# 4. 자원 해제

cap.release()
if out:
    out.release()
cv.destroyAllWindows()