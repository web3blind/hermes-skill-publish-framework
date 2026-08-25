# Preview template

```text
Publication preview
- Status: READY_TO_CONFIRM|REVISE|BLOCKED
- Platform:
- Target:
- Mode: publish_now|schedule|manual_fallback
- Time:
- Text:
- Attachments:
  - file/path:
  - description:
  - verified: yes|no|not_available
- Checks before action:
- Exact confirmation needed:
- Blockers:
```

Rules:
- If status is not `READY_TO_CONFIRM`, do not ask for publish confirmation.
- If status is `READY_TO_CONFIRM`, ask for exact confirmation after showing the preview.
- Do not treat target date/time as confirmation.
