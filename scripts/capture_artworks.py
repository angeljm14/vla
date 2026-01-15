import os
import time
import cv2
import mujoco as mj

import sys
sys.path.append(os.path.abspath(os.path.join(os.getcwd(), "..")))  # 프로젝트 루트로

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(PROJECT_ROOT)

from utils.mujoco_renderer import MuJoCoViewer

# 사용할 XML 파일 경로
XML_PATH = "/home/jimin/ToyProject/asset/robotis_tb3/tb3_factory_artworks.xml"

# 저장 위치 (train 이미지)
OUT_DIR = "img_dataset/images"
os.makedirs(OUT_DIR, exist_ok=True)

def main():
    model = mj.MjModel.from_xml_path(XML_PATH)
    data = mj.MjData(model)

    viewer = MuJoCoViewer(model, data)

    idx = 0
    frame = 0
    target_dt = 1.0 / 60.0

    try:
        while not viewer.should_close():
            start = time.time()

            # ✅ 이벤트 먼저
            viewer.poll_events()

            # ✅ 시뮬레이션 step은 딱 1번
            viewer.step_simulation()

            # ✅ 렌더
            viewer.render_main()
            viewer.render_robot()

            frame += 1

            # ✅ 캡처
            if frame % 10 == 0:
                img = viewer.capture_img()
                out_path = os.path.join(OUT_DIR, f"img_{idx:05d}.jpg")
                cv2.imwrite(out_path, img)
                print("saved:", out_path)
                idx += 1
                del img

            # ✅ 프레임 유지
            elapsed = time.time() - start
            if elapsed < target_dt:
                time.sleep(target_dt - elapsed)

    finally:
        viewer.terminate()

if __name__ == "__main__":
    main()