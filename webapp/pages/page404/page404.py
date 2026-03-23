import reflex as rx

from webapp.flexdown import markdown_with_shiki
from webapp.pages.config import Config
from webapp.templates.webpage import webpage

contents = f"""
# Page Not Found

The page at `{rx.State.router.page.raw_path}` doesn't exist.
"""


@webpage(
    path="/404",
    title="Page Not Found · Personal Website",
    add_as_page=False,
    props={"config": Config},
)
def page404():
    return rx.box(
        markdown_with_shiki(contents),
        class_name="h-[80vh] w-full flex flex-col items-center justify-center",
    )
