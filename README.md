<div align="center">

# 🗂️ Desktop File Sorter

### Less clutter. More clarity.

A lightweight Windows desktop app that helps you organize files into extension-based folders — with a preview before moving anything.

[![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Windows](https://img.shields.io/badge/Platform-Windows%2010%20%7C%2011-0078D4?style=for-the-badge&logo=windows&logoColor=white)](https://www.microsoft.com/windows)
[![Tkinter](https://img.shields.io/badge/GUI-Tkinter-444444?style=for-the-badge)](https://docs.python.org/3/library/tkinter.html)
[![MIT License](https://img.shields.io/badge/License-MIT-2ea44f?style=for-the-badge)](LICENSE)

**English** | [Bahasa Indonesia](README.id.md)

[▶ Watch Demo](https://github.com/Bagaas-ind/desktop-file-sorter/issues/1) · [Report a Bug](https://github.com/Bagaas-ind/desktop-file-sorter/issues) · [View Releases](https://github.com/Bagaas-ind/desktop-file-sorter/releases)

</div>

---

## Overview

A crowded Downloads folder makes it harder to find the files you need. Desktop File Sorter gives you a simple way to clean it up:

**Choose a folder → Scan files → Review the preview → Organize.**

The app groups files into folders based on their extensions. For example, PDFs go into `PDF/`, images into their respective extension folders, and supported installer packages into `INSTALLER/`.

### Before and after

```text
BEFORE                                  AFTER
Downloads/                              Downloads/
├── notes.pdf                           ├── PDF/
├── holiday.jpg            ─────────▶   │   └── notes.pdf
├── archive.zip                         ├── JPG/
└── setup.exe                           │   └── holiday.jpg
                                        ├── ZIP/
                                        │   └── archive.zip
                                        └── INSTALLER/
                                            └── setup.exe
```

## Features

| Feature | Description |
| --- | --- |
| Folder selection | Use the Windows Downloads folder or choose another folder. |
| Scan and preview | Review detected files and their proposed destination before organizing. |
| Automatic sorting | Group files by extension, including common documents, images, audio, video, archives, and code files. |
| Installer grouping | Place supported installer packages in the `INSTALLER` folder. |
| Duplicate-name protection | Add a numbered suffix when a destination filename already exists instead of intentionally replacing it. |
| Operation history | Review previous organizing batches. |
| Undo | Restore moved files to their original paths when those paths are available. |
| Local-first | File organization and app settings are handled locally; no account or online service is required. |

## How to use

1. Launch the application.
2. Open **Settings** and check the target folder. The default location is your Windows **Downloads** folder.
3. Select **Browse** if you want to use a different folder, then save your settings.
4. Open **Organize Files** and select **Scan Ulang**.
5. Review the file list and proposed destination folders.
6. Select **RAPIKAN DOWNLOADS SEKARANG** and confirm the operation.
7. Open **History** to review the batch or use **Undo** when you need to restore files.

> **Scan scope:** The app scans files directly inside the selected folder. It does not scan nested subfolders recursively.

## Application sections

| Section | Purpose |
| --- | --- |
| Dashboard | Shows the selected folder and a summary of detected files and categories. |
| Organize Files | Scans files, displays the preview, and starts the organizing operation. |
| History | Lists previous batches and provides the Undo action. |
| Settings | Changes the target folder and confirmation preference. |
| About | Displays application information. |

## Installation

### Requirements

- Windows 10 or Windows 11.
- Python 3.12 or newer (the version used by the CI workflow).
- Tkinter, normally included with the standard Windows Python installer.
- Git is optional and only needed for the clone method.

### Option 1 — Download ZIP

1. Open the [repository page](https://github.com/Bagaas-ind/desktop-file-sorter).
2. Select **Code → Download ZIP**.
3. Extract the archive.
4. Open the extracted folder containing `main.py`.
5. Open PowerShell or Command Prompt in that folder.
6. Run:

```powershell
python main.py
```

### Option 2 — Clone with Git

Install [Python](https://www.python.org/downloads/windows/) and [Git](https://git-scm.com/download/win) first. During Python setup, enable **Add Python to PATH**.

```powershell
git clone https://github.com/Bagaas-ind/desktop-file-sorter.git
cd desktop-file-sorter
python main.py
```

### Dependencies

The application uses Python's standard library, including Tkinter, so no third-party package is required to launch it.

The optional tools listed in `requirements.txt` are used for development and packaging:

```powershell
python -m pip install -r requirements.txt
```

## Safety and limitations

The app moves files between folders. Before using it on important data, keep these points in mind:

- **Review before confirming.** Check the preview and destination folders before starting.
- **Try a test folder first.** Use copies of a few files to understand the result.
- **Keep a separate backup.** Undo is a convenience feature, not a backup system.
- **Avoid interrupting an operation.** Do not close the app or shut down Windows while files are being moved.
- **Duplicate names are handled.** The organizer uses a numbered filename when the destination name is already taken.
- **Undo may be partial.** A file cannot be restored to its original path if another file already occupies that path.

### Files the scanner skips

The scanner skips directories, symbolic links, hidden dotfiles, and selected application metadata files. It does not recursively inspect subfolders.

### Local data location

Settings and operation history are stored locally for the current Windows user:

```text
%APPDATA%\DesktopFileSorter\
```

On systems without the Windows `APPDATA` environment variable, the app uses `~/.desktopfilesorter/`.

## Run the tests

From the project root:

```powershell
python -m unittest discover -s tests -v
```

The same test command is used by the repository's GitHub Actions workflow.

## Build a Windows executable (optional)

You can package the app yourself with [PyInstaller](https://pyinstaller.org/):

```powershell
python -m pip install pyinstaller
pyinstaller --noconfirm --clean --onefile --windowed --name DesktopFileSorter main.py
```

The executable is generated in:

```text
dist/DesktopFileSorter.exe
```

A ready-to-download installer or executable is **not included by default**. Check [Releases](https://github.com/Bagaas-ind/desktop-file-sorter/releases) for published builds.

## Technology

| Technology | Role |
| --- | --- |
| **Python** | Application logic. |
| **Tkinter / ttk** | Native desktop GUI components. |
| **pathlib** | File and directory path handling. |
| **shutil** | File movement operations. |
| **JSON** | Local settings and operation history. |
| **unittest** | Automated tests. |
| **PyInstaller** | Optional Windows executable packaging. |

## Contributing

Bug reports, suggestions, and pull requests are welcome.

1. Fork the repository.
2. Create a focused branch for your change.
3. Add or update tests when behavior changes.
4. Run the test suite.
5. Open a Pull Request describing the problem and the proposed solution.

See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidelines. For bugs and feature requests, use [GitHub Issues](https://github.com/Bagaas-ind/desktop-file-sorter/issues).

## License

Distributed under the [MIT License](LICENSE).

---

<div align="center">

**Desktop File Sorter**  
*Less clutter. More clarity.*

Made by [Bagaas-ind](https://github.com/Bagaas-ind)

If this project is useful to you, consider giving it a ⭐.

</div>
