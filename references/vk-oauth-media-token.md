# VK OAuth pattern for media publishing

Use this reference when a user wants VK community publishing with media attachments and the existing publishing tool says the current token/scope is not enough.

This is a generic beginner-friendly pattern. Do not reuse somebody else's VK application, client id, tokens, community id, or account. The user should create and control their own VK application and authorize the account that has rights to the target community.

## Proven working path for beginner/student setups

For a simple VK wall/media publishing lesson, recommend this path first:

```text
normal VK Developer app → OAuth implicit token → minimum scope 8196 → store token in secret storage → capability probes
```

Use the regular VK Developer panel, not VK ID Business, for this specific lesson-style token setup:

```text
https://dev.vk.com/ru/admin/create-app
```

Recommended app type for the lesson/demo:

```text
Мини-приложение
```

After creating the app, take its `APP_ID` and open an OAuth URL like this:

```text
https://oauth.vk.ru/authorize?client_id=<APP_ID>&display=page&redirect_uri=https%3A%2F%2Foauth.vk.ru%2Fblank.html&scope=8196&response_type=token&v=5.199&revoke=1
```

Where:

```text
photos = 4
wall   = 8192
photos + wall = 8196
```

This is enough for the common student workflow:

- `photos.getWallUploadServer` for wall image uploads;
- `wall.get` / wall checks;
- `wall.post` only after preview and explicit confirmation.

## What not to recommend for this narrow task

Do not steer beginners toward VK ID Business app + PKCE/code flow as the default for simple VK wall/media publishing. That path may produce only basic VK ID scopes such as:

```text
vkid.personal_info
```

and can leave `photos.getWallUploadServer` blocked.

Do not add extra scopes just because they sound useful. In the observed working setup, adding scopes such as:

```text
groups
offline
```

caused VK to return `invalid scope` for this flow. In particular, do not assume `offline` is available. For this lesson workflow, start from the minimum working scope:

```text
8196
```

Only add scopes later when current VK docs and capability probes prove they are needed and accepted.

## When `response_type=code` is still appropriate

A server-side `code` exchange can be appropriate for more advanced production integrations where the app type, redirect URI, client secret/protected key handling, and VK permissions are known to support the required scopes.

But for the beginner/course pattern in this skill, do not make `code + PKCE` the first recommendation. It can send the agent toward VK ID Business and away from the simple working VK API setup.

## Capability probes after token setup

Before offering a live publish/schedule action, test safe capability checks first:

```text
users.get
photos.getWallUploadServer
wall.get
groups.getById, if the target is a community and this method is available for the token
```

Expected readiness signal for image wall publishing:

```text
users.get ok
photos.getWallUploadServer ok
wall.get ok
```

Do not create a public post as a probe unless the user explicitly confirms a test publication.

## Community rights

The token alone is not enough. The authorized account must also have the required rights in the target community/page.

For VK community workflows, the user usually needs one of these paths:

- authorize the account that already has rights in the target community;
- grant the operator/account an appropriate role in an existing community;
- skip automation and use the manual fallback until permissions are ready.

The exact role names and permissions can change. Check the current VK UI/API before promising that a specific role is sufficient.

## Secret safety rules

Never ask the user to paste these into a public/shared chat:

- user access token;
- OAuth redirect URL containing `access_token`;
- protected key / client secret;
- cookies/session exports;
- admin invite links;
- `.env` contents.

For the implicit token flow, the token appears in the redirect URL fragment after `#access_token=...`. The user or local trusted setup script should copy it into secret storage. Do not print it in chat, commits, lesson materials, registries, or logs.

## Output shape for the agent

When advising a beginner/student, keep it short:

```text
Нужен доступ:
- создать своё приложение VK Developer: dev.vk.com/ru/admin/create-app;
- тип: Мини-приложение;
- открыть OAuth URL с response_type=token и scope=8196;
- разрешить доступ под аккаунтом, у которого есть права в нужном сообществе;
- сохранить token только в .env / secret storage;
- проверить users.get, photos.getWallUploadServer, wall.get.

Не добавлять groups/offline на первом проходе: они могут дать invalid scope.
```
