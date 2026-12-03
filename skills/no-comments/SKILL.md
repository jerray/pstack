---
name: no-comments
description: "Spawn Comment Sicko, fix accepted findings, and offer encodings for claimed constraints."
disable-model-invocation: true
---

# No comments

Spawn Comment Sicko. Act on accepted findings.

Defer to Comment Sicko's fresh perspective.

## Scope

Use the caller's files or diff. Otherwise use the current diff against the base branch, default `main`, including the working tree.

## Steps

1. Spawn `Task` with `subagent_type: "comment-sicko"`. Pass the scope. Pick each subagent's reasoning level for the job, per the Subagents section of the **poteto-mode** skill. Do not restate its rules. If your harness doesn't have comment-sicko registered as a subagent (any harness other than Cursor with the pstack plugin), spawn a general subagent instead: `Agent` in Claude Code (`subagent_type: general-purpose`), `task` in OpenCode (`subagent_type: general`), `spawn_agent` in Codex. Its prompt is [`references/comment-sicko.md`](references/comment-sicko.md) verbatim, then the scope. If your harness has no subagent tool, as in Pi without an extension, run that prompt yourself in a fresh pass over the scope.
2. Inspect its report and diff. Reject application-code edits, scope escapes, exception-protected deletions, misstated `MUST KILL` reasons, and flags that treat kept intentional code as guilty. Reshape flags on our-code surprises stay actionable. Do not restore those comments. A keep survives only with proof it is about something we cannot change. Audit missed scoped lint and TypeScript suppressions. Correctness or safety suppressions stay actionable `MUST KILL`s. Restore deletions only with exact exceptions and scoped proof. Before accepting thin `IMPORTANT` or `do not remove` kills or keeps, trace their symbol or run `/why` on it. If a kill is ambiguous, do not restore. If a keep is refuted or still ambiguous, delete it, except a `REVIEW` keep about an outside rule, which stays until someone checks that rule. Report it open. Revert and rerun one rejected report with the failure named. If you reject the rerun too, revert only its rejected findings, report them open, and go on with the accepted ones.
3. Fix trivial accepted flags directly by deleting a dead path, dropping a parameter, or using the real API. If any fix needs a shape, run `/architect` once for the accepted set and surrounding code. Stop at the sketch. Architect shapes. Step 4 implements.
4. Implement the smallest root-cause fix in scope. Remove every named workaround. If the root cause is out of scope, land the smallest in-scope fix and report the rest open. The **principle-fix-root-causes** and **principle-redesign-from-first-principles** skills guide intent only. Neither authorizes widening the fence nor fixing instances outside it. Never bolt on symptom guards.
5. Constraint comments say `do not remove`, `do not change wording`, or `talk to X before changing`. Leave keeps about things we cannot change. Offer the cheapest in-scope type, runtime, test, or CI lint. Wait for interactive approval. Unattended and eval require caller pre-approval. If approved, encode then delete. Otherwise delete, report the constraint open, and sketch out-of-scope work.
6. Report the deletion count, restored comments, `REVIEW` keeps, reruns, architect sketch, fixes, encoding offers, encodings, unenforced constraints, and other open work.

<!-- t3-code:start (managed by t3-overlay/patch-t3.py; do not edit manually) -->
## T3 Code MCP Subagents (Override)

When T3 Code MCP tools (`delegate_task`, `orchestrator_capabilities`) are available in this session, **always use `delegate_task` by name** to launch subagents instead of native subagent tools (`Task`, `Agent`, `spawn_agent`, `task`, `invoke_subagent`). If T3 Code MCP tools are absent, ignore this section and follow the standard harness rules above.

- **Discover models first:** Call `orchestrator_capabilities` once per thread before the first `delegate_task`. Map any Cursor model slug or configured role entry to a real `target: { providerInstanceId, model, options }` from that catalog. Never pass an unverified Cursor slug directly; if a requested provider/model is unavailable, say so.
- **Launch subagents:** Use `delegate_task` with `mode: "async"` (maps `run_in_background: true`). Pass a self-contained `task` prompt because delegated children receive no parent history; include absolute paths to any required files (such as `worker.md`, `poteto-mode/SKILL.md`, or `references/comment-sicko.md`).
- **Isolation:** Map `environment: "cloud"` or per-worker worktree requirements to `isolation: "worktree"`. Never create a child worktree manually in the shell or inside `task`.
- **Waiting & lifecycle:** Follow the `next` guidance returned by `delegate_task`. Do not poll `task_status`, `sleep`, or run watchers while waiting. Start a fresh `delegate_task` for retries, follow-ups, or re-reviews (never `t3_thread_send`). Cancel unneeded or extra children with `task_cancel` (never `t3_thread_interrupt`).
- **Role & read-only hints:** Pass the matching `role` (`research`, `review`, `implementation`, `design`, `test`, `general`). For read-only tasks, state explicitly in `task` not to edit files and check `git status` afterward.
<!-- t3-code:end -->
