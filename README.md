# Codex CLI `config.toml` demo

This repo contains the files and four configuration mistakes shown in the Shipped Tonight video about Codex CLI project settings. The demo uses a Python MCP server to count the words in a sample meeting note.

Video: https://youtu.be/pLdVOGcYdnM

## Files

- [config.example.toml](config.example.toml) — Example project configuration with a local MCP server.
- [wordcount_mcp.py](wordcount_mcp.py) — MCP server with a `count_words` tool.
- [notes.md](notes.md) — The 24-word sample used in the demo.
- [mistakes/1-extreme-effort.toml](mistakes/1-extreme-effort.toml) — Unsupported reasoning effort.
- [mistakes/2-misspelled-keys.toml](mistakes/2-misspelled-keys.toml) — Two misspelled settings.
- [mistakes/3-untrusted-folder.md](mistakes/3-untrusted-folder.md) — What happened when the same config was placed in an untrusted project.
- [mistakes/4-mcp-typo.toml](mistakes/4-mcp-typo.toml) — Misspelled MCP command key.

## Use the example

1. Copy `config.example.toml` to `.codex/config.toml` in a trusted project.
2. Replace `/absolute/path/to/wordcount_mcp.py` with the absolute path to `wordcount_mcp.py`.
3. To try the tool with `codex exec`, uncomment the two lines under the approval comment if you trust the tool. From this repo, run `codex exec "Use the wordcount MCP tool to count the words in notes.md."`

## Check what loaded

Run `codex exec "Reply with the single word OK."` and look for the `approval:`, `sandbox:`, and `reasoning effort:` lines in the header. These show the effective settings for that run. In the interactive CLI, enter `/status` and open the **Configuration** tab to see the model, reasoning effort, provider, and permissions.

## What happened in the recording

1. **Unsupported reasoning effort.** The header showed `reasoning effort: extreme`, then the request failed with HTTP 400.

   ```text
   Invalid value: 'extreme'. Supported values are: 'none', 'minimal', 'low', 'medium', 'high', 'xhigh', and 'max'.
   ```

   `codex doctor` still reported `✓ config loaded` and `config.toml parse ok`. Changing the effort to `high` let the request complete.

2. **Misspelled settings.** Codex returned `OK` and printed this warning after the turn had already started, followed by the names `approval_polcy` and `model_reasoning_efort`.

   ```text
   Codex is ignoring 2 unrecognized configuration settings
   ```

   The header showed the user config's `on-request` approval policy and `medium` reasoning effort. The correctly spelled `sandbox_mode` applied `read-only`.

3. **Untrusted project.** Codex skipped the same project config in an untrusted folder and printed this warning.

   ```text
   warning: Untrusted project-local configuration is disabled. Run codex exec --trust ...
   ```

   The header still showed `sandbox: read-only`, the default for the untrusted project. `codex exec --trust` saves trust for the project, including allowing its configured MCP commands to run outside the sandbox.

4. **Misspelled MCP command key.** With `comand` in place of `command`, `codex exec` stopped with this error.

   ```text
   Error loading config.toml: invalid transport in mcp_servers.wordcount
   ```

   `codex doctor` reported `✗ config  config could not be loaded` and `error invalid data`. After the spelling was fixed, the server started, but the tool call was cancelled.

   ```text
   MCP tool call cancelled: interactive approval is unavailable in exec mode
   ```

   Setting `approval_mode = "approve"` under `[mcp_servers.wordcount.tools.count_words]` produced `mcp: wordcount/count_words (completed)` and the tool returned `24`.

## Limits

The video was recorded on December 22, 2026, on one MacBook Air M2 using Codex CLI 0.179.0, with one recorded run per case. Supported reasoning effort levels depend on the model.

Made for the Shipped Tonight YouTube channel. Code and files written by Codex.
