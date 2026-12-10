
from mcp.server.fastmcp import FastMCP
from pathlib import Path
import os
import uvicorn
from starlette.middleware.cors import CORSMiddleware


# ==================================================
# 1. Initialize MCP Server
# ==================================================

mcp = FastMCP("My Local MCP Server")

PROJECT_ROOT = Path(__file__).resolve().parent


# ==================================================
# 2. Project Directory Security
# ==================================================

IGNORED_DIRS = {
    ".venv",
    "venv",
    ".git",
    "__pycache__",
    "node_modules",
    ".pytest_cache",
    ".mypy_cache",
    ".ruff_cache",
    "build",
    "dist",
    ".idea",
    ".vscode"
}


def is_ignored_name(name: str) -> bool:
    """Check whether a file or directory should be ignored."""
    return name.startswith(".") or name in IGNORED_DIRS


def get_safe_path(relative_path: str):
    """Resolve a path and prevent access outside the project."""
    target = (PROJECT_ROOT / relative_path).resolve()

    if not target.is_relative_to(PROJECT_ROOT):
        return None, "Access denied: outside project directory"

    relative_parts = target.relative_to(PROJECT_ROOT).parts

    if any(is_ignored_name(part) for part in relative_parts):
        return None, "Access denied: hidden or generated files are excluded"

    return target, None


# ==================================================
# 3. Mathematics Tools
# ==================================================

@mcp.tool()
def add_numbers(a: int, b: int) -> int:
    """Add two numbers and return the result."""
    return a + b


@mcp.tool()
def subtract_numbers(a: int, b: int) -> int:
    """Subtract the second number from the first."""
    return a - b


@mcp.tool()
def multiply_numbers(a: int, b: int) -> int:
    """Multiply two numbers."""
    return a * b


# ==================================================
# 4. Greeting Tool
# ==================================================

@mcp.tool()
def greet_user(name: str) -> str:
    """Generate a greeting for the user."""
    return f"Hello {name}! Welcome to my MCP server."


# ==================================================
# 5. File Management Tools
# ==================================================

@mcp.tool()
def list_project_files(relative_path: str = ".") -> list[str]:
    """List files and folders inside the project directory."""

    target, error = get_safe_path(relative_path)

    if error:
        return [error]

    if not target.exists():
        return ["Path does not exist"]

    if not target.is_dir():
        return ["Provided path is not a directory"]

    try:
        items = []

        for item in sorted(target.iterdir()):
            if is_ignored_name(item.name):
                continue

            if item.is_dir():
                items.append(f"[DIR] {item.name}")
            else:
                items.append(f"[FILE] {item.name}")

        return items if items else ["Directory is empty"]

    except OSError as e:
        return [f"Error listing directory: {e}"]


@mcp.tool()
def read_project_file(relative_path: str) -> str:
    """Read a text file from the project directory."""

    target, error = get_safe_path(relative_path)

    if error:
        return error

    if not target.exists():
        return "File does not exist"

    if not target.is_file():
        return "Provided path is not a file"

    try:
        return target.read_text(encoding="utf-8")

    except (OSError, UnicodeDecodeError) as e:
        return f"Error reading file: {e}"


@mcp.tool()
def create_project_file(relative_path: str, content: str) -> str:
    """Create a new text file inside the project directory."""

    target, error = get_safe_path(relative_path)

    if error:
        return error

    if target.exists():
        return "File already exists. Creation cancelled."

    if not target.parent.exists():
        return "Parent directory does not exist"

    if not target.parent.is_dir():
        return "Parent path is not a directory"

    try:
        target.write_text(content, encoding="utf-8")
        return f"File created successfully: {relative_path}"

    except OSError as e:
        return f"Error creating file: {e}"


@mcp.tool()
def delete_project_file(relative_path: str) -> str:
    """Delete a file inside the project directory."""

    target, error = get_safe_path(relative_path)

    if error:
        return error

    if not target.exists():
        return "File does not exist"

    if not target.is_file():
        return "Provided path is not a file"

    try:
        target.unlink()
        return f"File deleted successfully: {relative_path}"

    except OSError as e:
        return f"Error deleting file: {e}"


# ==================================================
# 6. Search Tool
# ==================================================

@mcp.tool()
def search_in_project_files(keyword: str) -> list[str]:
    """Search for a keyword inside text files in the project directory."""

    results = []

    for root, dirs, files in os.walk(PROJECT_ROOT):

        # Exclude hidden and generated directories
        dirs[:] = [
            directory
            for directory in dirs
            if not is_ignored_name(directory)
        ]

        for filename in files:

            if is_ignored_name(filename):
                continue

            if not filename.lower().endswith(".txt"):
                continue

            file_path = Path(root) / filename

            try:
                content = file_path.read_text(encoding="utf-8")

                if keyword.lower() in content.lower():
                    relative_path = file_path.relative_to(PROJECT_ROOT)
                    results.append(f"Match found in: {relative_path}")

            except (OSError, UnicodeDecodeError):
                continue

    if not results:
        return ["No matching files found"]

    return results


# ==================================================
# 7. Streamable HTTP Server
# ==================================================

if __name__ == "__main__":

    app = mcp.streamable_http_app()

    app = CORSMiddleware(
        app,
        allow_origins=[
            "http://127.0.0.1:6274",
            "http://localhost:6274"
        ],
        allow_methods=["GET", "POST", "DELETE", "OPTIONS"],
        allow_headers=["*"],
        expose_headers=["Mcp-Session-Id"]
    )

    uvicorn.run(
        app,
        host="127.0.0.1",
        port=8000
    )
