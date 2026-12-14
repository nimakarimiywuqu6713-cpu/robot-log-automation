import csv
import json
import logging
from pathlib import Path


REPORT_FILE = Path(__file__).resolve().parent / "reports" / "robot_report.txt"
logger = logging.getLogger(__name__)


def read_robot_config(config_path):
    with Path(config_path).open(encoding="utf-8") as config_file:
        return json.load(config_file)


def read_all_motor_logs(data_dir):
    motors = []
    for csv_path in sorted(Path(data_dir).glob("*.csv")):
        with csv_path.open(encoding="utf-8-sig", newline="") as csv_file:
            for motor in csv.DictReader(csv_file):
                motor["temperature"] = float(motor["temperature"])
                motors.append(motor)

    return motors


def analyze_motors(motors, limit=70):

    abnormal_motors = []

    for motor in motors:

        temperature = motor["temperature"]

        if temperature >= limit:

            motor["status"] = "异常"

            abnormal_motors.append(motor)

            logger.warning(
                "发现异常电机：%s，温度：%s",
                motor["motor_id"],
                temperature
            )

        else:

            motor["status"] = "正常"

            logger.info(
                "正常电机：%s，温度：%s",
                motor["motor_id"],
                temperature
            )

    logger.info(
        "温度分析完成，异常电机数量：%s",
        len(abnormal_motors)
    )

    return abnormal_motors


def generate_report(robot, motors, abnormal_motors):
    lines = [
        "机器人自动化日志分析报告",
        "========================",
        f"机器人编号：{robot['robot_id']}",
        f"机器人名称：{robot['robot_name']}",
        f"机器人状态：{robot['robot_status']}",
        f"电机总数：{len(motors)}",
        f"异常电机数量：{len(abnormal_motors)}",
        "",
        "电机检测明细：",
    ]
    for motor in motors:
        lines.append(
            f"{motor['motor_id']} {motor['motor_name']} "
            f"温度：{motor['temperature']} 状态：{motor['status']}"
        )

    lines.extend(["", "异常电机明细："])
    for motor in abnormal_motors:
        lines.append(f"{motor['motor_name']}，温度：{motor['temperature']}")

    REPORT_FILE.parent.mkdir(parents=True, exist_ok=True)
    REPORT_FILE.write_text("\n".join(lines) + "\n", encoding="utf-8")
