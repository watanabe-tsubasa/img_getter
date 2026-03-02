# img_getter

`img_getter` is a small Python script for downloading all images from a given web page.
It fetches the HTML of a target URL, parses out `<img>` tags, and saves the images to a local folder.

## Features

- Async HTTP requests using `aiohttp` for efficient downloading.
- Relative URL support (`urllib.parse.urljoin`).
- Simple command-line interface.

## Requirements

- Python 3.8+
- `aiohttp`
- `beautifulsoup4`

You can install the dependencies with:

```bash
uv sync
```

## Usage

```bash
uv run main.py <save-folder> <url>
```

The script will create the destination folder if it does not exist and download all images found on the page into it.

## Project Structure

```
main.py          # entry point
pyproject.toml   # project metadata
README.md        # this file
downloads/       # example output directories
```

## Notes

- The script skips images with no filename.
- It prints status messages on success or failure.

Feel free to adapt or extend this utility as needed.