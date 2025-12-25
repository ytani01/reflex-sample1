from simple_game_app.simple_game_app import State

def test_initial_game_state():
    app_state = State()
    assert app_state.score == 0
    assert app_state.is_playing == False
    assert app_state.game_over == False
    assert app_state.ball_x == 300
    assert app_state.ball_y == 50
    assert app_state.ball_dx == 5
    assert app_state.ball_dy == 5
    assert app_state.paddle_x == 260
