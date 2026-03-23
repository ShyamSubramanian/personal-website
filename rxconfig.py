import reflex as rx

config = rx.Config(
    app_name="webapp",
    telemetry_enabled=False,
    frontend_packages=[
        "tailwindcss-animated",
    ],
    plugins=[rx.plugins.TailwindV4Plugin(), rx.plugins.SitemapPlugin()],
)
