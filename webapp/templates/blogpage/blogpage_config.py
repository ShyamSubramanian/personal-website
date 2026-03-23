import reflex as rx


class BlogpageConfig:
    # navbar
    has_navbar = True
    app_logo = "/logo.png"
    app_name = "Shyam Subramanian"
    app_navlinks = [
        {"text": "Home", "icon": "home", "url": "/"},
        {"text": "Work", "icon": "folder-kanban", "url": "/work"},
        # {"text": "Blog", "icon": "rss", "url": "/blog"},
        # {"text": "Collections", "icon": "library", "url": "/collections"},
        {"text": "Resume", "icon": "clipboard-list", "url": "/resume"},
        {"text": "Contact", "icon": "circle-user", "url": "/contact"},
    ]
    app_header_bg = "#202248"
    app_header_color = "#f0f8ff"
    show_theme_toggle = True

    # sidebar
    has_sidebar = False
    sidebar_variant = "tab"
    sidebar_items = [{"text": "Settings", "icon": "settings", "url": "/"}]
    sidebar_content = [rx.fragment()]

    # footer
    has_footer = True
    copyright = "© All rights reserved. 2026."
    socials = [
        {"icon": "linkedin", "url": "https://www.linkedin.com/in/shyamsubramanian/"},
        {"icon": "github", "url": "https://github.com/ShyamSubramanian"},
    ]
    footer_navlinks = [
        {
            "group": "CONTENT",
            "links": [
                {"text": "Work", "url": "/work"},
                {"text": "Blog", "url": "/blog"},
                # {"text": "Collections", "url": "/collections"},
            ],
        },
        {
            "group": "QUICK LINKS",
            "links": [
                {"text": "Home", "url": "/"},
                {"text": "Resume", "url": "/resume"},
                # {"text": "About", "url": "/about"},
                {"text": "Contact", "url": "/contact"},
            ],
        },
    ]
