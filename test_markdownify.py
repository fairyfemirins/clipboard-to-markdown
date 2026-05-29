#!/usr/bin/env python3

import re
from markdownify import markdownify as md


def clipboard_to_markdown(html, no_links=False, no_images=False):
    """Convert HTML to Markdown with granular control."""
    markdown_content = md(html)
    
    if no_links:
        markdown_content = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', markdown_content)
    
    if no_images:
        markdown_content = re.sub(r'!\[([^\]]*)\]\([^)]+\)', '', markdown_content)
    
    return markdown_content


def test_markdownify():
    """Test markdownify logic without clipboard access."""
    test_cases = [
        ("<b>Hello</b> <a href='https://example.com'>World</a>", False, False, "**Hello** [World](https://example.com)"),
        ("<b>Hello</b> <a href='https://example.com'>World</a>", True, False, "**Hello** World"),
        ("<b>Hello</b> <img src='image.png' alt='Image'> World", False, True, "**Hello**  World"),
    ]

    for html, no_links, no_images, expected in test_cases:
        result = clipboard_to_markdown(html, no_links, no_images)
        print(f"Test: no_links={no_links}, no_images={no_images}")
        print(f"Expected: {expected}")
        print(f"Got:      {result}")
        print("PASS" if result.strip() == expected.strip() else "FAIL")
        print()


if __name__ == "__main__":
    test_markdownify()