import unittest

from scripts.tag_owned_forks import (
    DEFAULT_TOPICS,
    merge_topics,
    select_owned_forks,
    validate_topics,
)


class OwnedForkTopicTaggerTests(unittest.TestCase):
    def test_selects_only_owned_active_forks(self):
        repositories = [
            {"name": "z-fork", "full_name": "TRTT-VOYAGE/z-fork",
             "owner": {"login": "TRTT-VOYAGE"}, "fork": True,
             "archived": False, "disabled": False},
            {"name": "a-fork", "full_name": "TRTT-VOYAGE/a-fork",
             "owner": {"login": "TRTT-VOYAGE"}, "fork": True,
             "archived": False, "disabled": False},
            {"name": "upstream", "owner": {"login": "upstream-owner"},
             "fork": False, "archived": False},
            {"name": "archived-fork", "owner": {"login": "TRTT-VOYAGE"},
             "fork": True, "archived": True},
            {"name": "disabled-fork", "owner": {"login": "TRTT-VOYAGE"},
             "fork": True, "disabled": True},
        ]
        selected = select_owned_forks(repositories, "TRTT-VOYAGE", 200)
        self.assertEqual([repo["name"] for repo in selected], ["a-fork", "z-fork"])

    def test_limit_is_deterministic(self):
        repositories = [
            {"name": name, "owner": {"login": "TRTT-VOYAGE"}, "fork": True}
            for name in ("c", "a", "b")
        ]
        selected = select_owned_forks(repositories, "TRTT-VOYAGE", 2)
        self.assertEqual([repo["name"] for repo in selected], ["a", "b"])

    def test_merge_preserves_existing_topics_and_adds_defaults(self):
        result = merge_topics(["python", "trtt-voyage", "Python"])
        self.assertEqual(result, sorted(set(DEFAULT_TOPICS).union({"python"})))

    def test_topic_names_are_valid_github_topics(self):
        validate_topics(DEFAULT_TOPICS)

    def test_invalid_topic_is_rejected(self):
        with self.assertRaises(ValueError):
            validate_topics(("Not A Topic",))


if __name__ == "__main__":
    unittest.main()
