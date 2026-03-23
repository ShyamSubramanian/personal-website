import reflex as rx


def sidebar(*children, **props) -> rx.Component:
    return rx.vstack(
        *children,
        padding_x="0.5em",
        padding_y="1.5em",
        height="100vh",
        **props
    )