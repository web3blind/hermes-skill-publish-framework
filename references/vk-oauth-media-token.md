# VK OAuth pattern for media publishing

Use this reference when a user wants VK community publishing with media attachments and the existing publishing tool says the current token/scope is not enough.

This is a generic pattern. Do not reuse somebody else's VK application, client id, protected key, tokens, community id, or account. The user should create and control their own VK application and authorize the account that has rights to the target community.

## When this is needed

Text-only publishing may work with one kind of access, while media upload and scheduled-post verification may require a user access token with broader rights.

Common cases:
- attaching images to a community wall post;
- uploading video before attaching it to a post;
- reading/verifying scheduled posts;
- publishing through an operator account that has community rights.

## Recommended approach

1. Create a VK application owned by the user or their organization.
2. Configure a safe redirect URI, commonly VK's blank redirect page or the user's own local/server callback.
3. Build an OAuth authorization URL with `response_type=code`.
4. Open the URL while logged in as the account that has rights to the target community.
5. After approval, receive the short-lived `code` from the redirect URL.
6. Exchange the `code` on the user's trusted machine/server using the application's protected key/client secret.
7. Store the resulting user token in a secret store or environment file, not in prompts, chats, registries, README files, commits, or logs.
8. Probe the needed API capabilities before claiming publishing is ready.

## Why `response_type=code`

Avoid relying on a pasted browser `access_token` from `response_type=token` for server-side publishing. Some platforms can bind a browser-issued token to the browser/client context or reject it from another server/IP.

The safer pattern is:

```text
OAuth authorize URL → code → server-side code exchange → stored user token → capability probes
```

## Scopes

VK scope values can be passed as names or numeric bitmasks depending on the flow/tool. Check current VK documentation before final setup.

Useful common rights:

```text
photos — upload/save images
video  — upload/save videos
wall   — create/read wall posts, including scheduled-post workflows where allowed
```

Common numeric values used by VK API docs/tools:

```text
photos = 4
video  = 16
wall   = 8192
photos + wall = 8196
photos + video + wall = 8212
```

Use only the minimum scope needed for the workflow:
- image posts: usually `photos + wall`;
- image/video posts: usually `photos + video + wall`;
- text-only posting may need only wall-related access, depending on the publishing tool.

## Capability probes after token exchange

Before offering a live publish/schedule action, test only safe read/setup checks first where possible:

```text
users.get → confirms the authorized account
photos.getWallUploadServer or equivalent → confirms photo upload path
wall.get with scheduled/postponed filter where supported → confirms verification path
video.save with wallpost disabled → confirms video upload path, if video is needed
```

Do not create a public post as a probe unless the user explicitly confirms a test publication.

## Community rights

The token alone is not enough. The authorized account must also have the required rights in the target community/page/channel.

For VK community workflows, the user usually needs one of these paths:
- grant the operator/account an appropriate role in an existing community;
- create a new community under the right account, then transfer/administer rights as needed;
- skip automation and use the manual fallback until permissions are ready.

The exact role names and permissions can change. Check the current VK UI/API before promising that a specific role is sufficient.

## Secret safety rules

Never ask the user to paste these into a public/shared chat:
- protected key / client secret;
- user access token;
- OAuth code, unless the current channel is explicitly treated as a safe one-time secret channel;
- cookies/session exports;
- admin invite links;
- `.env` contents.

If the workflow needs one of these, stop and tell the user to handle it through a trusted local terminal, password manager, encrypted secret store, or a separate safe setup step.

## Output shape for the agent

When advising the user, keep it short:

```text
Нужен доступ:
- приложение VK, созданное вами;
- OAuth через code, не через вставку готового token;
- scope: <минимальный scope для задачи>;
- аккаунт с правами в нужном сообществе;
- токен хранить только в secret storage.

Сейчас можно:
- <что агент может сделать без секрета>;
- <что пользователь должен сделать локально>;
- <какой ручной вариант использовать, если доступ не готов>.
```
