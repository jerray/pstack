---
name: how
description: "Use for \"how does X work\", code walkthroughs before changing something, and placement / ownership / layering questions (\"where should this live\", \"which package owns this\", \"is this the right layer\"). Explains subsystem architecture, runtime flow, onboarding mental models. Use why for motivation."
disable-model-invocation: true
---

# How

Explore the codebase to answer "how does X work?" questions.

If the scope is ambiguous, state your interpretation and explore. The user can redirect.

## 1. Explain

Spawn one read-only general-purpose subagent that explores and explains in one pass: `Task` with `subagent_type: generalPurpose` and `readonly: true` in Cursor, `Agent` in Claude Code (`subagent_type: general-purpose`), `task` in OpenCode (`subagent_type: general`), `spawn_agent` in Codex. If your harness has no subagent tool, as in Pi without an extension, do the exploring and writing yourself. Give it the user's question and this brief:

> You are writing an architectural explanation for a senior engineer. Explore the codebase and write an explanation that a senior engineer unfamiliar with this area could read and walk away with a solid mental model. They should understand the architecture well enough to start working in it confidently. You have read-only access to the codebase.

## 2. Present

Present the subagent's output. Light edits for clarity or context from the conversation are fine. Do not substantially rewrite it.

<!-- t3-code:start (managed by t3-overlay/patch-t3.py; do not edit manually) -->
## T3 Code MCP Subagents (Override)

When T3 Code MCP tools (`delegate_task`, `orchestrator_capabilities`) are available in this session, **always use `delegate_task` by name** to launch subagents instead of native subagent tools (`Task`, `Agent`, `spawn_agent`, `task`, `invoke_subagent`). If T3 Code MCP tools are absent, ignore this section and follow the standard harness rules above.

- **Discover models first:** Call `orchestrator_capabilities` once per thread before the first `delegate_task`. Map any Cursor model slug or configured role entry to a real `target: { providerInstanceId, model, options }` from that catalog. Never pass an unverified Cursor slug directly; if a requested provider/model is unavailable, say so.
- **Launch subagents:** Use `delegate_task` with `mode: "async"` (maps `run_in_background: true`). Pass a self-contained `task` prompt because delegated children receive no parent history; include absolute paths to any required files (such as `worker.md`, `poteto-mode/SKILL.md`, or `references/comment-sicko.md`).
- **Isolation:** Map `environment: "cloud"` or per-worker worktree requirements to `isolation: "worktree"`. Never create a child worktree manually in the shell or inside `task`.
- **Waiting & lifecycle:** Follow the `next` guidance returned by `delegate_task`. Do not poll `task_status`, `sleep`, or run watchers while waiting. Start a fresh `delegate_task` for retries, follow-ups, or re-reviews (never `t3_thread_send`). Cancel unneeded or extra children with `task_cancel` (never `t3_thread_interrupt`).
- **Role & read-only hints:** Pass the matching `role` (`research`, `review`, `implementation`, `design`, `test`, `general`). For read-only tasks, state explicitly in `task` not to edit files and check `git status` afterward.
<!-- t3-code:end -->
