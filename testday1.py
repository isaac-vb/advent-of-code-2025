from day1 import get_new_position


def test_get_new_position_move_left():
    assert get_new_position(50, "L50") == 0
    assert get_new_position(70, "L156") == 14

def test_get_new_position_move_right():
    assert get_new_position(95, "R5") == 0
    assert get_new_position(50, "R123") == 73
    assert get_new_position(70, "R230") == 0
