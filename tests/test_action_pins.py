from tools.check_action_pins import unpinned

SHA = "3d3c42e5aac5ba805825da76410c181273ba90b1"


def test_accepts_sha_pins_and_local_actions() -> None:
    text = f"""
    steps:
      - uses: actions/checkout@{SHA} # v7.0.1
      - uses: ./.github/actions/local
        uses: 'org/action@{SHA}'
    """
    assert unpinned(text) == []


def test_flags_tags_and_branches() -> None:
    text = """
      - uses: actions/checkout@v7
        uses: org/action@main
      - uses: docker://alpine:3
    """
    assert [ref for _, ref in unpinned(text)] == [
        "actions/checkout@v7",
        "org/action@main",
        "docker://alpine:3",
    ]
