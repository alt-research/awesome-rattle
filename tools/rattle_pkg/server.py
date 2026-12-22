"""Read-only tools. Inputs never select a filesystem path or remote host."""
from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations
from typing import Any, Literal

from .catalog import bazel, metadata
from .refresh import active_catalog


def serve():
    catalog = active_catalog()
    server = FastMCP("awesome-rattle")
    hints = ToolAnnotations(readOnlyHint=True, destructiveHint=False, openWorldHint=False)

    @server.tool(annotations=hints, structured_output=True)
    def rattle_search(query: str = "", kind: Literal["library", "skill", "tool", "all"] = "all",
                      offset: int = 0) -> dict[str, Any]:
        """Search the local README and package index. Pages contain at most 20 matches."""
        if offset < 0 or len(query) > 256:
            raise ValueError("Use a nonnegative offset and at most 256 characters")
        rows = catalog.search(query, kind)
        return dict(total=len(rows), items=rows[offset:offset + 20])

    @server.tool(annotations=hints, structured_output=True)
    def rattle_info(name: str) -> dict[str, Any]:
        """Look up a library, its catalog proof label and available evidence link."""
        return catalog.get(name)

    @server.tool(annotations=hints, structured_output=True)
    def rattle_plan(names: list[str]) -> dict[str, Any]:
        """Preview locked dependencies and Bazel declarations. Writes nothing."""
        if not 1 <= len(names) <= 20:
            raise ValueError("Supply 1 to 20 package names")
        pins = catalog.plan(names)
        return dict(packages=pins, bazel=bazel(pins))

    @server.tool(annotations=hints, structured_output=True)
    def rattle_skill(name: str) -> dict[str, Any]:
        """Return the library's skill URL and expected SHA-256. No download."""
        item = catalog.get(name, install=True)
        return {k: item[k] for k in ("name", "skill", "skill_sha256", "revision")}

    @server.tool(annotations=hints, structured_output=True)
    def rattle_metadata(names: list[str]) -> dict[str, Any]:
        """Return versioned metadata for current direct catalog pins. No project access."""
        if not 1 <= len(names) <= 20:
            raise ValueError("Supply 1 to 20 package names")
        return metadata(catalog, catalog.plan(names))

    server.run(transport="stdio")
