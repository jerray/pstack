## T3 Code MCP Model Detection (Override)

When T3 Code MCP tools (`orchestrator_capabilities`, `delegate_task`) are available in this session:

- **Step 1 (Detect available models):** Call `orchestrator_capabilities` (and use `search` if needed to find additional catalog models) as the primary source of available providers, models, and reasoning-effort options. Because T3 Code can delegate across providers via `delegate_task`, include models from all available providers in the detected set—not just the current session's provider.
- **Settings file:** Write to `~/.agents/pstack-models.md` (or `~/.claude/rules/pstack-models.md` if running Claude Code under T3 Code). Record real model identifiers from `orchestrator_capabilities` (and effort level where applicable) so `delegate_task` can map each role cleanly.
