"""IT7075C Cybersecurity Capstone.
Student: Brandi Hancock.
Authorized laboratory use only.
AI-assisted implementation; testing required.
"""

import socket
from pathlib import Path
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("capstone-security-analyst")

ALLOWED_TARGETS = {
    "172.30.0.10": 80,
    "172.30.0.20": 3000,
}

BASE_DIR = Path(__file__).resolve().parent


@mcp.tool()
def list_targets() -> str:
    """Return authorized laboratory targets."""
    return ", ".join(ALLOWED_TARGETS)


@mcp.tool()
def check_lab_service(target: str) -> str:
    """Check connectivity to an authorized lab service."""

    if target not in ALLOWED_TARGETS:
        return "DENIED: Target is outside the authorized lab."

    port = ALLOWED_TARGETS[target]

    try:
        with socket.create_connection(
            (target, port), timeout=3
        ):
            return f"{target}:{port} is reachable."

    except OSError as exc:
        return f"Connection unsuccessful: {exc}"


@mcp.tool()
def lookup_cve(service: str) -> str:
    """Retrieve potentially relevant knowledge-base entries."""

    path = BASE_DIR / "cve_knowledge_base.md"

    if not path.exists():
        return "Knowledge base unavailable."

    sections = path.read_text(
        encoding="utf-8"
    ).split("\n#")

    query = service.lower().strip()

    if not query:
        return "Provide a service name."

    matches = [
        section for section in sections
        if query in section.lower()
    ]

    return "\n\n".join(matches) if matches else (
        "No matching knowledge-base entry."
    )


@mcp.resource("kb://cve")
def cve_kb() -> str:
    """Expose the local CVE knowledge base."""

    path = BASE_DIR / "cve_knowledge_base.md"

    if not path.exists():
        return "Knowledge base unavailable."

    return path.read_text(encoding="utf-8")


if __name__ == "__main__":
    mcp.run()

