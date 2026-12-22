# Must code ship for new domain data?

Separate **closed invariants** from **open-ended variation** along every stated axis of change. Keep closed, bounded rules (wire protocols, standards, unit math, finite workflow states, access and accounting invariants) direct in code—do not build a generic rule engine for a fixed spec or a hypothetical future axis.

When the stated domain is open-ended (unseen tenants, product verticals, regions, natural language, arbitrary external schemas, or adversarial inputs), refuse to enumerate it in static code lists, regexes, or hand-rolled heuristics. Pick a mechanism that generalizes without code deploys:

- **Data or corpus structure:** derive lexicons, mappings, salience, or routing from live catalog, tenant schema, or statistical counts.
- **Tenant or operator config:** store per-tenant schemas, policies, or allowlists behind validation and versioning.
- **Standard registry or library:** use maintained standards and libraries over hand-rolled parsers, stemmers, or splitters.
- **Statistical or ML model:** move semantic classification, entailment, or disambiguation to a model or offline pipeline instead of faking determinism with word lists.

## Test the guarantee against the mechanism

Name one valid unseen case within the stated domain (a new vertical, phrasing, or tenant schema) that is absent from today's examples. If a deterministic rule can satisfy the claimed promise only by enumerating an open set, the guarantee and constraints conflict. Surface that trade-off instead of building a brittle heuristic: move the semantic step to a generalizing mechanism, or narrow the deterministic guarantee to the closed invariant code can genuinely enforce.

Give each normalization or classification rule one owner—see [boundaries](boundaries.md)—so sibling services do not grow divergent word lists or competing parsers.
