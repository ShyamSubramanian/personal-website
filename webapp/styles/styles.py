"""App styling."""

import reflex as rx

import webapp.styles.fonts as fonts
from webapp.styles.colors import c_color

font_weights = {
    "bold": "800",
    "heading": "700",
    "subheading": "600",
    "section": "600",
}


def get_code_style(color: str):
    return {
        "color": c_color(color, 9),
        "border_radius": "4px",
        "border": f"1px solid {c_color(color, 4)}",
        "background": c_color(color, 3),
        **fonts.code,
        "line_height": "1.5",
    }


def get_code_style_rdx(color: str):
    return {
        "color": rx.color(color, 11),
        "border_radius": "0.25rem",
        "border": f"1px solid {rx.color(color, 5)}",
        "background": rx.color(color, 3),
    }


cell_style = {
    **fonts.small,
    "color": c_color("slate", 11),
    "line_height": "1.5",
}

# General Styles.
SANS = "Instrument Sans"
BOLD_WEIGHT = font_weights["bold"]

DOC_BORDER_RADIUS = "6px"

# The base application style.
BASE_STYLE = {
    "font_family": SANS,
    rx.markdown: {
        "background": "transparent",
    },
}

# Stylesheets
STYLESHEETS = [
    "https://fonts.googleapis.com/css2?family=Instrument+Sans:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500;1,600;1,700&family=Space+Mono:ital,wght@0,400;0,700;1,400;1,700&family=IBM+Plex+Mono:ital,wght@0,500;0,600;1,600&family=Source+Code+Pro:wght@400;500&display=swap&family=JetBrains+Mono:wght@400;500;600;700&display=swap",
    "/header.css",
    "/animate.css",
    "custom-colors.css",
    "tailwind-theme.css",
    "custom-tabs.css",
]
