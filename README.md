# Research Skills

Start with a question. Keep the scientific decisions in your hands. Use Matt Pocock's engineering workflow when an experiment needs lasting code. One living handbook explains the project across sessions.

## Install globally with the skills CLI

Ten portable SKILL.md workflows for Claude Code, Codex and compatible agents. Use Node.js with npx, Git and Python 3.9+. For a private repository, first ensure your Git credentials allow cloning it. If you previously used the manual installer, run `python3 install.py uninstall` from that original checkout first. Keep any edits you want before updating.

```sh
npx skills add doraviv02/research-skills --list
npx skills add doraviv02/research-skills -g -a claude-code -a codex --skill '*'
```

Choose either agent by omitting the other -a option, or omit both to use the CLI agent selector. Restart your agent. To update only this source run:

```sh
npx skills update -g --source doraviv02/research-skills
```

Updates refresh installed skills. Rerun project setup to review template changes in existing projects. Matt Pocock's skills are installed and updated separately.

## Alternative manual install for the universal skills directory

Requires Git, Python 3.9+ and Codex with local skills support. No Python packages, API keys or network access are required by the installer. Keep the extracted folder in a permanent location. For example, from the directory containing the ZIP, with no existing research-skills folder:

```sh
unzip research-skills.zip
cd research-skills
python3 install.py --dry-run
python3 install.py
python3 install.py status
```

The installer links ten directories into ~/.agents/skills. It checks names before writing and refuses collisions. It never changes ~/.codex/AGENTS.md or Matt's installation. Skills are explicitly invoked, so other repos do not opt in to research behavior. Restart Codex and use the skill picker or type a dollar sign and the skill name. Examples use Codex syntax. If a skill is missing, check for disabled skills and duplicate names.

## Onboard each project

Start your agent at the Git root of the research project, separate from this toolkit. Use slash commands in Claude Code and dollar-prefixed names in Codex. For example in Claude Code:

```text
/setup-research-project
/ask-scientist Help me identify the next experiment
```

In Codex enter:

```text
$setup-research-project
```

The interview checks the actual project. If Matt's global skills are installed but this repository hasn't been configured, follow the prompt to run:

```text
$setup-matt-pocock-skills
```

Choose AGENTS.md when offered. Review tracker choices and remote actions. Then enter:

```text
$setup-research-project resume
```

Setup adds shared instructions to AGENTS.md and a local @AGENTS.md import to CLAUDE.md. Existing text is preserved. Use --no-claude on the helper to skip the import. Other clients may need a reference in their own project instructions. The agents/openai.yaml files are optional client metadata. Hosts vary in support for manual invocation flags. Review the diff and new files, then start a fresh session. Ask “What choices do I own in this repository? What happens if XGBoost is missing?” Expect the agent to preserve the request, surface blockers and ask before substitution. Plain follow-ups use local instructions. They do not require a skill. Instructions guide judgment and cannot guarantee compliance.

## Work in one conversation

Try “$ask-scientist I think my model loses small objects. Help me figure out where.” Expect one consequential question at a time. For a reproducible anomaly, start with one failing sample. For a consequential model change, agree on the comparison and controls before writing code. For a website, define what the viewer must distinguish, then transfer the agreed behavior to Matt's workflow. A simple feature can go straight to a behavior check.

| Explicit skill | Intended outcome |
|---|---|
| $setup-research-project | One repo's persistent agreements and handbook |
| $ask-scientist | A guided next decision and a concrete handoff |
| $grill-research | Competing explanations and a discriminating test |
| $design-experiment | Controlled comparison, resource bounds and implementation brief |
| $diagnose-model | Ranked causes and cheap probes |
| $interpret-results | Evidence, uncertainty and a decision |
| $review-research | Skeptical read-only assessment |
| $maintain-research-book | Existing chapters revised around concepts |
| $walkthrough | System overview, execution trace or interactive quiz |
| $research-retro | Reassess direction, complexity and next experiment |

User-only skills need a manual handoff. These prompts do not register background jobs, publish a site or automatically launch training. When a conversation reaches an invocation boundary, paste the suggested command. The research book remains coherent across handoffs. Use the existing tracker for raw evidence.

## Practical handoff

> $ask-scientist Can intermediate layers improve segmentation?

After clarifying the baseline and metric, an example next prompt is:

> $to-spec Implement a selectable intermediate layer. Keep the default unchanged. Verify default parity on a fixed sample, check shape and gradient flow, and retain the same split and evaluation. No full training yet.

After reviewing the small diff, try “$walkthrough Trace one crop from source to AP calculation.” Run approved comparisons through the project runner, then “$interpret-results Compare these run IDs and identify what would change our decision.” Use “$maintain-research-book Integrate the supported result into the architecture and findings chapters.” Skip that last step if already integrated.

## What is enforced

The setup helper checks paths, detects common missing Matt configuration, and preserves existing content. Run it from the project root without flags to preview:

```sh
python3 ~/.agents/skills/setup-research-project/scripts/setup.py
```

The interview handles customization. The helper alone only creates starter files. Custom layouts require review. If a later Matt setup changes instructions, rerun research setup to check drift. Project changes can be reviewed and versioned with your normal Git workflow.

For executable constraints, see [runtime verification](skills/design-experiment/references/verification.md). Wire the check into your real training path and add a negative test. The helper cannot enforce a policy in a runner that never calls it. Protect approved config and checks from unreviewed edits.

## Read the book

Read the QMD sources directly or install [Quarto](https://quarto.org/) separately. From the configured project run `quarto preview book` for local navigation, search, diagrams and collapsible details. No hosting is required. Replace illustrative material with verified project evidence. Keep generated output private.

## Maintenance

Run `python3 -m unittest discover -s tests -v` from the toolkit. To remove links before moving the folder run `python3 install.py uninstall`. Project files remain intact. Updates to linked skills take effect after restart. Rerun setup to reconcile existing project guidance. To disable project behavior remove the research-skills marked section from the effective root instructions and review the project documents separately. Preserve Matt's section.

Matt's skills are a separate upstream dependency and are not redistributed here.

- [Matt Pocock's engineering skills](https://github.com/mattpocock/skills)
- [Codex skill discovery](https://developers.openai.com/codex/skills/)
- [Codex project instructions](https://developers.openai.com/codex/guides/agents-md/)
