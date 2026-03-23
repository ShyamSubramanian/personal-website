from typing import Callable

import reflex as rx
from webapp import styles
from webapp.route import Route

from .blogpage_config import BlogpageConfig

DEFAULT_TITLE = "My Web App"


class SidebarState(rx.State):
    open: bool = False

    def trigger(self):
        self.open = not self.open

    def on_change(self, active):
        self.open = active != ""


def blogpage(
    path: str,
    title: str = DEFAULT_TITLE,
    description: str | None = None,
    image: str | None = None,
    props=None,
    add_as_page=True,
    on_load=None,
    show_patterns=True,
) -> Callable:
    """A template that most pages on the reflex.dev site should use.

    This template wraps the webpage with the navbar and footer.

    Args:
        path: The path of the page.
        title: The title of the page.
        props: Props to apply to the template.
        add_as_page: whether to add the route to the app pages.

    Returns:
        A wrapper function that returns the full webpage.
    """

    props = props or {}
    Config = props.pop("config", BlogpageConfig)

    def blogpage(contents: Callable[[], Route]) -> Route:
        """Wrapper to create a templated route.

        Args:
            contents: The function to create the page route.

        Returns:
            The templated route.
        """

        def wrapper(*children, **props) -> rx.Component:
            """The template component.

            Args:
                children: The children components.
                props: The props to apply to the component.

            Returns:
                The component with the template applied.
            """
            # Import here to avoid circular imports.
            from webapp.components.icons.patterns import default_patterns
            from webapp.components.webpage.footer import footer
            from webapp.components.webpage.navbar import navbar
            from webapp.components.webpage.sidebar import sidebar

            # Wrap the component in the template.
            return rx.flex(
                rx.box(
                    *default_patterns(),
                    position="absolute",
                    top=0,
                    left=0,
                    width="100%",
                    height="100%",
                    z_index=-1,
                )
                if show_patterns
                else rx.fragment(),
                rx.box(
                    navbar(
                        Config.app_logo,
                        Config.app_name,
                        Config.app_navlinks,
                        show_theme_toggle=Config.show_theme_toggle,
                        bg=Config.app_header_bg,
                        color=Config.app_header_color,
                    ),
                    class_name="navbar",
                    position="sticky",
                    top=0,
                    width="100%",
                    z_index=10,
                )
                if Config.has_navbar
                else rx.fragment(),
                rx.hstack(
                    rx.box(
                        rx.box(
                            sidebar(
                                Config.sidebar_items,
                                Config.sidebar_content,
                                variant="tab",
                                on_change=SidebarState.on_change,
                            )
                            if Config.sidebar_variant == "tab"
                            else sidebar(Config.sidebar_items),
                            position="fixed",
                            z_index="8",
                        ),
                        flex_shrink="0",
                        width=rx.cond(SidebarState.open, "24em", "4em"),
                        transition="width.5s cubic-bezier(.32, .72, 0, 1)",
                    )
                    if Config.has_sidebar
                    else rx.fragment(),
                    rx.vstack(
                        rx.box(
                            contents(*children, **props),
                            flex="1",
                            width="100%",
                            # height="100vh" if Config.has_footer else "100%",
                            # padding_x="4em",
                            # padding_top="2em"
                        ),
                        footer(
                            Config.app_logo,
                            Config.app_name,
                            Config.copyright,
                            Config.socials,
                            Config.footer_navlinks,
                        )
                        if Config.has_footer
                        else rx.fragment(),
                        # padding="3em",
                        justify_content="center",
                        align_items="center",
                        width=rx.cond(
                            SidebarState.open, r"calc(100%-26em)", r"calc(100%-6em)"
                        )
                        if Config.has_sidebar
                        else "100%",
                    ),
                    width="100%",
                    height="100%",
                ),
                font_family=styles.SANS,
                align_items="center",
                justify_content="start",
                width="100%",
                height="100%",
                position="relative",
                direction="column",
                **props,
            )

        return Route(
            path=path,
            title=title,
            description=description,
            image=image,
            component=wrapper,
            add_as_page=add_as_page,
            on_load=on_load,
        )

    return blogpage
