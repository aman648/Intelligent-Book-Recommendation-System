PREMISES = (
    "a reluctant apprentice uncovers a secret that changes everything",
    "an unexpected friendship grows during a dangerous journey",
    "a forgotten promise draws two strangers into a hidden conflict",
    "a storm forces the characters to confront truths they buried",
    "a mysterious invitation leads to an impossible choice",
    "an old map reveals an overlooked truth about the community",
    "a rival returns with knowledge that could reshape the future",
    "a small discovery sets off consequences across the region",
    "the protagonist must protect a vulnerable community under pressure",
    "a midnight message sends the characters racing against time",
)

SETTINGS = (
    "a forgotten city", "a windswept border town", "an isolated research station",
    "a crowded harbor", "an abandoned estate", "a remote mountain valley",
    "a moonlit desert", "a floating settlement", "a forest at the edge of history",
    "a city preparing for change", "a coastal village", "an underground archive",
)

THEMES = (
    "courage and loyalty", "memory and identity", "trust and betrayal",
    "family and sacrifice", "discovery and ambition", "hope and reinvention",
    "justice and redemption", "loss and belonging", "change and resilience",
)


def generate_description(title, genre, index):
    premise = PREMISES[index % len(PREMISES)]
    setting = SETTINGS[index % len(SETTINGS)]
    theme = THEMES[index % len(THEMES)]
    volume = (index // 10) + 1
    return (
        f"In {title}, {premise} in {setting}. "
        f"The story builds through a distinct conflict, unexpected alliances and a turning point "
        f"that tests {theme}. This {genre.lower()} installment belongs to the collection's part {volume}."
    )
