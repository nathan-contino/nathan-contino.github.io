#!/usr/bin/env python3
"""
Look up Open Library cover IDs for entries in _data/books.yaml that lack a
`cover:` field, and write them back in place (right after the `author:` line).

Set `cover: none` on an entry to skip it permanently. To fix a wrong match,
replace the ID with one from https://openlibrary.org (the number in a cover
URL like covers.openlibrary.org/b/id/12345-M.jpg).
"""

import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

BOOKS = os.path.join(os.path.dirname(__file__), "..", "_data", "books.yaml")
SEARCH = "https://openlibrary.org/search.json"
UA = "lambdalatitudinarians.org cover fetcher"


def unquote(value):
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value


def clean_title(title):
    # drop "(Temeraire 3)", "(series)" etc, and subtitles
    title = re.sub(r"\s*\(.*?\)", "", title)
    return title.split(":")[0].split(" & ")[0].strip()


def first_author_surname(author):
    first = re.split(r",| & | and ", author)[0].strip()
    return first.split()[-1] if first else ""


def search(title, author):
    params = {"title": clean_title(title), "fields": "cover_i,title", "limit": 10}
    surname = first_author_surname(author)
    if surname:
        params["author"] = surname
    req = urllib.request.Request(
        SEARCH + "?" + urllib.parse.urlencode(params), headers={"User-Agent": UA}
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        docs = json.load(resp).get("docs", [])
    for doc in docs:
        if doc.get("cover_i"):
            return doc["cover_i"]
    return None


def main():
    with open(BOOKS, encoding="utf-8") as f:
        lines = f.read().split("\n")

    # map each entry's start line to its fields
    entries = []
    for i, line in enumerate(lines):
        if line.startswith("- title:"):
            entries.append({"start": i, "title": unquote(line[len("- title:"):])})
        elif entries and re.match(r"^  (author|cover):", line):
            key, _, value = line.strip().partition(":")
            entries[-1][key] = unquote(value)
            entries[-1][key + "_line"] = i

    inserts = []
    for entry in entries:
        if "cover" in entry:
            continue
        try:
            cover = search(entry["title"], entry.get("author", ""))
        except Exception as e:
            print(f"error   {entry['title']}: {e}", file=sys.stderr)
            continue
        status = cover if cover else "none"
        print(f"{'found' if cover else 'missing':8}{entry['title']} -> {status}")
        after = entry.get("author_line", entry["start"])
        inserts.append((after, f"  cover: {status}"))
        time.sleep(0.5)

    # insert bottom-up so earlier line numbers stay valid
    for after, text in sorted(inserts, reverse=True):
        lines.insert(after + 1, text)

    with open(BOOKS, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


if __name__ == "__main__":
    main()
