# ThumbCraft Tools

Small open-source Python CLI that helps YouTube creators check thumbnail text, video titles and hashtags for readability before publishing.

## Why
Thumbnails are viewed very small on phones. Long text, too many words and excessive punctuation reduce readability. This tool gives a quick score, plain-English issues and a shorter suggestion.

## Install
```bash
pip install -e .
```

## Usage
```bash
thumbcraft --thumbnail "No Clicks?" --title "How to make better thumbnails" --hashtags "#youtube #creator" --suggest
thumbcraft --csv examples/sample.csv
```

## Features
- Thumbnail text score (words, length, punctuation, long words)
- Title length / caps check
- Hashtag count check
- Shorter thumbnail text suggestion
- Batch mode from CSV

See [examples](examples/README.md), [roadmap](ROADMAP.md) and [contributing](CONTRIBUTING.md).

## Tests
```bash
python -m pytest -q
```

## License
MIT
