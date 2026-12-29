"""Shared catalog routes for Awesome Rattle and Fang."""
import re


def slug(title):
    return re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")


def library_id(name):
    identifier = slug(name.removesuffix("-rattle"))
    if not identifier:
        raise ValueError(f"Invalid library path for {name}")
    return identifier
