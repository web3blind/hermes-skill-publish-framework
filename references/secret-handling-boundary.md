# Secret-handling boundary

This skill does not define a full secure secret-transfer protocol. It defines a safety stop.

Treat these as secret or sensitive:
- API tokens;
- OAuth codes;
- cookies/session strings;
- passwords;
- wallet/admin signing material;
- admin invite links;
- non-public webhook URLs;
- `.env` contents;
- screenshots containing credentials or one-time codes.

Rules:
- Do not ask the user to paste secrets into an ordinary shared/public chat.
- Do not store secrets in `SKILL.md`, references, README, templates, registry files, commits, or lesson materials.
- Do not echo secrets back in reports.
- Use placeholders such as `<VK_ACCESS_TOKEN>` or `[REDACTED]` in examples.
- If a secret is required, stop and ask for a secure transfer/setup path appropriate to the user's environment.

For course/demo materials, use fake placeholders only.
