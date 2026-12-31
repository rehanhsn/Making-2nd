import unittest
from unittest.mock import Mock, patch

from scripts.project import ADD, LOOKUP, UPDATE, change, graphql


class ProjectTests(unittest.TestCase):
    def setUp(self):
        self.board = dict(id="p", viewerCanUpdate=True, closed=False,
                          field=dict(id="f", options=[dict(name="Todo", id="v")]))
        self.data = {"user": {"projectV2": self.board},
                     "repository": {"issueOrPullRequest": {"id": "c"}}}
        self.added = {"addProjectV2ItemById": {"item": {"id": "i"}}}
        self.updated = {"updateProjectV2ItemFieldValue": {"projectV2Item": {"id": "i"}}}
        self.api = Mock(side_effect=[self.data, self.added, self.updated])

    def test_preview(self):
        change("10", "Status", "Todo", False, self.api)
        self.api.assert_called_once_with(LOOKUP, number=10, name="Status")

    def test_invalid_inputs(self):
        for args in [("0", "Add", ""), ("1; echo", "Add", ""), ("1", "Other", "x"),
                     ("1", "Status", ""), ("1", "Add", "Todo")]:
            with self.assertRaises(ValueError):
                change(*args, True, self.api)
        self.api.assert_not_called()

    def test_no_write_on_bad_configuration(self):
        for override in [dict(closed=True), dict(viewerCanUpdate=False), dict(field=None),
                         dict(field={"options": []})]:
            self.data["user"]["projectV2"] = self.board | override
            api = Mock(return_value=self.data)
            with self.assertRaises(ValueError):
                change("10", "Priority", "Unknown", True, api)
            self.assertEqual(api.call_count, 1)

    def test_add_and_rerun(self):
        self.api.side_effect = [self.data, self.added] * 2
        for _ in range(2):
            change("10", "Add", "", True, self.api)
            self.api.assert_called_with(ADD, project="p", content="c")

    def test_select(self):
        change("10", "Status", "Todo", True, self.api)
        self.api.assert_called_with(UPDATE, project="p", item="i", field="f",
                                    value={"singleSelectOptionId": "v"})

    def test_iteration(self):
        self.board["field"] = dict(id="f", configuration=dict(iterations=[dict(id="s", title="Week 1")]))
        change("10", "Iteration", "Week 1", True, self.api)
        self.api.assert_called_with(UPDATE, project="p", item="i", field="f",
                                    value={"iterationId": "s"})

    @patch("scripts.project.subprocess.run")
    def test_partial_graphql_response(self, run):
        run.return_value = Mock(returncode=0, stdout='{"errors":[{}],"data":{}}')
        with self.assertRaises(ValueError):
            graphql(LOOKUP, number=10, name="Status")


if __name__ == "__main__":
    unittest.main()
