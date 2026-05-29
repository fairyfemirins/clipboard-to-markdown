from setuptools import setup, find_packages

setup(
    name="clipboard-to-markdown",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "pyperclip>=1.8.2",
        "markdownify>=1.2.2",
    ],
    entry_points={
        "console_scripts": [
            "clipboard-to-markdown=clipboard_to_markdown:main",
        ],
    },
    author="Femirins",
    description="Convert clipboard content to Markdown via CLI.",
    license="MIT",
)