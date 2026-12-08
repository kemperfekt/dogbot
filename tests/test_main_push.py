from tools.check_main_push import commits_without_merged_pr


def test_accepts_commits_from_merged_pull_requests() -> None:
    associations = {"a1": [{"number": 44, "merged_at": "2026-12-08T20:30:00Z"}]}
    assert commits_without_merged_pr(associations) == []


def test_flags_direct_pushes_and_unmerged_pull_requests() -> None:
    associations = {
        "a1": [],
        "b2": [{"number": 45, "merged_at": None}],
        "c3": [{"number": 44, "merged_at": "2026-12-08T20:30:00Z"}],
    }
    assert commits_without_merged_pr(associations) == ["a1", "b2"]
