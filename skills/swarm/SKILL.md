---
name: swarm
description: "Fan out N parallel workers, drain them, and return one report. Use for /swarm, 'swarm this', or parallel coverage, races, gauntlets, and exploration."
disable-model-invocation: true
---

# Swarm

## Start

Open a todolist with one entry per phase before launching anything.

1. Frame
2. Fan out
3. Aggregate
4. Report

## Phase A: Frame

1. State the done predicate and the artifact or report the swarm must return.
2. Choose the shape. Partition into slices, race N workers on identical briefs, or mix both. For a race or mixed shape, declare `first pass`, `rank all`, or `best-of` before spawning.
3. Pick the worker model from the `swarm workers` line in the pstack settings file (`~/.cursor/rules/pstack-models.mdc` in Cursor, `~/.claude/rules/pstack-models.md` in Claude Code, `~/.agents/pstack-models.md` in other harnesses). If the file or that line is missing, use `claude-opus-5-5-high-fast`. For `auto` or `inherit-parent`, omit `model` so the workers run on the parent model. If your subagent tool rejects a slug, use the default and say so. If it rejects the default, use the closest valid slug of the same family from its error message or your harness's model list. For a model race, name each arm's model up front. Pick each subagent's reasoning level for the job, per the Subagents section of the **poteto-mode** skill.
4. Give each worker its own writable output when it writes. When workers verify or measure commits, each brief names the exact SHAs. A measurement brief also names the method (sample count, what one sample is, order). The worker records both in its result.

## Phase B: Fan out

Spawn all N workers in one message with `subagent_type: generalPurpose`, `environment: "cloud"`, `run_in_background: true`, and the step 3 model, left unset for `auto` or `inherit-parent`. Use `environment: "local"` only when the worker needs access to something on the user's computer.

When a worker must start from a non-default pushed branch, pass `cloud_base_branch`.

**Other harnesses.** These parameters belong to Cursor's `Task` tool, and `environment: "cloud"` runs a Cursor cloud agent. In another harness, use its subagent tool: `Agent` in Claude Code (`subagent_type: general-purpose`), `task` in OpenCode (`subagent_type: general`), `spawn_agent` in Codex. Workers run locally there, so give each one its own worktree or output path. Keep the brief and the model. Drop parameters your tool doesn't have. If your harness has no subagent tool, as in Pi without an extension, run the workers yourself, one after another.

Every brief stands alone. Include the goal, scope, exact slice or race arm, how to verify, and what to report. Reports use `PASS`, `ISSUES`, or `BLOCKED` with evidence. A worker that can prove a defect reports `ISSUES` and lists every issue it can prove, not only the first.

If a worker drops out, proceed with N-1 and note it.

## Phase C: Aggregate

Read the terminal results. Drop a result that does not record the SHAs and method its brief names, and respawn that worker once. After a second miss, record a gap. A gap does not count as a pass. For coverage, every required slice needs a result. For a race, apply the selection rule declared up front. Use first pass, rank all, or best-of. Do not paste raw worker dumps.

## Phase D: Report

Return one consolidated in-chat report with a result table, issue one-liners, gaps or dropouts, and the race rule when used.

<!-- t3-code:start (managed by t3-overlay/patch-t3.py; do not edit manually) -->
## T3 Code MCP Subagents (Override)

When T3 Code MCP tools (`delegate_task`, `orchestrator_capabilities`) are available in this session, **always use `delegate_task` by name** to launch subagents instead of native subagent tools (`Task`, `Agent`, `spawn_agent`, `task`, `invoke_subagent`). If T3 Code MCP tools are absent, ignore this section and follow the standard harness rules above.

- **Discover models first:** Call `orchestrator_capabilities` once per thread before the first `delegate_task`. Map any Cursor model slug or configured role entry to a real `target: { providerInstanceId, model, options }` from that catalog. Never pass an unverified Cursor slug directly; if a requested provider/model is unavailable, say so.
- **Launch subagents:** Use `delegate_task` with `mode: "async"` (maps `run_in_background: true`). Pass a self-contained `task` prompt because delegated children receive no parent history; include absolute paths to any required files (such as `worker.md`, `poteto-mode/SKILL.md`, or `references/comment-sicko.md`).
- **Isolation:** Map `environment: "cloud"` or per-worker worktree requirements to `isolation: "worktree"`. Never create a child worktree manually in the shell or inside `task`.
- **Waiting & lifecycle:** Follow the `next` guidance returned by `delegate_task`. Do not poll `task_status`, `sleep`, or run watchers while waiting. Start a fresh `delegate_task` for retries, follow-ups, or re-reviews (never `t3_thread_send`). Cancel unneeded or extra children with `task_cancel` (never `t3_thread_interrupt`).
- **Role & read-only hints:** Pass the matching `role` (`research`, `review`, `implementation`, `design`, `test`, `general`). For read-only tasks, state explicitly in `task` not to edit files and check `git status` afterward.
<!-- t3-code:end -->
