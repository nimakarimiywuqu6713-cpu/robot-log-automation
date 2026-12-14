from main import analyze_motors


def test_normal_ok():

    motors = [
        {
            "motor_id": "M002",
            "motor_name": "右腿电机",
            "temperature": 55
        },
        {
            "motor_id": "M004",
            "motor_name": "右臂电机",
            "temperature": 65
        }
    ]

    result = analyze_motors(motors)

    assert len(result) == 0
    assert motors[0]["status"] == "正常"
    assert motors[1]["status"] == "正常"


def test_boundary():

    motors = [
        {
            "motor_id": "M003",
            "motor_name": "左臂电机",
            "temperature": 70
        }
    ]

    result = analyze_motors(motors)

    assert len(result) == 1
    assert result[0]["status"] == "异常"


def test_custom_limit():

    motors = [
        {
            "motor_id": "M004",
            "motor_name": "右臂电机",
            "temperature": 65
        }
    ]

    result = analyze_motors(motors, limit=60)

    assert len(result) == 1
    assert result[0]["status"] == "异常"


def test_empty_list():

    motors = []

    result = analyze_motors(motors)

    assert result == []
def test_normal_abnormal():

    motors = [
        {
            "motor_id": "M001",
            "motor_name": "左腿电机",
            "temperature": 82
        },
        {
            "motor_id": "M002",
            "motor_name": "右腿电机",
            "temperature": 55
        }
    ]

    result = analyze_motors(motors)

    # 检查异常电机数量
    assert len(result) == 1

    # 检查异常电机编号
    assert result[0]["motor_id"] == "M001"

    # 检查两台电机状态
    assert motors[0]["status"] == "异常"
    assert motors[1]["status"] == "正常"