# Local MCP Server – Python

A local Model Context Protocol (MCP) server built using Python and the MCP Python SDK. This project exposes custom tools that allow an AI assistant or MCP-compatible client to perform mathematical operations and interact with files inside a designated project directory.

The server uses **Streamable HTTP transport** and can be tested using the MCP Inspector or connected to compatible MCP clients.

## Features

- **Mathematical Operations:** Perform addition, subtraction, and multiplication.
- **User Greeting:** Generate personalized greeting messages.
- **File Management:** List, read, create, and delete project files.
- **File Search:** Search for specific text inside project `.txt` files.
- **Path Protection:** Restricts file operations to the project directory.
- **Ignored Directories:** Excludes virtual environments, cache folders, and other unnecessary directories from file listing and searching.
- **MCP Integration:** Exposes tools through the Model Context Protocol.

## Available MCP Tools

The server currently provides the following nine tools:

| Tool Name | Description |
|---|---|
| `add_numbers` | Adds two numbers. |
| `subtract_numbers` | Subtracts the second number from the first. |
| `multiply_numbers` | Multiplies two numbers. |
| `greet_user` | Generates a greeting for a given username. |
| `list_project_files` | Lists files and folders inside the project directory. |
| `read_project_file` | Reads the contents of a project file. |
| `create_project_file` | Creates a new file inside the project directory. |
| `delete_project_file` | Deletes a file from the project directory. |
| `search_in_project_files` | Searches for text inside project `.txt` files. |

## Technologies Used

- Python
- Model Context Protocol (MCP)
- MCP Python SDK (`mcp[cli]`)
- FastMCP
- Uvicorn
- Starlette
- MCP Inspector

## Project Structure

```text
Local_MCP_Project/
│
├── server.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── .venv/              # Local virtual environment (not uploaded)
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

Navigate to the project directory:

```bash
cd Local_MCP_Project
```

### 2. Create a Virtual Environment

```bash
py -m venv .venv
```

### 3. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

Then activate the environment again.

### 4. Install Dependencies

```bash
py -m pip install -r requirements.txt
```

## Running the MCP Server

Start the server using:

```bash
py server.py
```

The server will run locally using Streamable HTTP transport.

**MCP Endpoint:**

```text
http://127.0.0.1:8000/mcp
```

Keep the terminal running while using the server.

## Testing with MCP Inspector

MCP Inspector provides an interface to connect to and test MCP servers.

### 1. Start MCP Inspector

Open another terminal and execute:

```bash
npx -y @modelcontextprotocol/inspector
```

### 2. Connect to the Server

In MCP Inspector:

- Select **Streamable HTTP** as the transport.
- Enter the server URL:

```text
http://127.0.0.1:8000/mcp
```

- Click **Connect**.
- Open the Tools section to view the available tools.
- Select a tool, provide its input parameters, and execute it.

## Example Tool Usage

### Mathematical Operations

**Addition**

Input:

```json
{
  "a": 10,
  "b": 20
}
```

Output:

```text
30
```

**Subtraction**

Input:

```json
{
  "a": 20,
  "b": 10
}
```

Output:

```text
10
```

**Multiplication**

Input:

```json
{
  "a": 5,
  "b": 4
}
```

Output:

```text
20
```

### File Management

The file management tools operate within the configured project directory.

Examples include:

- Listing project files.
- Reading an existing text file.
- Creating a new text file.
- Deleting an existing file.
- Searching for specific text in `.txt` files.

## Security and File Handling

This project includes basic safeguards for file operations:

- File paths are resolved relative to the project directory.
- Paths outside the project directory are rejected.
- Hidden and ignored directories are excluded from supported file operations.
- Virtual environments and common cache directories are excluded from listing and searching.

**Important:** The `delete_project_file` tool permanently deletes the selected file. Use it carefully and test file operations only with files that you are comfortable modifying or deleting.

These safeguards are intended for a local development project and should not be considered a complete production security system.

## Future Improvements

Potential improvements for this project include:

- Support for additional MCP transports.
- Integration with AI agents and local LLMs.
- Advanced file search capabilities.
- Improved logging and error handling.
- Authentication and access control for remote deployments.
- Additional tools for interacting with external services.

## Author

Developed as a Python-based project to explore the Model Context Protocol (MCP), FastMCP, and AI tool integration.

---

**If you find this project useful, feel free to explore, test, and improve it.**