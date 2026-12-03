import pytest

from robot_logic import can_start_mission, get_robot_status


def test_robot_is_ready():
    result = get_robot_status(80)
    assert result == "Готов к миссии"


def test_robot_is_ready_with_21_percent():
    result = get_robot_status(21)
    assert result == "Готов к миссии"


def test_robot_needs_charging_with_20_percent():
    result = get_robot_status(20)
    assert result == "Нужна зарядка"


def test_robot_needs_charging_with_zero_percent():
    result = get_robot_status(0)
    assert result == "Нужна зарядка"


def test_negative_battery_raises_error():
    with pytest.raises(ValueError):
        get_robot_status(-1)


def test_battery_above_100_raises_error():
    with pytest.raises(ValueError):
        get_robot_status(101)


def test_mission_starts_when_battery_is_enough():
    assert can_start_mission(80, 30) is True


def test_mission_starts_with_21_percent_when_energy_is_enough():
    assert can_start_mission(21, 20) is True


def test_mission_does_not_start_with_20_percent():
    assert can_start_mission(20, 10) is False


def test_mission_does_not_start_when_energy_is_not_enough():
    assert can_start_mission(50, 70) is False


def test_mission_does_not_start_with_zero_battery():
    assert can_start_mission(0, 1) is False


def test_mission_with_negative_battery_raises_error():
    with pytest.raises(ValueError):
        can_start_mission(-1, 10)


def test_mission_with_battery_above_100_raises_error():
    with pytest.raises(ValueError):
        can_start_mission(101, 10)


def test_mission_with_zero_energy_raises_error():
    with pytest.raises(ValueError):
        can_start_mission(50, 0)


def test_mission_with_negative_energy_raises_error():
    with pytest.raises(ValueError):
        can_start_mission(50, -1)
