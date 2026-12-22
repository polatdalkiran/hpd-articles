# Provenance: facts the methods, limitations and disclosure sections must state truthfully

## Who did the work
- The problem statement, five-body framing and propositions are the human author's.
- Search, screening, extraction, coding, synthesis, drafting and editing were done by Claude models (Anthropic)
  working as specialised agents: Claude Haiku 5.5, Claude Sonnet 5.5, Claude Opus 5.5.
- **Both social-media coders were language models.** Coder A was Claude Haiku 5.5 (whole sample), coder B was
  Claude Sonnet 5.5 (random 18% subsample, blind to A). No human coded or validated posts. Agreement is therefore
  model-to-model, and models from one family may share biases. Empty speaker fields from coder A were normalised to U.
- No human has yet checked the article. The author must do so before submission.
- The "brainstorm personas" were simulated by a model. They are not informants and must never be presented or
  quoted as people, interviews or data.

## Literature
- A structured rapid scoping review, searched on 22 November 2026. Not a systematic review, not registered, no PRISMA
  screening, single-pass selection.
- Searches: web search plus OpenAlex, Crossref, ERIC, Europe PMC, arXiv. Landmark works were added by DOI and
  title-checked against Crossref. Notices were screened through Crossref.
- A large share of sources were abstract-only or inaccessible (paywalls, robots refusals). OECD, RAND and Gallup
  refused automated download. TALIS 2024 averages come from Japan's national institute (NIER) report of TALIS.
- Every evidence row carries a quote matched mechanically against stored text. That proves the quote exists. It
  does not prove that the interpretation is right.

## Social corpus
- Bluesky public search API (8 languages: en, tr, de, fr, ja, ko, zh, no), Hacker News and Stack Exchange (English).
- November 2024 to October 2026. For Bluesky, one random end instant per month with a 14-day look-back and the
  50 most recent matches per query, so selection leans toward the end of each window. Stack Exchange was not
  restricted to this period (newest 100 questions per query).
- Queries named topics and actors, not complaints. Query choice still shapes which body appears.
- Excluded because they refuse automated or AI access: Reddit, Eksi Sozluk, mastodon.social, Apple review feeds.
  YouTube needs a key. X, Instagram, TikTok, Facebook, Weibo, Zhihu, Naver were not collected. This is not
  "all social media" and is not representative of any population.
- No identities stored, text scrubbed, at most five posts per account, nothing quoted.
- Language is not country. English mixes platforms: use `languages_bluesky_only` when comparing languages.
