# My Multi-Function Video Recorder
> **Description**: A simple and interactive video recorder with real-time filters and a self-photo capture mode using OpenCV.

---

## 1. 프로젝트 개요 (Overview)
본 프로젝트는 **OpenCV**를 활용하여 컴퓨터 웹캠 영상을 실시간으로 제어하고 기록하는 비디오 레코더 프로그램입니다. 기본적인 녹화 기능 외에도 실시간 영상 처리 필터와 카운트다운 기반의 사진 촬영 기능을 포함하고 있습니다.

## 2. 주요 기능 (Key Features)

### 기본 기능ß
* **실시간 프레임 획득**: `cv.VideoCapture`를 사용하여 웹캠으로부터 영상을 가져옵니다.
* **동영상 저장**: `cv.VideoWriter`를 사용하여 실시간 영상을 `.avi` 파일로 인코딩하여 저장합니다.
* **모드 제어 (Preview/Record)**: Space 키를 통해 대기 모드와 녹화 모드를 자유롭게 전환할 수 있습니다.
* **시각적 상태 표시**: 녹화 중일 때는 화면에 빨간색 원이 표시되어 사용자가 상태를 즉시 인지할 수 있습니다.

### 추가 기능
* **인생네컷 모드 (Countdown Selfie)**: Enter 키 입력 시 3초 카운트다운 후 사진이 촬영되며, `photo` 폴더에 자동 저장됩니다.
* **셔터 애니메이션**: 사진 촬영 순간 화면 전체에 하얀색 플래시 효과를 주어 촬영 피드백을 강화했습니다.
* **실시간 흑백 필터 (Grayscale)**: 'f' 키를 통해 실시간으로 흑백 영상 전환이 가능합니다.
* **사용자 친화적 UI**: 화면 상단에 현재 상태(녹화 중/대기 중) 및 적용된 필터 정보를 텍스트로 실시간 표시합니다.

## 3. 조작 가이드 (Controls)
| 키 (Key) | 설명 (Function) |
| :--- | :--- |
| **Space** | 녹화 시작 및 중지 (Mode Toggle) |
| **Enter** | 3초 카운트다운 후 사진 촬영 |
| **f** | 흑백 필터 (Grayscale) ON/OFF |
| **ESC** | 프로그램 안전 종료 |

## 4. 실행 화면 (Screenshots)
*(주의: 아래 이미지 파일이 저장소에 실제로 존재해야 합니다)*

### [메인 대기 화면 및 필터 적용]
![Standby](./image/screen_shot_standby.png)
*설명: 대기 상태에서의 안내 UI와 흑백 필터가 적용된 모습입니다.*

### [녹화 모드 실행]
![Recording](./image/screen_shot_recording.png)
*설명: 녹화 중일 때 빨간색 원과 "RECORDING" 문구가 표시되는 화면입니다.*

### [카운트다운 촬영]
![Filter](./image/screen_shot_filter.png)
*설명: 흑백 모드 입니다*

### [흑백 모드 및 사진 촬영 기능]
![Filter](./image/output.gif)
![Filter](./image/output1.gif)
*설명: 흑백 모드 상태에서 사진 촬영 기능*

## 5. 설치 및 실행 (Setup)
본 프로그램은 **Python 3.9** 환경에서 제작되었습니다.

```bash
# 필수 라이브러리 설치
python3 -m pip install numpy opencv-python

# 프로그램 실행