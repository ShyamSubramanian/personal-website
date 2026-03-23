import reflex as rx
from webapp.components.applib.navbar import navbar as navbar_layout
from webapp.utils.rx_utils import conditional_render


class NavbarState(rx.State):
    mobile_menu_open: bool = False

    def toggle_mobile_menu(self):
        self.mobile_menu_open = not self.mobile_menu_open

    def close_mobile_menu(self):
        self.mobile_menu_open = False


def navbar_root(*children, **props):
    return rx.hstack(*children, justify="between", align_items="center", **props)


def navbar_group(*children, **props):
    return rx.hstack(*children, **props)


def navbar_header(logo, title):
    return rx.link(
        rx.hstack(
            rx.image(src=logo, width="2.25em", height="auto", border_radius="25%"),
            rx.heading(
                title,
                weight="bold",
                size=rx.breakpoints(
                    initial="5",
                    md="6",
                    lg="7",
                ),
                align_self="center",
            ),
            align_items="center",
            spacing="3",
        ),
        href="/",
        underline="none",
        color="inherit",
        class_name="cursor-pointer",
    )


def navbar_nav(*children, **props):
    return navbar_group(*children, spacing="6", **props)


def navbar_navlink(icon, text, url):
    current_path = rx.State.router.page.raw_path
    is_home = url == "/"
    is_active = rx.cond(
        is_home,
        current_path == "/",
        (current_path == url) | current_path.startswith(f"{url}/"),
    )

    return rx.link(
        rx.hstack(
            rx.icon(icon),
            rx.text(text, size="4", weight="medium"),
            align_items="center",
            spacing="2",
        ),
        href=url,
        underline="none",
        color="inherit",
        padding_x="0.25rem",
        padding_top="0.25rem",
        padding_bottom="0.5rem",
        box_shadow=rx.cond(
            is_active,
            "inset 0 -2px 0 rgba(234, 179, 8, 0.95)",
            "none",
        ),
        class_name="transition-all duration-200",
    )


def navbar_mobile_button():
    return rx.button(
        rx.icon("menu", size=20),
        on_click=NavbarState.toggle_mobile_menu,
        variant="ghost",
        color="#f0f8ff",
        padding="0.5rem",
        min_width="auto",
        border_radius="999px",
        class_name="min-[940px]:hidden",
    )


def navbar_mobile_menu(links):
    return rx.cond(
        NavbarState.mobile_menu_open,
        rx.box(
            rx.vstack(
                *[
                    rx.link(
                        rx.hstack(
                            rx.icon(it["icon"]),
                            rx.text(it["text"], size="4", weight="medium"),
                            align_items="center",
                            spacing="2",
                            width="100%",
                        ),
                        href=it["url"],
                        underline="none",
                        color="inherit",
                        width="100%",
                        padding_x="0.25rem",
                        padding_y="0.6rem",
                        on_click=NavbarState.close_mobile_menu,
                    )
                    for it in links
                ],
                align_items="start",
                spacing="2",
                width="100%",
            ),
            width="100%",
            margin_top="0.75rem",
            padding_top="0.5rem",
            border_top="1px solid rgba(255, 255, 255, 0.18)",
            class_name="min-[940px]:hidden",
        ),
        rx.fragment(),
    )


class Navbar:
    root = staticmethod(navbar_root)
    group = staticmethod(navbar_group)
    header = staticmethod(navbar_header)
    nav = staticmethod(navbar_nav)
    navlink = staticmethod(navbar_navlink)

    def __call__(self, icon, title, links, show_theme_toggle=False, **props):
        return navbar_layout(
            rx.vstack(
                self.root(
                    self.group(
                        self.header(icon, title),
                        conditional_render(
                            show_theme_toggle,
                            rx.color_mode.button(
                                align_self="center",
                            ),
                            rx.fragment(),
                        ),
                        spacing="3",
                    ),
                    self.group(
                        rx.box(
                            self.nav(
                                *[
                                    self.navlink(it["icon"], it["text"], it["url"])
                                    for it in links
                                ],
                                class_name="hidden min-[940px]:flex",
                            ),
                            navbar_mobile_button(),
                            display="flex",
                            justify_content="flex-end",
                            width="100%",
                        )
                    ),
                    width="100%",
                ),
                navbar_mobile_menu(links),
                width="100%",
                spacing="0",
            ),
            **props,
        )


navbar = Navbar()
