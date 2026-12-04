# Jashva for Claude

Create editable invitation cards and biodata, or read the schedule from a shared Jashva invitation. This repository contains connector configuration and documentation, not Jashva’s app or server source.

## Install in Claude Code

```text
/plugin marketplace add Tanvrit/jashva-claude
/plugin install jashva-preview@tanvrit-jashva
```

See [plugin documentation](plugins/jashva-preview/README.md) for capabilities, privacy and support. The public MCP endpoint is https://mcp.jashva.com/v2/public/mcp. It handles only preview and document creation.

## Directory status

[Install Jashva in Claude](https://claude.ai/plugins/id/005e7ca5-4555-488d-a0c4-171fe73c61e1%40anthropic-plugin-directory). Claude tracks the plugin on main, scans new versions, and can refer a passing version for human review. Each release records its source commit in release.json and has a matching v1.1.x tag.

## License

The standalone plugin configuration and documentation use MIT. Jashva’s app, server, hosted service and trademarks are not relicensed. The bundled icon identifies Jashva; no trademark rights are granted.
