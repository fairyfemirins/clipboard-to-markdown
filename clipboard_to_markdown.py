#!/usr/bin/env python3

import re
import pyperclip
from markdownify import markdownify as md
import argparse
import sys


def clipboard_to_markdown(no_links=False, no_images=False):
    """Convert clipboard content to Markdown."""
    try:
        clipboard_content = pyperclip.paste()
        if not clipboard_content:
            print("Error: Clipboard is empty.", file=sys.stderr)
            sys.exit(1)

        # Convert to Markdown
        markdown_content = md(clipboard_content)
        
        # Post-process
        if no_links:
            markdown_content = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', markdown_content)
        
        if no_images:
            markdown_content = re.sub(r'!\[([^\]]*)\]\([^)]+\)', '', markdown_content)

        return markdown_content
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(description="Convert clipboard content to Markdown.")
    parser.add_argument("--no-links", action="store_true", help="Remove links from output.")
    parser.add_argument("--no-images", action="store_true", help="Remove images from output.")
    args = parser.parse_args()

    markdown_content = clipboard_to_markdown(
        no_links=args.no_links, no_images=args.no_images
    )
    print(markdown_content)


if __name__ == "__main__":
    main()