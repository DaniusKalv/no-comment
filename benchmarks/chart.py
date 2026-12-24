import argparse
import json
import sys
from html import escape
from pathlib import Path

RESULTS = Path(__file__).resolve().parent / "results"
WIDTH = 760
LABEL_WIDTH = 190
VALUE_WIDTH = 230
ROW_HEIGHT = 34
BAR_HEIGHT = 16
TITLE_HEIGHT = 40
TEXT_COLOR = "#8b949e"
BAR_COLOR = "#d29922"
TRACK_COLOR = "#8b949e"
FONT = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"


def bar_chart(title, rows):
    bar_space = WIDTH - LABEL_WIDTH - VALUE_WIDTH
    largest = max(share for _, share, _ in rows)
    height = TITLE_HEIGHT + ROW_HEIGHT * len(rows) + 8
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {height}" width="{WIDTH}" role="img"'
        f' font-family="{FONT}" font-size="13" fill="{TEXT_COLOR}">',
        f"<title>{escape(title)}</title>",
        f'<text x="0" y="18" font-size="14">{escape(title)}</text>',
    ]
    for index, (label, share, detail) in enumerate(rows):
        middle = TITLE_HEIGHT + index * ROW_HEIGHT + ROW_HEIGHT / 2
        top = middle - BAR_HEIGHT / 2
        bar_width = max(2, bar_space * share / largest)
        parts += [
            f'<text x="0" y="{middle + 4:.0f}">{escape(label)}</text>',
            f'<rect x="{LABEL_WIDTH}" y="{top:.0f}" width="{bar_space}" height="{BAR_HEIGHT}" fill="{TRACK_COLOR}"'
            ' opacity="0.15"/>',
            f'<rect x="{LABEL_WIDTH}" y="{top:.0f}" width="{bar_width:.0f}" height="{BAR_HEIGHT}" fill="{BAR_COLOR}"/>',
            f'<text x="{LABEL_WIDTH + bar_space + 12}" y="{middle + 4:.0f}">{escape(detail)}</text>',
        ]
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def read_cost_rows(result):
    ordered = sorted(result["repositories"], key=lambda row: -row["comment_share"])
    return [
        (
            row["repository"],
            row["comment_share"],
            f"{100 * row['comment_share']:.1f}%  {row['comment_tokens'] / 1e6:.2f}M tokens",
        )
        for row in ordered
    ]


def main(argv=None):
    parser = argparse.ArgumentParser(description="Draw the read cost result as an SVG bar chart.")
    parser.add_argument("--result", type=Path, default=RESULTS / "read-cost.json")
    parser.add_argument("--out", type=Path, default=RESULTS / "read-cost.svg")
    arguments = parser.parse_args(argv)
    result = json.loads(arguments.result.read_text(encoding="utf-8"))
    title = "Share of source tokens that are comments"
    arguments.out.write_text(bar_chart(title, read_cost_rows(result)), encoding="utf-8", newline="\n")
    print(arguments.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
