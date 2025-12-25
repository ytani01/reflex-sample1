from app2.app2 import index
from reflex.components.radix.themes.typography.text import (
    Text as RxText,
)  # Correct class for rx.text
from reflex.components.radix.themes.layout.box import (
    Box as RxBox,
)  # Correct class for rx.box


def find_component_by_id(component, component_id):
    # Reflex components often store their attributes as direct attributes on the object
    # For ID, it's typically component.id if it was passed directly as id=...
    if hasattr(component, "id") and component.id == component_id:
        return component

    # For components like rx.Container, the id might be part of the _internal_props
    if hasattr(component, "_internal_props") and isinstance(
        component._internal_props, dict
    ):
        if component._internal_props.get("id") == component_id:
            return component

    if hasattr(component, "children") and component.children:
        # Children can be a list or a single component
        if isinstance(component.children, list):
            for child in component.children:
                found = find_component_by_id(child, component_id)
                if found:
                    return found
        else:  # Single child component
            found = find_component_by_id(component.children, component_id)
            if found:
                return found
    return None


def _get_component_text_content(component_child):
    if isinstance(component_child, dict):
        return (
            str(component_child.get("contents"))
            if component_child.get("contents") is not None
            else None
        )
    return str(component_child) if component_child is not None else None


def test_game_layout_initial_display():
    # 1. Call the index function to get the root component
    root_component = index()

    # 2. Assert that the returned rx.Component contains the expected child components
    # Verify score display
    score_display = find_component_by_id(root_component, "score_display")
    assert score_display is not None
    assert isinstance(score_display, RxText)
    assert (
        _get_component_text_content(score_display.children[0])
        == '("Score: "+reflex___state____state__app2___app2____state.score_rx_state_)'
    )

    # Verify game area
    game_area = find_component_by_id(root_component, "game_area")
    assert game_area is not None
    assert isinstance(game_area, RxBox)
    assert (
        getattr(game_area, "width", None) == "600px"
        or game_area._internal_props.get("width") == "600px"
    )
    assert (
        getattr(game_area, "height", None) == "400px"
        or game_area._internal_props.get("height") == "400px"
    )

    # Verify paddle
    paddle = find_component_by_id(game_area, "paddle")
    assert paddle is not None
    assert isinstance(paddle, RxBox)

    # Verify ball
    ball = find_component_by_id(game_area, "ball")
    assert ball is not None
    assert isinstance(ball, RxBox)

    # Verify game message
    game_message = find_component_by_id(root_component, "game_message")
    assert game_message is not None
    assert isinstance(game_message, RxText)
    assert (
        _get_component_text_content(game_message.children[0])
        == '"Press SPACE to Start!"'
    )
