# Reference and model verification — 2026-12-06

Every reference and every model identifier in `PAPER.md` was checked against public sources
with web search and page fetches. This file records what was found, so a reviewer does not
have to take the citations on trust.

Two things this pass changed:

- **One reference had the wrong first author.** arXiv:2312.12575 is by **Ullah**, Han, Pujar,
  Pearce, Coskun and Stringhini — not "Bostanci". The paper cited it correctly by title and
  arXiv id and wrongly by author. Corrected in `PAPER.md` §2 and reference 7.
- **One claim was removed.** The draft said "16% of 29 empirical studies used an external,
  pre-registered ground truth". That figure could not be located in the SoK's public record,
  so it is gone; §1 now quotes the TSE review's own sentence, which is stronger and was
  verified verbatim.

## References

| # | As cited in `PAPER.md` | Verified against | Status |
|---|---|---|---|
| 1 | Tran, Verreydt, Yskout, Joosen. *A Multivocal Literature Review on the Effectiveness of Security Threat Modeling.* IEEE TSE 52(4), 2026, 1352–1370. doi:10.1109/TSE.2026.3662996 | IEEE Xplore doc 11392719: vol 52, issue 4, April 2026, pp. 1352–1370, published 11 Feb 2026; DOI resolves | **exact** |
| 2 | Van Landuyt et al. *A comparative benchmark study of LLM-based threat elicitation tools.* FGCS 177, 2026, 108243. doi:10.1016/j.future.2025.108243 | DOI resolves; *Future Generation Computer Systems* 177:108243, online 20 Nov 2025; author list confirmed (Mollaeefar, Raciti, Verreydt, Kalash, Bissoli, Preuveneers, Bella, Ranise) | **exact** |
| 3 | Van Landuyt et al. *SoK: A quality model for threat modeling methods and tools.* Computers & Security 172, 2026. doi:10.1016/j.cose.2026.105179 | DOI resolves, online 30 Sep 2026; KU Leuven's publication list gives volume 172, January 2027 | **verified, issue date differs** (volume 172 is right; the issue is dated 2027) |
| 4 | Bakka et al. *A Hierarchical Evaluation Framework for LLM-driven Threat Modelling Tools.* SECRYPT 2026, 689–700. doi:10.5220/0015000400004103 | SCITEPRESS paper 150004: SECRYPT 2026 vol 1, pp. 689–700, ISBN 978-989-758-858-7, DOI matches; authors Bakka, Brandhøj, Bøgedal, Bjerva | **exact** |
| 5 | Dolan-Gavitt et al. *LAVA: Large-scale Automated Vulnerability Addition.* IEEE S&P 2016. doi:10.1109/SP.2016.15 | IEEE S&P 2016 proceedings paper 0824a110; DOI printed in the paper | **exact** |
| 6 | Hazimeh, Herrera, Payer. *Magma: A Ground-Truth Fuzzing Benchmark.* ACM SIGMETRICS 2021. doi:10.1145/3543516.3456276 | ACM DL: SIGMETRICS PER 49(1), pp. 81–82; DOI resolves | **exact** |
| 7 | Ullah, Han, Pujar, Pearce, Coskun, Stringhini. *LLMs Cannot Reliably Identify and Reason About Security Vulnerabilities (Yet?)…* arXiv:2312.12575, 2024 | arXiv abs page: six authors as listed, submitted 2023, revised 2024 | **corrected this pass** (author was wrong) |
| 8 | Ding et al. *Vulnerability Detection with Code Language Models: How Far Are We?* arXiv:2403.18624 | arXiv PDF: "a state-of-the-art 7B model scored 68.26% F1 on BigVul but only 3.09% F1 on PrimeVul" — the source of the 68.3 → 3.1 figures, which are a *transfer* measurement, and §2 now says so | **verified, wording tightened** |
| 9 | Kleinberg, Raghavan. *Algorithmic monoculture and social welfare.* PNAS 118(22), e2018340118, 2021. doi:10.1073/pnas.2018340118 | PNAS page; article number added this pass | **exact** |

## Model identifiers

All ten identifiers appearing in the stored run records resolve to public model releases.
"Public" here means a model card or provider documentation exists at the identifier.

| Identifier in the runs | Provider | Public source found |
|---|---|---|
| `gemma-4-31b-it` | Google DeepMind | `huggingface.co/google/gemma-4-31B-it` (Gemma 4 family, 256K context) |
| `gemma-4-26b-a4b-it` | Google DeepMind | `huggingface.co/google/gemma-4-26B-A4B-it` |
| `claude-haiku-5-5` | Anthropic | `platform.claude.com/docs/en/models/haiku-5-5/overview` (released 7 Oct 2026) |
| `gpt-5.6-luna` | OpenAI | `developers.openai.com/api/docs/models/gpt-5.6-luna` |
| `gemini-4-argon` | Google DeepMind | model card, published 13 Oct 2026 |
| `grok-4.7` | xAI | `grok.com/model` |
| `qwen3.8-27b` | Alibaba/Qwen | `huggingface.co/Qwen/Qwen3.8-27B` |
| `glm-5.3-flash` | Zhipu (z.ai) | z.ai blog, 26 Aug 2026 |
| `deepseek-v4.1-flash` | DeepSeek | DeepSeek API docs, 10 Sep 2026 (API alias `deepseek-flash`) |
| `llama3.2` | Meta | local Ollama tag used for the 68-run pilot |

## What remains unchecked

- **Page numbers for reference 3.** The DOI resolves and volume 172 is right; the issue is
  dated January 2027, after this submission. Cited as 2026 by online publication date.
- **The exact quoted sentence in §1 and §2** is from the TSE abstract as indexed
  (IEEE Xplore doc 11392719), truncated with an ellipsis in §1 and quoted in full effect in §2.
- **Nothing about the study's own numbers.** Those are checked by `verify.py` and
  `consolidate.py`, not by web search.

Method: `web_search_exa` and `web_fetch_exa` on 2026-12-06, one query per reference and per
model, reading the publisher page or model card rather than a secondary index where available.
