"""Welcome to Reflex! This file outlines the steps to create a basic app."""

import reflex as rx


class State(rx.State):
    """The app state."""
    score: int = 0

def index() -> rx.Component:
    # Welcome Page (Index)
    return rx.container(
        rx.center(
            rx.vstack(
                rx.hstack(
                    rx.text(
                        f"Score: {State.score}", # Bind to State.score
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
                        left="calc(50% - 40px)", # Centered
                    ),
                    rx.box(
                        id="ball",
                        width="15px",
                        height="15px",
                        background_color="red",
                        border_radius="50%",
                        position="absolute",
                        bottom="25px", # Above paddle
                        left="calc(50% - 7.5px)", # Centered
                    ),
                    id="game_area",
                    width="600px",
                    height="400px",
                    border="2px solid black",
                    background_color="lightgray",
                    position="relative",
                    overflow="hidden",
                ),
                rx.text(
                    "Press SPACE to Start!",
                    id="game_message",
                    font_size="2em",
                    margin_top="1em",
                    color="blue",
                ),
                align="center",
                width="100%",
            ),
            width="100vw",
            height="100vh",
        ),
        fluid=True,
    )


app = rx.App()
app.add_page(index)
