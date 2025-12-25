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

def test_reset_game_state():
    app_state = State()
    # Modify some state variables
    app_state.score = 100
    app_state.is_playing = True
    app_state.game_over = True
    app_state.ball_x = 100
    app_state.ball_y = 200
    app_state.ball_dx = -10
    app_state.ball_dy = -10
    app_state.paddle_x = 50

    app_state.reset_game_state()

    # Assert that all state variables are back to their initial values
    assert app_state.score == 0
    assert app_state.is_playing == False
    assert app_state.game_over == False
    assert app_state.ball_x == 300
    assert app_state.ball_y == 50
    assert app_state.ball_dx == 5
    assert app_state.ball_dy == 5
    assert app_state.paddle_x == 260

