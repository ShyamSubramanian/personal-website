import re

import reflex as rx

from webapp.pages.blog.blog import card_content
from webapp.pages.blog.paths import blog_data
from webapp.pages.config import Config
from webapp.pages.work.paths import work_data
from webapp.styles.theme import Theme
from webapp.templates.webpage import webpage

text_color = Theme.TEXT_COLOR
background_color = Theme.BACKGROUND_COLOR
primary_color = Theme.PRIMARY_COLOR
secondary_color = Theme.SECONDARY_COLOR
accent_color = Theme.ACCENT_COLOR
dark_highlight_color = Theme.DARK_HIGHLIGHT_COLOR
lite_highlight_color = Theme.LITE_HIGHLIGHT_COLOR
banner_color_lite = Theme.BANNER_COLOR_LITE
banner_color_dark = Theme.BANNER_COLOR_DARK

get_highlight_color = Theme.highlight
get_primary_action_color = Theme.primary_action
get_tag_bg_color = Theme.tag_bg
get_tag_text_color = Theme.tag_text
get_subtle_text_color = Theme.subtle_text
get_card_border_color = Theme.card_border


def highlight_text(
    text,
    highlight_words,
    highlight_color=None,
    highlight_weight="medium",
):
    if highlight_color is None:
        highlight_color = get_highlight_color()

    highlight_re = "|".join([re.escape(word) for word in highlight_words])
    text_parts = re.split(rf"({highlight_re})", text)

    return [
        part
        if part not in highlight_words
        else rx.text(
            part,
            color=highlight_color,
            as_="span",
            weight=highlight_weight,
        )
        for part in text_parts
    ]


def badge(text):
    return rx.badge(
        rx.text(
            text,
            weight="light",
        ),
        # bg=get_tag_bg_color(),
        # color=get_tag_text_color(),
        color_scheme="yellow",
        border_radius="10px",
        padding_left="8px",
        padding_right="8px",
    )


def tags(tags_list, **styles):
    root_styles = dict(styles.get("root", {}))
    wrap = root_styles.pop("wrap", False)

    tag_items = [
        rx.badge(rx.text(tag, **styles.get("text", {})), **styles.get("tag", {}))
        for tag in tags_list
    ]

    if wrap:
        return rx.flex(
            *tag_items,
            wrap="wrap",
            **root_styles,
        )

    return rx.hstack(
        tag_items,
        **root_styles,
    )


def nuggets(nuggets_list, **styles):
    root_styles = dict(styles.get("root", styles.get("tag", {})))
    wrap = root_styles.pop("wrap", False)

    nugget_items = [
        rx.flex(
            rx.icon(
                nugget.get("icon"),
                size=16,
                color=get_subtle_text_color(),
            ),
            rx.text(
                nugget.get("text"),
                size="2",
                color_scheme="gray",
            ),
            align_items="center",
            spacing="1",
            class_name=nugget.get("class_name", ""),
        )
        if not nugget.get("link", "")
        else rx.link(
            rx.flex(
                rx.icon(nugget.get("icon"), size=16),
                rx.text(nugget.get("text"), size="2"),
                align_items="center",
                spacing="1",
                class_name=nugget.get("class_name", ""),
            ),
            href=nugget.get("link"),
            color=get_subtle_text_color(),
            is_external=True,
        )
        for nugget in nuggets_list
    ]

    if wrap:
        return rx.flex(
            *nugget_items,
            wrap="wrap",
            **root_styles,
        )

    return rx.hstack(
        nugget_items,
        **root_styles,
    )


class State(rx.State):
    see_more: dict[str, bool] = {"datasci": False, "swe": False, "webdev": False}

    def on_see_more(self, value):
        if value:
            self.see_more[value] = not self.see_more[value]

    def on_load(self):
        self.see_more = {"datasci": False, "swe": False, "webdev": False}

    def reset_see_more(self):
        self.see_more = {"datasci": False, "swe": False, "webdev": False}


def profile_info():
    hero_tags = [
        "Applied NLP",
        "Multi-modal AI",
        "Agentic Systems",
        "Production ML",
    ]

    return rx.vstack(
        rx.vstack(
            rx.heading(
                "Shyam Subramanian",
                weight="bold",
                color=Theme.hero_title(),
                size=rx.breakpoints(
                    initial="7",
                    md="8",
                    lg="9",
                ),
                line_height="1.05",
                letter_spacing="-0.03em",
            ),
            job_title(),
            rx.text(
                "I enjoy solving challenging problems end-to-end at the intersection of language, vision, and human-centric systems.",
                size="4",
                color=Theme.hero_muted_text(),
                line_height="1.8",
                max_width="34rem",
            ),
            spacing="3",
            align_items="start",
            width="100%",
        ),
        # rx.flex(
        #     *[
        #         rx.badge(
        #             rx.text(
        #                 tag,
        #                 weight="medium",
        #                 color="#4B5563",
        #             ),
        #             background="#F8FAFC",
        #             border="1px solid #E5E7EB",
        #             border_radius="999px",
        #             padding_x="0.8rem",
        #             padding_y="0.35rem",
        #         )
        #         for tag in hero_tags
        #     ],
        #     wrap="wrap",
        #     spacing="3",
        #     width="100%",
        # ),
        rx.hstack(
            rx.link(
                rx.button(
                    "View Work",
                    background=lite_highlight_color,
                    color="#111827",
                    border="1px solid #EAB308",
                    border_radius="999px",
                    padding_x="1.25rem",
                    padding_y="0.9rem",
                    font_weight="600",
                    class_name="transition-all duration-200 hover:-translate-y-0.5 hover:shadow-md",
                ),
                href="/#selected-work",
                underline="none",
            ),
            rx.link(
                rx.button(
                    "Get in Touch",
                    background=Theme.hero_surface(),
                    color=Theme.hero_title(),
                    border=f"1px solid {Theme.hero_surface_border()}",
                    border_radius="999px",
                    padding_x="1.25rem",
                    padding_y="0.9rem",
                    font_weight="500",
                    class_name="transition-all duration-200 hover:-translate-y-0.5 hover:shadow-sm",
                ),
                href="/contact",
                underline="none",
            ),
            spacing="2",
            wrap="wrap",
            width="100%",
        ),
        spacing="5",
        align_items="start",
        width="100%",
        max_width="60ch",
    )


def job_title():
    return rx.text(
        "Data Scientist | ML Engineer | Researcher",
        font_size="1.2rem",
        font_weight="500",
        color=Theme.hero_text(),
        max_width="36rem",
        line_height="1.5",
    )


def profile_picture():
    return rx.hstack(
        rx.box(
            rx.image(
                src="/ProfilePic3.jpg",
                alt="Portrait of Shyam Subramanian",
                border_radius="50%",
                object_fit="cover",
                width="100%",
                height="100%",
                scale="1.5",
            ),
            width="256px",
            height="256px",
            border_radius="50%",
            border=f"4px solid {Theme.hero_surface()}",
            outline=f"1px solid {Theme.hero_surface_border()}",
            padding="0.35rem",
            background=Theme.hero_surface(),
            overflow="hidden",
        ),
        justify_content="center",
        width="100%",
        align_items="center",
    )


def profile_contacts():
    contact_list = [
        {
            "icon": "linkedin",
            "label": "LinkedIn",
            "url": "https://www.linkedin.com/in/shyamsubramanian/",
        },
        {
            "icon": "mail",
            "label": "Email",
            "url": "mailto:shyamsubramanian24@gmail.com",
        },
        {
            "icon": "github",
            "label": "GitHub",
            "url": "https://github.com/ShyamSubramanian",
        },
    ]

    return rx.hstack(
        *[
            rx.link(
                rx.box(
                    rx.icon(tag=contact["icon"], size=18, color=Theme.hero_title()),
                    background=Theme.hero_surface(),
                    border=f"1px solid {Theme.hero_surface_border()}",
                    border_radius="999px",
                    padding="0.8rem",
                    box_shadow=Theme.hero_shadow(),
                    class_name="transition-all duration-200 hover:-translate-y-0.5 hover:shadow-md",
                ),
                href=contact["url"],
                is_external=True,
                underline="none",
                title=contact["label"],
            )
            for contact in contact_list
        ],
        spacing="3",
        justify_content="center",
        wrap="wrap",
        width="100%",
    )


def location():
    return rx.hstack(
        rx.icon(tag="map-pin", size=18, color=Theme.hero_text()),
        rx.text(
            "Boston, MA",
            font_size="1rem",
            color=Theme.hero_muted_text(),
            font_weight="500",
        ),
        align_items="center",
        justify_content="center",
        spacing="2",
        width="100%",
    )


def profile_card():
    return rx.box(
        rx.box(
            rx.grid(
                rx.box(
                    profile_picture(),
                    profile_contacts(),
                    location(),
                    class_name="order-1 md:order-2",
                    display="flex",
                    flex_direction="column",
                    align_items="center",
                    gap="1.5rem",
                    width="100%",
                    max_width="20rem",
                    justify_self="center",
                ),
                rx.box(
                    profile_info(),
                    class_name="order-2 md:order-1",
                    width="100%",
                    max_width="580px",
                ),
                width="100%",
                class_name="grid grid-cols-1 md:grid-cols-[65%_35%] gap-6 lg:gap-8 items-center",
            ),
            width="100%",
            max_width="1160px",
            margin="0 auto",
            class_name="px-6 py-8 sm:px-8 sm:py-10 lg:px-12 lg:py-12",
        ),
        width="100%",
        background=Theme.hero_bg(),
        class_name="px-4 py-6 sm:px-6 sm:py-8",
    )


def section_header(title):
    return rx.flex(
        rx.hstack(
            rx.heading(
                title,
                size="7",
                weight="medium",
            ),
        ),
        rx.divider(width="80px", height="4px", background=get_highlight_color()),
        flex_direction="column",
        spacing="1",
    )


def section(title, content, width="1150px", section_id=None):
    def section_header(title):
        return rx.flex(
            rx.hstack(
                rx.heading(
                    title,
                    size="7",
                    weight="medium",
                ),
            ),
            rx.divider(width="80px", height="4px", background=get_highlight_color()),
            flex_direction="column",
            spacing="1",
        )

    return rx.box(
        rx.vstack(
            section_header(title),
            content,
            width="100%",
            spacing="6",
        ),
        width="100%",
        max_width=width,
        align_self="center",
        padding_x="2em",
        padding_y="2em",
        id=section_id,
    )


def about_me():
    title = "About Me"
    content = rx.vstack(
        rx.text(
            *highlight_text(
                """I am a Data Scientist with strong AI/ML background and Software engineering expertise focused on building end-to-end AI solutions from modeling to production. 
                        I build intelligent language and visual understanding systems that work alongside humans to solve real-world problems.    
                        """,
                [
                    "end-to-end AI solutions from modeling to production",
                ],
            ),
        ),
        rx.text(
            *highlight_text(
                """At Fidelity Investments, my recent work has focused on applying Agentic AI to reduce manual work for associates, enabling faster and more accurate customer request resolution.
                        My active areas of interest include Multi-Modal Document Understanding and Task-Oriented Dialogue Systems. 
                        This drives my research & experimentation in Agentic Document Graph Navigation and Script-Based Dialog Policy Planning.""",
                [
                    "Agentic AI",
                    "Multi-Modal Document Understanding",
                    "Task-Oriented Dialogue Systems",
                ],
            ),
        ),
        rx.text(
            *highlight_text(
                """
                    Outside of work and research, I enjoy playing piano, chess, volleyball, and visiting exciting places. If you want to jam, battle over a chess game, or share similar interests, let's connect!
                    """,
                ["let's connect!"],
            ),
        ),
        width="100%",
    )

    return section(title, content)


def education():
    def degree(name, university, year, site, link):
        return (
            rx.flex(
                rx.icon("graduation_cap", size=30),
                rx.flex(
                    rx.flex(
                        rx.text(
                            name,
                            weight="medium",
                        ),
                        rx.text(
                            year,
                            weight="medium",
                        ),
                        width="100%",
                        align_items="start",
                        class_name="flex-col gap-1 sm:flex-row sm:items-center sm:justify-between sm:gap-4",
                    ),
                    rx.flex(
                        rx.text(
                            university,
                            size="2",
                            color_scheme="gray",
                        ),
                        rx.link(
                            rx.flex(
                                rx.text(
                                    site,
                                    size="2",
                                ),
                                rx.icon(
                                    "external_link",
                                    size=13,
                                ),
                                align_items="center",
                                spacing="1",
                                cursor="pointer",
                            ),
                            color=get_subtle_text_color(),
                            href=link,
                            is_external=True,
                        ),
                        width="100%",
                        align_items="start",
                        class_name="flex-col gap-1 sm:flex-row sm:items-center sm:justify-between sm:gap-4",
                    ),
                    width="100%",
                    flex_direction="column",
                    gap="1",
                ),
                width="100%",
                align_items="start",
                class_name="flex-row gap-3 sm:gap-4",
            ),
        )

    title = "Education"
    content = rx.vstack(
        degree(
            "Master's in Business Administration",
            "University of the Cumberlands (UC)",
            "2023 - 2024",
            "ucumberlands.edu",
            "https://www.ucumberlands.edu/academics/executive/masters-business-administration",
        ),
        degree(
            "Master's in Data Science",
            "Worcester Polytechnic Institute (WPI)",
            "2018 - 2020",
            "rajalakshmi.org",
            "https://www.wpi.edu/academics/study/data-science-ms",
        ),
        degree(
            "Bachelor's in Computer Science & Engineering",
            "Rajalakshmi Engineering College (Anna University)",
            "2012 - 2016",
            "rajalakshmi.org",
            "https://www.rajalakshmi.org/departments/cse",
        ),
        width="100%",
        spacing="4",
    )

    return section(title, content)


def experience():
    def see_more_roles(value, *roles):
        return (
            rx.accordion.root(
                rx.accordion.item(
                    header=rx.text(
                        rx.cond(State.see_more[value], "Show less", "Show more"),
                        color_scheme="gray",
                        font_size="15px",
                    ),
                    content=rx.flex(
                        *roles,
                        spacing="6",
                        flex_direction="column",
                    ),
                    style={
                        "& .AccordionChevron": {"color": get_subtle_text_color()},
                        "& .AccordionContent": {
                            "color": rx.color_mode_cond(
                                light="rgb(28 32 36)",
                                dark="rgb(237 238 226)",
                            )
                        },
                    },
                    value=value,
                ),
                style={"margin-top": "-5px"},
                width="100%",
                collapsible=True,
                variant="ghost",
                on_value_change=lambda x: State.on_see_more(value),
            ),
        )

    def role(role_title, company, company_link, year, *projects):
        return rx.flex(
            rx.flex(
                rx.text(
                    role_title + " ",
                    rx.link(
                        rx.text(
                            "@ " + company,
                            as_="span",
                            color=get_highlight_color(),
                        ),
                        href=company_link,
                        is_external=True,
                    ),
                    weight="medium",
                ),
                rx.text(
                    year,
                    size="2",
                    color_scheme="gray",
                ),
                flex_direction="column",
            ),
            *projects,
            spacing="4",
            flex_direction="column",
        )

    def project(project_title, project_tags, project_content, project_link=None):
        return (
            rx.flex(
                *(
                    [
                        rx.link(
                            rx.hstack(
                                rx.text(
                                    project_title,
                                    weight="medium",
                                    font_size="14px",
                                    border_left=f"3px solid {get_highlight_color()}",
                                    padding_left="10px",
                                ),
                                rx.box(
                                    rx.icon("link", size=12),
                                ),
                                align_items="center",
                                spacing="1",
                            ),
                            href=project_link,
                            is_external=False,
                            color=rx.color_mode_cond(
                                light="rgb(28 32 36)",
                                dark="white",
                            ),
                            underline="always",
                            width="fit-content",
                            cursor="pointer",
                        )
                    ]
                    if project_link
                    else [
                        rx.text(
                            project_title,
                            weight="medium",
                            font_size="14px",
                            border_left=f"3px solid {get_highlight_color()}",
                            padding_left="10px",
                        )
                    ]
                ),
                tags(
                    project_tags,
                    text=dict(weight="light"),
                    tag=dict(
                        bg=get_tag_bg_color(),
                        color=get_tag_text_color(),
                        border_radius="10px",
                        padding_left="8px",
                        padding_right="8px",
                    ),
                    # tag=dict(
                    #     color_scheme="yellow",
                    #     border_radius="10px",
                    #     padding_left="8px",
                    #     padding_right="8px",
                    # ),
                    root=dict(
                        padding_left="10px",
                        wrap=True,
                        gap="6px"
                    ),
                ),
                project_content,
                spacing="1",
                flex_direction="column",
            ),
        )

    def render_experience_tabs(orientation, list_class_name, root_class_name):
        custom_style = {
            "& .rt-BaseTabListTrigger:where([data-state='active'], [data-active])": {
                "border_color": get_highlight_color(),
                "color": get_highlight_color(),
            }
        }
        
        return rx.tabs.root(
            rx.tabs.list(
                rx.tabs.trigger(
                    rx.html("2020 - Present <br/> Data Scientist"),
                    value="datasci"
                ),
                rx.tabs.trigger(
                    rx.html("2019 - 2020 <br/> Web Developer"),
                    value="webdev"
                ),
                rx.tabs.trigger(
                    rx.html("2016 - 2018 <br/> Software Engineer"),
                    value="swe"
                ),
                class_name=list_class_name,
                style=custom_style,
            ),
            rx.tabs.content(
                rx.vstack(
                    role(
                        "Principal Data Scientist",
                        "Fidelity Investments",
                        "https://about.fidelity.com/",
                        "Jan 2024 - Present",
                        project(
                            "Agentic AI for Service Request Automation",
                            [
                                "Multi-Agent",
                                "Tool Use",
                                "LLaMA/GPT/Claude",
                                "vLLM",
                                "OpenSearch",
                                "LangGraph",
                                "LangSmith"
                            ],
                            rx.list.unordered(
                                rx.list.item("""
                                    Developed and Deployed: A multi-agent AI system to automate contact center service request classification, description generation, and routing with human-in-the-loop validation.
                                    """),
                                rx.list.item(
                                    *highlight_text(
                                        """
                                            Impact: 10% ↑ routing accuracy, 6% ↓ rework rate, ~40% ↓ manual request creation time scaled across multiple business groups.
                                            """,
                                        [
                                            "10% ↑",
                                            "6% ↓",
                                            "~40% ↓",
                                        ],
                                        highlight_color="green",
                                    ),
                                ),
                                padding_left="10px",
                                font_size="14px",
                            ),
                            "/work/2026-02-16-99-agentic-ai-service-request-automation/",
                        ),
                        project(
                            "Conversational Intelligence for Contact Center Assistants",
                            [
                                "Conversational RAG",
                                "Dialog Management",
                                "LLaMA/Gemma/GPT",
                                "vLLM",
                                "DeepSpeed",
                                "Milvus",
                                "LangGraph"
                            ],
                            rx.list.unordered(
                                rx.list.item("""
                                    Researched and prototyped: A multi-turn Conversational RAG pipeline on customer calls with script-based dialog management, powered by a domain-adapted LLM continuously pre-trained and fine-tuned on a large curated customer call dataset.
                                    """),
                                rx.list.item(
                                    *highlight_text(
                                        """
                                            Impact: Combined latest research on LLM pre-training and fine-tuning, call embeddings, and multi-turn dialog management demonstrating an average 4.6/5 response rating and 87% response acceptance rate.
                                            """,
                                        [
                                            "4.6/5",
                                            "87%"
                                        ],
                                        highlight_color="green",
                                    ),
                                ),
                                padding_left="10px",
                                font_size="14px",
                            ),
                            "/work/2026-02-16-98-conversational-ai-assistant-customer-servicing/",
                        ),
                        project(
                            "Web Platform for AI Model Management",
                            [
                                "ReactJS",
                                "NodeJS",
                                "PostgreSQL",
                                "OpenSearch",
                                "Strapi CMS",
                                "Kubernetes",
                                "Jenkins",
                            ],
                            rx.list.unordered(
                                rx.list.item("""
                                    Developed and Deployed: An AI Model Management application that registers AI models, and integrates usecases, model risk, governance, and deployment workflows.
                                    """),
                                rx.list.item(
                                    *highlight_text(
                                        """
                                            Impact: 1000+ models, 100+ usecases, 15+ business groups, 700+ users enabling model owners, risk managers, and leadership to track cost, performance, risk, and prioritize usecases in a single system. 
                                            """,
                                        [
                                            "1000+",
                                            "100+",
                                            "15+",
                                            "700+",
                                        ],
                                        highlight_color="green",
                                    ),
                                ),
                                font_size="14px",
                                padding_left="10px",
                            ),
                            "/work/2026-02-16-96-ai-model-management-platform/",
                        ),
                    ),
                    role(
                        "Senior Data Scientist",
                        "Fidelity Investments",
                        "https://about.fidelity.com/",
                        "May 2021 - Dec 2023",
                        project(
                            "Multi-Modal Document Understanding for 401-K Client Onboarding",
                            [
                                "Layout Analysis",
                                "Visual Understanding",
                                "Knowledge Graphs",
                                "Flan-T5/GPT",
                                "PEFT/LoRA",
                                "DocOwl/GPT4V",
                            ],
                            rx.list.unordered(
                                rx.list.item("""
                                    Developed and Deployed: A document understanding system to extract complex multi-hop, multi-modal information from 401-K client onboarding documents that are long, hierarchically structured with varied layouts.
                                    """),
                                rx.list.item(
                                    *highlight_text(
                                        """
                                            Impact: 80+ extracted items, ~85% accuracy in extraction, estimated time savings equivalent of ~6 Full Time Employees.
                                            """,
                                        ["80+", "~85%", "~6"],
                                        highlight_color="green",
                                    ),
                                ),
                                padding_left="10px",
                                font_size="14px",
                            ),
                            "/work/2026-02-16-97-document-extraction/",
                        ),
                    ),
                    see_more_roles(
                        "datasci",
                        role(
                            "Data Scientist",
                            "Fidelity TalentSource",
                            "https://www.fidelitytalentsource.com/",
                            "Jun 2020 - Apr 2021 (Fidelity Investments)",
                            project(
                                "Document Extraction for 401-K Client Onboarding",
                                [
                                    "OCR",
                                    "Layout Analysis",
                                    "LayoutLM/YOLO",
                                    "Spacy",
                                    "Bi/Cross-Encoders",
                                    "BERT/T-5",
                                    "Fine-Tuning",
                                ],
                                rx.list.unordered(
                                    rx.list.item("""
                                                Developed and Deployed: A document extraction system to extract key information from long, hierarchically structured 401-K client onboarding documents.
                                                """),
                                    rx.list.item(
                                        *highlight_text(
                                            """
                                                        Impact: 30+ extracted items, ~75% accuracy in extraction, estimated time savings equivalent of ~2.5 Full Time Employees.
                                                        """,
                                            ["30+", "~75%", "~2.5"],
                                            highlight_color="green",
                                        ),
                                    ),
                                    padding_left="10px",
                                    font_size="14px",
                                ),
                            ),
                        ),
                        role(
                            "Data Science Intern",
                            "Fidelity Investments",
                            "https://about.fidelity.com/",
                            "Jun 2019 - Aug 2019",
                            project(
                                "Deep Learning framework for Time-Series Forecasting",
                                [
                                    "Time-Series",
                                    "Forecasting",
                                    "DeepAR",
                                    "PyTorch",
                                    "Kubeflow",
                                    "Docker",
                                ],
                                rx.list.unordered(
                                    rx.list.item("""
                                        Developed: A reusable framework for neural network based time-series forecasting integrated with models including Deep Auto-regressive Recurrent Networks by Amazon
                                        """),
                                    rx.list.item(
                                        *highlight_text(
                                            """
                                                Impact: Enabled scalable, abstracted multi-GPU time-series modeling on Kubernetes.
                                                """,
                                            ["scalable", "multi-GPU"],
                                            highlight_color="green",
                                        ),
                                    ),
                                    padding_left="10px",
                                    font_size="14px",
                                ),
                            ),
                        ),
                    ),
                    spacing="6",
                ),
                value="datasci",
                padding="8px",
            ),
            rx.tabs.content(
                rx.vstack(
                    role(
                        "Web Developer",
                        "Worcester Polytechnic Institute",
                        "https://www.wpi.edu/",
                        "Jan 2019 - May 2020 (Part-Time)",
                        project(
                            "WPI University Website Enhancements",
                            [
                                "JS/HTML/CSS",
                                "PHP",
                                "MySQL",
                                "Drupal CMS",
                                "Google Lighthouse",
                                "SiteImprove",
                            ],
                            rx.list.unordered(
                                rx.list.item("""
                                    Developed: Responsive, accessible, and performance-optimized web components, UI/UX features, and content management for the WPI university website.
                                    """),
                                rx.list.item(
                                    *highlight_text(
                                        """
                                            Impact: Improved website performance and accessibility compliance to achieve ~40% higher Google Lighthouse scores; optimized database queries for faster load times and managed content to ensure up-to-date information.
                                            """,
                                        [
                                            "~40%",
                                            "faster load times",
                                            "up-to-date",
                                        ],
                                        highlight_color="green",
                                    ),
                                ),
                                padding_left="10px",
                                font_size="14px",
                            ),
                        ),
                    ),
                ),
                value="webdev",
                padding="8px",
            ),
            rx.tabs.content(
                rx.vstack(
                    role(
                        "Member Technical Staff",
                        "Zoho Corporation",
                        "https://www.zoho.com/",
                        "Jan 2016 - Jun 2018",
                        project(
                            "Remote Desktop Control Platform for IT Troubleshooting",
                            [
                                "C++",
                                "Java/JSP",
                                "WebSockets",
                                "Desktop Duplication",
                                "Multi-Threading",
                                "Jenkins",
                            ],
                            rx.list.unordered(
                                rx.list.item("""
                                    Developed and Deployed: A high-performance web-based remote desktop control application for real-time IT troubleshooting.
                                    """),
                                rx.list.item(
                                    *highlight_text(
                                        """
                                            Impact: Enabled low-latency, multi-monitor remote troubleshooting facilitating over 185K+ monthly remote sessions for 1,000+ high-value customers out of 280K+ global client enterprises.
                                            """,
                                        [
                                            "low-latency",
                                            "multi-monitor",
                                            "185K+",
                                            "1,000+",
                                        ],
                                        highlight_color="green",
                                    ),
                                ),
                                padding_left="10px",
                                font_size="14px",
                            ),
                        ),
                        project(
                            "Real-time Voice/Video Chat for IT Troubleshooting",
                            [
                                "C++",
                                "Java/JSP",
                                "ReactJS",
                                "WebRTC",
                                "STUN",
                                "TURN",
                                "NAT Traversal",
                            ],
                            rx.list.unordered(
                                rx.list.item("""
                                    Developed and Deployed: A high-performance voice, and video communication platform for real-time IT troubleshooting.
                                    """),
                                rx.list.item(
                                    *highlight_text(
                                        """
                                            Impact: Enabled peer-to-peer, multi-participant voice and video chat powered remote troubleshooting facilitating over 40K+ monthly remote sessions for 1,000+ high-value customers.
                                            """,
                                        [
                                            "peer-to-peer",
                                            "multi-participant",
                                            "40K+",
                                            "1,000+",
                                        ],
                                        highlight_color="green",
                                    ),
                                ),
                                padding_left="10px",
                                font_size="14px",
                            ),
                        ),
                        project(
                            "Intelligent Product Search",
                            [
                                "Java/JSP",
                                "Angular",
                                "Elastic Search",
                                "Apache Lucene",
                                "Entity Recognition",
                                "Entity Linking",
                            ],
                            rx.list.unordered(
                                rx.list.item("""
                                    Developed: A product-level search system enhanced with natural language query matching.
                                    """),
                                rx.list.item(
                                    *highlight_text(
                                        """
                                            Impact: Improved content discoverability by enabling keyword and natural language search across product features and documentation.
                                            """,
                                        [
                                            "content discoverability",
                                        ],
                                        highlight_color="green",
                                    ),
                                ),
                                padding_left="10px",
                                font_size="14px",
                            ),
                        ),
                    ),
                    see_more_roles(
                        "swe",
                        role(
                            "Software Engineer Intern",
                            "Zoho Corporation",
                            "https://www.zoho.com/",
                            "May 2015 - Jul 2015",
                            project(
                                "Support Tools for Remote IT Administration",
                                [
                                    "C#",
                                    ".Net",
                                    "WinForms",
                                    "Windows Presentation Foundation",
                                    "Windows Native APIs",
                                ],
                                rx.list.unordered(
                                    rx.list.item("""
                                    Developed: IT tools for remote system inspection and helpdesk support on Windows platforms.
                                    """),
                                    rx.list.item(
                                        *highlight_text(
                                            """
                                                        Impact: Improved efficiency of IT support workflows by enabling remote system visibility and rich help-desk issue reporting.
                                                        """,
                                            [
                                                "remote system visibility",
                                                "issue reporting",
                                            ],
                                            highlight_color="green",
                                        ),
                                    ),
                                    padding_left="10px",
                                    font_size="14px",
                                ),
                            ),
                        ),
                    ),
                    spacing="6",
                ),
                value="swe",
                padding="8px",
            ),
            default_value="datasci",
            orientation=orientation,
            on_change=State.reset_see_more,
            width="100%",
            class_name=root_class_name,
        )

    title = "Experience"
    content = rx.vstack(
        rx.mobile_and_tablet(
            render_experience_tabs(
                "horizontal",
                "flex-row overflow-x-auto whitespace-nowrap max-w-[calc(100vw-75px)]",
                "flex flex-col gap-4",
            )
        ),
        rx.desktop_only(
            render_experience_tabs(
                "vertical",
                "flex-col overflow-visible w-[190px] lg:w-[220px]",
                "flex flex-row gap-4 lg:gap-6",
            )
        ),
    )

    return section(title, content)


def patents_publications():
    def entry(
        entry_title,
        entry_pdf,
        entry_info,
        entry_site,
        entry_link,
        authors,
        highlight_authors,
        entry_nuggets,
    ):
        highlight_author = (
            highlight_authors[0].rstrip(", ") if highlight_authors else "Shyam Subramanian"
        )
        mobile_authors = authors
        author_count = len([author for author in authors.split(",") if author.strip()])
        if author_count > 3 and highlight_author in authors:
            prefix, suffix = authors.split(highlight_author, 1)
            if suffix.strip(", "):
                mobile_authors = f"{prefix}{highlight_author} et al."

        return rx.vstack(
            rx.flex(
                rx.link(
                    rx.flex(
                        rx.icon("link_2", size=16, flex_shrink="0", margin_top="2px"),
                        rx.heading(
                            entry_title,
                            size="4",
                            weight="bold",
                            # text_decoration="underline",
                        ),
                        align_items="start",
                        spacing="1",
                    ),
                    color=rx.color_mode_cond(
                        light="rgb(28 32 36)", dark="rgb(237 238 226)"
                    ),
                    href=entry_pdf,
                    is_external=True,
                ),
                rx.text(
                    entry_info,
                    weight="bold",
                    size="3",
                    class_name="hidden lg:block",
                ),
                width="100%",
                align_items="start",
                class_name="flex-col gap-1 lg:flex-row lg:items-center lg:justify-between lg:gap-4",
            ),
            rx.flex(
                rx.text(
                    *highlight_text(
                        authors, highlight_authors, highlight_weight="bold"
                    ),
                    size="2",
                    weight="light",
                    class_name="hidden lg:block",
                ),
                rx.text(
                    *highlight_text(
                        mobile_authors,
                        [highlight_author],
                        highlight_weight="bold",
                    ),
                    size="2",
                    weight="light",
                    class_name="lg:hidden",
                ),
                rx.link(
                    rx.flex(
                        rx.text(
                            entry_site,
                            size="2",
                        ),
                        rx.icon(
                            "external_link",
                            size=13,
                        ),
                        align_items="center",
                        spacing="1",
                        cursor="pointer",
                    ),
                    color=get_subtle_text_color(),
                    href=entry_link,
                    is_external=True,
                    class_name="hidden lg:inline-flex",
                ),
                width="100%",
                align_items="start",
                class_name="flex-col gap-1 lg:flex-row lg:items-center lg:justify-between lg:gap-4",
            ),
            nuggets(
                [
                    dict(
                        icon="scroll_text",
                        text=entry_info,
                        class_name="lg:hidden",
                    ),
                    *entry_nuggets,
                ],
                root=dict(
                    wrap=True,
                    gap="10px",
                ),
            ),
            spacing="1",
            width="100%",
        )

    title = "Patents & Publications"
    content = (
        rx.fragment(
            entry(
                "Systems and methods for detection and extraction of borderless checkbox tables",
                "https://patentimages.storage.googleapis.com/1c/01/32/8701f1cca00830/US12315280B2.pdf",
                "US Patent 2025",
                "patents.google.com",
                "https://patents.google.com/patent/US12315280B2/en?q=(shyam+subramanian+fmr.llc)&oq=shyam+subramanian+fmr.llc",
                "Mohamed Mahdi Alouane, Shyam Subramanian, Hui Su",
                ["Shyam Subramanian, "],
                [
                    # dict(icon="scroll_text", text="US Patent"),
                    dict(icon="calendar_1", text="Filed 2022"),
                    # dict(icon="calendar_check", text="Granted 2025"),
                    dict(icon="map_pin_house", text="Fidelity Investments"),
                ],
            ),
            entry(
                "Systems and methods for automated end-to-end text extraction of electronic documents",
                "https://patentimages.storage.googleapis.com/94/05/4f/282e5ca718de47/US12217524.pdf",
                "US Patent 2025",
                "patents.google.com",
                "https://patents.google.com/patent/US12217524B2/en?q=(shyam+subramanian+fmr.llc)&oq=shyam+subramanian+fmr.llc",
                "Keerthan Ramnath, Punitha Chandrasekar, Hui Su, Shyam Subramanian, Mohamed Mahdi Alouane, Vinay Iyengar",
                ["Shyam Subramanian, "],
                [
                    # dict(icon="scroll_text", text="US Patent"),
                    dict(icon="calendar_1", text="Filed 2022"),
                    # dict(icon="calendar_check", text="Granted 2025"),
                    dict(icon="map_pin_house", text="Fidelity Investments"),
                ],
            ),
            entry(
                "Hierarchical Evidence Set Modeling for Automated Fact Extraction and Verification",
                "https://aclanthology.org/2020.emnlp-main.627.pdf",
                "EMNLP 2020",
                "scholar.google.com",
                "https://scholar.google.com/scholar_lookup?arxiv_id=2010.05111",
                "Shyam Subramanian, Kyumin Lee",
                ["Shyam Subramanian, "],
                [
                    # dict(icon="notepad_text", text="EMNLP Conference"),
                    # dict(icon="calendar_check", text="Published 2020"),
                    dict(icon="quote", text="Cited By 45"),
                    dict(
                        icon="github",
                        text="Git",
                        link="https://github.com/ShyamSubramanian/HESM",
                    ),
                    dict(icon="map_pin_house", text="WPI"),
                ],
            ),
        ),
    )

    return section(title, content)


def selected_work():
    title = "Selected Work"

    def work(work_thumbnail, work_title, work_date, work_desc, work_author, work_link):
        return rx.flex(
            rx.box(
                rx.image(
                    src=work_thumbnail,
                    object_fit="cover",
                    margin_left="0.5px",
                    class_name="group-hover:scale-105 transition-transform duration-150 ease-out",
                ),
                border_radius="10px 0 0 10px",
                overflow="hidden",
                height="200px",
                width="300px",
            ),
            rx.flex(
                rx.flex(
                    rx.text(
                        work_title,
                        weight="medium",
                        size="3",
                    ),
                    rx.text(
                        work_date,
                        size="2",
                        color_scheme="gray",
                    ),
                    spacing="1",
                    flex_direction="column",
                ),
                rx.flex(
                    rx.text(
                        work_desc,
                        color_scheme="gray",
                        size="2",
                    ),
                    flex_grow="1",
                ),
                rx.flex(
                    rx.text(work_author, size="2", align_self="center"),
                    rx.spacer(),
                    rx.link(
                        rx.button(
                            rx.text("Read more"),
                            rx.icon("external_link", size=14),
                            cursor="pointer",
                            size="1",
                        ),
                        href=work_link,
                        is_external=True,
                    ),
                    width="100%",
                ),
                spacing="4",
                flex_direction="column",
                padding="10px 14px 10px 14px",
                flex="1",
                min_width="0",
            ),
            border_radius="10px",
            border=f"1px solid {get_card_border_color()}",
            width="100%",
            class_name="group",
            cursor="pointer",
            on_click=rx.redirect(work_link, is_external=True),
        )

    content = rx.grid(
        work(
            "agentic_ai_thumbnail.png",
            "Agentic AI for Customer Service Request Automation",
            "Feb 16, 2026",
            "An Agentic AI system to classify, generate, and route customer service requests from customer calls.",
            "Shyam Subramanian",
            "https://google.com",
        ),
        work(
            "ai_model_management_thumbnail.png",
            "Web Platform for AI Model Management",
            "Feb 16, 2026",
            "An AI Model Management application that registers AI models, and integrates usecases, model risk, governance, and deployment workflows.",
            "Shyam Subramanian",
            "https://google.com",
        ),
        work(
            "conv_ai_assistant_thumbnail.png",
            "Conversational AI Assistants for Customer Servicing",
            "Feb 16, 2026",
            "A customer service assistant that can listen in on conversations, proactively fetch relevant information, and generate recommended responses.",
            "Shyam Subramanian",
            "https://google.com",
        ),
        columns="1",
        spacing="4",
        width="100%",
    )

    return section(title, content, section_id="selected-work")


def selected_work_blog_style(max_items=3):
    title = "Selected Work"

    def work_horizontal(
        work_thumbnail,
        work_title,
        work_date,
        work_desc,
        work_tags,
        work_link,
    ):
        return rx.link(
            rx.box(
                rx.box(
                    rx.image(
                        src=work_thumbnail,
                        loading="lazy",
                        alt="Image preview for selected work: " + str(work_title),
                        class_name="group-hover:scale-105 w-full h-full transition-transform duration-150 ease-out object-center object-cover",
                    ),
                    class_name="relative flex-shrink-0 w-full md:w-[140px] md:min-w-[140px] h-[215px] md:h-[92px] overflow-hidden self-start rounded-md md:mt-3 md:ml-3",
                ),
                rx.vstack(
                    rx.hstack(
                        rx.el.h4(
                            work_title,
                            class_name="font-smbold text-slate-12",
                        ),
                    ),
                    rx.text(
                        rx.moment(
                            str(work_date),
                            format="MMM DD, YYYY",
                            class_name="font-normal text-slate-9 text-xs",
                        ),
                    ),
                    rx.text(
                        work_desc,
                        class_name="font-small text-slate-11 leading-relaxed",
                    ),
                    rx.hstack(
                        tags(
                            work_tags,
                            text=dict(size="1", weight="light"),
                            tag=dict(
                                bg=get_tag_bg_color(),
                                color=get_tag_text_color(),
                                border_radius="9999px",
                                padding_left="8px",
                                padding_right="8px",
                            ),
                            root=dict(
                                spacing="2",
                                wrap=True,
                                gap="6px",
                                min_width="0",
                                width="100%",
                                class_name="md:w-auto md:min-w-[320px]",
                            ),
                        ),
                        rx.hstack(
                            rx.text(
                                "Explore this work",
                                class_name="font-small text-slate-9",
                            ),
                            rx.icon("arrow_right", size=14, class_name="text-slate-9"),
                            class_name="flex items-center gap-1 text-slate-9 transition-transform duration-200 group-hover:translate-x-1 md:ml-auto",
                            flex_shrink="0",
                            align_self="end",
                        ),
                        class_name="flex flex-col items-start gap-x-3 gap-y-2 min-w-0 w-full pt-2 md:mt-auto md:flex-row md:flex-nowrap md:items-center",
                    ),
                    class_name="flex flex-col gap-2 w-full px-3 py-2 md:min-h-[152px]",
                ),
                class_name="box-border flex flex-col md:flex-row items-start flex-shrink-0 gap-1 w-full group rounded-lg border border-solid border-slate-5 bg-slate-1 shadow-small transition-all duration-200 hover:bg-slate-2 hover:border-slate-6 hover:-translate-y-[1px]",
            ),
            href=work_link,
            is_external=False,
            underline="none",
            class_name="no-underline min-w-[340px] self-center",
        )

    work_cards = []
    for path, document in list(work_data.items())[:max_items]:
        meta = document.metadata
        work_cards.append(
            work_horizontal(
                meta.get("image", ""),
                meta.get("title", "Untitled Work"),
                str(meta.get("date", "")),
                meta.get("description_long", meta.get("description", "")),
                meta.get("tags", []),
                f"/work/{path}",
            )
        )

    content = rx.vstack(
        rx.box(
            *work_cards,
            class_name="flex flex-col gap-4 w-full",
        ),
        rx.flex(
            rx.spacer(),
            rx.link(
                rx.button(
                    rx.text("View all"),
                    rx.icon("arrow_right", size=14),
                    size="1",
                    cursor="pointer",
                ),
                href="/work",
            ),
            width="100%",
        ),
        width="100%",
        spacing="4",
    )

    return section(title, content, section_id="selected-work")


def blogs():
    title = "Blogs"

    def blog(work_thumbnail, work_title, work_date, work_desc, work_author, work_link):
        return rx.box(
            rx.box(
                rx.image(
                    src=work_thumbnail,
                    object_fit="cover",
                    margin_left="0.5px",
                    class_name="group-hover:scale-105 transition-transform duration-150 ease-out",
                ),
                border_radius="10px 10px 0 0",
                overflow="hidden",
            ),
            rx.flex(
                rx.flex(
                    rx.text(
                        work_title,
                        weight="medium",
                        size="3",
                    ),
                    rx.text(
                        work_date,
                        size="2",
                        color_scheme="gray",
                    ),
                    spacing="1",
                    flex_direction="column",
                ),
                rx.flex(
                    rx.text(
                        work_desc,
                        color_scheme="gray",
                        size="2",
                    ),
                    flex_grow="1",
                ),
                rx.flex(
                    rx.text(work_author, size="2", align_self="center"),
                    rx.spacer(),
                    rx.link(
                        rx.button(
                            rx.text("Read more"),
                            rx.icon("external_link", size=14),
                            # variant="surface",
                            # color_scheme="yellow",
                            cursor="pointer",
                            size="1",
                        ),
                        href=work_link,
                        is_external=True,
                    ),
                    width="100%",
                ),
                height="230px",
                spacing="4",
                flex_direction="column",
                padding="10px 14px 10px 14px",
            ),
            border_radius="10px",
            border=f"1px solid {get_card_border_color()}",
            width="100%",
            class_name="group",
            cursor="pointer",
            on_click=rx.redirect(work_link, is_external=True),
        )

    content = rx.grid(
        blog(
            "agentic_ai_thumbnail.png",
            "Agentic AI for Customer Service Request Automation",
            "Feb 16, 2026",
            "An Agentic AI system to classify, generate, and route customer service requests from customer calls.",
            "Shyam Subramanian",
            "https://google.com",
        ),
        blog(
            "ai_model_management_thumbnail.png",
            "Web Platform for AI Model Management",
            "Feb 16, 2026",
            "An AI Model Management application that registers AI models, and integrates usecases, model risk, governance, and deployment workflows.",
            "Shyam Subramanian",
            "https://google.com",
        ),
        blog(
            "conv_ai_assistant_thumbnail.png",
            "Conversational AI Assistants for Customer Servicing",
            "Feb 16, 2026",
            "A customer service assistant that can listen in on conversations, proactively fetch relevant information, and generate recommended responses.",
            "Shyam Subramanian",
            "https://google.com",
        ),
        columns="3",
        spacing="4",
        width="100%",
    )

    return section(title, content)


def blogs_from_markdown(max_posts=3):
    title = "Blogs"

    posts = []
    for path, document in list(blog_data.items())[:max_posts]:
        posts.append(card_content(meta=document.metadata, path=f"/blog/{path}"))

    content = rx.vstack(
        rx.box(
            *posts,
            class_name="gap-6 grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 [&>*]:min-w-[320px] w-full blog-grid",
        ),
        rx.flex(
            rx.spacer(),
            rx.link(
                rx.button(
                    rx.text("View all"),
                    rx.icon("arrow_right", size=14),
                    size="1",
                    cursor="pointer",
                ),
                href="/blog",
            ),
            width="100%",
        ),
        width="100%",
        spacing="4",
    )

    return section(title, content)


@webpage(
    path="/",
    title="Shyam | Home",
    add_as_page=True,
    on_load=State.on_load,
    props={"config": Config},
)
def home():
    return rx.vstack(
        profile_card(),
        about_me(),
        education(),
        experience(),
        patents_publications(),
        # selected_work(),
        selected_work_blog_style(),
        # blogs_from_markdown(),
        # blogs(),
        # background_color=background_color,
        # color=text_color,
    )
