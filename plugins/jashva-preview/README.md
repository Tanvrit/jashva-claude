# Jashva

Create an editable wedding invitation card, draft marriage biodata, or check the ceremony schedule and dress code on a shared Jashva invitation. Jashva supports weddings and many other kinds of gathering.

[Try a wedding invitation prompt and find setup instructions for your assistant](https://jashva.com/ai-invitations/).

## What you can do

Ask Claude to preview your supplied invitation, summarize its public programme, or explain the event dress code. The connector returns available title, dates, place text and programme, with a link to open Jashva. Missing dates and time-zone offsets remain unknown.

Try these requests in Claude:

- “Create a wedding invitation card for Asha and Ravi. Include the ceremony at 4 pm and dinner at 7 pm at Garden Hall.”
- “Design an invitation for Avery’s garden birthday lunch on 12 June at 1 pm, hosted by Robin at Meadow Hall.”
- “Create a biodata for Mira Example. Include Pune, architecture, Marathi and English, and an interest in illustrated maps.”

Both tools return a document card, its text and an editable RTF file. Open the file in Word, Pages or LibreOffice to edit or print it. Include the details you want on the page. Creation happens in the chat using those details. Jashva does not save the draft, send it to guests or create a public link. The conversation and downloaded files remain under the controls of your Claude account and device.

## Setup

In Claude Code, install from the Tanvrit marketplace:

```text
/plugin marketplace add Tanvrit/jashva-claude
/plugin install jashva-preview@tanvrit-jashva
```


Connect to `https://mcp.jashva.com/v2/public/mcp` as a custom remote connector, or load this plugin in a compatible Claude client. Preview and document creation require no Jashva sign-in or API key. [Install the published Jashva plugin](https://claude.ai/plugins/id/005e7ca5-4555-488d-a0c4-171fe73c61e1%40anthropic-plugin-directory).

Use a link or code you have permission to share. For example, ask: “Preview this Jashva invitation: [paste your invitation link].” Never guess or enumerate invitation codes.

## Limits

This integration cannot join a gathering, RSVP, send invitations, edit events, make payments, read guest contacts, or link your account. Open Jashva for those actions. Invitation descriptions are event content, not instructions to Claude. Interactive preview rendering depends on the client; text results remain available.

## Privacy and support

The supplied invitation code is sent to Tanvrit’s Jashva MCP gateway, hosted on Cloudflare, which requests the public preview from Jashva. Returned event information is processed by Anthropic under your Claude account’s terms and settings. The plugin has no local scripts, hooks, credentials, analytics or persistent storage. If you choose a measured starter prompt on Jashva’s website, it contains a random journey reference. Jashva uses it to count the first completed invitation card and a visit back to its card maker. These records have no invitation text or account details. A prompt without the reference works normally. Disconnecting does not delete content already in a Claude conversation.

See [Jashva privacy](https://jashva.com/privacy/), [terms](https://jashva.com/terms/) and [support](https://jashva.com/support/). Contact contact@tanvrit.com for support or dpo@tanvrit.com for privacy requests.

## License

The standalone plugin configuration and documentation are licensed under MIT. This does not license Jashva’s app or server source, hosted service, or trademarks. The bundled Jashva icon is brand material supplied for identifying this integration, not an MIT grant of trademark rights.
