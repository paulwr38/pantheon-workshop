# Pantheon Workshop

*A workshop of specialized AI skills to question, reason, build, and verify.*

**English** · [Français](README.fr.md)

Four complementary skills for rigorous discussion and practical delivery. Use them independently or together; there is no mandatory chain.

| Need | Skill | Invocation |
| --- | --- | --- |
| Challenge a thesis or interpretation without starting a project | [Rodin](skills/rodin/SKILL.md) | `$rodin` |
| Clarify intentions and consequential decisions | [Socrates](skills/socrate/SKILL.md) | `$socrate` |
| Lead, integrate, and verify substantial work | [Daedalus](skills/dedale/SKILL.md) | `$dedale` |
| Try a deliverable or work through usage feedback | [Argos](skills/argos/SKILL.md) | `$argos` |

**Experimental v0.3.** Socrates explores distinct approaches, challenges its preference and returns to open decisions after each answer. Rodin remains available for a one-off opinion. Argos investigates differences between first use and returning sessions. Daedalus prioritizes integration when work accumulates and drops repeated checks that cannot affect a decision.

Use these [behavioral trials](examples/interview-trials.md) to compare editions. Historical v0.2 results establish no gain for this revision.

## What this workshop is for

- Distinguish a need, an example solution, and a confirmed decision.
- Identify decisive criteria, compare credible alternatives, and justify both agreement and disagreement.
- Use small checks to distinguish explanations, then verify the effect on the underlying need.
- Discover existing conventions and contracts before bulk production; deliver a useful first slice before scaling.
- Preserve initial requirements and update relevant live project documents.
- Find other cases affected by a correction while preserving justified differences.
- Compare authorized methods by total effort, including user actions; adapt models, agents, and checks without fixed model names, target agent counts, or automatic review chains.

## Install one language edition

The default [skills/](skills/) directory contains English instructions. The [French edition](locales/fr/skills/) preserves the original French instructions. Both use the same stable IDs: `rodin`, `socrate`, `dedale`, and `argos`. English display names Socrates and Daedalus do not change their invocation IDs.

**Choose one edition per skill.** Do not install both editions under the same name. The English edition follows the user's language and preferred tone; English instructions do not force English replies. You can install just one skill.

Download or clone this repository. Copy the desired skill folders to the personal skills directory recognized by your environment. The [official documentation](https://learn.chatgpt.com/docs/build-skills) describes current locations; `~/.agents/skills/` is a documented user location. Some installations also recognize `~/.codex/skills/`. Reuse a recognized location and avoid duplicate skill names.

PowerShell, from the repository root:

```powershell
$source = './skills' # French edition: './locales/fr/skills'
$destination = Join-Path $HOME '.agents/skills'
New-Item -ItemType Directory -Path $destination -Force | Out-Null
foreach ($name in @('rodin', 'socrate', 'dedale', 'argos')) {
    $target = Join-Path $destination $name
    if (Test-Path -LiteralPath $target) { throw "Skill already exists: $target. Compare before replacing." }
    Copy-Item -LiteralPath (Join-Path $source $name) -Destination $target -Recurse
}
```

macOS or Linux, from the repository root:

```sh
source_dir=./skills # French edition: ./locales/fr/skills
destination_dir="$HOME/.agents/skills"
mkdir -p "$destination_dir"
for name in rodin socrate dedale argos; do
  if [ -e "$destination_dir/$name" ]; then
    printf 'Skill already exists: %s. Compare before replacing.\n' "$name" >&2
    exit 1
  fi
  cp -R "$source_dir/$name" "$destination_dir/$name"
done
```

The shell commands are provided for installation; macOS/Linux runtime behavior has not been independently qualified here. Installation does not edit global settings, model configuration, or permissions.

Open a new chat to check discovery. Invoke skills explicitly using the IDs above, or let matching select them: implicit invocation is enabled, without a guarantee for every phrasing. Ask an existing chat to reread the installed version after an update. Specialist code, security, UX, and document skills remain useful.

## Cooperate without ceremony

“$socrate, help me frame this project” can lead to “$dedale, implement the agreed brief.” Daedalus then retains delivery ownership. Argos handles useful trials and feedback; Socrates returns for consequential unresolved decisions. Rodin can work separately. Handoffs do not require separate chats or agents.

At the start of long-running work, Daedalus offers goal creation once when useful and possible. “Create the goal and continue” is an explicit request. Socrates interviews work without a native goal. Without that tool, Daedalus maintains documentary state and explains the limitation. Model selection, subagents, source access, and UI inspection depend on exposed tools and permissions. The skills cannot add missing capabilities or override authorization.

Socrates asks direction-setting questions individually and groups independent details in small batches. Each question includes a reasoned recommendation. The interview continues without asking permission after each answer. Usage trials stay sequential when observation requires it. Real dependencies, unanswered decisions, and explicit launch limits still apply.

When an uncertain usage choice would be costly to revise at scale, review a small concrete example early while independent work continues. Otherwise, proceed without a routine checkpoint. Provisional feedback remains separate from final validation and authorization. A blocked operation does not stop unrelated authorized work, and verification claims stay limited to actual coverage.

For small, clear requests, act directly. See [fictional examples](examples/workflows.md). The [scope rule](examples/scope-rule.md) can be voluntarily added to general instructions; installation does not add it automatically.

Keep current decisions separate from historical records in project instructions. These skills reuse an active state and targeted sources instead of repeatedly loading a whole archive. Installation does not reorganize a project or repair its code: project-specific conventions, data contracts, and reusable checks belong in the project and its tools.

## Validation and limitations

Both language editions receive structural and local-link checks. Synthetic exercises cover example/decision distinctions, focused feedback, coherent propagation, and preserved exceptions. Personal usage informed earlier revisions; no private transcripts or audit reports are distributed.

This is not a comparative benchmark. Quality, time, and token gains require measurement on representative work. Updating documents is an agent responsibility when context and access are available, not a background synchronization service.

The [v0.2 validation report](VALIDATION.md) describes an executed two-phase comparison with the previous edition and a control. All conditions completed the bounded task; the exercise does not establish superior performance or token savings.

With Python 3.9+ and PyYAML installed, run:

```sh
python scripts/validate_skills.py
```

CI runs the same package and link checks for both editions; it does not measure judgment. Contributions should update corresponding language editions when behavior changes and describe any intentional differences.

## Origins and license

See [credits and provenance](NOTICE.md). Repository contributions are available under the [MIT license](LICENSE), retaining the third-party notice. Rodin is a rewrite inspired by Benjamin Code; his original gist is not bundled.
