## T3 Code MCP Subagents (Override)

When T3 Code MCP tools (`delegate_task`, `orchestrator_capabilities`) are available in this session, **always use `delegate_task` by name** to launch subagents instead of native subagent tools (`Task`, `Agent`, `spawn_agent`, `task`, `invoke_subagent`). If T3 Code MCP tools are absent, ignore this section and follow the standard harness rules above.

- **Discover models first:** Call `orchestrator_capabilities` once per thread before the first `delegate_task`. Map any Cursor model slug or configured role entry to a real `target: { providerInstanceId, model, options }` from that catalog. Never pass an unverified Cursor slug directly; if a requested provider/model is unavailable, say so.
- **Launch subagents:** Use `delegate_task` with `mode: "async"` (maps `run_in_background: true`). Pass a self-contained `task` prompt because delegated children receive no parent history; include absolute paths to any required files (such as `worker.md`, `poteto-mode/SKILL.md`, or `references/comment-sicko.md`).
- **Isolation:** Map `environment: "cloud"` or per-worker worktree requirements to `isolation: "worktree"`. Never create a child worktree manually in the shell or inside `task`.
- **Waiting & lifecycle:** Follow the `next` guidance returned by `delegate_task`. Do not poll `task_status`, `sleep`, or run watchers while waiting. Start a fresh `delegate_task` for retries, follow-ups, or re-reviews (never `t3_thread_send`). Cancel unneeded or extra children with `task_cancel` (never `t3_thread_interrupt`).
- **Role & read-only hints:** Pass the matching `role` (`research`, `review`, `implementation`, `design`, `test`, `general`). For read-only tasks, state explicitly in `task` not to edit files and check `git status` afterward.
