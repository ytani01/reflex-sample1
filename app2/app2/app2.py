"""Welcome to Reflex! This file outlines the steps to create a basic app."""

import reflex as rx


class State(rx.State):
    """The app state."""

    score: int = 0
    is_playing: bool = False
    game_over: bool = False
    ball_x: int = 300  # Ball X position
    ball_y: int = 50  # Ball Y position
    ball_dx: int = 5  # Ball X direction speed
    ball_dy: int = 5  # Ball Y direction speed
    paddle_x: int = 260  # Paddle X position

    def reset_game_state(self):
        self.score = 0
        self.is_playing = False
        self.game_over = False
        self.ball_x = 300
        self.ball_y = 50
        self.ball_dx = 5
        self.ball_dy = 5
        self.paddle_x = 260

    def start_game(self):
        self.reset_game_state()
        self.is_playing = True

    def move_paddle_left(self):
        if self.is_playing and not self.game_over:
            self.paddle_x = max(0, self.paddle_x - 20)

    def move_paddle_right(self):
        if self.is_playing and not self.game_over:
            self.paddle_x = min(
                600 - 80, self.paddle_x + 20
            )  # 600 is game_area width, 80 is paddle width

    def check_game_over(self):
        if self.ball_y <= 0:  # Ball reached bottom
            self.game_over = True
            self.is_playing = False

    def update_ball_position(self):
        # This will be implemented in a later task
        # For now, just check game over condition
        self.check_game_over()

    def increment_score(self):
        self.score += 1


def index() -> rx.Component:
    # Welcome Page (Index)
    return rx.container(
        rx.center(
            rx.vstack(
                rx.hstack(
                    rx.text(
                        f"Score: {State.score}",  # Bind to State.score
                        id="score_display",
                        font_size="1.5em",
                        margin_bottom="1em",
                    ),
                    width="100%",
                    justify="end",
                ),
                rx.box(
                    rx.box(
                        id="paddle",
                        width="80px",
                        height="10px",
                        background_color="blue",
                        position="absolute",
                        bottom="10px",
                        left=f"{State.paddle_x}px",  # Bind to State.paddle_x
                    ),
                    rx.box(
                        id="ball",
                        width="15px",
                        height="15px",
                        background_color="red",
                        border_radius="50%",
                        position="absolute",
                        bottom=f"{State.ball_y}px",  # Bind to State.ball_y
                        left=f"{State.ball_x}px",  # Bind to State.ball_x
                    ),
                    id="game_area",
                    width="600px",
                    height="400px",
                    border="2px solid black",
                    background_color="lightgray",
                    position="relative",
                    overflow="hidden",
                ),
                rx.cond(
                    State.game_over,
                    rx.vstack(
                        rx.text(
                            "Game Over!",
                            id="game_message",
                            font_size="2em",
                            margin_top="1em",
                            color="red",
                        ),
                        rx.button(
                            "Restart Game",
                            on_click=State.start_game,
                            margin_top="1em",
                        ),
                    ),
                    rx.cond(
                        ~State.is_playing
                        & ~State.game_over,  # Not playing and not game over
                        rx.text(
                            "Press SPACE to Start!",
                            id="game_message",
                            font_size="2em",
                            margin_top="1em",
                            color="blue",
                        ),
                        rx.text(""),  # Empty text when playing
                    ),
                ),
                rx.cond(
                    State.is_playing
                    & ~State.game_over,  # Only show buttons when playing
                    rx.hstack(
                        rx.button("Left", on_click=State.move_paddle_left),
                        rx.button("Right", on_click=State.move_paddle_right),
                        margin_top="1em",
                        spacing="2",
                    ),
                    rx.box(),  # Empty box when not playing
                ),
                align="center",
                width="100%",
            ),
            width="100vw",
            height="100vh",
        ),
        fluid=True,
        on_mount=State.reset_game_state,
    )


app = rx.App()
app.add_page(index)

