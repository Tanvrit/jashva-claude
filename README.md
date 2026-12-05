# Jashva for Claude

Create an editable wedding invitation card, draft marriage biodata, or check the ceremony schedule and dress code on a shared Jashva invitation. This repository contains connector configuration and documentation, not Jashva’s app or server source.

[Try a wedding invitation prompt and find setup instructions for your assistant](https://jashva.com/ai-invitations/).

## Install in Claude Code

```text
/plugin marketplace add Tanvrit/jashva-claude
/plugin install jashva-preview@tanvrit-jashva
```

See [plugin documentation](plugins/jashva-preview/README.md) for capabilities, privacy and support. The public MCP endpoint is https://mcp.jashva.com/v2/public/mcp. It handles only preview and document creation.

## Directory status

- The Claude plugin is published. Open the [Jashva plugin listing](https://claude.ai/plugins/id/005e7ca5-4555-488d-a0c4-171fe73c61e1%40anthropic-plugin-directory) to add it.
- The separate MCP connector submission remains in Anthropic review as of 5 December 2026. See the [onboarding record](docs/ONBOARDING.md) for verification details.

Claude tracks main and scans each new release. A passing version can still require human review. Each automated release records its source in release.json and a matching v1.1.x tag.

## License

The standalone plugin configuration and documentation use MIT. Jashva’s app, server, hosted service and trademarks are not relicensed. The bundled icon identifies Jashva; no trademark rights are granted.
