"""Format a social media caption: tidy spaces and append hashtags.

Usage: echo "my   caption" | python main.py brand launch
"""
import sys


def format_caption(text, tags=()):
    caption = " ".join(text.split())
    if tags:
        hashtags = " ".join("#" + t.lstrip("#") for t in tags)
        caption += "\n\n" + hashtags
    return caption


if __name__ == "__main__":
    print(format_caption(sys.stdin.read(), sys.argv[1:]))
