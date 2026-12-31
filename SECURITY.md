# Security

Only the current main branch is maintained. This prototype is for non-sensitive notes. Review all generated text before sharing. Clipboard managers and receiving services may retain copies.

## Reporting a vulnerability

Keep details, credentials and reproduction steps out of public issues. Use **Security → Report a vulnerability** if available. Otherwise open an issue titled “Private security contact requested” with no details and wait for a private channel. Revoke any exposed key immediately.

## Maintainer checklist

- Enable private vulnerability reporting, secret scanning and push protection under Settings → Code security. Verify each control in GitHub.
- Protect main against deletion and force pushes. Require pull requests and resolved conversations. Require an independent reviewer once there is a second trusted maintainer.
- Keep Actions permissions read-only. Require approval for outside contributors. Inspect workflow changes before running them. Never expose secrets to fork builds.
- Use two-factor authentication and grant the minimum necessary repository access. Review access regularly.

This checklist describes intended settings. CODEOWNERS requests review and does not enforce approval on its own.
