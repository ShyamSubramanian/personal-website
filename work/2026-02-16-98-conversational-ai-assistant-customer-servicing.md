---
author: Shyam Subramanian
date: 2026-02-16
title: Conversational Intelligence for Contact Center Assistants
description: Work done during my time as Principal Data Scientist at Fidelity Investments.
description_long: Large language models lack the company-specific knowledge, operational expertise, and conversational context that experienced contact center representatives build over years. Built a multi-turn Conversational RAG pipeline with structured dialog management paired with a domain-adapted LLM through continuous pre-training and fine-tuning. Evaluated through an expert pilot study with contact center representatives, demonstrating strong retrieval quality, response acceptability, and human ratings.
image: /work/conv_intelligence_thumbnail.svg
tags: ["Conversational Agents", "Pre-training & Fine-tuning", "Research"]
meta: [
  {
    "name": "keywords",
    "content": "contact center ai, call feature engineering, call embeddings, multi-turn conversational chatbot, conversational trees, dialog policy"
  }
]
---

```md alert info open
# Project Snapshot
- Curated a high-quality dataset from ~27M calls through a multi-step stratified sampling pipeline across call, rep, and customer metadata attributes
- Designed curriculum-style continuous pre-training and fine-tuning of a foundation model on financial knowledge, internal policies, and call data
- Built a multi-turn Conversational RAG pipeline with script-based dialog management constructed from real call data
- Evaluated through a 10-week expert evaluation study with 20 contact center representatives, achieving 4.6/5 human rating and 87% acceptance rate
- Delivered two foundational enterprise assets: a Fidelity-specific domain-adapted LLM and a multi-turn conversational framework
```

## Problem

Contact centers across Fidelity handle millions and millions of calls annually, but the institutional knowledge embedded in those calls is largely untapped. Large language models are powerful but context-blind out of the box as they lack company-specific knowledge, customer history, and the operational expertise that experienced representatives build over years. Customer call interactions capture exactly this knowledge in raw form: how representatives navigate internal tools and systems, how they handle complex compliance scenarios, and how company policies play out in real customer interactions. That institutional knowledge lives in the calls but is never systematically extracted or used to power AI systems.

## My Role

- Established the data strategy for the project by designing the feature-engineering, sampling, filtering, and complexity stratification pipeline across ~27M calls to curate a high-quality call dataset 
- Owned the training design for continuous pre-training and fine-tuning of foundation models on financial knowledge, curated call dataset, and internal policies & FAQs.
- Designed and led the multi-turn Conversational RAG pipeline including script-based dialog management, powered by the custom tuned foundation models.
- Contributed to broader team explorations in audio-LLM research, benchmarking speech-to-text and text-to-speech models, and end-to-end audio-enabled conversational agent framework.


## Approach

The first step was establishing the data foundation. Curating a high-quality dataset from ~27M calls required a multi-step stratified sampling pipeline balancing across a rich set of call, rep, and customer metadata attributes joining data across disparate internal tables and aggregating across interactions within each call. Statistical and LLM-generated features were engineered from transcripts to assess call quality and complexity, filtering out low-quality calls and enabling a curriculum-style training progression.

With the dataset in place, we adapted a foundation model through continuous pre-training and fine-tuning, drawing on research into effective continual pre-training strategies. Balancing new domain abilities against catastrophic forgetting, we exposed the model to financial regulatory documents, internal policies, and the curated call corpus in a structured progression, followed by task-specific fine-tuning on internal FAQ and Q&A datasets to ground the model in company-specific knowledge.

Alongside model training, we explored retrieval-augmented generation as a complementary approach to surfacing company knowledge at inference. While effective for single-turn factual lookups, real contact center conversations are inherently multi-turn and context-dependent. Integrating the domain-trained model into the RAG pipeline improved response quality, but navigating the varied and branching nature of real conversations remained a challenge. Flat scripts extracted directly from transcripts failed to capture diverse conversational flows, leading us to construct hierarchical conversational trees from the call corpus instead. This mapped how conversations branch across topics and subtopics and we derived scripts from those trees. The final system combined the domain-trained model, the RAG pipeline, and script-based dialog management grounded in the conversational trees. We also conducted a pilot testing phase

Beyond the core system, I also contributed in a limited capacity to the team's broader exploration of audio-enabled conversational AI, testing speech-to-text models including Whisper and NVIDIA Parakeet, text-to-speech systems such as MeloTTS and Fish Speech, audio-native language models including Voxtral and Qwen-Audio, and experimenting with LiveKit as an end-to-end audio agent framework.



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

The system was evaluated through a 10-week expert evaluation study with 20 contact center representatives. Evaluation cases were stratified across call types and topics to ensure broad coverage. For each case, representatives were shown a real call transcript alongside the system's retrieved results and generated response evaluating up to 3 turns per call. They were asked to reorder retrieved results by relevance, rate the overall response quality, and provide reasons when responses could not be used as-is. This multi-dimensional feedback design gave us signal on both retrieval quality and response acceptability simultaneously, grounded in real call contexts rather than synthetic scenarios.

Beyond the pilot results, this project delivered two foundational assets for the enterprise - a first-of-its-kind Fidelity-specific domain-adapted LLM, and a multi-turn conversational framework with potential to enhance RAG-style systems across the company.

```python exec
import reflex as rx

def impact_metrics():
    metrics = [
        (
            "4.6/5",
            "Response rating",
            "Average human rating from 20 representatives during the 10-week pilot, up from 4.3/5 baseline.",
        ),
        (
            "87%",
            "Acceptance rate",
            "Percentage of responses found acceptable by representatives, up from 79% baseline RAG system.",
        ),
        (
            "0.70",
            "Retrieval MRR",
            "Mean Reciprocal Rank of the final system's retrieval pipeline across the evaluation cohort.",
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

**Quality over quantity.** At ~27M calls, the knowledge most useful for grounding an AI system is concentrated in a high-quality subset. Volume alone is not a proxy for value. Careful curation is what makes the data useful.

**Engineered features outperform raw embeddings.** Using raw transcript embeddings is computationally expensive and impractical at this scale. Moreover, similarity in embeddings of summaries does not capture similarity in conversational flow since two calls can look alike on the surface but follow entirely different paths. Specific, interpretable features are more efficient and more meaningful.

**Curriculum-style training improves domain adaptation.** Exposing the model to progressively more complex calls rather than training on the full dataset uniformly, produced more stable and effective domain adaptation, with better retention of general capabilities alongside new domain knowledge.

**Flat scripts cannot capture conversational complexity.** Extracting scripts directly from transcripts at the topic and subtopic level failed to represent the varied branching paths within real conversations. Hierarchical conversational trees were necessary to faithfully capture how conversations actually evolve and deriving scripts from trees produced better dialog management.

**Two foundational enterprise assets.** Beyond the pilot results, we realized the project has org wide impact with a domain-adapted LLM with Fidelity-specific knowledge that could serve as a stronger base model for future AI initiatives, and a multi-turn conversational framework with potential to enhance RAG-style systems across the company.


## What I Would Do Next

- Evolve the system from a standalone conversational chatbot into a real-time call assistant that surfaces suggestions and retrieves information alongside representatives during live calls.
- Integrate dynamic customer context through AI agents and function calling, enabling the system to pull real-time customer data.
- Benchmark the conversational RAG pipeline against intent-based rule dialog systems that are currently the industry standard for contact center assistants.

## Stack

```python exec
import reflex as rx

def stack_flashcards():
    items = [
        (
            "Snowflake",
            "/icons/snowflake.svg",
            "Large-scale data extraction, filtering, and sampling across ~27M calls.",
        ),
        (
            "Dask",
            "/icons/dask.svg",
            "Distributed feature engineering and parallel processing across call transcripts.",
        ),
        (
            "Milvus",
            "https://milvus.io/favicon.ico",
            "Vector store for retrieval-augmented generation.",
        ),
        (
            "LangGraph",
            rx.color_mode_cond(dark="/icons/langgraph-dark.png", light="/icons/langgraph-light.svg"),
            "Conversational RAG pipeline orchestration and dialog management.",
        ),
        (
            "DeepSpeed",
            "/icons/deepspeed.svg",
            "Distributed training for continuous pre-training and fine-tuning across LLaMA family models.",
        ),
        (
            "vLLM",
            "/icons/vllm-color.svg",
            "High-throughput inference serving for the domain-adapted model.",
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

