def test_initial_game_state(app_state_instance):
    app_state = app_state_instance
    assert app_state.score == 0
    assert not app_state.is_playing
    assert not app_state.game_over
    assert app_state.ball_x == 300
    assert app_state.ball_y == 50
    assert app_state.ball_dx == 5
    assert app_state.ball_dy == 5
    assert app_state.paddle_x == 260


def test_reset_game_state(app_state_instance):
    app_state = app_state_instance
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
    assert not app_state.is_playing
    assert not app_state.game_over
    assert app_state.ball_x == 300
    assert app_state.ball_y == 50
    assert app_state.ball_dx == 5
    assert app_state.ball_dy == 5
    assert app_state.paddle_x == 260


def test_start_game_state_transition(app_state_instance):
    app_state = app_state_instance
    # Initial state should be not playing, not game over
    assert not app_state.is_playing
    assert not app_state.game_over
    assert app_state.score == 0

    # Simulate some game progress before restarting
    app_state.score = 50
    app_state.game_over = True
    app_state.ball_x = 100
    app_state.ball_y = 100

    app_state.start_game()

    # After starting the game, it should be playing, not game over, and score reset
    assert app_state.is_playing
    assert not app_state.game_over
    assert app_state.score == 0
    assert app_state.ball_x == 300
    assert app_state.ball_y == 50
    assert app_state.ball_dx == 5
    assert app_state.ball_dy == 5
    assert app_state.paddle_x == 260


def test_paddle_movement_with_buttons(app_state_instance):
    app_state = app_state_instance
    app_state.is_playing = True  # Paddle should only move when game is playing
    initial_paddle_x = app_state.paddle_x

    # Move left
    app_state.move_paddle_left()
    assert app_state.paddle_x < initial_paddle_x

    # Test boundary for moving left
    app_state.paddle_x = 0
    app_state.move_paddle_left()
    assert app_state.paddle_x == 0

    # Move right
    app_state.move_paddle_right()
    assert app_state.paddle_x > 0

    # Test boundary for moving right (game_area width 600 - paddle width 80 = 520)
    app_state.paddle_x = 520
    app_state.move_paddle_right()
    assert app_state.paddle_x == 520

    # Test no movement when not playing
    app_state.is_playing = False
    app_state.paddle_x = initial_paddle_x
    app_state.move_paddle_left()
    assert app_state.paddle_x == initial_paddle_x


def test_score_and_game_over(app_state_instance):
    app_state = app_state_instance
    
    # Test increment_score
    initial_score = app_state.score
    app_state.increment_score()
    assert app_state.score == initial_score + 1

    # Test check_game_over
    app_state.is_playing = True # Game must be playing for game over to be effective
    app_state.game_over = False

    # Simulate ball above game over threshold
    app_state.ball_y = 10
    app_state.check_game_over()
    assert not app_state.game_over
    assert app_state.is_playing

    # Simulate ball below game over threshold
    app_state.ball_y = -1
    app_state.check_game_over()
    assert app_state.game_over
    assert not app_state.is_playing # Game should stop playing