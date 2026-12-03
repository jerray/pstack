---
name: interrogate
description: "Use for \"interrogate\", \"adversarial review\", \"multi-model review\", \"challenge this\", \"stress test this code\", \"find blind spots\", or \"tear this apart\". Adversaries try to break a change or design, and only findings proven by a run survive."
disable-model-invocation: true
---

# Interrogate

Adversaries try to break a change or a design. A finding survives only when a run proves it. Report the findings. Do not apply fixes.

## Frame

The scope is what the user names. Otherwise it is the branch diff from its merge base with the base branch, through the working tree. State the intent with the **in-your-own-words** skill, from the user's message, the commits, and the PR description. Ask the user when the intent is unclear.

## Fan out

Run Phase A steps 3 and 4 and Phase B of the **arena** skill, with four changes. Read the `interrogate reviewers` line in place of `arena runners`. Copy the scope's uncommitted changes into each worktree. Spawn each adversary as a general-purpose subagent (`generalPurpose` in Cursor). In place of the arena task and rationale, give each adversary the scope, the intent, and this brief:

> Break this change. Prove each finding with a run against the real code, such as a failing test, a repro script, or command output that shows the wrong behavior. For a design or plan, run a prototype or probe the current tree. Keep repros in your own worktree. Report each finding with a title, the exact command, the output it printed, and the output the intent requires. Leave out anything you did not run. That covers style, naming, structure, and risks that need a future change to matter. No findings is a valid result.

## Verify

Verify each finding per arena Phase F by rerunning its command. Keep a finding when the output shows the failure and the failure breaks the intent. Drop the rest. Merge findings that share a root cause.

Skip arena Phases C, D, and E. Adversaries find different failures, so the verdict keeps every verified finding, not one adversary's list.

## Output

- **Intent**: the restatement.
- **Findings**: for each verified finding, the command, its output, how it breaks the intent, and the adversaries that found it. Say "no verified findings" when none survive.
- **Dropped**: for each adversary, the count of dropped findings and why.

<!-- t3-code:start (managed by t3-overlay/patch-t3.py; do not edit manually) -->
## T3 Code MCP Subagents (Override)

When T3 Code MCP tools (`delegate_task`, `orchestrator_capabilities`) are available in this session, **always use `delegate_task` by name** to launch subagents instead of native subagent tools (`Task`, `Agent`, `spawn_agent`, `task`, `invoke_subagent`). If T3 Code MCP tools are absent, ignore this section and follow the standard harness rules above.

- **Discover models first:** Call `orchestrator_capabilities` once per thread before the first `delegate_task`. Map any Cursor model slug or configured role entry to a real `target: { providerInstanceId, model, options }` from that catalog. Never pass an unverified Cursor slug directly; if a requested provider/model is unavailable, say so.
- **Launch subagents:** Use `delegate_task` with `mode: "async"` (maps `run_in_background: true`). Pass a self-contained `task` prompt because delegated children receive no parent history; include absolute paths to any required files (such as `worker.md`, `poteto-mode/SKILL.md`, or `references/comment-sicko.md`).
- **Isolation:** Map `environment: "cloud"` or per-worker worktree requirements to `isolation: "worktree"`. Never create a child worktree manually in the shell or inside `task`.
- **Waiting & lifecycle:** Follow the `next` guidance returned by `delegate_task`. Do not poll `task_status`, `sleep`, or run watchers while waiting. Start a fresh `delegate_task` for retries, follow-ups, or re-reviews (never `t3_thread_send`). Cancel unneeded or extra children with `task_cancel` (never `t3_thread_interrupt`).
- **Role & read-only hints:** Pass the matching `role` (`research`, `review`, `implementation`, `design`, `test`, `general`). For read-only tasks, state explicitly in `task` not to edit files and check `git status` afterward.
<!-- t3-code:end -->
