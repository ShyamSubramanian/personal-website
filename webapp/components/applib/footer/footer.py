import reflex as rx


def footer(*children, **props) -> rx.Component:
    return rx.el.footer(
        rx.vstack(
            rx.divider(),
            *children,
            spacing="8",
            padding_x="4em",
            padding_y="2em",
            **props
        ),
        width="100%"
    )