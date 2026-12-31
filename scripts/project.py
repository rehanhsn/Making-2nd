"""Manage one Making-2nd issue or PR in rehanhsn's Project 4."""
import json
import os
import re
import subprocess
import sys

LOOKUP = """
query Lookup($number: Int!, $name: String!) {
  user(login:"rehanhsn") {
    projectV2(number:4) {
      id viewerCanUpdate closed
      field(name:$name) {
        ... on ProjectV2SingleSelectField { id options { id name } }
        ... on ProjectV2IterationField { id configuration { iterations { id title } } }
      }
    }
  }
  repository(owner:"rehanhsn", name:"Making-2nd") {
    issueOrPullRequest(number:$number) {
      ... on Node { id }
    }
  }
}
"""
ADD = """
mutation Add($project:ID!, $content:ID!) {
  addProjectV2ItemById(input:{projectId:$project, contentId:$content}) {
    item { id }
  }
}
"""
UPDATE = """
mutation Update($project:ID!, $item:ID!, $field:ID!, $value:ProjectV2FieldValue!) {
  updateProjectV2ItemFieldValue(input:{
    projectId:$project, itemId:$item, fieldId:$field, value:$value
  }) { projectV2Item { id } }
}
"""


def graphql(query, **variables):
    result = subprocess.run(
        ["gh", "api", "graphql", "--input", "-"],
        input=json.dumps({"query": query, "variables": variables}),
        text=True, capture_output=True, timeout=30,
    )
    if result.returncode:
        raise ValueError("GitHub request failed. Check project access and retry in preview mode.")
    response = json.loads(result.stdout)
    if response.get("errors"):
        raise ValueError("GitHub returned GraphQL errors. Check access and field configuration.")
    return response["data"]


def change(number, name, value, apply, api=graphql):
    if not re.fullmatch(r"[1-9][0-9]{0,9}", number) or int(number) > 2147483647:
        raise ValueError("Enter a positive issue or PR number.")
    if name not in ("Add", "Status", "Priority", "Iteration"):
        raise ValueError("Unsupported field.")
    if (name == "Add" and value) or (name != "Add" and not value.strip()):
        raise ValueError("Provide a value only for a field update.")
    data = api(LOOKUP, number=int(number), name=name)
    board = (data["user"] or {}).get("projectV2")
    content = (data["repository"] or {}).get("issueOrPullRequest")
    if not board or board["closed"] or not board["viewerCanUpdate"]:
        raise ValueError("Project 4 must be open and writable.")
    if not content:
        raise ValueError("Issue or PR unavailable in Making-2nd.")
    if name != "Add":
        field = board["field"] or {}
        iteration = name == "Iteration"
        options = (field.get("configuration", {}).get("iterations", []) if iteration
                   else field.get("options", []))
        matches = [o["id"] for o in options if o["title" if iteration else "name"] == value]
        if len(matches) != 1:
            raise ValueError("Check the field and exact option or active/upcoming iteration title.")
        target = {"iterationId" if iteration else "singleSelectOptionId": matches[0]}

    action = "ensure membership" if name == "Add" else f"ensure membership and set {name} to {ascii(value)}"
    print(f"Project 4, Making-2nd #{number}: {action}")
    if not apply:
        print("Preview only. No changes requested.")
        return
    # GitHub returns the existing item when the content already belongs to this project.
    added = api(ADD, project=board["id"], content=content["id"])
    item = added["addProjectV2ItemById"]["item"]["id"]
    if name != "Add":
        print("Membership confirmed. If the field update fails, retry with the same inputs.")
        updated = api(UPDATE, project=board["id"], item=item, field=field["id"], value=target)
        if updated["updateProjectV2ItemFieldValue"]["projectV2Item"]["id"] != item:
            raise ValueError("Unexpected item returned. Verify the board.")
    print("GitHub confirmed the request.")


if __name__ == "__main__":
    if not os.getenv("GH_TOKEN"):
        sys.exit("Configure PROJECT_4_TOKEN in the protected project-4 environment.")
    try:
        change(os.environ["ITEM"], os.environ["FIELD"], os.getenv("VALUE", ""),
               os.getenv("APPLY") == "true")
    except (ValueError, subprocess.TimeoutExpired, KeyError, TypeError) as error:
        sys.exit(f"Project request failed: {error}")
