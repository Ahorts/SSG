# Static Site Generator

A simple Python static site generator that converts Markdown files in `content/` into HTML using `template.html`. It also copies assets from `static/` into the generated site.

## Current limitations

This generator supports only a subset of Markdown. Tables, nested lists, and nested inline formatting (such as italic text inside a bold span) are not currently supported. These features may be added in the future.

## Local development

Build the site with the root path and start a local server:

```sh
./main.sh
```

Open [http://localhost:8888](http://localhost:8888). Generated files are written to `docs/`.

## Production build

```sh
./build.sh
```

The production script builds with the `/SSG/` base path for GitHub Pages. To use a different base path, pass it as the argument to `src/main.py`, for example `python3 src/main.py "/REPO_NAME/"`.
