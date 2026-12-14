import main
import json
import pytest


from main import analyze_motors, read_all_motor_logs, read_robot_config


def test_read_and_analyze_motor_logs(tmp_path):
    robot_config = {
        "robot_id": "R001",
        "robot_name": "测试机器人",
        "robot_status": "运行中",
    }
    config_path = tmp_path / "robot_config.json"
    config_path.write_text(json.dumps(robot_config, ensure_ascii=False), encoding="utf-8")

    (tmp_path / "motor_logs.csv").write_text(
        "robot_id,motor_id,motor_name,temperature\n"
        "R001,M001,左腿电机,82\n"
        "R001,M002,右腿电机,55\n",
        encoding="utf-8-sig",
    )
    (tmp_path / "motor_logs_extra.csv").write_text(
        "robot_id,motor_id,motor_name,temperature\n"
        "R001,M003,左臂电机,70\n"
        "R001,M004,右臂电机,69.5\n"
        "R001,M005,腰部电机,60\n",
        encoding="utf-8",
    )

    actual_config = read_robot_config(config_path)
    motors = read_all_motor_logs(tmp_path)
    abnormal_motors = analyze_motors(motors)

    assert actual_config == robot_config
    assert len(motors) == 5
    assert len(abnormal_motors) == 2
    assert {motor["motor_id"] for motor in abnormal_motors} == {"M001", "M003"}
    assert all(
    isinstance(motor["temperature"], float)
    for motor in motors
)


def test_generate_report(tmp_path, monkeypatch):

    # 1. 准备机器人信息
    robot = {
        "robot_id": "R001",
        "robot_name": "测试机器人",
        "robot_status": "运行中"
    }

    # 2. 准备电机数据
    motors = [
        {
            "motor_id": "M001",
            "motor_name": "左腿电机",
            "temperature": 82.0
        },
        {
            "motor_id": "M002",
            "motor_name": "右腿电机",
            "temperature": 55.0
        },
        {
            "motor_id": "M003",
            "motor_name": "左臂电机",
            "temperature": 91.0
        }
    ]

    # 3. 分析电机
    abnormal_motors = main.analyze_motors(motors)

    # 4. 创建临时报告路径
    report_path = tmp_path / "test_report.txt"

    # 5. 临时修改正式报告路径
    monkeypatch.setattr(
        main,
        "REPORT_FILE",
        report_path
    )

    # 6. 调用真实报告生成函数
    main.generate_report(
        robot,
        motors,
        abnormal_motors
    )

    # 7. 检查报告是否存在
    assert report_path.exists()

    # 8. 读取报告内容
    content = report_path.read_text(encoding="utf-8")

    # 9. 检查报告数据
    assert "机器人编号：R001" in content
    assert "电机总数：3" in content
    assert "异常电机数量：2" in content
    assert "左腿电机" in content
    assert "左臂电机" in content


def test_missing_robot_config(tmp_path):

    missing_file = tmp_path / "missing.json"

    with pytest.raises(FileNotFoundError):

        read_robot_config(missing_file)