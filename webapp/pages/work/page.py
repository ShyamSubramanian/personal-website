import reflex as rx
from webapp.components.icons import get_icon
from webapp.components.webpage.comps import h1_title
from webapp.flexdown import xd2 as xd
from webapp.pages.markdown_collection import get_related_items

from .paths import work_data


def more_work(current_post: dict) -> rx.Component:
    from .work import card_content

    posts = []
    for path, document in get_related_items(work_data, current_post, count=3):
        meta = document.metadata
        posts.append(card_content(meta=meta, path=f"/work/{path}"))

    return rx.el.section(
        rx.el.h2(
            "More Work",
            class_name="font-x-large gradient-heading",
        ),
        rx.box(
            *posts,
            class_name="gap-6 grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 [&>*]:min-w-[320px] w-full mb-4 blog-grid",
        ),
        class_name="flex flex-col gap-10 mt-20",
    )


def page(document, route) -> rx.Component:
    """Create a work detail page."""
    meta = document.metadata
    return rx.el.section(
        rx.el.article(
            rx.link(
                rx.box(
                    get_icon("arrow_right", class_name="rotate-180"),
                    "Back to Work",
                    class_name="box-border flex justify-center items-center gap-2 border-slate-5 bg-slate-1 hover:bg-slate-3 -mb-4 px-3 py-0.5 border rounded-full font-small text-slate-9 transition-bg cursor-pointer",
                ),
                underline="none",
                href="/work",
            ),
            rx.el.header(
                h1_title(title=meta["title"]),
                rx.el.h2(
                    str(meta["description"]),
                    class_name="font-md text-balance text-slate-10 text-center w-full",
                ),
                rx.box(
                    rx.text(meta["author"]),
                    rx.text("·"),
                    rx.moment(
                        str(meta["date"]),
                        format="MMM DD, YYYY",
                    ),
                    class_name="flex justify-center items-center gap-2 !font-normal font-small text-nowrap text-slate-9 w-full",
                ),
                class_name="section-header",
            ),
            rx.image(
                src=f"{meta['image']}",
                alt=f"Image for work project: {meta['title']}",
                loading="lazy",
                class_name="rounded-[1.125rem] w-auto object-cover max-w-full max-h-[25rem] aspect-[2/1]",
            ),
            rx.box(
                xd.render(document, document.filename),
                class_name="flex flex-col gap-4 w-full max-w-2xl",
            ),
            more_work(meta),
            class_name="flex flex-col justify-center items-center gap-12 max-w-full",
        ),
        class_name="flex flex-col justify-center items-center gap-10 mx-auto mb-20 px-4 lg:px-6 pt-24 w-full max-w-6xl",
    )
