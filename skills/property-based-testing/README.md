# Property-Based Testing Skill

Guidance for property-based testing across languages, including Echidna and Medusa for
EVM smart contracts.

## What it does

- **Spots PBT opportunities** — encode/decode pairs, validators, normalizers, pure
  functions with wide input domains, smart-contract invariants
- **Writes property tests** — strategy design, edge-case pinning, settings
- **Reviews existing ones** — tautologies, vacuous `assume()`, missing stronger
  properties
- **Triages failures** — separates a wrong property from an ambiguous spec from a
  real bug

## Structure

```
skills/property-based-testing/
├── SKILL.md                          # Property catalog, failure modes, routing
└── references/
    ├── generating.md                 # Strategy design, settings, edge cases
    ├── refactoring.md                # Rearrangements that expose a property
    ├── reviewing.md                  # Quality issues by severity
    ├── interpreting-failures.md      # Grounding and classifying a failure
    └── libraries.md                  # Library per language; Echidna/Medusa
```

## Using this skill in Concava

Invoke `/concava:property-based-testing` and run the resulting tests in GitHub CI.
The [original Trail of Bits plugin](https://github.com/trailofbits/skills/tree/c8b882174a4a67ef0ff56ea9eb1f02fd62e764e5/plugins/property-based-testing)
contains the evaluation scripts, fixtures and design notes. Concava ships the guidance only.

## Example prompts

```
"Write property-based tests for this JSON serializer"
"Review this Hypothesis test for quality issues"
"Write Echidna invariants for this staking contract"
"Hypothesis shrank to '\x00' — is this a real bug?"
```
