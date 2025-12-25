from app2.app2.app2 import index
from reflex.components.radix.themes.typography.text import (
    Text as RxText,
)  # Correct class for rx.text
from reflex.components.radix.themes.layout.box import (
    Box as RxBox,
)  # Correct class for rx.box


def find_all_components_by_id(component, component_id, found_components=None):
    if found_components is None:
        found_components = []

    if hasattr(component, "id") and component.id == component_id:
        found_components.append(component)

    if hasattr(component, "_internal_props") and isinstance(
        component._internal_props, dict
    ):
        if component._internal_props.get("id") == component_id:
            found_components.append(component)

        # Check if it's an rx.cond component
        if "cond_state" in component._internal_props:
            # Recursively search in true_value and false_value branches
            if "true_value" in component._internal_props:
                find_all_components_by_id(
                    component._internal_props["true_value"],
                    component_id,
                    found_components,
                )
            if "false_value" in component._internal_props:
                find_all_components_by_id(
                    component._internal_props["false_value"],
                    component_id,
                    found_components,
                )

    if hasattr(component, "children") and component.children:
        if isinstance(component.children, list):
            for child in component.children:
                find_all_components_by_id(child, component_id, found_components)
        else:
            find_all_components_by_id(
                component.children, component_id, found_components
            )
    return found_components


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
    score_display = find_all_components_by_id(root_component, "score_display")[0]
    assert score_display is not None
    assert isinstance(score_display, RxText)
    assert (
        _get_component_text_content(score_display.children[0])
        == '("Score: "+reflex___state____state__app2___app2___app2____state.score_rx_state_)'
    )

    # Verify game area
    game_area = find_all_components_by_id(root_component, "game_area")[0]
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
    paddle = find_all_components_by_id(game_area, "paddle")[0]
    assert paddle is not None
    assert isinstance(paddle, RxBox)

    # Verify ball
    ball = find_all_components_by_id(game_area, "ball")[0]
    assert ball is not None
    assert isinstance(ball, RxBox)

    # Verify game message - check both conditional messages exist
    game_messages = find_all_components_by_id(root_component, "game_message")

    # Expecting two game_message components in the tree due to rx.cond
    assert len(game_messages) == 2

    start_message = None
    game_over_message = None
    for msg_comp in game_messages:
        content = _get_component_text_content(msg_comp.children[0])
        if content == '"Press SPACE to Start!"':
            start_message = msg_comp
        elif content == '"Game Over!"':
            game_over_message = msg_comp

    assert start_message is not None
    assert game_over_message is not None

    # Assert that "Press SPACE to Start!" is the one that would be visible
    # This part is more complex as it requires evaluating the cond_state at test time.
    # For now, we assert that both message components exist.
    # The current test setup doesn't allow easy evaluation of State in test context
    # so we can't assert which rx.cond branch is taken directly.
    # Instead, we assert that the structure to support it is there.
