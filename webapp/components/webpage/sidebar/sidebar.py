import reflex as rx
from webapp.components.applib.sidebar import sidebar as sidebar_layout
from webapp.components.applib.tabs import tabs


def sidebar_root(*children, **props):
    return rx.vstack(*children, justify="between", **props)


def sidebar_group(*children, **props):
    return rx.vstack(*children, **props)


def sidebar_link_item(icon, text, url):
    return rx.link(
        rx.vstack(
            rx.icon(icon, size=30),
            rx.text(text, size="4") if text else "",
            width="100%",
            padding_x="0.5rem",
            padding_y="0.75rem",
            align="center",
            style={
                "border-radius": "0.5em",
            },
        ),
        href=url,
        underline="none",
        weight="medium",
        width="100%",
    )


def sidebar_tab_root(*children, **props):
    return tabs.root(*children, orientation="vertical", **props)


def sidebar_tab_list(*children, **props):
    return tabs.list(*children, **props)


def sidebar_tab_item(icon, text, on_change=None):
    return tabs.trigger(
        rx.vstack(
            rx.icon(icon, size=30),
            width="100%",
            align="center",
        ),
        value=text,
        on_change=on_change,
    )


def sidebar_tab_content(*children, **props):
    return tabs.content(*children, **props)


def sidebar_items(*children, **props):
    return sidebar_group(*children, **props)


class Sidebar:
    root = staticmethod(sidebar_root)
    group = staticmethod(sidebar_group)
    items = staticmethod(sidebar_items)
    link_item = staticmethod(sidebar_link_item)
    tab_root = staticmethod(sidebar_tab_root)
    tab_list = staticmethod(sidebar_tab_list)
    tab_item = staticmethod(sidebar_tab_item)
    tab_content = staticmethod(sidebar_tab_content)

    def __call__(self, items, content=None, variant="link", on_change=None, **props):
        return sidebar_layout(
            self.root(
                self.group(
                    self.items(
                        self.tab_root(
                            self.tab_list(
                                *[
                                    self.tab_item(
                                        item["icon"], item["text"], on_change=on_change
                                    )
                                    for item in items
                                ]
                            ),
                            *[
                                self.tab_content(item_content, value=item["text"])
                                for item, item_content in zip(items, content)
                            ],
                        ),
                        flex="1",
                    )
                    if variant == "tab"
                    else self.items(
                        *[
                            self.link_item(item["icon"], item["text"], item["url"])
                            for item in items
                        ]
                    ),
                    flex="1" if variant == "tab" else "none",
                ),
                flex="1" if variant == "tab" else "none",
            ),
            **{"padding": "0" if variant == "tab" else {}},
            **props,
        )


sidebar = Sidebar()
