# Untrusted project folder

Codex 0.179.0 skipped the entire project config when the same file, `2-misspelled-keys.toml`, was copied to `.codex/config.toml` in an untrusted project. It printed this warning:

```text
warning: Untrusted project-local configuration is disabled. Run codex exec --trust ...
```

The header still showed `sandbox: read-only`, the default for the untrusted project. `codex exec --trust` saves trust for the project, including allowing its configured MCP commands to run outside the sandbox.
