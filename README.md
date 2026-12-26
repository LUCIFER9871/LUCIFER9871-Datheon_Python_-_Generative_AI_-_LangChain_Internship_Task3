# Multi-Tool Autonomous AI Agent

An AI-powered assistant built using **Python, LangChain, and Ollama**. The agent uses a locally running Large Language Model (LLM) to understand user requests and automatically select appropriate tools to perform tasks.

The project integrates web searching, mathematical calculations, and local file reading into one AI assistant.

## Features

- **Web Search:** Search the internet using DuckDuckGo.
- **Calculator:** Perform mathematical calculations using a safe Python AST-based evaluator.
- **File Reader:** Read local TXT, MD, and CSV files.
- **Automatic Tool Selection:** The agent selects tools based on the user's request.
- **Local LLM:** Uses Ollama to run language models locally.
- **Error Handling:** Handles tool and execution errors.
- **Automated Testing:** Includes tests for individual tools.

## Architecture

```text
              User Input
                  |
                  v
          LangChain AI Agent
                  |
                  v
          Ollama Language Model
                  |
                  v
          Automatic Tool Selection
                  |
       +----------+----------+
       |          |          |
       v          v          v
   Web Search Calculator File Reader
       |          |          |
       +----------+----------+
                  |
                  v
           Tool Results
                  |
                  v
           Final Response
```

## Project Structure

```text
task3-multiagent/
│
├── main.py
├── tools.py
├── test_tools.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── sample_data/
    └── example.txt
```

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| LangChain | Agent and tool orchestration |
| Ollama | Local LLM execution |
| Qwen 2.5 3B | Language model |
| DuckDuckGo Search | Web searching |
| AST | Safe mathematical expression evaluation |
| python-dotenv | Environment configuration |
| unittest | Automated testing |

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/task3-multiagent.git
cd task3-multiagent
```

### 2. Install Ollama

Install Ollama for your operating system:

https://ollama.com/

### 3. Download the language model

```bash
ollama pull qwen2.5:3b
```

Make sure Ollama is running before starting the agent.

### 4. Create a virtual environment

```bash
python -m venv .venv
```

Activate it in Fish shell:

```fish
source .venv/bin/activate.fish
```

### 5. Install Python dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Configure the model

Create a `.env` file in the project directory:

```env
OLLAMA_MODEL=qwen2.5:3b
```

You can change the model name to another model installed in Ollama.

## Usage

Start the AI agent:

```bash
python main.py
```

The agent will start an interactive session.

To stop the agent:

```text
exit
```

## Example Queries

### Calculator

```text
Calculate 100 + 50 * 2
```

### Web Search

```text
Search the web for artificial intelligence trends.
```

### File Reader

```text
Read example.txt and summarize its contents.
```

### Multiple Tool Usage

```text
Read example.txt and calculate how many lines it contains.
```

The agent can use multiple tools when required by a request.

The tests cover:

- Calculator operations
- Mathematical expression validation
- File reading
- File access restrictions
- Web search result formatting



## Author

**Shantanu Kumar Sharma**

---

*Built with Python, LangChain, and Ollama.*
