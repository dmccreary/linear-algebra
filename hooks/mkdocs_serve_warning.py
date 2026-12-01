"""MkDocs-only hook: warn when this book is previewed with `mkdocs serve`.

This book is built and deployed with Zensical (see AGENTS.md). MkDocs renders
it differently -- most visibly it does not rewrite relative <iframe src>
paths the way Zensical does, so a MicroSim embedded from a flat (non-
index.md) page one level below the docs root can show up as a broken frame.
This repo's own MicroSims are all embedded from chapter pages (e.g.
chapters/01-vectors-and-vector-spaces/index.md, which embeds
../../sims/vector-2d-3d-visualizer/main.html) and sim index pages, which are
not affected by the rewrite difference -- but the warning is kept generic so
it still applies if a future flat page embeds one.

Zensical does not run `hooks:` from mkdocs.yml, so this only ever runs under
MkDocs. The warning is emitted for `serve` only, never for `build`, so that
`mkdocs build --strict` (the authoritative check) still passes cleanly.
"""

import logging
import sys

log = logging.getLogger("mkdocs.hooks.serve-warning")

# One logical line per sentence group, no manual padding: in a terminal MkDocs'
# log formatter wraps each line to the window width and indents continuation
# lines itself, so hand-aligned text would end up double-indented.
MESSAGE = (
    "You are running `mkdocs serve`, but this book is built and deployed with "
    "Zensical.\n"
    "MkDocs renders it differently: it does not rewrite relative <iframe src> "
    "paths the way Zensical does, so a MicroSim embedded from a flat page "
    "could appear as a broken frame in this preview.\n"
    "Use `zensical serve` from the `zensical` conda env instead (see AGENTS.md)."
)


def _subcommand():
    """The mkdocs subcommand actually typed: the first non-option argument."""
    return next((arg for arg in sys.argv[1:] if not arg.startswith("-")), None)


def on_startup(command, dirty):
    # `mkdocs serve --clean` reports command == "build", so also check argv.
    if command == "serve" or _subcommand() == "serve":
        log.warning(MESSAGE)
