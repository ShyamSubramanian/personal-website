import reflex as rx


class TabState(rx.State):
    active: str = ""

    def activate_tab(self, tab):
        if self.active == tab:
            self.active = ""
        else:
            self.active = tab

    def on_change(self, x):
        print("No on_change method given", x)


def tabs_root(*children, **props):
    return rx.tabs.root(
        *children,
        flex="1",
        value=TabState.active,
        **props,
    )


def tabs_list(*children, **props):
    width = props.get("width", "84px")

    return rx.tabs.list(
        *children,
        size="2",
        display="flex !important",
        flexDirection="column",
        padding_y="10px",
        zIndex="1",
        width=width,
        **props,
    )


def tabs_trigger(*children, on_change=None, **props):
    if on_change is None:
        on_change = TabState.on_change

    value = props.get("value", "")
    return rx.tabs.trigger(
        *children,
        padding_x="10px",
        padding_y="30px",
        style={
            "_before": {
                "height": "100%",
                "width": "2px",
                "right": "0",
                "top": "0",
                "bottom": "auto",
                "left": "auto",
            }
        },
        on_click=[
            lambda: TabState.activate_tab(value),
            on_change(rx.cond(TabState.active == value, "", value)),
        ],
        **props,
    )


def tabs_content(*children, animate=False, **props):
    value = props.get("value", "")
    width = props.get("width", "20em")
    left = props.get("left", "84px" if animate else "")

    return rx.tabs.content(
        *children,
        padding="20px",
        boxShadow="inset -1px 0 0 0 var(--gray-a5)",
        width=f"{width} !important",
        height="100%",
        marginLeft=rx.cond(TabState.active != value, f"-{width}", "0")
        if animate
        else "0",
        transition=rx.cond(
            TabState.active == value,
            "margin-left.5s cubic-bezier(.32, .72, 0, 1)",
            "none",
        )
        if animate
        else "none",
        force_mount=animate,
        position="absolute" if animate else "relative",
        left=left,
        **props,
    )


class Tabs:
    root = staticmethod(tabs_root)
    list = staticmethod(tabs_list)
    trigger = staticmethod(tabs_trigger)
    content = staticmethod(tabs_content)


tabs = Tabs()
