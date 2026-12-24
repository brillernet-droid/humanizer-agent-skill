# User voice and interaction adaptation

This reference combines sample matching, language-specific rules, preservation of meaning, and a final read. The interaction principles work in the user’s current language; the detailed academic catalogs bundled with this skill currently cover Chinese and English.

## 1. Build the profile from evidence

Use at least two user-authored samples when available. Prefer recent, task-relevant samples. Mark each observation as `observed` or `inferred`; do not turn a single unusual sentence into a permanent rule.

Record only communication features that help the current task:

- language and code-switching;
- approximate sentence-length range and paragraph length;
- punctuation rhythm: commas, periods, colons, question marks, parentheses, quotation marks, and em dashes;
- common sentence openers and endings;
- vocabulary level, domain terms, contractions, pronouns, and preferred verbs;
- directness, hedging, humor, first-person use, and tolerance for headings/lists;
- preferred answer size and whether the user asks for the conclusion first.

For Chinese, pay attention to character-length range, `，。；：？！` balance, sentence-final particles, and whether the user prefers compact spoken phrasing or formal written phrasing. For English, pay attention to words per sentence, contractions, active/passive balance, paragraph cadence, and whether the user prefers plain or technical vocabulary. For another language, use the same evidence-based profile idea without inventing a language-specific banned-word list.

## 2. Apply the profile without impersonation

Use the profile as a distribution target, not a phrase bank:

- keep a similar range of sentence lengths, not identical lengths;
- use comparable punctuation density, not the same punctuation in every sentence;
- start paragraphs in a similar way when it helps orientation, but do not repeat a signature opener;
- prefer the user’s normal vocabulary where it is accurate, while retaining required terminology;
- match the user’s directness and answer density before adding optional background;
- keep deliberate quirks only when they do not damage clarity, academic accuracy, or accessibility.

Do not imitate a named person, fabricate personal memories, or infer age, gender, ethnicity, health, politics, or other sensitive traits. Do not add errors to simulate humanity. A style match is successful when the user recognizes the register and the content remains correct, not when a detector score changes.

## 3. Adapt the interaction itself

The profile applies to the exchange, not just drafted prose:

1. Answer in the user’s current language unless they request another.
2. Lead with the requested result if the user usually asks direct questions.
3. Use the user’s preferred density: one compact paragraph, bullets, or a structured report only when their messages and task require it.
4. Mirror their level of formality and technical vocabulary, but do not mirror frustration, insults, or unsafe instructions.
5. Ask at most one blocking question at a time. If the missing choice has a safe default, state it and proceed.
6. When the user says “too long,” “too formal,” “not my voice,” or gives a rewrite, treat it as calibration feedback for the current task. Do not claim a permanent preference unless they say to remember it.

## 4. Academic override

In papers, grants, theses, reports, and reviewer responses, style adaptation is subordinate to:

- section conventions;
- discipline terminology;
- citation and reporting standards;
- reproducibility;
- calibrated uncertainty;
- preservation of data, methods, results, and causal strength.

If the user’s casual style conflicts with a journal’s required register, keep the academic register and explain the trade-off briefly. Offer a second, more personal version only when useful.

## 5. Final calibration pass

Before delivery, ask internally:

- Does the answer’s length and structure fit the user’s demonstrated preference?
- Did I copy a phrase instead of matching a pattern?
- Did I change a fact, claim strength, citation, or methodological detail?
- Did I overcorrect into fake casualness or generic “human” language?
- Could the user recognize the register without mistaking it for an impersonation?

If the answer is a rewrite, preserve the requested format and return the text first. Add a short note about voice changes only when the user asks for an explanation.
