---
author: Shyam Subramanian
date: 2026-02-16
title: Agentic AI for Service Request Automation
description: Ongoing work as a Principal Data Scientist at Fidelity Investments.
description_long: Contact center representatives manually create thousands of service requests under real-world time constraints. Built a multi-agent AI system that classifies, generates, and routes requests with significantly higher accuracy and speed. Designed to scale across multiple business groups with measurable impact on quality and handling time.
image: /work/agentic_ai_thumbnail.svg
tags: ["AI Agents", "Workflow Automation", "Multi-Business Impact"]
meta: [
  {
    "name": "keywords",
    "content": "ai agents, tool use, reflection, human in the loop, service request routing, enterprise scale"
  }
]
---

```md alert info open
# Project Snapshot
- Built an agentic AI workflow to automate manual service request classification, description generation, and routing
- Improved service request quality and routing accuracy while reducing manual effort and request resolution time
- Designed to handle broad & ambiguous request types, noisy & incomplete human inputs, context-dependent business rules & exceptions
- Used specialized agent design patterns and multi-agent orchestration while balancing performance and cost
- Developed using LangGraph; Deployed and monitored through LangSmith 
```

## Problem

Contact Centers across Fidelity create hundreds of thousands of service requests annually on behalf of customers. Even small inefficiencies in classification, creation, and routing compound into significant resolution delays and operational cost. When representatives manually create them in-between calls, the process is inconsistent and error-prone, and cuts directly into their handle time metrics.

## My Role

- I led this project as Principal Data Scientist, contributing hands-on across subject matter expertise collection, agent development, and validation while driving the team's technical direction. 
- I also collaborated closely with the engineering team on operationalization including containerized deployment and production monitoring, and with business teams on a phased rollout staged across business groups with varying workflows. 
- Beyond this project, I helped establish the internal playbook for agentic AI: how to identify the right use cases, build reliable agents, and scale them across business groups.


## Approach

The foundation of the system was historical service request data with original Contact Center Rep selected types, subtypes, and descriptions. However the challenge is that these are frequently incorrect. We used downstream explicit rejection flags, longer resolution time indicating implicit low-quality, and other sophisticated multi-LLM agreement approaches to isolate bad labels. However, these methods did not completely resolve the issue because these signals are either not available for all requests or not highly reliable. While both good and bad labels helped with designing the agent and the prompts, we also had subject matter experts both qualitatively and quantitatively validate the agent and iteratively collected labeled data based on the agent's outputs.

We started with a pragmatic baseline: (1) an LLM classifier over call notes and a lightweight intake questionnaire, (2) structured description templates prefilled by LLM based on the predicted type and subtype, and (3) deterministic routing to the right downstream team. It worked well for straightforward unambiguous cases, but noisy inputs, ambiguous request boundaries, and subtle errors together revealed the limits of an LLM-only workflow.

Rather than prompt engineering the LLMs more, we redesigned the workflow around the structure of the problem itself. To handle missing or noisy inputs, we added clarification steps that interactively probed contact center representatives for additional details. To resolve ambiguity between similar request types and subtypes, we introduced looking up similar historical requests, including both successful and rejected examples, that grounds classification decisions in precedent. Reflection and feedback loops helped catch and correct subtle errors before handoff. This evolved into a multi-agent architecture where a high-level orchestrator coordinated between specialized sub-agents for classification, description generation, and routing, with explicit stages for clarification, validation, and reflection throughout.

On the operationalization side, the system was deployed as a containerized service and monitored in production through LangSmith, which provided step-level tracing and alerting to give the team visibility into agent behavior at each stage of the pipeline. User feedback was collected through ratings, thumbs up/down signals, bug reports, and surveys providing a lightweight but meaningful quality signal that helped surface edge cases and inform ongoing improvements.


```python exec
import reflex as rx

def agent_flow():
    chip = lambda text: rx.badge(
        text,
        class_name="rounded-full bg-slate-2 px-3 py-1 text-slate-11 border border-slate-5"
    )
    return rx.hstack(
        chip("Rep Notes + Intake"),
        rx.icon("arrow_right", size=14),
        chip("Classifier Sub-Agent"),
        rx.icon("arrow_right", size=14),
        chip("Description Sub-Agent"),
        rx.icon("arrow_right", size=14),
        chip("Routing"),
        align_items="center",
        spacing="2",
        wrap="wrap",
        width="100%",
    )
```

## Impact

```python exec
import reflex as rx

def impact_metrics():
    metrics = [
        (
            "+10%",
            "Routing accuracy",
            "Improvement in routing accuracy compared to the manual process.",
        ),
        (
            "-6%",
            "Rework rate",
            "Reduction in rework rate due to improved request quality in classification and description.",
        ),
        (
            "-40%",
            "Creation time",
            "Reduction in average request creation time",
        ),
    ]
    return rx.box(
        rx.grid(
            *[
                rx.box(
                    rx.hstack(
                        rx.text(label, size="2", class_name="text-slate-10"),
                        rx.spacer(),
                        rx.tooltip(
                            rx.icon("info", size=14),
                            content=detail,
                            class_name="text-slate-9 cursor-help",
                        ),
                        width="100%",
                        align_items="center",
                    ),
                    rx.text(value, size="7", weight="bold", class_name="text-slate-12"),
                    class_name="rounded-xl border border-slate-5 bg-slate-1 p-4 shadow-small",
                )
                for value, label, detail in metrics
            ],
            columns="3",
            spacing="4",
            width="100%",
        ),
        margin_bottom="1.5rem",
    )
```

```python eval
impact_metrics()
```


## Learnings

**Prompt design directly affects agent autonomy and prediction stability:** Small changes in how instructions were framed could make an agent more or less exploratory in unpredictable ways. To stabilize critical classification decisions, we experimented with making parts of the pipeline more deterministic where it mattered most.

**Context engineering is as important as model selection:** How context was constructed and passed between steps had an outsized effect on quality. We experimented extensively with summarization, key information extraction, and retrieval to find the right level of context for each stage.

**Model size is a design decision, not a default:** Larger models are not always better. They are slower and more expensive. We learned to match model capability to task complexity, using smaller models for well-defined steps and larger ones where reasoning over ambiguous inputs was required.

**Know when to explore and when to move on:** Deciding when the agent should probe representatives for more information versus proceed to the next stage was a non-trivial design problem. Too much exploration hurt handle time; too little hurt quality. Finding that balance required careful experimentation.

**Agentic evaluation requires strategic thinking:** We evaluated at three levels: step level to validate individual agent actions, trajectory level to assess the overall reasoning path, and response level to measure final output quality. Each revealed failure modes the others missed.


## What I Would Do Next

- Close the feedback loop into a data flywheel to continuously retrain and improve the system.
- Fetch information from real-time call transcription and tools/APIs that hosts customer information.
- Extend intelligent routing deeper into downstream handoffs to reduce misrouting.
- Use downstream resolution notes to assist representatives in real-time during calls.

## Stack

```python exec
import reflex as rx

def stack_flashcards():
    items = [
        (
            "LangGraph",
            rx.color_mode_cond(dark="/icons/langgraph-dark.png", light="/icons/langgraph-light.svg"),
            "Used for stateful agent orchestration, tool routing, and control-flow between sub-agents.",
        ),
        (
            "LangSmith",
            rx.color_mode_cond(dark="/icons/langsmith-dark.png", light="/icons/langsmith-light.svg"),
            "Used for deploying, tracing, and evaluation of agent behavior.",
        ),
        (
            "OpenSearch",
            "/icons/opensearch.svg",
            "Used as retrieval infrastructure for looking up similar historical requests.",
        ),
        (
            "LLMs",
            rx.color_mode_cond(dark="/icons/openai-dark.png", light="/icons/openai-light.svg"),
            "Used OpenAI, Anthropic, LLaMA models as the reasoning and generation backbone.",
        ),
    ]

    return rx.grid(
        *[
            rx.box(
                rx.box(
                    rx.hstack(
                        rx.image(src=icon_url, width="28px", height="28px"),
                        rx.text(label, size="2", weight="medium"),
                        spacing="2",
                        align_items="center",
                        justify_content="center",
                        width="100%",
                    ),
                    class_name="absolute inset-0 flex items-center justify-center px-3 text-center transition-opacity duration-200 group-hover:opacity-0",
                ),
                rx.box(
                    rx.text(
                        detail,
                        size="1",
                        class_name="text-slate-11 leading-snug text-center",
                    ),
                    class_name="absolute inset-0 flex items-center justify-center p-3 opacity-0 transition-opacity duration-200 group-hover:opacity-100",
                ),
                class_name="relative h-[110px] rounded-xl border border-slate-5 bg-slate-1 shadow-small overflow-hidden group cursor-default",
            )
            for label, icon_url, detail in items
        ],
        columns="2",
        spacing="3",
        width="100%",
    )
```

```python eval
stack_flashcards()
```
