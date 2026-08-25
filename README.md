# hermes-skill-publish-framework

A public Hermes skill for safe social-media publishing workflows.

It helps an agent prepare content for VK, Telegram, X/Twitter, LinkedIn, or another platform without publishing accidentally.

Core flow:

```text
idea/source → platform draft → visual attachment → preview → explicit confirmation → publish/schedule/fallback → verification → registry update
```

## Install

In Hermes, ask:

```text
Install this public skill:
https://github.com/web3blind/hermes-skill-publish-framework

After installation, verify the skill is available and summarize its modes.
```

Raw skill file:

https://raw.githubusercontent.com/web3blind/hermes-skill-publish-framework/main/SKILL.md

## What it is

`publish-framework` is a workflow skill, not an API client.

It can use whatever publishing tools the user's Hermes already has, but it does not assume access to Denis's private `tgpublish`, `vkpublish`, channels, scripts, credentials, or registries.

## What it includes

- publication brief template;
- platform style profile template;
- preview gate;
- explicit confirmation rules;
- manual fallback template;
- safe publication registry template;
- registry validator script;
- integration notes for VK/Telegram-style setups;
- secret-handling boundary;
- postpack workflow for multi-platform adaptation.

## Safety model

The skill requires:

- preview before external action;
- explicit confirmation after preview;
- no secrets in prompts, registries, examples, commits, or logs;
- honest `BLOCKED` / manual fallback when integration is missing;
- verification after publish/schedule when possible.

## Example prompt

```text
Use publish-framework to prepare a VK publication preview.

Post idea:
<IDEA>

Target:
<VK COMMUNITY OR PAGE>

Mode:
preview only

Use my style profile if available, attach or request a visual if needed, and return READY_TO_CONFIRM / REVISE / BLOCKED. Do not publish without my explicit confirmation.
```

## License

MIT
