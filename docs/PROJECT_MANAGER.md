# Manage Project 4

Native auto-add handles new issues and PRs. Use this manual workflow to repair missing items or change one field on [Project 4](https://github.com/users/rehanhsn/projects/4/views/1). Only rehanhsn can dispatch or rerun it on main. The target repository and project are fixed in the script. No issue text, fork code or public comment triggers this workflow.

## One-time setup after merge

1. In [Environments](https://github.com/rehanhsn/Making-2nd/settings/environments), create **project-4**. Under deployment branches and tags, allow only the **main** branch. Add yourself as a required reviewer and allow self-review if you are the only maintainer. Check the commit and workflow before approving each run.
2. For this personal project, use a short-lived [classic GitHub token](https://github.com/settings/tokens/new) with only the **project** scope. This grants broad Projects access across the account, beyond this board. The repository is public. Leave repo, workflow and admin unchecked. Skip setup if that scope is too broad.
3. Save it as **PROJECT_4_TOKEN** under **Environment secrets** for project-4. Keep it out of chats, repository files, workflow inputs and logs. Anyone able to change approved workflow code could misuse the token. Review changes to workflows and scripts before merging. Revoke it in GitHub settings and delete the environment secret to disable access.

## First run

1. Open [Actions](https://github.com/rehanhsn/Making-2nd/actions) → **Manage Project 4** → **Run workflow**. Choose main, number **10**, field **Add**, blank value and leave **Apply** unchecked. Approve the pending environment deployment after reviewing the run.
2. A successful preview verifies that the issue exists and the token can update the board. It prints the requested operation without checking current membership or making changes. Run logs are public. Use only public field values.
3. Repeat with **Apply** checked to ensure membership. GitHub returns the existing card if already added. Confirm issue #10 appears once on the board.
4. To move a card, select **Status** and enter an exact option such as **In Progress**. Preview first. Priority requires a single-select field named Priority. Iteration requires an active or upcoming title in the Iteration field. Missing or ambiguous choices stop before any write.

A field update runs after adding the card. If that second operation fails, the card can remain on the board. Verify the card and retry. Native project automations may also change its status. This workflow grants no additional connector permissions.

## Tests

Run `python3 -m unittest test_project` for offline API simulations. Live access requires the protected environment above.
