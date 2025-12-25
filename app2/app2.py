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
                400 - 80, self.paddle_x + 20
            )  # 400 is game_area width, 80 is paddle width

    def check_game_over(self):
        if self.ball_y <= 0:  # Ball reached bottom
            self.game_over = True
            self.is_playing = False

    def update_ball_position(self):
        if not self.is_playing or self.game_over:
            return

        # Move ball
        self.ball_x += self.ball_dx
        self.ball_y += self.ball_dy

        # Wall collision (left/right)
        if self.ball_x <= 0 or self.ball_x >= 400 - 15: # 400 is game_area width, 15 is ball width
            self.ball_dx *= -1

        # Wall collision (top)
        if self.ball_y >= 400 - 15: # 400 is game_area height, 15 is ball height
            self.ball_dy *= -1

        # Paddle collision
        if (
            self.ball_y <= 10 + 10  # Ball bottom within paddle height (paddle bottom 10px, height 10px)
            and self.ball_y >= 10 # Ball top at or below paddle bottom
            and self.ball_x >= self.paddle_x
            and self.ball_x <= self.paddle_x + 80 # 80 is paddle width
            and self.ball_dy < 0 # Ball is moving downwards
        ):
            self.ball_dy *= -1
            self.increment_score()

        self.check_game_over()

    def increment_score(self):
        self.score += 1


def index() -> rx.Component:
    # Welcome Page (Index)
    return rx.container(
        rx.center(
            rx.cond(
                State.is_playing & ~State.game_over, # Only run game loop if playing and not game over
                rx.box(rx.moment(key=str(State.is_playing), interval=50, on_change=State.update_ball_position, format=""), display="none"),
            ),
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
                        width=f"calc(80 / 400 * 100%)",
                        height=f"calc(10 / 400 * 100%)",
                        background_color="blue",
                        position="absolute",
                        bottom=f"calc(10 / 400 * 100%)",
                        left=f"calc({State.paddle_x} / 400 * 100%)",  # Bind to State.paddle_x
                    ),
                    rx.box(
                        id="ball",
                        width=f"calc(15 / 400 * 100%)",
                        height=f"calc(15 / 400 * 100%)",
                        background_color="red",
                        border_radius="50%",
                        position="absolute",
                        bottom=f"calc({State.ball_y} / 400 * 100%)",  # Bind to State.ball_y
                        left=f"calc({State.ball_x} / 400 * 100%)",  # Bind to State.ball_x
                    ),
                    id="game_area",
                    width="100%", # Use 100% width of its parent vstack
                    max_width="400px", # Max width should be 400px for a square game
                    aspect_ratio="1", # Maintain aspect ratio 1:1 for a square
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
                        ~State.is_playing, # Only show start button if not playing
                        rx.button(
                            "Press to Start!", # Simplified message
                            on_click=State.start_game,
                            id="start_button",
                            font_size="2em",
                            margin_top="1em",
                            color="blue",
                        ),
                        rx.box(), # Empty box when playing or game over
                    ),
                ),
                rx.cond(
                    State.is_playing & ~State.game_over, # Only show paddle buttons when playing
                    rx.hstack(
                        rx.button("Left", on_click=State.move_paddle_left),
                        rx.button("Right", on_click=State.move_paddle_right),
                        margin_top="1em",
                        spacing="2",
                    ),
                    rx.box(), # Empty box when not playing
                ),
                align="center",
                width="100%",
            ),
        ),
        fluid=True,
        on_mount=State.reset_game_state,
    )


app = rx.App(
    head_components=[
        rx.el.link(rel="manifest", href="/assets/manifest.json"),
        rx.script(
            """
            if ('serviceWorker' in navigator) {
              window.addEventListener('load', () => {
                navigator.serviceWorker.register('/assets/sw.js').then(registration => {
                  console.log('SW registered: ', registration);
                }).catch(registrationError => {
                  console.log('SW registration failed: ', registrationError);
                });
              });
            }
            """
        ),
    ]
)
app.add_page(index)
