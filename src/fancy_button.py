#
#  Import LIBRARIES
from typing import Any

import flet as ft

#  Import FILES
#  ______________________
#


@ft.component
def FancyButton(text: str, color: str = ft.Colors.BLUE) -> ft.GestureDetector:
    is_hovered, set_hovered = ft.use_state(initial=False)  # type: ignore

    # We cast it to a local variable to help Pylance understand it's a bool
    hover_active: bool = is_hovered

    def on_hover(e: Any) -> None:
        set_hovered(e.data == "true")

    # We wrap the Container in a GestureDetector to provide the mouse_cursor
    return ft.GestureDetector(
        mouse_cursor=ft.MouseCursor.CLICK,
        on_hover=on_hover,
        content=ft.Container(
            content=ft.Text(value=text, color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD),
            padding=ft.Padding.symmetric(vertical=12, horizontal=24),
            bgcolor=ft.Colors.ORANGE if hover_active else color,
            border_radius=25,
            alignment=ft.Alignment.CENTER,
            animate=ft.Animation(duration=300, curve=ft.AnimationCurve.DECELERATE),
            shadow=ft.BoxShadow(blur_radius=10, color=ft.Colors.BLACK_26) if hover_active else None,
            scale=1.1 if hover_active else 1.0,
        ),
    )


# @ft.component
# def FancyButton(text: str, color: str = ft.Colors.BLUE):
#     # Local state to track if the mouse is hovering
#     is_hovered, set_hovered = ft.use_state(initial=False) # type: ignore
#     is_hovered: bool = is_hovered

#     def on_hover(e: Any) -> None:
#         set_hovered(e.data == "true")

#     return ft.Container(
#         content=ft.Text(value=text, color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD),
#         padding=ft.Padding.symmetric(vertical=12, horizontal=24),
#         bgcolor=ft.Colors.ORANGE if is_hovered else color,
#         border_radius=25,
#         alignment=ft.Alignment.CENTER,
#         on_hover=on_hover,
#         animate=ft.Animation(duration=300, curve=ft.AnimationCurve.DECELERATE),
#         shadow=ft.BoxShadow(blur_radius=10, color=ft.Colors.BLACK_26) if is_hovered else None,
#         scale=1.1 if is_hovered else 1.0,
#         mouse_cursor=ft.MouseCursor.CLICK,
#     )
