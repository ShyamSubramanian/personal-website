import reflex as rx


class Theme:
    TEXT_COLOR = "#ebe9f7"
    BACKGROUND_COLOR = "#0d0920"
    PRIMARY_COLOR = "#a194e6"
    SECONDARY_COLOR = "#2d1895"
    ACCENT_COLOR = "#3e1ce9"

    DARK_HIGHLIGHT_COLOR = "#f0c041"
    LITE_HIGHLIGHT_COLOR = "#EAB308"
    BANNER_COLOR_LITE = "#f7f8fb"
    BANNER_COLOR_DARK = "linear-gradient(to bottom, #0D1220 0%, #141A2A 100%)"

    @staticmethod
    def mode(light: str, dark: str):
        return rx.color_mode_cond(light=light, dark=dark)

    @classmethod
    def highlight(cls):
        return cls.mode(cls.LITE_HIGHLIGHT_COLOR, cls.DARK_HIGHLIGHT_COLOR)

    @classmethod
    def primary_action(cls):
        return cls.mode("#5B4DD6", "#8F84FF")

    @classmethod
    def tag_bg(cls):
        return cls.mode("#ECE9FF", "#2B245A")

    @classmethod
    def tag_text(cls):
        return cls.mode("#2D1895", "#E6E2FF")

    @classmethod
    def subtle_text(cls):
        return cls.mode("#5F6470", "#B7BED0")

    @classmethod
    def card_border(cls):
        return cls.mode("#D7DCE7", "#303236")

    @classmethod
    def hero_bg(cls):
        return cls.mode("#F5F5F1", "#111524")

    @classmethod
    def hero_title(cls):
        return cls.mode("#111827", "#F8FAFC")

    @classmethod
    def hero_text(cls):
        return cls.mode("#374151", "#D1D9E6")

    @classmethod
    def hero_muted_text(cls):
        return cls.mode("#6B7280", "#B7C0CC")

    @classmethod
    def hero_surface(cls):
        return cls.mode("white", "#182230")

    @classmethod
    def hero_surface_border(cls):
        return cls.mode("#E5E7EB", "#334155")

    @classmethod
    def hero_shadow(cls):
        return cls.mode(
            "0 10px 25px rgba(15, 23, 42, 0.08)",
            "0 10px 25px rgba(2, 6, 23, 0.35)",
        )
