# Business Skills

Twelve portable instructions for turning business knowledge into repeatable work. **Preview** · Synthetic examples · No connected services required.

Start with [ask-business](docs/foundation/ask-business.md) if you have a problem in mind but no procedure yet. For a worked example, follow [one Friday billing handoff](examples/friday.md).

## Choose a skill

| Area | Guide | Outcome |
| --- | --- | --- |
| Foundation | [setup-business](docs/foundation/setup-business.md) | Build a business profile |
| Foundation | [structured-interview](docs/foundation/structured-interview.md) | Resolve a decision through an interview |
| Operations | [discover-workflow](docs/operations/discover-workflow.md) | Map how a job actually runs |
| Operations | [create-sop](docs/operations/create-sop.md) | Write a procedure an operator can follow |
| Automation | [create-skill](docs/automation/create-skill.md) | Turn a repeatable job into a skill |
| Automation | [evaluate-skill](docs/automation/evaluate-skill.md) | Compare a skill against a baseline |
| Branding | [develop-brand](docs/branding/develop-brand.md) | Coordinate a full identity from discovery through approval |
| Branding | [design-logo](docs/branding/design-logo.md) | Explore, refine and verify an original logo |
| Branding | [create-brand-package](docs/branding/create-brand-package.md) | Develop a brand identity package |
| Branding | [create-brand-skill](docs/branding/create-brand-skill.md) | Encode approved brand rules |
| Foundation | [business-retro](docs/foundation/business-retro.md) | Learn from a completed engagement |
| Foundation | [ask-business](docs/foundation/ask-business.md) | Choose a starting skill |

## Try one skill

Open the guide above, follow its instructions link and give the SKILL.md file and example request to your assistant. For project-local installation in Codex, run the following from the target project's root with Git and Python 3.10+.

```sh
git clone https://github.com/ShadReyes/business-skills.git .local/business-skills
python3 .local/business-skills/scripts/install.py discover-workflow
```

Start a new session and ask “Use $discover-workflow to map our Friday billing handoff.” The installer copies selected folders into .agents/skills and refuses to overwrite existing skills. Keep .local/ out of source control. Record the source revision printed at installation. Review changes before replacing a copy. Installing only ask-business does not install its recommendations.

## Combine skills

- Process improvement · discover-workflow → create-sop → create-skill → evaluate-skill → business-retro
- Branding · `$develop-brand` coordinates setup-business → design-logo → selection → create-brand-package → approval → create-brand-skill. Installing develop-brand also installs its supporting skills.

Each step produces an artifact the next can read. Carry only the relevant approved inputs. A skill cannot grant access to a system or authority to act.

Read [scope](SCOPE.md), [authoring rules](AGENTS.md) and [evaluation instructions](evaluations/README.md) before contributing. Run `python3 scripts/check.py` to verify the catalog.
