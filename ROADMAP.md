# Making-2nd roadmap

Each phase ends with a user-visible test. Follow [Project #4](https://github.com/users/rehanhsn/projects/4/views/1). We track work in [issues](https://github.com/rehanhsn/Making-2nd/issues) and group it into milestones.

| Phase | What users should be able to do | Exit test |
| --- | --- | --- |
| 01 · Portable memory | Compose, review, copy and download a handoff | A mobile user can transfer a brief with Unicode and line breaks intact. [Export](https://github.com/rehanhsn/Making-2nd/issues/2) and [count](https://github.com/rehanhsn/Making-2nd/issues/3) are implemented. |
| [02 · Private cloud projects](https://github.com/rehanhsn/Making-2nd/issues/4) | Sign in, save notes and resume on another device | A second account cannot list, read or change the first account’s notes. Verify deletion and restore with test data. [Join the design](https://github.com/rehanhsn/Making-2nd/issues/1) |
| [03 · First AI chat](https://github.com/rehanhsn/Making-2nd/issues/7) | Choose which notes an authorized provider receives | Preview the exact context, revoke access and verify that no keys reach the browser or logs. |
| [04 · Model switching](https://github.com/rehanhsn/Making-2nd/issues/6) | Continue a conversation with another approved provider | Simulate quota exhaustion. Require consent for new destinations and stop when free options run out in free-only mode. |
| [05 · Cloud coding](https://github.com/rehanhsn/Making-2nd/issues/5) | Review proposed edits in a disposable sandbox | Test isolation, resource limits, restricted network access and rollback before accepting code execution. |

## Design decisions

Keep the memory format portable. Start with plain text and add search only when projects outgrow manual selection. Treat retrieved notes as untrusted input. Separate public development artifacts from private user data. Measure storage and inference costs before promising free capacity.
