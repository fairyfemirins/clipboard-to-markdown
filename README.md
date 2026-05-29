# ClipboardToMarkdown

Convert clipboard content (HTML, rich text, or plain text) to Markdown via CLI.

## Features
- Convert clipboard content to Markdown with a single command.
- Granular control: `--no-links`, `--no-images`.
- Cross-platform: Linux, macOS, Windows.

## Installation
```bash
pip install clipboard-to-markdown
```

## Usage
```bash
# Convert clipboard to Markdown
clipboard-to-markdown

# Convert without links
clipboard-to-markdown --no-links

# Convert without images
clipboard-to-markdown --no-images
```

## Technical Architecture
- **Core Logic**: Uses `markdownify` to convert HTML to Markdown, with post-processing for granular control.
- **Dependencies**: `pyperclip` (clipboard access), `markdownify` (HTML-to-Markdown conversion).
- **Testing**: Validated with mock HTML test cases (see `test_markdownify.py`).

## Limitations
- Requires `xclip` or `wl-clipboard` on Linux for clipboard access.
- Does not support `--no-formatting` due to `markdownify` limitations (planned for v0.2.0).

## Development
```bash
git clone https://github.com/femirins/clipboard-to-markdown.git
cd clipboard-to-markdown
python3 -m venv venv
source venv/bin/activate
pip install -e .
```

## License
MIT# Note

This repository is published under `fairyfemirins` due to GitHub namespace restrictions. A transfer to `femirins` is pending.

## Transfer Instructions

To request a transfer:
1. Open an issue in this repository.
2. Contact `@femirins` on GitHub.

### Manual Transfer Process
1. Navigate to: [https://github.com/fairyfemirins/clipboard-to-markdown/settings](https://github.com/fairyfemirins/clipboard-to-markdown/settings)
2. Under "Danger Zone", select "Transfer ownership".
3. Enter the target namespace (`femirins`) and confirm.