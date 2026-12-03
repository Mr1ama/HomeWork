from robot_logic import can_start_mission, get_robot_status


def check_status(battery, expected_status):
    actual_status = get_robot_status(battery)
    assert actual_status == expected_status
    print(
        f"Проверка пройдена: заряд {battery}% — "
        f"{actual_status}"
    )


def check_mission(battery, task_energy, expected_result):
    actual_result = can_start_mission(battery, task_energy)
    assert actual_result == expected_result
    print(
        f"Проверка пройдена: заряд {battery}%, "
        f"энергия задания {task_energy} — {actual_result}"
    )


def check_mission_value_error(battery, task_energy):
    try:
        can_start_mission(battery, task_energy)
        assert False, "Ожидалась ошибка ValueError"
    except ValueError:
        print(
            f"Проверка пройдена: значения {battery} и {task_energy} "
            "вызвали ValueError"
        )


check_status(80, "Готов к миссии")
check_status(21, "Готов к миссии")
check_status(20, "Нужна зарядка")
check_status(0, "Нужна зарядка")

try:
    get_robot_status(-1)
    assert False, "Ожидалась ошибка ValueError для отрицательного заряда"
except ValueError:
    print("Проверка пройдена: отрицательный заряд вызвал ValueError")

check_mission(80, 30, True)
check_mission(21, 20, True)
check_mission(20, 10, False)
check_mission(50, 70, False)
check_mission(0, 1, False)

check_mission_value_error(-1, 1)
check_mission_value_error(101, 1)
check_mission_value_error(80, 0)
check_mission_value_error(80, -1)
