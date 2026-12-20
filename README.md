# Rake for agents

Run firmware on a board you haven’t built yet.

Rake turns your PCB design into a simulated board so your coding agent can run your firmware, find bugs and test fixes.

## Connect

Sign in with a free Rake account when prompted.

**Claude Code**

```sh
claude mcp add --transport http rake-mcp https://mcp.rakelabs.ai/mcp
```

**Codex**

```sh
codex mcp add rake-mcp --url https://mcp.rakelabs.ai/mcp
```

**Antigravity**

```sh
agy plugin install https://github.com/rakelabs-ai/rake-mcp
```

The plugin includes the Rake MCP server connection and the `rake-debug` skill. Sign in when prompted, then try the sample below.

<details>
<summary>Gemini CLI</summary>

```sh
gemini extensions install https://github.com/rakelabs-ai/rake-mcp
```

</details>

[Cursor](https://www.rakelabs.ai/docs/firmware-mcp#cursor) · [VS Code](https://www.rakelabs.ai/docs/firmware-mcp#vs-code) · [Antigravity without the plugin](https://www.rakelabs.ai/docs/firmware-mcp#antigravity) · [Other agents](https://www.rakelabs.ai/docs/firmware-mcp#server-address)

## Try it

> Run the HardFault sample on an STM32F407 Discovery. Break at `HardFault_Handler`. Which address caused the fault?

[Documentation](https://www.rakelabs.ai/docs/firmware-mcp) · [More examples](examples/README.md) · [Debugging skill](skills/rake-debug/SKILL.md) · [Data handling](https://www.rakelabs.ai/docs/data-handling#rake-mcp)
