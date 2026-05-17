# Claude Code — Anaconda & Python Development Guide

## Anaconda Installation

| Item | Path |
|---|---|
| Anaconda Root | `C:\ProgramData\Anaconda3` |
| Conda Executable | `C:\ProgramData\Anaconda3\Scripts\conda.exe` |
| Active Environment | `Vibe_Coding` |
| Python Interpreter | `C:\Users\abhis\.conda\envs\Vibe_Coding\python.exe` |
| Projects Directory | `C:\Users\abhis\ClaudeProjects` |

## Running Python Scripts

Always use the Vibe_Coding Python interpreter directly:

```powershell
$env:PYTHONIOENCODING = "utf-8"
& "C:\Users\abhis\.conda\envs\Vibe_Coding\python.exe" "your_script.py"
```

## Running Conda Commands

```powershell
# List environments
& "C:\ProgramData\Anaconda3\Scripts\conda.exe" env list

# Install a package into Vibe_Coding
& "C:\ProgramData\Anaconda3\Scripts\conda.exe" install -n Vibe_Coding <package>

# Run a command inside Vibe_Coding
& "C:\ProgramData\Anaconda3\Scripts\conda.exe" run -n Vibe_Coding python script.py
```

## Installed Packages in Vibe_Coding (as of 2026-05-17)

| Package | Version |
|---|---|
| Python | 3.13.13 |
| numpy | 2.4.4 |
| pandas | 3.0.2 |
| matplotlib | 3.10.9 |
| scikit-learn | 1.8.0 |
| scipy | 1.17.1 |
| xgboost | 3.2.0 |
| PyQt6 | 6.11.0 |
| pillow | 11.1.0 |

## Code Style & Best Practices

- Use type hints for all function arguments and return types
- Follow PEP 8 naming conventions (snake_case for variables/functions)
- Use f-strings for string formatting
- Always set `PYTHONIOENCODING=utf-8` before running scripts (Windows Unicode fix)
- Do NOT use emojis in print() statements — Windows cp1252 console cannot encode them
- Use `matplotlib.use('Agg')` for non-interactive chart rendering

## Project Structure

```
C:\Users\abhis\ClaudeProjects\
├── CLAUDE.md               # This file
├── ml_classifier.py        # Student Performance ML example
└── results.png             # Generated chart output
```

## GitHub Account & Git Access

| Item | Value |
|---|---|
| **GitHub Username** | `ABDarkKnightReturns` |
| **GitHub Email** | `abhisekbera@gmail.com` |
| **GitHub Dashboard** | https://github.com/dashboard |
| **Primary Repo** | https://github.com/ABDarkKnightReturns/Python-ML-ClaudeCode |
| **Git Credential** | Windows Credential Manager (auto-auth via browser session) |
| **Chrome Extension** | Claude in Chrome — connected, Device ID: `9cc27769-9485-4f38-8771-7c2be32f027a` |

### Git Workflow (Push Code to GitHub)

```powershell
# Step 1 — Navigate to project folder
cd "C:\Users\abhis\ClaudeProjects"

# Step 2 — Initialize git (first time only)
git init
git config user.name "ABDarkKnightReturns"
git config user.email "abhisekbera@gmail.com"

# Step 3 — Stage and commit files
git add .
git commit -m "Your commit message here"

# Step 4 — Set remote and push (first time)
git branch -M main
git remote add origin https://github.com/ABDarkKnightReturns/<repo-name>.git
git push -u origin main

# Step 5 — Subsequent pushes
git push
```

### Creating a New GitHub Repository

1. Use Chrome connector to navigate to https://github.com/new
2. Click the Repository name field using `find` tool (ref search: "Repository name input field")
3. Type repo name, set visibility (Public/Private)
4. User clicks "Create repository" button
5. Run git init + push commands above

### Existing Repositories

| Repository | URL |
|---|---|
| Python-ML-ClaudeCode | https://github.com/ABDarkKnightReturns/Python-ML-ClaudeCode |
| Demo_condition_monitoring | https://github.com/ABDarkKnightReturns/Demo_condition_monitoring |

## Notes

- `conda activate` requires `conda init` — use the Python interpreter directly instead
- The Vibe_Coding environment lives at: `C:\Users\abhis\.conda\envs\Vibe_Coding\`
- Always run scripts with the full path to Vibe_Coding's python.exe for reliability
- GitHub auth works via Windows Credential Manager — no token needed for push
- Chrome connector tab navigating to `/new` then clicking description field may redirect to Copilot — use `find` tool + `ref` click for repo name field only
