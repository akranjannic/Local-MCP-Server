# 🚀 Local MCP Server

A Python-based **Model Context Protocol (MCP) Server** built using FastMCP. It allows AI assistants and MCP-compatible clients to interact with custom tools for mathematical operations and local file management.

## ✨ Features

- Mathematical operations (Addition, Subtraction, Multiplication).
- Personalized user greetings.
- File listing, reading, creation, and deletion.
- Text search inside `.txt` files.
- Basic file path validation and directory filtering.
- Streamable HTTP transport support.

## 🛠️ Tech Stack

- Python
- MCP Python SDK (FastMCP)
- Uvicorn
- Starlette
- MCP Inspector

## 🔧 Available Tools

| Tool | Description |
|---|---|
| `add_numbers` | Adds two numbers. |
| `subtract_numbers` | Subtracts two numbers. |
| `multiply_numbers` | Multiplies two numbers. |
| `greet_user` | Generates a greeting. |
| `list_project_files` | Lists project files. |
| `read_project_file` | Reads a file. |
| `create_project_file` | Creates a file. |
| `delete_project_file` | Deletes a file. |
| `search_in_project_files` | Searches text in `.txt` files. |

## ⚙️ Installation

**1. Clone the repository**

```bash
git clone https://github.com/akranjannic/Local-MCP-Server.git
cd Local-MCP-Server
```

**2. Create and activate a virtual environment**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

**3. Install dependencies**

```bash
py -m pip install -r requirements.txt
```

## ▶️ Run the Server

```bash
py server.py
```

**MCP Endpoint:**

`http://127.0.0.1:8000/mcp`

## 🧪 Test with MCP Inspector

Run in a separate terminal:

```bash
npx -y @modelcontextprotocol/inspector
```

Select **Streamable HTTP** and connect to the MCP endpoint above to discover and test the tools.

## 🔒 Security

File operations are restricted to the configured project directory. The delete tool permanently removes files, so use it carefully.

## 👨‍💻 Author

**Alok Kumar Ranjan**

GitHub: [@akranjannic](https://github.com/akranjannic)

---

⭐ If you find this project useful, consider giving it a star!
