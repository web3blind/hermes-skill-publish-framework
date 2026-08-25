# Publication registry

The registry tracks publication state. It is an index, not proof.

Use JSON Lines (`.jsonl`), one record per platform target.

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

Safe fields:
- id;
- title;
- source_ref;
- platform;
- target_label;
- status;
- planned_for;
- published_at;
- public_url;
- platform_post_id;
- files;
- preview_hash;
- verification;
- notes.

Forbidden fields/content:
- tokens;
- cookies;
- passwords;
- private keys;
- OAuth codes;
- raw credentials;
- admin invite links;
- `.env` text.

Validate with:

```bash
python scripts/validate_publication_registry.py templates/publication-registry.example.jsonl
```
