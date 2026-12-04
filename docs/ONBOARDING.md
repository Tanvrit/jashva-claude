# Directory onboarding evidence

## 2026-12-05

| Destination | Claude developer portal | Verified evidence |
| --- | --- | --- |
| Plugin directory | Published | The portal records the security scan, approval, and publication of v1.1.1 at [`b367f65`](https://github.com/Tanvrit/jashva-claude/commit/b367f65cb1a4f65fb892580362f3e50d268c9a39). The [public listing](https://claude.ai/plugins/id/005e7ca5-4555-488d-a0c4-171fe73c61e1%40anthropic-plugin-directory) shows Add and v1.1.1. |
| MCP connector directory | In review | The [connector review panel](https://claude.ai/directory/manage/jashva-preview?tab=feedback) says no action is required until the reviewer decides. The [submitted listing](https://claude.ai/directory/manage/jashva-preview) references the dedicated public gateway and this source repository. |

The live gateway at `https://mcp.jashva.com/v2/public/mcp` replied to MCP initialization and listed exactly `jashva_preview_invitation`, `jashva_create_invitation_card`, and `jashva_create_biodata`. OAuth protected-resource discovery on the public route returned HTTP 404. The gateway and plugin routing changes were merged in [server PR #331](https://github.com/Tanvrit/server/pull/331) and [plugin PR #3](https://github.com/Tanvrit/jashva-claude/pull/3). These checks cover the live transport and tool inventory. A successful preview of a shared invitation still requires a shareable fixture.

## 2026-12-03

- The Claude developer portal shows the [Jashva connector](https://claude.ai/directory/manage/jashva-preview) in review. It is the submission for three public tools. The separate plugin bundle had not been submitted at this checkpoint.
- The plugin source passed directory validation at `a2cfdce`. The five warnings describe listing metadata read by the directory and ignored by the local CLI. The portal also suggested moving the icon into `.claude-plugin/`.
- A live tool list showed three OAuth account tools had been enabled on the shared `/v2/mcp` endpoint. The separate `/v2/public/mcp` endpoint in [server PR #331](https://github.com/Tanvrit/server/pull/331) preserves public preview and document creation as a three-tool route. Verify the public URL and update the existing connector entry before submitting this plugin bundle.
- The portal requires a GitHub connection in the Claude organization that owns the connector. Validation of a public repository succeeds before this ownership check. The bundle also requires acceptance of the Software Directory Terms and Directory Policy.

## 2026-11-21

- Owner authorized MIT for standalone plugin files only. App and server source are excluded.
- Live public endpoint transport and discovery passed on 2026-11-20: one public-preview tool, account linking disabled. No real invitation lookup performed.
- Local plugin manifest and strict directory-profile checks passed after adding the license. These checks do not prove portal approval or runtime acceptance.
- Claude portal authentication succeeded, but the selected account cannot submit: the portal requires a paid plan.
- Invitation acceptance and actual screenshots await an intentionally shareable owner-supplied fixture. Never guess codes or use production unit-test placeholders.
- Website Claude privacy disclosure is prepared separately in English/Hindi, not yet published.
- No directory submission IDs or approval claims exist yet.

## Lessons

Default local validation can exit zero while reporting a directory-blocking missing license. Use the directory profile and keep portal validation separate. Do not replace genuine screenshots with synthetic results represented as live acceptance.

Marketplace strict validation initially rejected a missing description; the description was added before review.
