import os
import sys

# 현재 파일 기준 프로젝트 루트
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(PROJECT_ROOT)

xml_path = os.path.join(PROJECT_ROOT, "asset", "robotis_tb3", "tb3_factory.xml")
print("Using XML:", xml_path)

from tb3_sim import TurtlebotFactorySim

if __name__ == "__main__":
    sim = TurtlebotFactorySim(xml_path=xml_path, use_yolo=False)
    
    # 바로 전진 명령
    sim.apply_command("직진", base_duration=10.0)  # 10초 동안 직진
    
    sim.start()
