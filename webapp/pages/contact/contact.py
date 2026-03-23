import reflex as rx

from webapp.components.webpage.comps import h1_title
from webapp.pages.config import Config
from webapp.templates.webpage import webpage

FORMSPREE_URL = "https://formspree.io/f/xwvrnaer"


@webpage(
    path="/contact",
    title="Shyam | Contact",
    add_as_page=True,
    show_patterns=False,
    props={"config": Config},
)
def contact():
    return rx.box(
        rx.vstack(
            h1_title(title="Contact"),
            rx.text(
                "Have a project, role, or collaboration in mind? Send me a note.",
                class_name="font-md text-balance text-slate-10 text-center w-full",
            ),
            class_name="section-header mb-4",
        ),
        rx.html(
            f"""
            <form action="{FORMSPREE_URL}" method="POST" target="_blank" class="w-full max-w-2xl mx-auto flex flex-col gap-4">
              <input
                type="text"
                name="name"
                placeholder="Your name"
                required
                class="w-full rounded-lg border border-slate-5 dark:border-slate-7 bg-white dark:bg-slate-3 px-3 py-2 text-slate-12 outline-none"
              />
              <input
                type="email"
                name="email"
                placeholder="Your email"
                required
                class="w-full rounded-lg border border-slate-5 dark:border-slate-7 bg-white dark:bg-slate-3 px-3 py-2 text-slate-12 outline-none"
              />
              <input
                type="text"
                name="subject"
                placeholder="Subject"
                class="w-full rounded-lg border border-slate-5 dark:border-slate-7 bg-white dark:bg-slate-3 px-3 py-2 text-slate-12 outline-none"
              />
              <textarea
                name="message"
                placeholder="Your message"
                required
                rows="7"
                class="w-full rounded-lg border border-slate-5 dark:border-slate-7 bg-white dark:bg-slate-3 px-3 py-2 text-slate-12 outline-none"
              ></textarea>
              <input type="hidden" name="_subject" value="New contact form message" />
              <button
                type="submit"
                class="inline-flex items-center justify-center rounded-lg border px-4 py-2 font-medium text-white transition-colors cursor-pointer bg-[#5b5bd6] border-[#5b5bd6] hover:bg-[#5151cd]"
              >
                Send Message
              </button>
            </form>
            """,
            class_name="w-full"
        ),
        class_name="flex flex-col justify-center items-center gap-10 mx-auto mb-20 px-4 lg:px-6 pt-24 w-full max-w-6xl",
    )
