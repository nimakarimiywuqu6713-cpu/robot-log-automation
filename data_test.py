import csv
import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
ROBOT_FILE = BASE_DIR / "robot.json"
MOTOR_FILE = BASE_DIR / "data" / "motor_logs.csv"

robot_data = {
    "robot_id": "R001",
    "name": "人形测试机器人",
    "status": "running"
}

with ROBOT_FILE.open("w", encoding="utf-8") as f:
    json.dump(robot_data, f, ensure_ascii=False, indent=2)

with ROBOT_FILE.open("r", encoding="utf-8") as f:
    robot_info = json.load(f)

print("===== 机器人信息 =====")
print(robot_info)

count = 0
print("\n===== 电机温度检测 =====")
with MOTOR_FILE.open("r", encoding="utf-8-sig", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        temp = float(row["temperature"])
        motor_id = row["motor_id"]
        motor_name = row["motor_name"]

        if temp >= 70:
            print(f"【异常】电机 {motor_id} {motor_name}，温度：{temp} ℃")
            count += 1
        else:
            print(f"【正常】电机 {motor_id} {motor_name}，温度：{temp} ℃")

print(f"\n异常电机总数：{count}")