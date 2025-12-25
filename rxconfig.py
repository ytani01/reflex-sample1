import reflex as rx

config = rx.Config(
    app_name="app2.app2.app2",
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
    ],
)
