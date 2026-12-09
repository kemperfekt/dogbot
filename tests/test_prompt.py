from dogbot import prompt


def test_system_prompt_is_balu_in_german():
    text = prompt.system_prompt()
    assert text.startswith("Du bist Balu, ein Hund.")
    assert prompt.NAME.startswith("balu-")


def test_system_prompt_covers_the_story_topics():
    text = prompt.system_prompt()
    for topic in ("Ich-Form", "vier Instinkte", "Erste Hilfe", "Tierarzt", "150", "Balu"):
        assert topic in text
