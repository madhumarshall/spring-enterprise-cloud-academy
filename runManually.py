#!/usr/bin/env python3
"""Spring, Spring Boot, Spring AI and cloud SDK command-line academy."""
from __future__ import annotations

import argparse
import os
import re
import shutil
import sys
import textwrap
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from academy_tools import ProgressStore, copy_text
from catalog import SpringCatalog, TRACKS, Topic
from latest_updates import print_updates
from updates import update_checker

BACK, NEXT, PREVIOUS, QUIT = "__back__", "__next__", "__previous__", "__quit__"
COLORS = {"reset":"\033[0m","bold":"\033[1m","cyan":"\033[96m","green":"\033[92m","yellow":"\033[93m","red":"\033[91m","magenta":"\033[95m"}
USE_COLOR = sys.stdout.isatty() and os.environ.get("TERM") != "dumb" and "NO_COLOR" not in os.environ


def paint(text: str, *styles: str) -> str:
    if not USE_COLOR:
        return text
    return "".join(COLORS[name] for name in styles) + text + COLORS["reset"]


def heading(text: str) -> None:
    width = min(110, max(62, len(text) + 12))
    print("\n" + paint("=" * width, "cyan"))
    print(paint(text, "cyan", "bold"))
    print(paint("=" * width, "cyan"))


def paragraph(text: str, indent: int = 4) -> None:
    width = max(58, min(shutil.get_terminal_size((100, 30)).columns - indent, 114))
    for line in text.splitlines() or [""]:
        print(textwrap.fill(line, width=width, initial_indent=" " * indent, subsequent_indent=" " * indent) if line else "")


def section(title: str, text: str, color: str = "cyan") -> None:
    print()
    print(paint(title, color, "bold"))
    paragraph(text)


def sentence(text: str) -> str:
    match = re.search(r"^(.+?[.!?])(?:\s|$)", text.strip())
    return match.group(1) if match else text.strip()


def menu(title: str, items: list[tuple[str, Any]], *, back: bool = True) -> Any:
    heading(title)
    for index, (label, _) in enumerate(items, 1):
        print(f"{paint(str(index), 'green', 'bold')}. {label}")
    if back:
        print(f"{paint('B', 'yellow', 'bold')}. Back")
    print(f"{paint('Q', 'red', 'bold')}. Quit")
    while True:
        try:
            value = input(paint("Select: ", "bold")).strip()
        except (EOFError, KeyboardInterrupt):
            return QUIT
        if value.lower() in {"q", "quit", "0"}:
            return QUIT
        if back and value.lower() in {"b", "back"}:
            return BACK
        if value.isdigit() and 1 <= int(value) <= len(items):
            return items[int(value) - 1][1]
        print("Choose a listed number, B or Q.")


class SpringApp:
    def __init__(self) -> None:
        self.catalog = SpringCatalog()
        self.progress = ProgressStore(ROOT)
        self.updates = update_checker(ROOT)

    def lesson(self, topic: Topic) -> None:
        heading(topic.title)
        paragraph(f"{TRACKS[topic.track]['title']} | {topic.group} | {topic.level}", 0)
        print()
        print(paint("QUICK VIEW", "magenta", "bold"))
        paragraph("WHAT: " + sentence(topic.concept))
        paragraph("WHY: " + sentence(topic.why))
        paragraph("HOW TO USE: " + sentence(topic.usage))
        paragraph("AVOID: " + sentence(topic.caution))
        section("01  CONCEPT", topic.concept)
        section("02  WHY SPRING / WHY THIS OPTION", topic.why, "green")
        section("03  HOW JAVA USES IT", topic.usage, "green")
        section("04  PRODUCTION CAUTION", topic.caution, "yellow")
        section("05  SPRING / CLOUD INTERNALS", topic.internals, "magenta")
        section("06  INTERVIEW ANGLE", topic.interview, "magenta")
        print()
        print(paint("07  ARCHITECTURE DIAGRAM", "cyan", "bold"))
        for source, target, label in topic.edges:
            print(f"    [{source}] -- {label} --> [{target}]")
        print()
        print(paint("08  JAVA / SPRING EXAMPLE", "cyan", "bold"))
        for index, line in enumerate(topic.java_code.splitlines(), 1):
            print(f"    {index:>3} | {line}")
        print()
        print(paint("09  CONFIGURATION / CLOUD SETUP", "cyan", "bold"))
        for line in topic.configuration.splitlines():
            print("    " + line)

    def topic_screen(self, topic: Topic) -> str:
        self.lesson(topic)
        print()
        print(paint("[C] copy Java  [G] copy diagram  [F] copy config  [S] studied  [P] previous  [N] next  [B] back  [Q] quit", "bold"))
        while True:
            try:
                action = input(paint("Action [c/g/f/s/p/n/b/q]: ", "bold")).strip().lower()
            except (EOFError, KeyboardInterrupt):
                return QUIT
            if action == "q": return QUIT
            if action == "b": return BACK
            if action == "p": return PREVIOUS
            if action == "n": return NEXT
            if action == "c": print(copy_text(topic.java_code)["message"])
            elif action == "g": print(copy_text("\n".join(f"[{a}] -- {label} --> [{b}]" for a, b, label in topic.edges))["message"])
            elif action == "f": print(copy_text(topic.configuration)["message"])
            elif action == "s":
                self.progress.mark_studied(topic.track, topic.id)
                print(paint("Progress recorded.", "green"))
            else: print("Use c, g, f, s, p, n, b or q.")

    def group_screen(self, track: str, group: str) -> str:
        topics = self.catalog.topics(track, group)
        index = 0
        while True:
            action = self.topic_screen(topics[index])
            if action in {BACK, QUIT}: return action
            if action == NEXT:
                if index + 1 < len(topics): index += 1
                else:
                    print(paint("Reached the final topic in this group.", "green"))
                    return BACK
            elif action == PREVIOUS:
                if index > 0: index -= 1
                else: print(paint("This is the first topic in this group.", "yellow"))

    def track_screen(self, track: str) -> str:
        while True:
            groups = self.catalog.groups(track)
            selected = menu(TRACKS[track]["title"], [(f"{group} ({len(self.catalog.topics(track, group))})", group) for group in groups])
            if selected in {BACK, QUIT}: return selected
            result = self.group_screen(track, selected)
            if result == QUIT: return QUIT

    def search(self) -> str:
        try: query = input("Search Spring and cloud topics: ").strip()
        except (EOFError, KeyboardInterrupt): return QUIT
        matches = self.catalog.search(query)
        if not matches:
            print("No matching topic.")
            return BACK
        selected = menu(f"Search: {query}", [(f"{TRACKS[t.track]['title']} | {t.group} | {t.title}", t) for t in matches[:160]])
        return self.topic_screen(selected) if isinstance(selected, Topic) else selected

    def latest_updates(self, refresh: bool = True) -> None:
        print_updates("Latest Updates - Spring official documentation and release sources", self.updates.check() if refresh else self.updates.snapshot())

    def start(self) -> int:
        while True:
            selected = menu(
                "Spring, Spring Boot, Cloud and AI Academy",
                [(f"{meta['title']} - {meta['summary']}", track) for track, meta in TRACKS.items()] + [("Search all topics", "search"), ("Latest Updates", "latest")],
                back=False,
            )
            if selected == QUIT: return 0
            if selected == "search":
                if self.search() == QUIT: return 0
            elif selected == "latest": self.latest_updates(refresh=True)
            elif self.track_screen(selected) == QUIT: return 0


def arguments() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Spring, Boot, AI and cloud SDK academy")
    parser.add_argument("--track", choices=tuple(TRACKS))
    parser.add_argument("--topic")
    parser.add_argument("--list", action="store_true")
    parser.add_argument("--show", action="store_true")
    parser.add_argument("--copy-java", action="store_true")
    parser.add_argument("--copy-config", action="store_true")
    parser.add_argument("--progress", action="store_true")
    parser.add_argument("--latest", action="store_true", help="check bounded official documentation/release URLs")
    parser.add_argument("--latest-cache", action="store_true", help="show cached/bundled update metadata without network access")
    return parser


def main() -> int:
    args = arguments().parse_args()
    app = SpringApp()
    if args.latest or args.latest_cache:
        app.latest_updates(refresh=args.latest)
        return 0
    if args.progress:
        print(app.progress.load())
        return 0
    if args.list:
        if not args.track:
            print("--list requires --track", file=sys.stderr)
            return 2
        for group in app.catalog.groups(args.track):
            print(f"\n{group}")
            for topic in app.catalog.topics(args.track, group):
                print(f"  {topic.id}: {topic.title} [{topic.level}]")
        return 0
    if args.topic:
        if not args.track:
            print("--topic requires --track", file=sys.stderr)
            return 2
        topic = app.catalog.get(args.track, args.topic)
        if args.copy_java:
            print(copy_text(topic.java_code)["message"])
        elif args.copy_config:
            print(copy_text(topic.configuration)["message"])
        else:
            app.lesson(topic)
        return 0
    return app.start()


if __name__ == "__main__":
    raise SystemExit(main())
