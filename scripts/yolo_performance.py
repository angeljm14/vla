import os
import sys

# 1. 프로젝트 루트 경로 설정 (환경에 맞게 수정 필요)
PROJECT_ROOT = os.path.abspath(os.path.join(os.getcwd(), ".."))
sys.path.append(PROJECT_ROOT)

# 2. 통합 시뮬레이션 클래스 Import
from tb3_sim import TurtlebotFactorySim

# 3. 리소스 경로 설정
XML_PATH = os.path.join(PROJECT_ROOT, "asset", "robotis_tb3", "tb3_factory_cards.xml")
YOLO_WEIGHTS = os.path.join(PROJECT_ROOT, "scripts", "best.pt") # 학습된 모델 경로

print(f"XML Path: {XML_PATH}")
print(f"Weights: {YOLO_WEIGHTS}")

if __name__ == "__main__":
    # 시뮬레이션 인스턴스 생성
    sim = TurtlebotFactorySim(
        xml_path=XML_PATH,
        use_yolo=True,              # 핵심: YOLO 활성화
        yolo_weight_path=YOLO_WEIGHTS,
        yolo_conf=0.5,              # Confidence Threshold
    )

    # 시뮬레이션 시작
    # 내부 동작: MuJoCo Step -> 렌더링 -> 캡처 -> YOLO 추론 -> 시각화
    sim.start()