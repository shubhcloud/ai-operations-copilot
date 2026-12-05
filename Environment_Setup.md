# Environment Setup — AI Operations Copilot

**Course:** From LLM Fundamentals to Agentic AI  
**Environment:** Windows 10, Visual Studio Code, Python, Git, and NVIDIA NIM  
**Scope:** Set up the shared course repository and LLM client. The lab-specific `main.py` is created in the separate Lab 1 demonstration.

## 1. Prerequisites

Install or prepare the following on your Windows 10 laptop **before starting the demo**.

| Prerequisite | Purpose | How to check |
|---|---|---|
| Python 3.11 or newer | Run the lab code | `python --version` |
| pip | Install Python dependencies | `python -m pip --version` |
| Visual Studio Code | Edit and run the project | Open VS Code |
| VS Code Python extension | Select the Python interpreter | Install **Python** by Microsoft in Extensions |
| Git for Windows | Clone and manage the repository | `git --version` |
| GitHub account | Host the course repository | Sign in to GitHub |
| NVIDIA developer account and API key | Call the hosted Nemotron model | Generate an API key in NVIDIA's model/API portal |
| Internet connection | Access GitHub and NVIDIA NIM | Open those websites in your browser |

**You do not need** Docker, Ollama, Kubernetes, Azure, or a local GPU for Module 1, Lab 1. Do not share the real API key on-screen during the demo.

### Confirm your tools

Open **PowerShell** or **VS Code → Terminal → New Terminal** and run:

```powershell
python --version
python -m pip --version
git --version
```

If `python` is not recognized, repair the Python installation or its PATH before continuing. If Git is missing, install Git for Windows, then reopen the terminal.

## 2. Create an empty GitHub repository

1. Sign in to [GitHub](https://github.com/).
2. Select **+ → New repository**.
3. Enter the repository name **`ai-operations-copilot`**.
4. Choose **Public** or **Private** depending on how you intend to share the course.
5. **Do not** select **Add a README**, **Add .gitignore**, or **Choose a license**. We want an empty repository for this walkthrough.
6. Select **Create repository**.
7. Copy the repository's **HTTPS clone URL**. It will look like:

   ```text
   https://github.com/YOUR_USERNAME/ai-operations-copilot.git
   ```

Replace `YOUR_USERNAME` with your GitHub username. This is a sample URL, not a command you should run unchanged.

## 3. Clone the repository and open it in VS Code

### Option A — Using VS Code (recommended for the demo)

1. Open VS Code.
2. Press **Ctrl + Shift + P** to open the Command Palette.
3. Search for **Git: Clone** and select it.
4. Paste the HTTPS clone URL copied from GitHub.
5. Choose a **parent folder** on your laptop (for example, `E:\AI Fundamental Course Creation`).
6. When VS Code asks whether to open the cloned repository, select **Open**.
7. Trust the folder if prompted and if it is your own repository.

The cloned folder is automatically named `ai-operations-copilot`. **Do not manually create another repository folder inside it.**

### Option B — Using the terminal

Use this only if you prefer terminal commands:

```powershell
cd "E:\AI Fundamental Course Creation"
git clone https://github.com/YOUR_USERNAME/ai-operations-copilot.git
cd ai-operations-copilot
code .
```

Adjust the parent folder and GitHub username to your own setup. If GitHub asks you to authenticate, complete the sign-in process.

## 4. Create the folder structure

In VS Code, open **Terminal → New Terminal**. The terminal should be in the cloned repository root.

Check your location:

```powershell
Get-Location
```

Create the folders and empty Python files:

```powershell
New-Item -ItemType Directory -Force -Path "module-01\lab-01"
New-Item -ItemType Directory -Force -Path "src\ai_copilot"
New-Item -ItemType File -Force -Path "module-01\lab-01\main.py"
New-Item -ItemType File -Force -Path "src\ai_copilot\__init__.py"
New-Item -ItemType File -Force -Path "src\ai_copilot\llm_client.py"
```

> We create `main.py` here as an empty placeholder. Its implementation belongs to **Module 1, Lab 1**, not this environment-setup walkthrough.

The structure at this stage will be:

```text
ai-operations-copilot/
├── module-01/
│   └── lab-01/
│       └── main.py               # empty for now
├── src/
│   └── ai_copilot/
│       ├── __init__.py           # empty package initializer
│       └── llm_client.py         # shared API client
├── .env.nvidia                    # to be created
├── .env                           # local-only copy
├── .gitignore                     # to be created
└── pyproject.toml                 # to be created
```

**Why this structure?** Every lab will get its own folder and `main.py`, while the reusable LLM client stays under `src/ai_copilot/`. Later modules can import the same `chat()` function instead of repeating API-connection code. We will add more module and lab folders as the course progresses.

## 5. Create and activate a Python virtual environment

From the **repository root** in the VS Code PowerShell terminal:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

The terminal prompt should begin with `(.venv)`.

If PowerShell blocks activation, run these commands in the same terminal:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

The execution-policy change applies only to that PowerShell process.

Upgrade pip:

```powershell
python -m pip install --upgrade pip
```

In VS Code, press **Ctrl + Shift + P**, choose **Python: Select Interpreter**, and select the Python interpreter inside `.venv\Scripts\python.exe`.

## 6. Create `pyproject.toml` and install dependencies

In the repository root, create a file named **`pyproject.toml`** and add:

```toml
[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

[project]
name = "ai-operations-copilot"
version = "0.1.0"
description = "Hands-on AI course labs"
requires-python = ">=3.11"
dependencies = [
    "openai>=1.30,<3",
    "python-dotenv>=1.0,<2",
]

[tool.setuptools.packages.find]
where = ["src"]
```

Install the project in editable mode:

```powershell
python -m pip install -e .
```

This installs:

- **`openai`** — the Python client used with NVIDIA's OpenAI-compatible API.
- **`python-dotenv`** — loads configuration from the `.env` file.

Editable installation lets lab scripts import `ai_copilot` from `src` without copying the client into every lab folder.

## 7. Create the safe NVIDIA environment template

In the repository root, create **`.env.nvidia`**:

```dotenv
LLM_BASE_URL=https://integrate.api.nvidia.com/v1
LLM_API_KEY=your_nvidia_api_key_here
LLM_MODEL=nvidia/nemotron-3.5-lightning-30b-a3b

EMBED_BASE_URL=http://localhost:11434/v1
EMBED_API_KEY=ollama
EMBED_MODEL=nomic-embed-text
```

The embedding variables are included for later modules; **they are not used in Lab 1**. Keep the API-key placeholder in this template so it is safe to commit to GitHub.

Now copy the template to your local-only **`.env`**:

```powershell
Copy-Item .env.nvidia .env
```

Open `.env` in VS Code and change **only** the `LLM_API_KEY` value to your real NVIDIA key:

```dotenv
LLM_API_KEY=nvapi-your-real-key-goes-here
```

The value above is an **example format**. Use your actual key locally; never paste it into course materials, screenshots, a public repository, or chat messages. The model name and API endpoint remain in `.env` as configured above.

## 8. Create `.gitignore`

In the repository root, create **`.gitignore`**:

```gitignore
# Virtual environment
.venv/

# Local secrets and environment files
.env
.env.*
!.env.nvidia
!.env.ollama

# Python build/cache files
__pycache__/
*.pyc
*.egg-info/

# Local generated data
storage/

# VS Code local settings
.vscode/
```

This keeps the real API key in `.env` out of Git while allowing safe, placeholder-only environment templates to be shared.

## 9. Add the reusable code to `llm_client.py`

Open **`src/ai_copilot/llm_client.py`** and paste the complete code below:

```python
import os

from dotenv import load_dotenv
from openai import OpenAI


# Load values from the root .env file
load_dotenv()


def chat(messages, temperature=0.5, max_tokens=512):
    """Send messages to the configured NVIDIA-hosted LLM."""

    print("\n[LLM CLIENT] Starting LLM request...")

    # Read settings from the environment
    api_key = os.getenv("LLM_API_KEY")
    base_url = os.getenv("LLM_BASE_URL")
    model = os.getenv("LLM_MODEL")

    print("[LLM CLIENT] Reading configuration from .env")

    # Check the required settings (never hardcode the real API key here)
    if not api_key or api_key == "your_nvidia_api_key_here":
        raise ValueError("NVIDIA API key is missing in .env")

    if not base_url or not model:
        raise ValueError("LLM_BASE_URL or LLM_MODEL is missing")

    print("[LLM CLIENT] Configuration loaded successfully")
    print("[LLM CLIENT] API Endpoint:", base_url)
    print("[LLM CLIENT] Model:", model)

    # Create the OpenAI-compatible client for NVIDIA NIM
    print("\n[LLM CLIENT] Creating API client...")

    client = OpenAI(
        api_key=api_key,
        base_url=base_url,
        timeout=60.0,
        max_retries=2,
    )

    print("[LLM CLIENT] API client created successfully")

    # Send the prompt to the model
    print("\n[LLM CLIENT] Sending request to NVIDIA NIM...")

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temperature,
        max_tokens=max_tokens,
        extra_body={
            "chat_template_kwargs": {
                "enable_thinking": False
            }
        },
    )

    print("[LLM CLIENT] Response received successfully")

    return response
```

### What this code does

1. `load_dotenv()` loads the configuration from `.env`.
2. `os.getenv()` reads the key, URL, and model name without hardcoding secrets.
3. The `if` statements stop the program if required configuration is missing.
4. `OpenAI(...)` prepares a client pointed at the NVIDIA endpoint and configures timeout/retries.
5. `client.chat.completions.create(...)` sends the messages to the configured model.
6. `enable_thinking=False` requests direct responses from the selected Nemotron model for this beginner lab. This setting is model-specific and should be revisited if the model changes.
7. The full `response` is returned so future lab scripts can print the answer and token usage.

**Important:** The API client is reusable. **Do not copy this code into every `main.py`.** Each lab will import `chat()` from `ai_copilot.llm_client`.

## 10. Verify the environment setup

From the repository root, with `.venv` active, run:

```powershell
python -c "from ai_copilot.llm_client import chat; print('Shared LLM client import successful')"
```

Expected output:

```text
Shared LLM client import successful
```

This checks that the Python package is installed and the helper imports correctly. **It does not make a paid or hosted model request.** The first actual API call happens in Lab 1's `main.py`.

Check that the secret file is ignored by Git:

```powershell
git check-ignore .env
```

Expected output:

```text
.env
```

You can now show the final folders in the VS Code Explorer. The setup portion of the demo is complete.

## 11. Save the environment setup to GitHub (optional after the demo)

**Before committing:** Ensure `.env.nvidia` still contains only the placeholder key and `.env` is ignored.

```powershell
git status
git add .
git commit -m "Set up shared Python environment and NVIDIA LLM client"
git push -u origin HEAD
```

This uploads the setup files to the branch you cloned. Do **not** add `.env` manually or use `git add -f .env`.

---

### Demo completion checklist

- [ ] Created an **empty** GitHub repository
- [ ] Cloned the repository and opened it in VS Code
- [ ] Created the `module-01/lab-01` and `src/ai_copilot` folders
- [ ] Created and activated `.venv`
- [ ] Created `pyproject.toml` and installed project dependencies
- [ ] Created safe `.env.nvidia` and local `.env`
- [ ] Created `.gitignore`
- [ ] Added the complete `llm_client.py` implementation
- [ ] Successfully imported the shared client
- [ ] Confirmed `.env` is ignored by Git

**Next demo:** Add the actual code to `module-01/lab-01/main.py`, call `chat()`, print Nemotron's answer, and show token usage.
