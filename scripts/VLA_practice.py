import os
from queue import Queue
from tb3_sim import TurtlebotFactorySim
from gemini_tb3 import GeminiTb3

# 1. 경로 설정
PROJECT_ROOT = os.path.abspath(os.path.join(os.getcwd(), ".."))
xml_path = os.path.join(PROJECT_ROOT, "asset", "robotis_tb3", "tb3_factory_cards.xml")
prompt_path = os.path.join(PROJECT_ROOT, "scripts", "prompt.yaml")
yolo_weights = os.path.join(PROJECT_ROOT, "scripts", "best.pt")

# 2. 명령 큐 생성 (비동기 통신용)
cmd_q = Queue()

# 3. 터틀봇 + YOLO 시뮬레이션 인스턴스 생성
sim = TurtlebotFactorySim(
    xml_path=xml_path,
    use_yolo=True,
    yolo_weight_path=yolo_weights,
    yolo_conf=0.4,
    command_queue=cmd_q,
    fps=60,
)

# 4. Gemini + YOLO + 명령 생성 에이전트 생성
agent = GeminiTb3(
    prompt_path=prompt_path,
    model="gemini-robotics-er-1.5-preview", # 사용 모델 지정
    command_queue=cmd_q,
)

# 5. LLM 쓰레드 시작 (사용자 입력 대기)
agent.start(sim)

# 6. 시뮬레이션 루프 시작 (키보드로 'q' 누르면 종료)
sim.start()