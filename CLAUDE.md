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

## Notes

- `conda activate` requires `conda init` — use the Python interpreter directly instead
- The Vibe_Coding environment lives at: `C:\Users\abhis\.conda\envs\Vibe_Coding\`
- Always run scripts with the full path to Vibe_Coding's python.exe for reliability
