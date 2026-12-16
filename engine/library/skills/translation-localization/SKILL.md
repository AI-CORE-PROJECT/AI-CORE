---
name: translation-localization
description: Use to translate or localize text while preserving meaning, terminology, format, and protected runtime tokens.
---

# Translation and Localization

## Required inputs

The source material, target locale, register, terminology, and protected tokens or formatting.

## Execution steps

### Establish the brief

Identify the source, target language, audience, and any required locale, glossary, style guide, or format. Ask when a missing target language or unresolved ambiguity prevents a faithful result. Use the project's glossary and approved translations when available. Choose natural phrasing that preserves the source's intent and level of certainty.

### Translate and verify

1. Translate by coherent passages. Preserve all material information, including negation, conditions, obligations, exceptions, amounts, units, names, and dates. Maintain distinctions such as “may” versus “must” and “before” versus “after.” Preserve technical meanings when localizing literal wording.
2. Localize date, number, and currency formatting only when the target needs it. Preserve the underlying values, units, and currency. Resolve ambiguous source dates or terms with the user when guessing would change the result.
3. For structured content, preserve keys, identifiers, code, commands, URLs, markup, and substitution tokens unless the format explicitly allows changing them. For pluralized strings, preserve variable names, exact selectors, and source intent while using the target locale's plural rules and the project's message syntax.
4. Compare the source and translation for omissions, additions, wrong terms, numbers, and protected tokens. Read the target text on its own for calques, spelling, agreement, punctuation, and register. Use available parsers or localization checks to validate structured artifacts. Keep private source material within the authorized workspace or tools.

### Worked check

In “{name} may cancel up to 48 hours before departure,” preserve `{name}`, the 48-hour interval, the direction of the deadline, and the optional nature of cancellation. Before delivering a translated resource file, check that the key, variable, and formatting still work in context.

## Expected output

Return the translated content in the requested format. Flag only unresolved ambiguities or verification gaps that matter. Reserve claims of authorized or certified translation for work that actually has that status.

[European Commission translation quality](https://translation.ec.europa.eu/languages-and-translation-european-commission/translation-quality_en) · [Unicode locale data](https://cldr.unicode.org/) · [ICU message formatting](https://unicode-org.github.io/icu/userguide/format_parse/messages/)
