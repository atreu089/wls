<p align="center">
  <img src="banner.svg" alt="wls" width="520">
</p>


`wls` is a lightweight directory listing tool for Windows, written in Python. It lists the contents of the current folder, placing directories before files and sorting names without regard to case.

## Features

- Color-codes common executable, archive, code, and media file types.
- Keeps the output simple and readable in terminals that support ANSI colors.
- Runs directly with Python; no additional packages are required.

## Usage

Open a terminal in the folder you want to list, then run:

```powershell
py wls.py
```

Requires Python 3 and a terminal that supports ANSI colors. The command lists the current working folder; it does not currently accept a path or command-line options.

## Roadmap

- Support listing a specified folder.
- Add options for sorting and displaying file details.
- Make file-type colors configurable.
