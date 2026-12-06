# Local Workflow CLI

A lightweight, zero-dependency Python utility for automating repetitive local file organization, environment backups, and system cleanup tasks.

## Features
- **Automated File Sorting:** Organizes directories by extension, date, or custom rules.
- **Config Snapshots:** Creates timestamped backups of local configuration files.
- **Dry-Run Mode:** Preview changes safely before modifying any files on disk.
- **Zero External Dependencies:** Runs natively on Python 3.8+ using only the standard library.

## Quick Start

```bash
git clone [https://github.com/alecs3419/local-workflow-cli.git](https://github.com/alecs3419/local-workflow-cli.git)
cd local-workflow-cli
python main.py --scan ./target_folder --dry-run
