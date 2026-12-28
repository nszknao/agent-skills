# agent-skills

Reusable AI agent skills for Codex, Claude Code, Cursor, Copilot, and more.

## Skills

| Skill | Description |
|---|---|
| [development-workflow](./skills/development-workflow/) | Plan, implement, and verify code changes with independent reviews before and after implementation (Japanese) |
| [decision-context](./skills/decision-context/) | Capture the reasons behind product and engineering decisions, alternatives considered, and discoveries from a conversation (Japanese) |
| [codebase-diagnostics](./skills/codebase-diagnostics/) | Inspect existing code for technical debt, misplaced responsibilities, reliability issues, and security concerns, then prioritize findings (Japanese) |
| [marp-slides](./skills/marp-slides/) | Marp Markdown slide creation with information design, layout, and CSS quality |

## Usage

### Codex

#### Development workflow

```text
$skill-installer Install development-workflow from https://github.com/nszknao/agent-skills/tree/main/skills/development-workflow
```

Invoke `$development-workflow` with your task. To use it by default across projects, add the following to your existing `~/.codex/AGENTS.md`.

```markdown
コード変更を依頼されたときは $development-workflow を使う。
質問・調査・設計相談・レビューのみの依頼と、委任された子タスクは対象外とする。
```

The workflow uses independent subagents by default. [Optional external reviews](./skills/development-workflow/references/critique.md) use the Claude Code CLI or Codex CLI and require explicit permission to send the review materials to the selected service.

#### Decision context

```text
$skill-installer Install decision-context from https://github.com/nszknao/agent-skills/tree/main/skills/decision-context
```

Invoke `$decision-context` to draft a summary in chat. Ask explicitly to publish it on a PR or update an existing comment. When installed, the skill also works with `development-workflow` during PR creation and updates.

#### Codebase diagnostics

```text
$skill-installer Install codebase-diagnostics from https://github.com/nszknao/agent-skills/tree/main/skills/codebase-diagnostics
```

Invoke `$codebase-diagnostics` for a read-only assessment of the repository, or specify a feature or directory to focus on.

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
