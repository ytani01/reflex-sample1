"""Welcome to Reflex! This file outlines the steps to create a basic app."""

import reflex as rx


class State(rx.State):
    """The app state."""


def index() -> rx.Component:
    # Welcome Page (Index)
    return rx.container(
        rx.center(
            rx.vstack(
                rx.hstack(
                    rx.text(
                        "Score: 0",
                        id="score_display",
                        font_size="1.5em",
                        margin_bottom="1em",
                    ),
                    width="100%",
                    justify="end",
                ),
                rx.box(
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
