# Module 3 – Lab 1: Installation Guide

**Project:** AI Operations Copilot  
**Environment:** Windows 10 (VS Code and Python already installed) + Azure Ubuntu VM  
**Scope:** Azure VM creation, Ollama installation, `nomic-embed-text` setup, secure connection from Windows, and local ChromaDB installation.  

> **Scope note:** This document is installation and environment configuration only. It does not contain the lab's `main.py`, runbook dataset, embedding pipeline, ChromaDB collection code, or application implementation.

## 1. Target architecture

| Component | Location | Purpose |
|---|---|---|
| Ubuntu virtual machine | Microsoft Azure | Hosts Ollama and the embedding model |
| Ollama | Azure Ubuntu VM | Serves the embedding API |
| `nomic-embed-text` | Azure Ollama | Creates text embeddings |
| SSH tunnel | Windows laptop → Azure VM | Securely forwards local port 11434 to Ollama |
| Python and VS Code | Windows 10 laptop | Existing development environment |
| ChromaDB | Windows Python virtual environment | Local, persistent vector storage used by later lab code |

**Important:** ChromaDB runs locally on Windows, not on the Azure VM. No Docker container or separate ChromaDB server is required for this lab.

## 2. Prerequisites

- An active Azure subscription and permission to create a VM, networking resources, and a resource group.
- Windows 10 with VS Code, Python, and PowerShell installed.
- Windows OpenSSH client available (`ssh -V` in PowerShell).
- Existing `ai-operations-copilot` repository cloned locally, with its `.venv` Python environment.
- Internet connectivity from the Azure VM to download Ollama and the model.
- A safe location to store the private SSH key downloaded from Azure.

## 3. Create the Azure Ubuntu VM

1. Sign in to the [Azure Portal](https://portal.azure.com).
2. Search for **Virtual machines** and select **Create → Azure virtual machine**.
3. On the **Basics** tab, use the following settings:

   | Setting | Recommended value |
   |---|---|
   | Subscription | Your Azure subscription |
   | Resource group | `rg-ai-course-labs` (create new) |
   | Virtual machine name | `vm-ollama-lab` |
   | Region | Central India, if available (otherwise a nearby supported region) |
   | Image | Ubuntu Server 24.04 LTS, x64 |
   | VM size | `Standard_D2s_v5` or comparable 2-vCPU / 8-GiB VM |
   | Authentication type | SSH public key |
   | Username | `azureuser` |
   | SSH public key source | Generate new key pair |
   | Key pair name | `ollama-lab-key` |
   | Public inbound ports | SSH (22) **only** |
   | OS disk | Standard SSD, approximately 30 GiB or more |

4. Under **Networking**, use the default virtual network and subnet unless you have an existing lab network. Assign a public IP so you can SSH from your Windows laptop.
5. Restrict inbound SSH (TCP 22) in the network security group to **your current public IP** whenever possible. Do **not** open TCP 11434 to the internet.
6. Review disk and VM pricing for the chosen region and subscription. A GPU VM is not necessary for this small embedding demonstration; CPU inference may be slower.
7. Click **Review + create → Create**.
8. When prompted, select **Download private key and create resource**. Save the downloaded `.pem` file securely.
9. After deployment, select **Go to resource** and copy the VM's **Public IP address**.

> The exact portal labels, VM images, and available sizes may vary by Azure region and subscription.

## 4. Prepare the SSH key on Windows

For consistency, store the downloaded key at:

```text
C:\Users\YourUsername\.ssh\ollama-lab-key.pem
```

Replace `YourUsername` with your Windows username. Keep this private key out of your Git repository and do not share it. The key may initially be in your Downloads folder; move it into `.ssh` before continuing.

Open **PowerShell** and check the SSH client:

```powershell
ssh -V
```

If `ssh` is unavailable, install the **OpenSSH Client** through Windows optional features and reopen PowerShell.

## 5. Connect to the Azure VM

In **Windows PowerShell**, run:

```powershell
ssh -i "$env:USERPROFILE\.ssh\ollama-lab-key.pem" azureuser@<AZURE_PUBLIC_IP>
```

Replace `<AZURE_PUBLIC_IP>` with the VM's actual public IP address. On first connection, verify the VM's SSH host-key fingerprint through a trusted source before accepting it.

A successful login displays a prompt similar to:

```text
azureuser@vm-ollama-lab:~$
```

**All commands in the next two sections run inside the Ubuntu SSH session, not in Windows PowerShell.**

## 6. Update Ubuntu and install Ollama

Update the package indexes and installed packages:

```bash
sudo apt update
sudo apt upgrade -y
```

Install `curl` if needed:

```bash
sudo apt install -y curl
```

Install Ollama using the official Linux installation script:

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

For high-security environments, review downloaded installation scripts before executing them.

Check the Ollama version:

```bash
ollama --version
```

Check its service status:

```bash
sudo systemctl status ollama
```

Press `q` to exit the status viewer. If necessary, start and enable Ollama:

```bash
sudo systemctl enable --now ollama
```

For this lab, **leave Ollama listening on its default loopback address** (`127.0.0.1:11434`). Do not configure `OLLAMA_HOST=0.0.0.0` and do not expose Ollama publicly.

## 7. Download and test `nomic-embed-text`

On the Azure VM, download the model:

```bash
ollama pull nomic-embed-text
```

List installed models:

```bash
ollama list
```

Verify the Ollama API is responding:

```bash
curl http://127.0.0.1:11434/api/tags
```

Optionally verify embedding generation directly from the VM:

```bash
curl http://127.0.0.1:11434/api/embed \
  -H "Content-Type: application/json" \
  -d '{"model":"nomic-embed-text","input":"Kubernetes manages containerized applications."}'
```

The response should contain an `embeddings` array of numerical values. This confirms the model is usable; it is **not application code**.

## 8. Create a secure SSH tunnel from Windows

Keep the Azure VM running. On Windows, open a **new PowerShell terminal** and run:

```powershell
ssh -N -L 11434:127.0.0.1:11434 -i "$env:USERPROFILE\.ssh\ollama-lab-key.pem" azureuser@<AZURE_PUBLIC_IP>
```

- `-N` keeps the SSH connection open without launching a remote shell.
- `-L 11434:127.0.0.1:11434` forwards Windows localhost port 11434 to the remote VM's Ollama service.
- Keep this terminal open while using Ollama from Windows. Use **Ctrl+C** to stop the tunnel.

The tunnel command typically remains running without printing additional output; this is expected.

Open **another Windows PowerShell terminal** and verify the connection:

```powershell
curl.exe http://127.0.0.1:11434/api/tags
```

You should receive JSON listing the installed `nomic-embed-text` model.

> **Security:** Do not create an Azure inbound NSG rule for TCP 11434. This lab accesses Ollama through the encrypted SSH tunnel.

## 9. Open the existing course repository in VS Code

In Windows VS Code, open the **existing cloned repository**, for example:

```text
C:\AI-Course\ai-operations-copilot
```

Use **Terminal → New Terminal** and navigate to the project root if required:

```powershell
cd C:\AI-Course\ai-operations-copilot
```

The example path is illustrative; use the actual location of your cloned repository. Reuse the repository and `.venv` already configured for Modules 1 and 2. **Do not create a separate repository for Module 3.**

## 10. Activate the existing Python virtual environment

In the VS Code PowerShell terminal, run:

```powershell
.\.venv\Scripts\Activate.ps1
```

Your terminal prompt should show `(.venv)`. If PowerShell prevents activation, run the virtual environment's Python executable directly for the following installation commands:

```powershell
.\.venv\Scripts\python.exe -m pip --version
```

No global Python installation changes are required.

## 11. Install ChromaDB and supporting packages on Windows

With `.venv` activated, run:

```powershell
python -m pip install chromadb requests python-dotenv
```

These packages are used as follows:

| Package | Installation purpose |
|---|---|
| `chromadb` | Local vector database with persistent storage support |
| `requests` | HTTP communication with the remote Ollama API through the tunnel |
| `python-dotenv` | Loads environment configuration from the repository's `.env` file |

Verify installation:

```powershell
python -m pip show chromadb
python -m pip show requests
python -m pip show python-dotenv
```

Optionally confirm ChromaDB imports successfully, without writing an application script:

```powershell
python -c "import chromadb; print('ChromaDB import successful')"
```

**Do not install a standalone ChromaDB server or ChromaDB Docker container** for this lab. The subsequent lab code will use ChromaDB's local persistent client and will create its storage directory on first execution.

## 12. Add the environment settings

Open the **existing repository-root `.env`** file and preserve the settings already used by Modules 1 and 2. Append only the new values below:

```dotenv
# Module 3 - Azure Ollama through local SSH tunnel
OLLAMA_BASE_URL=http://127.0.0.1:11434
EMBED_MODEL=nomic-embed-text

# Local ChromaDB collection configuration
CHROMA_COLLECTION=technical_runbooks
```

The `OLLAMA_BASE_URL` is deliberately localhost: Python will reach the Azure VM **through the SSH tunnel**. It should not contain the VM's public IP or `/v1` suffix for this lab.

Ensure your repository-root `.gitignore` excludes local secrets and generated data:

```gitignore
.env
.venv/
__pycache__/
*.pyc
storage/chroma/
```

The later Python lab will use the following local storage location:

```text
storage/chroma/module03_lab01/
```

The installation guide does **not** create the collection, persist records, or execute semantic queries; those belong to the separate lab implementation guide.

## 13. Installation verification checklist

- [ ] Azure Ubuntu VM created and running.
- [ ] Private SSH key downloaded and stored securely on Windows.
- [ ] Windows PowerShell SSH login to the VM works.
- [ ] Ubuntu packages updated.
- [ ] Ollama installed and its `systemd` service running.
- [ ] `nomic-embed-text` appears in `ollama list`.
- [ ] Ollama API responds to `/api/tags` from the VM.
- [ ] The Windows SSH tunnel remains connected.
- [ ] `curl.exe http://127.0.0.1:11434/api/tags` works on Windows.
- [ ] Existing project `.venv` is active.
- [ ] `chromadb`, `requests`, and `python-dotenv` are installed.
- [ ] The existing `.env` contains the Module 3 settings.
- [ ] `.gitignore` excludes `.env` and local ChromaDB storage.

## 14. Common setup problems

| Error or symptom | What to check |
|---|---|
| `Permission denied (publickey)` | VM username, `.pem` path, key file permissions, and which key Azure registered |
| SSH connection timeout | VM running state, public IP, NSG inbound rule for port 22, and local network firewall |
| `ollama: command not found` | Installation completed successfully and a new Ubuntu shell has been opened if needed |
| `ollama` service inactive | `sudo systemctl enable --now ollama` and the service logs |
| Model missing from `/api/tags` | Run `ollama pull nomic-embed-text` on the VM |
| Windows `curl.exe` connection refused | SSH tunnel not running, wrong forwarded port, or Ollama service down |
| Windows local port 11434 already in use | Close any local process using that port or choose another local tunnel port and update `.env` |
| `No module named chromadb` | Activate the correct project `.venv` and reinstall into that environment |
| Slow model response | First model load and CPU inference can take longer than expected |

To examine Ollama service logs on the VM:

```bash
sudo journalctl -u ollama -n 50 --no-pager
```

## 15. Shutdown and cost control

1. Stop the Windows SSH tunnel using **Ctrl+C**.
2. Disconnect from the Ubuntu SSH session with `exit`.
3. In Azure Portal, choose **Stop** and verify the VM status becomes **Stopped (deallocated)** when not in use. Stopping the operating system alone might leave the VM allocated and billable.
4. Remember that disks, public IPs, and other resources may continue to incur charges even while compute is deallocated.
5. If the environment is no longer required, delete `rg-ai-course-labs` **only after checking that the resource group contains no resources you want to keep**.

## 16. Official reference documentation

- [Microsoft Learn: Create a Linux VM in Azure Portal](https://learn.microsoft.com/en-us/azure/virtual-machines/linux/quick-create-portal)
- [Microsoft Learn: SSH to Linux VMs from Windows](https://learn.microsoft.com/en-us/azure/virtual-machines/linux/ssh-from-windows)
- [Ollama Linux installation](https://ollama.com/download/linux)
- [Ollama API documentation](https://docs.ollama.com/api)
- [Ollama model: nomic-embed-text](https://ollama.com/library/nomic-embed-text)
- [Chroma installation](https://cookbook.chromadb.dev/core/install/)
- [Chroma clients and persistent storage](https://cookbook.chromadb.dev/core/clients/)

---

**Installation complete:** Azure hosts Ollama and `nomic-embed-text`; Windows can reach the API through an SSH tunnel; ChromaDB and related Python packages are installed in the existing course virtual environment. Application implementation is covered in the separate Lab 1 code guide.
