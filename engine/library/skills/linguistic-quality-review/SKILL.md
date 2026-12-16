---
name: linguistic-quality-review
description: Use to proofread prose or compare a translation with its source for meaning, spelling, grammar, and locale consistency.
---

# Linguistic Quality Review

## Required inputs

The text, requested editing depth, target locale and register, and source text for bilingual review.

## Execution steps

### Select review depth

Use the requested language, locale, glossary, and editing scope. For proofreading, correct linguistic errors while preserving meaning, voice, structure, and valid regional usage. For a bilingual audit, compare the translation with the source before improving fluency.

### Check in order of impact

| Area | Evidence to inspect |
| --- | --- |
| Meaning | Missing or added information, reversed conditions, changed obligations, negation, quantities, units, and dates |
| Terminology | Approved names, repeated technical terms, false friends, and conflicting translations |
| Language | Spelling, accents or diacritics, agreement, tense, punctuation, typography, and natural phrasing |
| Format | Protected placeholders, link destinations, headings, markup, and resource-file syntax |

Use dictionaries, official usage references, project glossaries, or a trusted locale-specific checker where useful. Treat automated corrections as suggestions and inspect changes in context. A monolingual review can assess the target text's language and consistency. A source comparison is required to verify translation fidelity.

### Worked check

If a Spanish source says “debe presentar el documento antes del viernes” and an English draft says “may submit the document by Friday,” flag both the weakened obligation and the shifted deadline. Preserve the obligation and use a rendering that keeps the earlier deadline.

## Expected output

Return the corrected text when asked to proofread. For an audit, cite the affected passage, explain the consequence, and propose the smallest correction. Keep optional style changes separate and identify any missing source, glossary, or locale guidance that limits the review.

[European Commission translation revision](https://translation.ec.europa.eu/languages-and-translation-european-commission/translation-quality_en) · [RAE and ASALE usage guidance for Spanish](https://www.rae.es/dpd/)
