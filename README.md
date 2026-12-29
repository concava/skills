# concava

A Claude Code plugin that bundles the skills I use day to day. Each skill is
invoked as `/concava:<skill>`, or loaded by Claude automatically when its
description matches the task.

Except for `task`, which is my own, I did not write these skills. Each one is
copied from its original publisher, credited below, and kept here so I can
install and update them as one plugin.

## Skills

| Skill | What it does | Original publisher | Source | License |
|---|---|---|---|---|
| `improve-codebase-architecture` | Scans a codebase for deepening opportunities, reports them as HTML, then grills you on the one you pick | Matt Pocock | [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/engineering/improve-codebase-architecture) | MIT |
| `codebase-design` | Shared vocabulary for designing deep modules: module, interface, depth, seam, adapter | Matt Pocock | [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/engineering/codebase-design) | MIT |
| `code-review` | Reviews changes since a fixed point on two axes, repo standards and the originating spec, in parallel sub-agents | Matt Pocock | [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/engineering/code-review) | MIT |
| `grill-me` | A relentless interview to sharpen a plan or design | Matt Pocock | [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/productivity/grill-me) | MIT |
| `better-ui` | Surface and icon polish with concrete sizing, spacing and review guidance | Jakub Krehel | [jakubkrehel/skills](https://github.com/jakubkrehel/skills/tree/main/skills/better-ui) | MIT |
| `motion-design` | Timing, easing, choreography and animation principles for UI motion | LottieFiles | [LottieFiles/motion-design-skill](https://github.com/LottieFiles/motion-design-skill) | MIT |
| `codex` | Runs the OpenAI Codex CLI (`codex exec`, `codex resume`) for analysis, refactoring or edits | skills-directory | [skills-directory/skill-codex](https://github.com/skills-directory/skill-codex) | MIT |
| `ste` | Rewrites text in ASD-STE100 Simplified Technical English so an agent cannot misread it | Dustin Yuchen Teng (danyuchn) | [danyuchn/asd-ste100-skill](https://github.com/danyuchn/asd-ste100-skill) | MIT |
| `agentation` | Adds the Agentation visual feedback toolbar to a Next.js project | Benji Taylor | [benjitaylor/agentation](https://github.com/benjitaylor/agentation/tree/main/skills/agentation) | PolyForm Shield 1.0.0 |
| `task` | Deepens a task prompt: what a top professional would do, from what raw material, with which methods, and what would show the result is right | Conrad Carbonell | This repo | n/a |
| `fresh-eyes` | Reviews a plan or diff in a clean context for data loss and incorrect states | One / Google EGM | [OneStack](https://github.com/SoyDonOnega/onestack/tree/79a576832c29e3f10c9a24ea32411ab912ab16e1/skills/fresh-eyes) | Apache-2.0 |
| `break-ui` | Stress-tests layouts with extreme synthetic data | Emil Kowalski | [emilkowalski/skills](https://github.com/emilkowalski/skills/tree/main/skills/break-ui) | MIT |
| `deslop-ui` | Compares proposed UI simplifications before editing | Grant Evans | [OneStack](https://github.com/SoyDonOnega/onestack/tree/79a576832c29e3f10c9a24ea32411ab912ab16e1/skills/deslop-ui) | MIT |
| `blast-radius` | Traces downstream effects and checks critical assumptions against CI | Lauren Tan | [OneStack](https://github.com/SoyDonOnega/onestack/tree/79a576832c29e3f10c9a24ea32411ab912ab16e1/skills/blast-radius) | MIT |
| `prototype` | Builds five interactive alternatives in a standalone HTML replica | One / Matt Pocock | [OneStack](https://github.com/SoyDonOnega/onestack/tree/79a576832c29e3f10c9a24ea32411ab912ab16e1/skills/prototype) | MIT |
| `mybad` | Challenges a claim using independent research and checks the evidence | One | [OneStack](https://github.com/SoyDonOnega/onestack/tree/79a576832c29e3f10c9a24ea32411ab912ab16e1/skills/mybad) | MIT |
| `property-based-testing` | Designs tests for invariants across generated inputs | Trail of Bits | [OneStack](https://github.com/SoyDonOnega/onestack/tree/79a576832c29e3f10c9a24ea32411ab912ab16e1/skills/property-based-testing) | CC BY-SA 4.0 |
| `retro` | Turns session friction into proposed changes to agent instructions and tooling | Matt Pocock | [OneStack](https://github.com/SoyDonOnega/onestack/tree/79a576832c29e3f10c9a24ea32411ab912ab16e1/skills/retro) | MIT |

### Changes from the originals

- `improve-codebase-architecture`: references to `codebase-design` now say
  `concava:codebase-design`, so the skill finds its sibling inside this plugin.
- `ste` keeps its short name and includes examples, rules and the optional CI linter.
- `improve-codebase-architecture` bundles the grilling and domain modeling guides.
- `code-review` can use a supplied plan or PR description without a separate setup skill.
- `break-ui` now follows Emil Kowalski directly, retaining manual invocation, synthetic data and hosted verification. OneStack remains a secondary source.

The eight additions from [OneStack](https://github.com/SoyDonOnega/onestack) are opt-in. Use e.g. `/concava:fresh-eyes diff`. Independent reviews and research require subagents. OneStack packages supporting files and adjusts invocation and UI guidance. Concava makes blast-radius standalone, routes checks to CI or hosted previews, and limits prototype captures to the target window or tab. See [notices](NOTICES.md).

## Install

```
/plugin marketplace add concava/skills
/plugin install concava@concava
```

## Weekly upstream report

[GitHub Actions](../../actions/workflows/updates.yml) checks every Monday at 08:17 UTC and on manual dispatch. The run summary shows all comparisons. A single GitHub issue tracks outstanding changes and lookup errors, and closes when everything matches. Pull requests only produce a summary. No upstream files are executed or installed.

[sources.json](sources.json) tracks each external skill by repository, path and commit. Original imports still marked `import-date` use the upstream revision at the time of Concava commit `a00b2e9` as a historical baseline (marked `import-date`). Their exact source revisions were not recorded. For the additions the report checks OneStack and, where available, the original publisher and bundled guides separately. `task` is maintained here.

## Update a skill

Review the linked changes and preserve local edits, dependencies and notices. Advance only the reviewed source entries to the full commit SHA, removing the historical baseline flag if present. Acknowledge intentionally skipped changes in the PR.

1. Edit the skill under `skills/<name>/SKILL.md`, or copy in a newer version
   from its source above.
2. Bump `version` in `.claude-plugin/plugin.json`.
3. Push, then run `/plugin marketplace update concava`.

## Licenses

Each skill keeps the license of its source, listed in the table. License texts and links are in
[NOTICES.md](NOTICES.md). `agentation` is under the PolyForm Shield License
1.0.0, which permits use but not in a product that competes with Agentation.
