# agent-skills

Reusable AI agent skills for Codex, Claude Code, Cursor, Copilot, and more.

## Skills

| Skill | Description |
|---|---|
| [development-workflow](./skills/development-workflow/) | Plan, implement, verify, and review changes with Codex (Japanese) |
| [marp-slides](./skills/marp-slides/) | Marp Markdown slide creation with information design, layout, and CSS quality |

## Usage

### Codex

#### Development workflow

```text
$skill-installer Install development-workflow from https://github.com/nszknao/agent-skills/tree/main/skills/development-workflow
```

Invoke `$development-workflow` with your task. To make it the default for code changes across projects, merge the marked block from [AGENTS.md.example](./skills/development-workflow/references/AGENTS.md.example) into `~/.codex/AGENTS.md`, preserving your other instructions.

Codex handles independent review by default. [Optional Claude Code review](./skills/development-workflow/references/review.md) requires explicit authorization to send the review materials externally, a POSIX environment, Python 3.9+, and the Claude Code CLI.

#### Marp slides

```text
$skill-installer Install marp-slides from https://github.com/nszknao/agent-skills/tree/main/skills/marp-slides
```

Invoke `$marp-slides` or ask for a Marp or Markdown-based slide deck.

### Claude Code

The Marp plugin requires [Claude Code 2.1.142](https://github.com/anthropics/claude-code/releases/tag/v2.1.142) or later.

```bash
/plugin marketplace add nszknao/agent-skills
/plugin install marp-slides
```

### Cursor

Reference `skills/marp-slides/SKILL.md` from `.cursorrules`.

### GitHub Copilot

Reference `skills/marp-slides/SKILL.md` from `.github/copilot-instructions.md`.

### Other agents

Point your agent to `skills/marp-slides/SKILL.md`.
