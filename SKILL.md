---
name: publish-framework
description: >-
  Use when preparing, previewing, confirming, publishing, scheduling, or manually handing off social-media posts: create publication briefs, platform drafts, previews, confirmation gates, publication registries, manual fallbacks, and verification reports without leaking secrets or publishing accidentally.
version: 1.0.0
author: web3blind
license: MIT
metadata:
  hermes:
    tags: [publishing, social-media, vk, telegram, content, safety, registry]
    category: social-media
    related_skills: [social-visual-framework]
---
# publish-framework

A safety-first workflow for preparing and publishing social-media content.

This skill is not a VK, Telegram, X/Twitter, or LinkedIn API client. It is the publication workflow layer:

```text
idea/source → platform draft → visual attachment → preview → explicit confirmation → publish/schedule/fallback → verification → registry update
```

Use real publishing tools only when they are already available in the user's Hermes environment and only after explicit confirmation.

## When to use

Use this skill when the user wants to:
- prepare a post for VK, Telegram, X/Twitter, LinkedIn, or another platform;
- turn a text, idea, or content plan into a publication-ready draft;
- combine text with a visual/card/carousel;
- create a publish preview before any external action;
- publish now or schedule a post safely;
- create a manual fallback when automatic publishing is unavailable;
- keep a publication registry or publishing manifest;
- adapt one master post into platform-specific versions.

Do not use this skill for generic copywriting with no publication workflow, deep API setup, token generation, paid ads, or irreversible account administration unless the user explicitly asks for that scope.

## Core principles

1. **Preview before publish.** Always show what will be posted, where, when, and with which attachments.
2. **Explicit confirmation only.** A date, desired time, draft request, or "looks okay" is not permission to publish.
3. **No fake success.** If publishing tools, permissions, or API access are missing, return `BLOCKED` and provide a manual fallback.
4. **Secrets stay out of content.** Never include tokens, keys, private URLs, cookies, or admin credentials in public files, registries, previews, or final reports.
5. **Registry is an index, not proof.** Record planned/draft/scheduled/published state, but verify the actual platform when possible.
6. **Platform style matters.** VK, Telegram, X/Twitter, and LinkedIn need different adaptation rules.
7. **One post first.** For a lesson, demo, or beginner workflow, complete one post end-to-end before making a month-long plan.

## Operating modes

### 1. Publication brief

Use when the user gives an idea/source and target platform.

Output:
- source idea;
- target platform and account/community/channel;
- audience and goal;
- format: text, image, carousel, video, link;
- style/profile references;
- planned mode: draft, preview, publish now, schedule;
- required access/tooling;
- risks and blockers.

Use `references/publication-brief-template.md`.

### 2. Platform draft

Prepare the platform-specific post, but do not publish.

Rules:
- preserve the source meaning;
- do not invent facts;
- adapt language to platform expectations;
- run the user's style/quality skills if available;
- use a platform style profile if available.

Platform defaults:
- **Telegram:** denser, more technical, useful for readers who tolerate detail.
- **VK:** easier entry, more context, warmer/emotional, broad-audience wording.
- **X/Twitter:** one strong hook, one idea, compact wording.
- **LinkedIn:** professional context, practical implication, clear takeaway.

Store reusable platform preferences with `templates/platform-style-profile.example.md`.

### 3. Visual/media attachment

If the post needs a visual:
- use or create the visual before preview;
- prefer `social-visual-framework` when installed;
- verify the file exists and opens when possible;
- describe attachments textually;
- do not claim an image is attached if it is only planned.

### 4. Preview gate

Before any external action, return a preview with status:

```text
READY_TO_CONFIRM / REVISE / BLOCKED
```

`READY_TO_CONFIRM` means all required text, media, target, timing, and access checks are ready enough to ask for confirmation.

`REVISE` means the content or metadata should be changed before confirmation.

`BLOCKED` means publishing cannot proceed because access, tooling, target, media, timing, or required information is missing.

Use `references/preview-template.md`.

### 5. Confirmation gate

Accept only explicit confirmations such as:
- "publish this now";
- "schedule this post";
- "yes, post it to this community";
- "да, публикуй";
- "да, запланируй";
- "ставь в VK";
- "отправляй в этот канал".

Do not treat these as confirmation:
- "prepare";
- "make a preview";
- "tomorrow at 10";
- "looks fine";
- "можно попробовать";
- "на завтра";
- "подготовь на 21:00".

If intent is ambiguous, stop at preview and ask for explicit confirmation.

### 6. Publish / schedule

After explicit confirmation:
1. Re-check target, text, attachments, mode, and time.
2. Use the available platform tool/API/browser workflow if present.
3. Capture platform evidence: post id, URL, scheduled status, or platform response.
4. Verify the result when possible.
5. Update the registry with evidence and state.

Never claim success based only on intention.

### 7. Manual fallback

If automatic publishing is not available, produce a copy-ready fallback:
- final text;
- attachment file/path and description;
- target platform/community/channel;
- suggested publish/schedule time;
- short manual steps;
- post-publication checklist.

Use `references/manual-fallback-template.md`.

### 8. Publication registry

Use a registry to track publication state without storing secrets.

Allowed states:
- `idea`
- `draft_ready`
- `preview_ready`
- `confirmed`
- `scheduled`
- `published`
- `failed`
- `blocked`
- `manual_fallback`
- `skipped`

The registry should store only safe metadata: title, platform, target label, dates, file paths, status, public URL/post id if available, and a redacted notes field.

Do not store:
- API tokens;
- cookies;
- passwords;
- wallet/admin signing material;
- OAuth codes;
- admin invite links;
- raw `.env` contents;
- private unpublished credentials.

Use `templates/publication-registry.example.jsonl` and validate with `scripts/validate_publication_registry.py`.

## Integrations

This skill can work at three levels:

### A. Agent-managed integration

For VK, this usually means the user gives the agent/operator account an appropriate community role, or asks the agent to create a new community and later transfer/administer rights.

The skill may guide the agent to check:
- which VK community/page is the target;
- whether the account/bot/operator has enough role permissions;
- whether media upload is available;
- whether scheduled posts are supported;
- whether a test/preview can be verified.

### B. User follows instructions

If the agent cannot operate VK UI/API directly, it should provide concise instructions and stop before asking for secrets in unsafe chat.

### C. Manual fallback

If no integration exists, the deliverable is still useful: text, visual, preview, manual steps, and checklist.

See `references/integration-options.md`.

For VK-style media publishing, if a tool says the current token or scope is insufficient, use `references/vk-oauth-media-token.md`. For beginner/student wall + photo publishing, the proven public pattern is: create your own regular VK Developer app (`dev.vk.com/ru/admin/create-app`, type `Мини-приложение`), authorize with `response_type=token` and minimum `scope=8196` (`photos + wall`), store the token only in secret storage, and probe `users.get`, `photos.getWallUploadServer`, and `wall.get` before promising live publishing. Do not default to VK ID Business / PKCE/code flow for this lesson task, and do not add `groups` or `offline` unless current VK docs and probes prove they are accepted.

## Secret handling boundary

This skill does not teach a full secret-transfer protocol. It enforces a stop sign:

- identify when a token/code/key/private link is required;
- do not ask the user to paste it into an ordinary public/shared chat;
- propose a secure channel or separate secret-handling step;
- never write secrets into the publication registry, examples, lesson materials, commits, or logs.

Use `references/secret-handling-boundary.md`.

## Postpack / multi-platform packages

For one idea across several platforms, create a staged postpack:

```text
master post → platform variants → visual/media handoff → preview per platform → confirmation per external action → registry update
```

Keep the master meaning stable. Adapt only platform shape and entry point.

Use `references/postpack-workflow.md`.

## Output contracts

For preview:

```text
Publication preview
- Status: READY_TO_CONFIRM|REVISE|BLOCKED
- Platform:
- Target:
- Mode: publish_now|schedule|manual_fallback
- Time:
- Text:
- Attachments:
- Checks before action:
- Exact confirmation needed:
- Blockers:
```

For verification:

```text
Publication result
- Status: published|scheduled|failed|blocked|manual_fallback
- Platform:
- Target:
- URL/post id:
- Text verified: yes|no|not_available
- Attachments verified: yes|no|not_available
- Registry updated: yes|no
- Notes:
```

## Common pitfalls

1. **Publishing from a draft request.** "Prepare" is not confirmation.
2. **Treating time as permission.** "Tomorrow at 10" is scheduling metadata, not consent.
3. **Overfitting to one private setup.** Do not assume the user's VK/Telegram integration matches someone else's.
4. **Storing secrets in the registry.** Registry is safe metadata only.
5. **Skipping platform adaptation.** Telegram and VK should not always receive identical text.
6. **Creating huge postpacks too early.** For beginners, complete one post first.
7. **Claiming uploaded media without evidence.** Verify or mark as not available.

## Verification checklist

Before any publish/schedule action:

- [ ] Platform and target are explicit.
- [ ] Final text is shown in preview.
- [ ] Attachments are listed and checked when possible.
- [ ] Mode and time are explicit.
- [ ] Preview status is `READY_TO_CONFIRM`.
- [ ] The user gave explicit confirmation after the preview.
- [ ] No secrets are in text, files, registry, or report.
- [ ] Result is verified or honestly marked unavailable/blocked.
- [ ] Registry entry was created/updated only with safe metadata.
