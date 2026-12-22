from ai import SYSTEM_PROMPT, build_prompt


def test_prompt_without_categories_is_base_prompt():
    assert build_prompt() == SYSTEM_PROMPT


def test_prompt_with_empty_list_is_base_prompt():
    assert build_prompt([]) == SYSTEM_PROMPT


def test_prompt_lists_existing_categories():
    prompt = build_prompt(["learning python", "pushups"])
    assert prompt.startswith(SYSTEM_PROMPT)
    assert "learning python, pushups" in prompt.removeprefix(SYSTEM_PROMPT)
