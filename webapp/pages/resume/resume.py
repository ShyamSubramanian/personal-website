import reflex as rx

from webapp.pages.config import Config
from webapp.templates.webpage import webpage

RESUME_PDF_URL = "/resume-files/SHYAM%20SUBRAMANIAN%20RESUME.pdf"


@webpage(
    path="/resume",
    title="Shyam | Resume",
    add_as_page=True,
    props={"config": Config},
)
def resume():
    return rx.el.section(
        rx.vstack(
            rx.flex(
                rx.spacer(),
                rx.link(
                    rx.button(
                        "Download Resume",
                        rx.icon("download", size=14),
                        size="2",
                        cursor="pointer",
                    ),
                    href=RESUME_PDF_URL,
                    is_external=True,
                    download=True,
                ),
                width="100%",
            ),
            rx.box(
                rx.el.iframe(
                    src=RESUME_PDF_URL,
                    title="Resume PDF Viewer",
                    class_name="w-full h-full border-0 rounded-lg",
                ),
                width="100%",
                height="100vh",
                border="1px solid",
                border_color=rx.color_mode_cond(light="#D7DCE7", dark="#303236"),
                border_radius="12px",
                overflow="hidden",
            ),
            width="100%",
            max_width="1100px",
            spacing="4",
            padding_y="2em",
        ),
        class_name="flex flex-col justify-start items-center gap-4 mx-auto mt-0 mb-8 px-4 lg:px-6 pt-0 w-full max-w-6xl",
    )
