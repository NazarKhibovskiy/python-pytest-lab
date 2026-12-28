"""
Лабораторна робота №9 з дисципліни "Програмування на мові Python"
Тема роботи: Автоматизоване тестування з використанням Pytest.
Варіант: 3
Виконав: Хібовський Назар Вікторович
Група: СУ-52
Форма навчання: денна
"""

import pytest

from tank_manager import TankLevelManager


# =====================================================================
# Завдання 2.1. Базові тести


def test_basic_functionality():
    tank = TankLevelManager(1000)
    assert tank.liters_to_gallons(10) == pytest.approx(2.64, abs=0.01)


# =====================================================================
# Завдання 2.2. Перевірка винятків


def test_invalid_type_raises_error():
    tank = TankLevelManager(1000)
    with pytest.raises((ValueError, TypeError)):
        tank.add_fluid(-50)


def test_invalid_value_raises_error():
    tank = TankLevelManager(1000)
    with pytest.raises((ValueError, OverflowError)):
        tank.add_fluid(1500)


# =====================================================================
# Завдання 2.3. Параметризація


@pytest.mark.parametrize(
    "input_value, expected_result",
    [
        (0, 0.0),
        (100, 26.42),
        (50, 13.21),
    ],
)
def test_with_parametrize(input_value, expected_result):
    tank = TankLevelManager(1000)
    assert tank.liters_to_gallons(input_value) == pytest.approx(expected_result, abs=0.01)


# =====================================================================
# Завдання 2.4. Використання фікстур


@pytest.fixture
def empty_tank():
    """Фікстура порожнього резервуара місткістю 500 л."""
    return TankLevelManager(500)


def test_scenario_1_with_fixture(empty_tank):
    status = empty_tank.get_pump_status()
    assert status == "DRY_RUN_ALARM"


def test_scenario_2_with_fixture(empty_tank):
    empty_tank.add_fluid(200)
    status = empty_tank.get_pump_status()
    assert "ALARM" not in status


def test_scenario_3_with_fixture(empty_tank):
    empty_tank.add_fluid(480)
    status = empty_tank.get_pump_status()
    assert "ALARM" in status