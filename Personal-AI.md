# Personal AI for the Azeroth character sheet

This optional feature uses your own OpenAI or xAI API account. You pay the provider for requests. You can keep playing with assistance off. Your GM does not need your key.

## One-time setup

1. Join the campaign from the [GitHub character sheet](https://justno11.github.io/stuff/wowdnd.html). In Play open Campaign → Companion. Leave assistance Off during setup.
2. Choose OpenAI or xAI. Use a dedicated provider key from [OpenAI](https://platform.openai.com/api-keys) or [xAI](https://console.x.ai/). Check billing and model access before enabling. Keep the API key out of the sheet, repository and messages.
3. Open [Cloudflare Workers](https://dash.cloudflare.com/) in your own account. Create a Worker using the Hello World starter. Open Edit code, replace its contents with the complete [personal-companion.mjs](https://raw.githubusercontent.com/justno11/stuff/main/personal-companion.mjs) file and deploy. Use your own Worker only. You do not need a custom domain.
4. In the sheet, click **Generate pairing code** once. Copy the selected value and save it privately in a password manager. It begins with pair_ and authorizes paid requests. Anyone who obtains it can use your Worker. Do not share it with other players.
5. In your Worker, open Settings → Variables and Secrets. Add these three values and deploy the changes. See [Cloudflare’s secrets guide](https://developers.cloudflare.com/workers/configuration/secrets/).

| Name | Type | Value |
|---|---|---|
| PROVIDER | Text | openai or xai, lowercase |
| PROVIDER_KEY | Secret | Your provider API key |
| PAIR_SECRET | Secret | Your private pairing code |

6. Copy the Worker's production HTTPS address, such as https://my-companion.my-account.workers.dev, into the sheet. Leave off any path. The pairing code field should still be filled. On later visits paste your saved pairing code. Generating another code requires updating PAIR_SECRET too.
7. Review latest request, check consent, then choose **On request**. Click **Suggest for latest scene** for one billable request. The profile is limited to name, species, class, subclass, level and HP. Focus is included. Personality and companion notes require the extra checkbox. Only the latest player-visible scene is sent. The request passes through your Worker to the selected provider. Cloudflare and the provider process that data. No portraits, full sheet, host login or other players’ suggestions are sent.
8. For **Automatic**, switch Off first, re-enter the pairing code and consent, then choose Automatic and confirm. This sends new individual scenes while connected with the tab visible. It skips backlog, reconnect catch-up and bursts. For a skipped scene use On request. Requests are spaced at least five seconds apart. The sheet caps attempts at 20 per page load, including errors. These are convenience limits, not a guaranteed spending cap. Worker throttling is per running instance. Set provider limits where available.

## Privacy and troubleshooting

- Off clears the temporary connection and displayed answer. Previously submitted requests can still be billed. A reload, session change or character switch requires reconnecting personal AI. The sheet does not store the pairing code in character data. Your browser or password manager may offer to save it.
- Keep the pairing code private like a password. Replace PAIR_SECRET to revoke access. Rotate the provider key if exposed. Delete the Worker when no longer needed. Avoid request logging and never put credentials in source code.
- If an answer fails, check the production address, provider selection, key, credits, model availability and pairing secret. There is no automatic paid retry. A failed automatic call turns assistance off. Narration continues independently.
- The model receives no tools. Treat its suggestions as ideas. The GM adjudicates, players choose, and dice stay physical.
