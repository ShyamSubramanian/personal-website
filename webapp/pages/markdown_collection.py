from pathlib import Path

import flexdown
from flexdown.document import Document


def load_markdown_collection(pages_path: str):
    """Load markdown files from a folder into a route-keyed dict."""
    paths = flexdown.utils.get_flexdown_files(pages_path)
    docs = {}
    base_path = Path(pages_path).resolve()
    for path in sorted(paths, reverse=True):
        document = Document.from_file(path)
        path_obj = Path(path).resolve()
        try:
            relative_path = path_obj.relative_to(base_path)
        except ValueError:
            relative_path = Path(path_obj.name)
        route_key = f"{relative_path.with_suffix('').as_posix()}/"
        docs[route_key] = document
    return docs


def build_markdown_detail_routes(
    collection_data: dict,
    *,
    base_route: str,
    page_decorator,
    page_renderer,
    page_suffix: str,
    props: dict,
):
    """Create detail routes for a markdown collection."""
    routes = []
    route_prefix = base_route.rstrip("/")

    for path, document in collection_data.items():
        route = f"{route_prefix}/{path}"
        title = f"{document.metadata['title']} · {page_suffix}"
        comp = page_decorator(
            path=route,
            title=title,
            description=document.metadata.get("description", ""),
            image=document.metadata.get("image", ""),
            props=props,
        )(lambda doc=document, route=route: page_renderer(doc, route))
        routes.append(comp)

    return routes


def get_related_items(collection_data: dict, current_post: dict, count: int = 3):
    """Pick nearby related items around the current post."""
    items = list(collection_data.items())
    current_index = next(
        (
            i
            for i, (_, document) in enumerate(items)
            if document.metadata.get("title") == current_post.get("title")
        ),
        None,
    )

    if not items:
        return []

    if current_index is None:
        return items[:count]
    if current_index == 0:
        return items[1 : count + 1]
    if current_index == len(items) - 1:
        return items[-(count + 1) : -1]

    items_before = items[:current_index]
    items_after = items[current_index + 1 :]

    # Prefer the immediate previous item plus the next items, then backfill
    # from earlier entries when there are not enough items after the current post.
    selected_before = items_before[-1:]
    selected_after = items_after[: count - len(selected_before)]
    remaining = count - (len(selected_before) + len(selected_after))

    if remaining > 0:
        selected_before = items_before[-(remaining + len(selected_before)) :]

    return (selected_before + selected_after)[:count]
