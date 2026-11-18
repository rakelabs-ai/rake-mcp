# Rake

Write and debug firmware with exact chip data.

On hardware, almost right does not work. Rake gives your AI assistant a firmware engineer's superpowers.

- Know the chip: exact details for 935 microcontrollers from ST, Nordic, Espressif, Raspberry Pi, Microchip, NXP and TI.
- Read a crash: turns a fault, a panic or a raw dump from the board into what went wrong and what to check next.
- Get it right before you flash: timing worked out from your clock, and code and configuration checked against your part, with Zephyr, FreeRTOS and ESP-IDF covered.
- Work like an engineer: what to measure first when a board hangs, resets or goes silent, and the order that keeps a bring-up on track.

Read-only, and every lookup names its source. Free with a Rake account.

Rake reaches your assistant as a hosted [Model Context Protocol](https://modelcontextprotocol.io) server. This repository holds no part of it. It holds the small files that point an assistant at it.

## Server address

```text
https://mcp.rakelabs.ai/mcp
```

## Connect an assistant

### Claude

In Claude on the web or in the desktop app, open **Plugins** and search for Rake. To add it by hand instead, choose **Add**, then **Add custom connector**, enter a name and the server address, and under **Authentication** choose **Sign in when needed**.

### Claude Code

```bash
claude mcp add --transport http rake-mcp https://mcp.rakelabs.ai/mcp
```

Then choose `rake-mcp` in `/mcp` and sign in.

### Codex

```bash
codex mcp add rake-mcp --url https://mcp.rakelabs.ai/mcp
```

Codex opens the sign-in page in your browser while it adds the server.

### Cursor

[Add to Cursor](cursor://anysphere.cursor-deeplink/mcp/install?name=rake-mcp&config=eyJ1cmwiOiJodHRwczovL21jcC5yYWtlbGFicy5haS9tY3AifQ==) opens Cursor with the server filled in. Cursor then shows the server as **Needs authentication**: choose it to sign in.

### Gemini CLI

```bash
gemini extensions install https://github.com/rakelabs-ai/rake-mcp
```

### VS Code

Run **MCP: Add Server** from the Command Palette, choose **HTTP**, and enter the server address.

### Other assistants

Any MCP client that supports remote servers over Streamable HTTP and OAuth can use the address above. No headers or keys are needed.

## Rake account

Every tool needs a Rake account. It is free, with no card and no password.

Your assistant asks you to sign in when it connects or the first time it calls a tool. A page on rakelabs.ai opens and names the assistant that is asking. You enter your email address and type the code that Rake mails you, or use GitHub or Google where the page offers them. If you have no account yet, this creates it.

Signing in tells the server one thing: that the caller has a Rake account. The assistant gets no access to the account, your email or your plan. A sign-in lasts ninety days.

This is Rake inside your assistant. On your own machine, [Rake](https://www.rakelabs.ai) builds, flashes and debugs firmware on your board.

## Not a certified tool

The server is a reference for an assistant and for you, not a certified tool. A vendor's file can be wrong, a computed value holds for the clock and the conditions you gave, and working practice is an opinion. Check anything safety-relevant against the reference manual and the standard that apply to your product.

## More

- Documentation: [rakelabs.ai/docs/firmware-mcp](https://www.rakelabs.ai/docs/firmware-mcp)
- What the server receives and records: [Data Handling](https://www.rakelabs.ai/docs/data-handling#rake-mcp)
- Privacy: [rakelabs.ai/privacy](https://www.rakelabs.ai/privacy)
- Support: [support@rakelabs.ai](mailto:support@rakelabs.ai)

## Licence

The files in this repository are under the MIT licence. The server and its data are a service of Rake Labs, under the [terms](https://www.rakelabs.ai/terms) of rakelabs.ai.
