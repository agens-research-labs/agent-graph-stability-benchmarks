"""The only changes allowed in benchmark 4 YAML after path normalization."""

DESCRIPTIONS = {
    "rules.yml": (
        "rule of its group; identity first, its answer to people and finances'",
        "rule of its group. People and finances also read lines selected by the identity rule.'",
    ),
    "rules_people3.yml": (
        "rule of its group (people split in examiner, trustees and others); identity first, its answer to the people agents and\n      finances'",
        "rule of its group. The three people agents and finances also read lines selected by the identity rule.'",
    ),
}


def published(text, path):
    if path.name not in DESCRIPTIONS:
        return text
    old, new = DESCRIPTIONS[path.name]
    prefix = "    description: 'The agents of benchmark v4 without split: each agent reads the lines of the report chosen by the keyword\n      "
    return text.replace(prefix + old, prefix + new, 1)
