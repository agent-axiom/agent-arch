from pathlib import Path

from mkdocs.config.defaults import MkDocsConfig
from mkdocs.structure.files import File, Files


def on_files(files: Files, config: MkDocsConfig) -> Files:
    i18n = config.plugins["i18n"]
    if i18n.default_language != "ru" or "en" not in i18n.build_languages:
        return files

    # Move the Russian home before i18n computes navigation and alternate URLs.
    home = files.src_uris["index.md"]
    home.dest_uri = "ru/index.html"
    if i18n.is_default_language_build:
        entry = Path(__file__).resolve().parents[1] / "overrides" / "book-entry.html"
        files.append(File.generated(config, "index.html", abs_src_path=str(entry)))
    return files
