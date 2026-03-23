import reflex as rx


def navbar(*children, **props) -> rx.Component:
    return rx.box(
        *children,
        padding="1em",
        width="100%",
        box_shadow="2.0px 4.0px 4.0px hsl(0deg 0% 0% / 0.38)",
        **props
    )