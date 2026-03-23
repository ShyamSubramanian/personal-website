import reflex as rx
from rxconfig import config


def get_static_path(path, format=False):
    if not format:
        return config.static_path + path
    else:
        return path.format(static_path=config.static_path)
    

def get_frontend_path(path, format=False):
    if not format:
        return config.frontend_prefix + path
    else:
        return path.format(frontend_path=config.frontend_prefix)
    

def conditional_render(condition, component1, component2):
    if isinstance(condition, bool):
        return component1 if condition else component2
    else:
        return rx.cond(condition, component1, component2)
    

def merge_props(default_props, passed_props):
    props = {}
    for k, v in default_props.items():
        if k in passed_props:
            props[k] = passed_props
        else:
            props[k] = v
    
    for k, v in passed_props.items():
        if k not in props:
            props[k] = v

    return props