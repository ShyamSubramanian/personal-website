import reflex as rx
from webapp.components.applib.footer import footer as footer_layout


def footer_root(*children, **props):
    return rx.box(
        *children,
        width="100%",
        class_name="grid grid-cols-1 gap-8 md:grid-cols-3 md:gap-10",
        **props,
    )


def footer_group(*children, **props):
    justify = props.pop("justify", "center")
    return rx.flex(
        *children,
        width="100%",
        justify=justify,
        align="center",
        **props,
    )


def footer_sociallink(icon, url):
    return rx.link(rx.icon(icon), href=url)


def footer_socials(*children, **props):
    return rx.flex(
        *children,
        spacing="3",
        width="auto",
        justify="start",
        **props,
    )


def footer_info(logo, title, copyright, *children, **props):
    return rx.vstack(
        rx.hstack(
            rx.image(
                src=logo,
                width="2.25em",
                height="auto",
                border_radius="25%",
            ),
            rx.heading(
                title,
                size=rx.breakpoints(
                    initial="5",
                    md="6",
                    lg ="7",
                ),
                weight="bold",
            ),
            align_items="center",
        ),
        *children,
        rx.text(
            copyright,
            size="3",
            white_space="nowrap",
            weight="medium",
        ),
        spacing="4",
        width="auto",
        text_align="start",
        align_items="start",
        **props,
    )


def footer_links(heading, *children, **props):
    return rx.flex(
        rx.heading(heading, size="4", weight="bold", as_="h3"),
        children,
        spacing="4",
        width="auto",
        text_align="start",
        align_items="start",
        flex_direction="column",
        **props,
    )


def footer_link(text, url):
    return rx.link(rx.text(text, size="3"), href=url)


class Footer:
    root = staticmethod(footer_root)
    group = staticmethod(footer_group)
    info = staticmethod(footer_info)
    socials = staticmethod(footer_socials)
    sociallink = staticmethod(footer_sociallink)
    links = staticmethod(footer_links)
    link = staticmethod(footer_link)

    def __call__(self, logo, title, copyright, socials, links, **props):
        return footer_layout(
            self.root(
                self.group(
                    self.info(
                        logo,
                        title,
                        copyright,
                        self.socials(
                            *[self.sociallink(it["icon"], it["url"]) for it in socials]
                        ),
                    ),
                    justify="start",
                    class_name="order-3 md:order-1",
                ),
                *[
                    self.group(
                        self.links(
                            links_grp["group"],
                            *[
                                self.link(link["text"], link["url"])
                                for link in links_grp["links"]
                            ],
                        ),
                        justify=rx.breakpoints(
                            initial="start",
                            sm="center" if idx < len(links) - 1 else "end",
                        ),
                        class_name=f"order-{idx + 1} md:order-{idx + 2}",
                    )
                    for idx, links_grp in enumerate(links)
                ],
            ),
            **props,
        )


footer = Footer()
