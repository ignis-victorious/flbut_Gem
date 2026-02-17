#
#  Import LIBRARIES
import flet as ft

#  Import FILES
from fancy_button import FancyButton

#  ______________________
#


def app() -> ft.Column:
    # page.title = "Declarative Fancy Button"
    # page.vertical_alignment = ft.MainAxisAlignment.CENTER
    # page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    # page.bgcolor = ft.Colors.GREY_100

    # UI structure declaratively
    return ft.Column(
        controls=[
            ft.Text(value="Welcome to Flet 1.0", size=24, weight=ft.FontWeight.W_500),
            ft.Row(
                controls=[
                    FancyButton(text="Get Started", color=ft.Colors.INDIGO),
                    FancyButton(text="Learn More", color=ft.Colors.BLUE_GREY_700),
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=20,
            ),
        ],
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=30,
    )


ft.run(lambda page: page.render(component=app))  # type: ignore
