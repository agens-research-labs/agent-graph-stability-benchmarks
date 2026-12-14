"""Generate the manuscript figures from the saved benchmark reports.

Run with Python 3 and Matplotlib after running bench.py setup.
By default, the script reads paper_results/ and writes to figures/output/.
"""
import argparse
import csv
import re
from collections import Counter
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.lines import Line2D
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Patch
from matplotlib.path import Path as PlotPath
from matplotlib.ticker import FixedLocator, FuncFormatter


INK = "#18252F"
MUTED = "#50616B"
GRID = "#DEE5EA"
BLUE = "#006D90"
ORANGE = "#B65029"
GREEN = "#22766B"
GRAY = "#6B7780"
SHADE = "#E8F3F4"
MODELS = [
    ("gpt-oss-20b-cloud", "GPT-OSS", GRAY, "s"),
    ("gemma4-31b-cloud", "Gemma", GREEN, "^"),
    ("haiku-5.5-cloud", "Haiku", BLUE, "o"),
]
METRICS_PATHS = (
    "benchmark-1-2/results/run_2026-11-25_13-50-47/benchmark_1/resume/metrics.csv",
    "benchmark-1-2/results/run_2026-11-25_13-50-47/benchmark_2/resume/metrics.csv",
    "benchmark-3/results/run_2026-12-01_12-17-56/report/metrics.csv",
    "benchmark-4/results/run_2026-12-04_14-18-03/report/metrics.csv",
)
RUNS = [
    ("haiku-5.5-cloud-random", "people · Haiku", BLUE),
    ("haiku-5.5-cloud-finances-random", "finances · Haiku", ORANGE),
    ("gemma4-31b-cloud-random", "people · Gemma", GREEN),
]
PRECISION = 0.022
# Gemma's own precision margin: half of its difference split_fixed against single node, 0.038 bits
# (benchmark-3/single_vs_fixed.txt; multi-input-test/README.md, "gemma, random order")
GEMMA_PRECISION = 0.019

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "text.color": INK,
    "axes.labelcolor": INK,
    "axes.edgecolor": GRID,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "xtick.color": MUTED,
    "ytick.color": INK,
    "grid.color": GRID,
    "grid.linewidth": 0.7,
    "pdf.fonttype": 42,
    "savefig.facecolor": "white",
})


def format_number(value, digits=2):
    if abs(value) < 0.5 * 10 ** -digits:
        value = 0
    return f"{value:.{digits}f}".replace("-", "−")


def axis_x(ax, ticks, digits=2):
    ax.xaxis.set_major_locator(FixedLocator(ticks))
    ax.xaxis.set_major_formatter(FuncFormatter(lambda value, _: format_number(value, digits)))
    ax.grid(axis="x")
    ax.set_axisbelow(True)


def rows_y(ax, labels, extent=(-0.55, None)):
    ax.set_yticks(range(len(labels)), labels)
    ax.set_ylim(len(labels) - 0.45 if extent[1] is None else extent[1], extent[0])
    ax.tick_params(axis="y", length=0, pad=9)
    ax.spines["left"].set_visible(False)


def page(number, title, footnote, size=(10.5, 5.0)):
    fig = plt.figure(figsize=size)
    fig.text(0.055, 0.94, f"FIGURE {number}", color=BLUE, fontsize=9, weight="bold")
    fig.text(0.055, 0.865, title, fontsize=19, weight="bold")
    fig.text(0.055, 0.055, footnote, fontsize=8.5, color=MUTED, linespacing=1.45)
    return fig


def graph_layouts():
    fig = page(1, "How text reaches the extraction agents",
               "Arrows show the flow of text or responses. Blue boxes mark the extraction agents whose responses are measured.",
               size=(10.5, 7.7))
    ax = fig.add_axes([0.055, 0.125, 0.89, 0.70])
    ax.set(xlim=(-1, 101), ylim=(-15, 92))
    ax.axis("off")

    def node(x, y, width, label, style="plain", height=7):
        background, border = {
            "plain": ("white", "#AAB9C4"),
            "utility": ("#F0F3F6", GRAY),
            "extractor": (SHADE, BLUE),
        }[style]
        box = FancyBboxPatch((x, y - height / 2), width, height,
                             boxstyle="round,pad=0,rounding_size=1.1",
                             facecolor=background, edgecolor=border, linewidth=1.0, zorder=2)
        ax.add_patch(box)
        ax.text(x + width / 2, y, label, ha="center", va="center", fontsize=9, zorder=3)

    def arrow(*points):
        path = PlotPath(points, [PlotPath.MOVETO] + [PlotPath.LINETO] * (len(points) - 1))
        ax.add_patch(FancyArrowPatch(path=path, arrowstyle="-|>", mutation_scale=10,
                                     color=MUTED, linewidth=1.05, zorder=1))

    bands = (
        (90, "Baseline · Single node"),
        (73, "Benchmark 1 · Full annual report"),
        (48, "Benchmarks 2 and 3 · Text selected by split"),
        (16, "Benchmark 4 · Text selected by rules"),
    )
    for y, title in bands:
        ax.text(0, y, title, fontsize=11, weight="bold", va="center")
    ax.hlines([77, 52, 20], 0, 100, colors=GRID, linewidth=0.8)

    node(0, 82, 16, "Full annual report")
    node(23, 82, 25, "One agent, all 28 fields", "extractor")
    arrow((16, 82), (23, 82))

    node(0, 62, 16, "Full annual report")
    node(23, 64.5, 15, "identity", "extractor")
    node(65, 64.5, 20, "people, finances", "extractor")
    node(65, 56, 20, "addresses, texts", "extractor")
    arrow((16, 62), (19, 62), (19, 64.5), (23, 64.5))
    arrow((16, 62), (19, 62), (19, 58.5), (61, 58.5), (61, 62.5), (65, 62.5))
    arrow((16, 62), (19, 62), (19, 56), (65, 56))
    arrow((38, 64.5), (65, 64.5))
    ax.text(51, 66, "identity response", fontsize=8, color=MUTED, ha="center")

    node(0, 35, 16, "Full annual report")
    node(21, 35, 12, "split", "utility")
    node(46, 39, 20, "Recover text from\nline numbers", "utility", height=8)
    node(73, 35, 13, "Five extraction\nagents", "extractor", height=9)
    node(91, 35, 9, "Final\ncheck", height=9)
    arrow((16, 35), (21, 35))
    arrow((33, 37), (38, 37), (38, 39), (46, 39))
    arrow((66, 39), (69, 39), (69, 37), (73, 37))
    arrow((33, 33), (73, 33))
    arrow((86, 35), (91, 35))
    ax.text(34, 41, "B3 · Line numbers", fontsize=8, color=MUTED)
    ax.text(43, 30, "B2 · Text copied by split", fontsize=8, color=MUTED)
    ax.text(0, 23.5, "people and finances also receive the text selected for identity.", fontsize=8.5, color=MUTED)

    node(0, 2, 16, "Full annual report")
    node(23, 2, 20, "Rule-based\nselection", "utility", height=8)
    node(62, 6, 18, "identity", "extractor")
    node(62, -3, 18, "Other extraction\nagents", "extractor", height=8)
    node(91, 2, 9, "Final\ncheck", height=9)
    arrow((16, 2), (23, 2))
    arrow((43, 2), (50, 2), (50, 6), (62, 6))
    arrow((43, 2), (50, 2), (50, -3), (62, -3))
    arrow((80, 6), (87, 6), (87, 3.5), (91, 3.5))
    arrow((80, -3), (87, -3), (87, 0.5), (91, 0.5))
    ax.text(0, -10.5, "people and finances also receive the lines selected by the rules for identity.",
            fontsize=8.5, color=MUTED)
    ax.text(0, -14.5, "Graph B assigns the people fields to three agents: examiner, trustees and other people.",
            fontsize=8.5, color=MUTED)
    return fig


def interval(ax, y, estimate, low, high, color, marker="o", filled=True):
    ax.hlines(y, low, high, color=color, linewidth=1.6, zorder=3)
    ax.vlines([low, high], y - 0.055, y + 0.055, color=color, linewidth=1.35, zorder=3)
    ax.plot(estimate, y, marker=marker, markersize=6.2, linestyle="none",
            markeredgewidth=1.25, markeredgecolor=color,
            markerfacecolor=color if filled else "white", zorder=4)


def metric_rows(path):
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def graph_comparisons(benchmark):
    comparisons = [
        [row for row in metric_rows(benchmark / path)
         if row["measure"] == "Mean entropy of the 26 short fields"]
        for path in METRICS_PATHS
    ]
    assert [len(rows) for rows in comparisons] == [3, 3, 2, 4]
    groups = comparisons[:3] + [
        [row for row in comparisons[3] if row["config_b"] == config]
        for config in ("rules", "rules_people3")
    ]
    fig = page(2, "Graph stability relative to the single-node baseline",
               "Test partition, 26 short fields. Bars show 95% bootstrap intervals for paired mean differences.\n"
               "Filled markers denote Holm-adjusted sign-test p < 0.05.", size=(10.5, 5.25))
    ax = fig.add_axes([0.315, 0.225, 0.625, 0.55])
    rows_y(ax, ["B1 · Full document", "B2 · Split copies text",
                "B3 · Split selects lines", "B4 · Rules, graph A", "B4 · Rules, graph B"])
    ax.set_xlim(-0.365, 0.082)
    axis_x(ax, [-0.35, -0.30, -0.25, -0.20, -0.15, -0.10, -0.05, 0, 0.05])
    ax.axvline(0, color=GRAY, linewidth=1.0, zorder=2)
    offsets = {model: offset for (model, *_), offset in zip(MODELS, (-0.23, 0, 0.23))}
    styles = {model: (color, marker) for model, _, color, marker in MODELS}
    for y, rows in enumerate(groups):
        for row in rows:
            model = row["model"]
            values = [float(row[key]) for key in ("difference", "ci_low", "ci_high")]
            interval(ax, y + offsets[model], *values, *styles[model],
                     filled=float(row["p_holm"]) < 0.05)
    ax.set_xlabel("Single-node entropy minus graph entropy (bits)", labelpad=8)
    ax.text(0.02, 1.015, "Graph more variable", transform=ax.transAxes, ha="left",
            color=MUTED, fontsize=8.5)
    ax.text(0.995, 1.015, "Graph less variable", transform=ax.transAxes, ha="right",
            color=MUTED, fontsize=8.5)
    handles = [Line2D([], [], marker=marker, color=color, linestyle="none", label=label)
               for _, label, color, marker in MODELS]
    fig.legend(handles=handles, loc="center left", bbox_to_anchor=(0.047, 0.147),
               ncol=3, frameon=False, handletextpad=0.25, columnspacing=1.15)
    return fig


def fixed_input_comparisons(benchmark):
    agents = ("identity", "addresses", "people", "finances", "texts")
    panels = (
        (METRICS_PATHS[1], "A   Benchmark 2 · split copies text", 0.15, MODELS),
        (METRICS_PATHS[2], "B   Benchmark 3 · split selects lines", 0.57, MODELS[1:]),
    )
    fig = page(3, "Change in entropy with fixed input",
               "Positive values indicate lower entropy with fixed input. Bars show 95% paired bootstrap intervals.\n"
               "Filled markers denote Holm-adjusted sign-test p < 0.05. Only short fields are included.",
               size=(10.5, 5.25))
    for column, (path, title, left, models) in enumerate(panels):
        rows = [row for row in metric_rows(benchmark / path)
                if (row["config_a"], row["config_b"]) == ("split", "split_fixed")]
        by_agent_model = {(row["measure"], row["model"]): row for row in rows}
        assert len(rows) == len(by_agent_model) == len(agents) * len(models)
        ax = fig.add_axes([left, 0.255, 0.365, 0.50])
        rows_y(ax, agents)
        ax.tick_params(labelleft=(column == 0))
        axis_x(ax, [0, 0.25, 0.50, 0.75, 1.00, 1.25])
        ax.set_xlim(-0.06, 1.42)
        ax.axvline(0, color=GRAY, linewidth=1.0, zorder=2)
        ax.set_title(title, loc="left", fontsize=11, weight="bold", pad=10)
        for index, (model, _, color, marker) in enumerate(models):
            offset = 0.23 * (index - (len(models) - 1) / 2)
            for y, agent in enumerate(agents):
                row = by_agent_model[agent, model]
                values = [float(row[key]) for key in ("difference", "ci_low", "ci_high")]
                interval(ax, y + offset, *values, color, marker,
                         filled=float(row["p_holm"]) < 0.05)
    fig.text(0.54, 0.18, "Variable-input entropy minus fixed-input entropy (bits)", ha="center")
    handles = [Line2D([], [], marker=marker, color=color, linestyle="none", label=label)
               for _, label, color, marker in MODELS]
    fig.legend(handles=handles, loc="center left", bbox_to_anchor=(0.047, 0.133),
               ncol=3, frameon=False, handletextpad=0.25, columnspacing=1.15)
    return fig


def covered_values(benchmark):
    report = (benchmark / "benchmark-4/empties_out.txt").read_text(encoding="utf-8")
    gemma_a = report.split("===== gemma4-31b-cloud", 1)[1].split("--- single vs rules_people3", 1)[0]
    keys = ("covered", "missed", "unlabelled")
    values = {}
    for key in keys:
        match = re.search(rf"^{key}\s+(\d+)\s+\|\s+([\d.]+)%\s+([\d.]+)%", gemma_a, re.M)
        assert match is not None, key
        values[key] = (int(match[1]), float(match[2]), float(match[3]))
    assert sum(row[0] for row in values.values()) == 2808
    shares = [float(re.search(rf"{key} ([\d.]+)%", gemma_a)[1]) for key in keys]
    assert abs(sum(shares) - 100) < 0.11
    fig = page(6, "Empty responses and entropy reduction",
               "Benchmark 4, Gemma, graph A, test partition. Shares are based on summed single-node minus graph\n"
               "entropy differences across document–field pairs.", size=(10.5, 4.55))
    left = fig.add_axes([0.287, 0.25, 0.275, 0.49])
    right = fig.add_axes([0.66, 0.25, 0.275, 0.49])
    descriptions = ["Coverage criterion met", "Incomplete coverage", "Unlabeled field"]
    labels = [f"{label}\n{format_number(values[key][0], 0)} pairs" for label, key in zip(descriptions, keys)]
    for ax in (left, right):
        axis_x(ax, [0, 20, 40, 60, 80], 0)
        ax.set_xlim(0, 85)
    rows_y(left, labels)
    rows_y(right, [""] * len(keys))
    for y, key in enumerate(keys):
        _, single, graph = values[key]
        left.barh(y - 0.15, single, height=0.24, color=GRAY, zorder=3)
        left.barh(y + 0.15, graph, height=0.24, color=BLUE, zorder=3)
        right.barh(y, shares[y], height=0.33, color=GREEN, zorder=3)
        for pos, value in [(y - 0.15, single), (y + 0.15, graph)]:
            left.text(value + 1.35, pos, format_number(value, 1), va="center", fontsize=8.3)
        right.text(shares[y] + 1.35, y, format_number(shares[y], 1), va="center", fontsize=8.3)
    left.set_title("Empty responses (%)", loc="left", fontsize=11, weight="bold", pad=10)
    right.set_title("Share of entropy reduction (%)", loc="left",
                    fontsize=11, weight="bold", pad=10)
    handles = [Line2D([], [], marker="s", linestyle="none", color=color, label=label)
               for color, label in [(GRAY, "Single node"), (BLUE, "Graph A")]]
    fig.legend(handles=handles, loc="center left", bbox_to_anchor=(0.28, 0.132),
               ncol=2, frameon=False, fontsize=8.8, handletextpad=0.1)
    return fig


def select_report_row(report, label):
    line = next(line for line in report.splitlines() if line.startswith(f"| {label} |"))
    cells = [cell.strip() for cell in line.strip("|").split("|")]
    low, high = map(float, cells[5].strip("[]").split(","))
    return int(cells[1]), float(cells[2]), float(cells[3]), float(cells[4]), low, high


def multi_reports(benchmark):
    results = benchmark / "multi-input-test/results"
    return [(label, color, (results / run / "report.md").read_text(encoding="utf-8"))
            for run, label, color in RUNS]


def multiple_inputs(reports):
    fig = page(4, "Context dependence and estimate precision",
               "All three runs used randomized call order. Panel A includes documents with multiple contexts.\n"
               "Panel B shows 95% bootstrap intervals across all documents in each comparison.",
               size=(10.5, 4.45))
    left = fig.add_axes([0.236, 0.25, 0.296, 0.48])
    right = fig.add_axes([0.661, 0.25, 0.272, 0.48])
    rows_y(left, [label for label, _, _ in reports])
    rows_y(right, [""] * len(reports))
    left.set_xlim(0, 0.278)
    right.set_xlim(-0.046, 0.046)
    axis_x(left, [0, 0.05, 0.10, 0.15, 0.20, 0.25])
    axis_x(right, [-0.04, -0.02, 0, 0.02, 0.04])
    right.axvspan(-PRECISION, PRECISION, color=SHADE, zorder=0)
    right.axvline(0, color=GRAY, linewidth=1, zorder=2)
    for y, (run_label, color, report) in enumerate(reports):
        _, actual, shuffled, *_ = select_report_row(report, "I(Y;X) real against shuffled")
        _, _, _, delta, low, high = select_report_row(report, "all reports")
        left.hlines(y, shuffled, actual, color=GRID, linewidth=2, zorder=3)
        left.plot(shuffled, y, marker="s", markersize=5.5, markerfacecolor="white", markeredgecolor=GRAY, zorder=4)
        left.plot(actual, y, "o", markersize=6.5, color=color, zorder=4)
        left.text(actual, y - 0.20, format_number(actual, 3), ha="center", va="bottom", fontsize=8.2)
        left.text(shuffled, y + 0.18, format_number(shuffled, 3), ha="center", va="top", fontsize=8.2, color=MUTED)
        interval(right, y, delta, low, high, color)
        if run_label == "people · Gemma":
            right.vlines([-GEMMA_PRECISION, GEMMA_PRECISION], y - 0.3, y + 0.3, color=color,
                         linestyles=(0, (3, 2)), linewidth=1.2, zorder=2)
    left.set_title("A   Mutual information (bits)", loc="left", fontsize=11, weight="bold", pad=9)
    right.set_title("B   Entropy difference (bits)", loc="left", fontsize=11, weight="bold", pad=9)
    handles = [
        Line2D([], [], marker="o", color=BLUE, linestyle="none", label="Observed"),
        Line2D([], [], marker="s", color=GRAY, markerfacecolor="white", linestyle="none", label="Shuffled"),
    ]
    fig.legend(handles=handles, loc="center left", bbox_to_anchor=(0.222, 0.15),
               frameon=False, ncol=2, fontsize=8.7, handletextpad=0.15)
    margins = [
        Patch(facecolor=SHADE, edgecolor="none", label=f"Precision margin ±{PRECISION} bits"),
        Line2D([], [], color=GREEN, linestyle=(0, (3, 2)), linewidth=1.2,
               label=f"Gemma precision margin ±{GEMMA_PRECISION} bits"),
    ]
    fig.legend(handles=margins, loc="upper left", bbox_to_anchor=(0.655, 0.128),
               frameon=False, ncol=1, fontsize=8.2, handlelength=1.6, handletextpad=0.5, labelspacing=0.3)
    fig.text(0.661, 0.155, "One input minus weighted mean across inputs", fontsize=8.2, color=MUTED, va="top")
    return fig


def document_agreement(reports):
    fig = page(5, "Agreement between estimates per document",
               "Marker area represents how many documents share the same reported estimates.\n"
               "The diagonal marks equal estimates.", size=(10.5, 4.95))
    papers = []
    for label, color, report in reports:
        rows = [line.strip("|").split("|") for line in report.splitlines()
                if re.match(r"^\| [0-9a-f]{8} \|", line)]
        n = select_report_row(report, "all reports")[0]
        assert len(rows) == n
        counts = Counter((float(row[4]), float(row[3])) for row in rows)
        papers.append((label, color, n, counts))
    limit = max(max(point) for _, _, _, counts in papers for point in counts)
    axis_max = (int(limit / 0.2) + 1) * 0.2
    ticks = [round(i * 0.2, 1) for i in range(round(axis_max / 0.2) + 1)]
    marker_area = 9
    for col, (label, color, n, counts) in enumerate(papers):
        ax = fig.add_axes([0.104 + col * 0.299, 0.24, 0.245, 0.52])
        ax.set_xlim(-0.08, axis_max)
        ax.set_ylim(-0.08, axis_max)
        ax.set_aspect("equal", adjustable="box")
        axis_x(ax, ticks, digits=1)
        ax.yaxis.set_major_locator(FixedLocator(ticks))
        ax.yaxis.set_major_formatter(FuncFormatter(lambda value, _: format_number(value, 1)))
        ax.grid(axis="y")
        ax.plot([0, axis_max], [0, axis_max], "--", color=GRAY, linewidth=1, zorder=2)
        points = counts.most_common()
        xs, ys = zip(*(point for point, _ in points))
        ax.scatter(xs, ys, color=color, alpha=0.60, s=[marker_area * count for _, count in points],
                   linewidths=0, zorder=3)
        ax.set_title(f"{label}\n{n} documents", loc="left", fontsize=10.4, weight="bold", pad=8)
        ax.tick_params(labelleft=(col == 0), axis="y")
    fig.text(0.04, 0.50, "Entropy on one input (bits)", rotation=90, ha="center", va="center")
    fig.text(0.525, 0.16, "Weighted mean entropy across observed inputs (bits)", ha="center")
    handles = [Line2D([], [], marker="o", linestyle="none", color=GRAY, alpha=0.60,
                      markeredgewidth=0, markersize=(marker_area * count) ** 0.5,
                      label=f"{count} {'document' if count == 1 else 'documents'}")
               for count in (1, 10, 40)]
    fig.legend(handles=handles, loc="center right", bbox_to_anchor=(0.95, 0.085),
               ncol=3, frameon=False, fontsize=8.5)
    return fig


STABILITY_CASES = (
    ("gemma4-31b-cloud", "Gemma", "test"),
    ("gemma4-31b-cloud", "Gemma", "validation"),
    ("haiku-5.5-cloud", "Haiku", "test"),
    ("haiku-5.5-cloud", "Haiku", "validation"),
)


def report_section(text, heading, level):
    """The lines under a heading of the given level, up to the next heading of the same or a higher level."""
    lines = text.splitlines() if isinstance(text, str) else text
    start = lines.index(heading)
    end = next((i for i in range(start + 1, len(lines))
                if re.match(rf"^#{{1,{level}}} ", lines[i])), len(lines))
    return lines[start + 1:end]


def table_cells(lines, *labels):
    """The cells of the only table row whose first cells are the given labels."""
    rows = [[cell.strip() for cell in line.strip().strip("|").split("|")]
            for line in lines if line.startswith("|")]
    found = [row for row in rows if row[:len(labels)] == list(labels)]
    assert len(found) == 1, labels
    return found[0]


def stability_composition(benchmark, model, partition):
    """Pooled counts of the 26 short fields, single node and graph A: (always empty, identical non-empty, variable)."""
    text = (benchmark / "response-disagreement/report.md").read_text(encoding="utf-8")
    name = "test" if partition == "test" else "validation replica"
    section = report_section(text, f"## Benchmark 4, {name}, {model}", 2)
    invariant = table_cells(report_section(section, "### Share of invariant pairs", 3),
                            "**26 short fields**", "single vs A")
    empty = table_cells(report_section(section, "### Invariant pairs whose answer is empty", 3),
                        "26 short fields", "single vs A")
    pairs = int(invariant[3])
    assert pairs == 2808
    counts = []
    for pooled, empty_cell in ((invariant[7], empty[2]), (invariant[8], empty[4])):
        n_invariant = int(re.fullmatch(r"[\d.]+ \((\d+)\)", pooled)[1])
        n_empty, total = map(int, re.fullmatch(r"[\d.]+ \((\d+)/(\d+)\)", empty_cell).groups())
        assert total == pairs
        counts.append((n_empty, n_invariant - n_empty, pairs - n_invariant))
        assert sum(counts[-1]) == pairs
    return pairs, counts


def recall_by_coverage(benchmark, model, partition):
    """Strict recall, single node minus graph A, for covered and missed pairs: {class: (pairs, reports, d, low, high)}."""
    text = (benchmark / "annotation-agreement/report.md").read_text(encoding="utf-8")
    name = "test (benchmark 4)" if partition == "test" else "validation replica"
    section = report_section(report_section(text, f"## {model}, {name}", 2), "### single against A", 3)
    values = {}
    for key, title in (("covered", "Covered pairs"), ("missed", "Missed pairs")):
        heading = next(line for line in section if line.startswith(f"#### {title} ("))
        pairs = int(re.fullmatch(rf"#### {title} \((\d+)\)", heading)[1])
        cells = table_cells(report_section(section, heading, 4), "Recall, strict")
        match = re.fullmatch(r"(-?[\d.]+) \[(-?[\d.]+), (-?[\d.]+)\]", cells[4])
        values[key] = (pairs, int(cells[1]), *map(float, match.groups()))
    return values


def stability_and_annotations(benchmark):
    composition = [stability_composition(benchmark, model, partition)
                   for model, _, partition in STABILITY_CASES]
    recall = [recall_by_coverage(benchmark, model, partition)
              for model, _, partition in STABILITY_CASES]
    # the classes of coverage are those of graph A: the same pairs for both models in a partition
    by_partition = {}
    for (_, _, partition), values in zip(STABILITY_CASES, recall):
        key = {cls: values[cls][:2] for cls in ("covered", "missed")}
        assert by_partition.setdefault(partition, key) == key, partition
    test, val = by_partition["test"], by_partition["validation"]

    def thousands(value):
        return f"{value:,}"

    fig = page(7, "Response stability and annotation agreement",
               "Benchmark 4, single node against graph A, 26 short fields. Panel A: all "
               f"{thousands(composition[0][0])} document–field pairs per configuration, 10 repetitions.\n"
               "Panel B: annotated pairs only, strict criterion, 95% paired bootstrap intervals over documents. "
               f"Coverage criterion met: {thousands(test['covered'][0])} pairs (test),\n"
               f"{thousands(val['covered'][0])} (validation). Incomplete coverage: {test['missed'][0]} pairs in "
               f"{test['missed'][1]} documents (test), {val['missed'][0]} in {val['missed'][1]} (validation). "
               "Exploratory; annotations do not mark every value.",
               size=(10.5, 6.1))
    left = fig.add_axes([0.215, 0.315, 0.375, 0.45])
    right = fig.add_axes([0.665, 0.315, 0.275, 0.45])
    groups = [f"{label}\n{partition}" for _, label, partition in STABILITY_CASES]
    half = 0.2
    positions = [(g - half, g + half) for g in range(len(groups))]
    ticks = [y for pair in positions for y in pair]
    for ax in (left, right):
        ax.set_ylim(len(groups) - 0.45, -0.55)
        ax.tick_params(axis="y", length=0, pad=6)
        ax.spines["left"].set_visible(False)
    left.set_yticks(ticks, ["Single node", "Graph A"] * len(groups), fontsize=8.8)
    right.set_yticks(range(len(groups)), [""] * len(groups))
    for g, label in enumerate(groups):
        left.text(-0.235, g, label, transform=left.get_yaxis_transform(), ha="right", va="center",
                  fontsize=10, weight="bold")
    categories = (
        ("Always empty", "#D3DBE0", "////", INK),
        ("Identical non-empty", GREEN, None, "white"),
        ("Variable", ORANGE, None, "white"),
    )
    axis_x(left, [0, 20, 40, 60, 80, 100], 0)
    left.set_xlim(0, 100)
    for (pairs, counts), ys in zip(composition, positions):
        for y, row in zip(ys, counts):
            start = 0
            for count, (_, color, hatch, text_color) in zip(row, categories):
                share = 100 * count / pairs
                left.barh(y, share, left=start, height=0.34, color=color, hatch=hatch,
                          edgecolor="white", linewidth=0.8, zorder=3)
                if share >= 4.5:
                    left.text(start + share / 2, y, format_number(share, 1), ha="center", va="center",
                              fontsize=7.8, color=text_color, zorder=4)
                start += share
    left.set_xlabel("Document–field pairs (%)", labelpad=8)
    left.set_title("A   Composition of response stability", loc="left", fontsize=11, weight="bold", pad=10)
    classes = (("covered", "Coverage criterion met", BLUE, "o", True, -0.13),
               ("missed", "Incomplete coverage", INK, "s", False, 0.13))
    right.set_xlim(-0.05, 0.70)
    axis_x(right, [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6], 1)
    right.axvline(0, color=GRAY, linewidth=1.0, zorder=2)
    for g, values in enumerate(recall):
        for key, _, color, marker, filled, offset in classes:
            _, _, difference, low, high = values[key]
            interval(right, g + offset, difference, low, high, color, marker, filled)
    right.set_xlabel("Recall difference (single node − graph A)", labelpad=8)
    right.set_title("B   Annotation recall by coverage", loc="left", fontsize=11, weight="bold", pad=10)
    shares = [Patch(facecolor=color, hatch=hatch, edgecolor="white", label=label)
              for label, color, hatch, _ in categories]
    fig.legend(handles=shares, loc="center left", bbox_to_anchor=(0.208, 0.2), ncol=3,
               frameon=False, fontsize=8.6, handletextpad=0.4, columnspacing=1.1)
    markers = [Line2D([], [], marker=marker, color=color, markerfacecolor=color if filled else "white",
                      linestyle="none", label=label)
               for _, label, color, marker, filled, _ in classes]
    fig.legend(handles=markers, loc="center left", bbox_to_anchor=(0.655, 0.2), ncol=2,
               frameon=False, fontsize=8.6, handletextpad=0.2, columnspacing=0.8)
    return fig


def main():
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--benchmark", type=Path, default=here.parent / "paper_results")
    parser.add_argument("--output", type=Path, default=here / "output")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    reports = multi_reports(args.benchmark)
    figures = [
        ("flusso-configurazioni", graph_layouts()),
        ("01-confronto-grafi", graph_comparisons(args.benchmark)),
        ("02-effetto-ingresso-fisso", fixed_input_comparisons(args.benchmark)),
        ("03-prove-su-piu-ingressi", multiple_inputs(reports)),
        ("04-accordo-per-documento", document_agreement(reports)),
        ("05-risposte-vuote", covered_values(args.benchmark)),
        ("06-stabilita-corrispondenza", stability_and_annotations(args.benchmark)),
    ]
    with PdfPages(args.output / "figure-paper-a-graph.pdf", metadata={"Title": "Figures for the A-Graph paper"}) as pdf:
        for name, fig in figures:
            fig.savefig(args.output / f"{name}.png", dpi=210)
            pdf.savefig(fig)
            plt.close(fig)


if __name__ == "__main__":
    main()
