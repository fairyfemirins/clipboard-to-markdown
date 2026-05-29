# Reproducible Tutorial: ClipboardToMarkdown

This tutorial guides you through installing and using `ClipboardToMarkdown`.

## Prerequisites
- Python 3.8+
- Linux/macOS/Windows
- `xclip` (Linux) or `wl-clipboard` (Wayland)

## Step 1: Install Dependencies
```bash
# Linux (X11)
sudo apt-get install -y xclip

# Linux (Wayland)
sudo apt-get install -y wl-clipboard
```

## Step 2: Install ClipboardToMarkdown
```bash
pip install clipboard-to-markdown
```

## Step 3: Test the Tool
1. Copy HTML content to your clipboard:
   ```bash
   echo '<b>Hello</b> <a href="https://example.com">World</a>' | xclip -selection clipboard
   ```
2. Convert to Markdown:
   ```bash
   clipboard-to-markdown
   ```
   Output:
   ```markdown
   **Hello** [World](https://example.com)
   ```
3. Convert without links:
   ```bash
   clipboard-to-markdown --no-links
   ```
   Output:
   ```markdown
   **Hello** World
   ```

## Step 4: Run Tests
```bash
cd ~/projects/clipboard-to-markdown
python test_markdownify.py
```

## Troubleshooting
- **Error: "Pyperclip could not find a copy/paste mechanism"**: Install `xclip` or `wl-clipboard`.
- **Error: "No module named markdownify"**: Run `pip install markdownify`.