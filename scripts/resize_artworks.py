import cv2
import os
import glob

# 1. 명화 이미지가 있는 폴더 경로 (본인의 경로로 수정!)
IMAGE_DIR = "/home/jimin/ToyProject/asset/robotis_tb3/textures" 
# (주의: 만약 이미지가 xml과 같은 폴더에 있다면 그 경로를 쓰세요)

# 2. 목표 크기 (YOLO 학습용으로 512~640이면 충분합니다)
TARGET_SIZE = (512, 512)

def resize_images():
    # jpg, png 파일 찾기
    files = glob.glob(os.path.join(IMAGE_DIR, "*.jpg")) + glob.glob(os.path.join(IMAGE_DIR, "*.png"))
    
    print(f"총 {len(files)}개의 이미지를 발견했습니다.")

    for file_path in files:
        try:
            # 이미지 읽기
            img = cv2.imread(file_path)
            if img is None:
                continue
            
            # 현재 크기 확인
            h, w = img.shape[:2]
            print(f"처리 중: {os.path.basename(file_path)} | 원래 크기: {w}x{h}", end="")

            # 이미 작으면 패스
            if w <= 640 and h <= 640:
                print(" -> 패스 (이미 작음)")
                continue

            # 리사이징
            img_resized = cv2.resize(img, TARGET_SIZE, interpolation=cv2.INTER_AREA)
            
            # 덮어쓰기 (원본 백업이 필요하면 다른 폴더에 저장하세요)
            cv2.imwrite(file_path, img_resized)
            print(f" -> {TARGET_SIZE}로 변환 완료")
            
        except Exception as e:
            print(f"\n[에러] {file_path}: {e}")

if __name__ == "__main__":
    resize_images()
