# Integration options

`publish-framework` does not assume direct access to a platform. It supports three levels.

## A. Agent-managed integration

The agent may configure or use a platform only when the user's environment already provides the necessary tools and permissions.

For VK-like community publishing, typical requirements may include:
- an existing community/page or a new one created for the project;
- an operator/bot/account with the required community role;
- permission to create posts and upload media;
- permission to schedule posts if needed;
- a way to verify post id, URL, or scheduled status.

The exact platform rules change. The agent must check current docs/UI/API before claiming a specific role is enough.

For VK media workflows, do not suggest a random third-party OAuth application. For beginner/student wall + photo publishing, prefer the user-owned regular VK Developer mini-app + `response_type=token` + `scope=8196` pattern described in `vk-oauth-media-token.md`. Treat server-side code exchange as an advanced option only when the app type and VK permissions are known to support the required scopes.

## B. User follows instructions

If the agent cannot operate the UI/API directly, it should provide short steps and stop before unsafe secrets.

Good instruction shape:
- open this platform area;
- select this community/channel;
- grant this role or enable this permission;
- copy only the non-secret identifier if needed;
- return to the agent for a preview check.

## C. Manual fallback

When automatic publishing is not configured, the agent still provides:
- copy-ready text;
- media file path/description;
- platform target;
- suggested date/time;
- checklist for manual verification.
