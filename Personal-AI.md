# Character journal and host-managed assistance

Use the current Windows host with the updated character sheet. ChatGPT still publishes approved scenes through the existing tunnel. The AI settings here control player assistance only.

## Host

1. Between sessions open **Companion AI**. Leave it Off to use the journal without any AI charges.
2. Choose **OpenAI**, **LM Studio**, **Ollama** or **Custom local**. For OpenAI use a separate inference API key with model access. The app saves it using Windows DPAPI. Forget key removes the saved inference credential. Your tunnel key is managed separately.
3. Local servers must run on the host PC and provide an OpenAI-compatible /v1/chat/completions endpoint on 127.0.0.1. Start LM Studio's local server (normally port 1234), Ollama (11434), or a compatible unauthenticated loopback server. Load a chat model. Local requests do not include your OpenAI key.
4. **Test connection** reads /v1/models without generating text. Choose a chat model or type its exact ID. The list can include models incompatible with chat completions. A successful list does not verify generation.
5. Set an output token limit and the shared maximum requests per session. Start conservatively with 400 tokens and 10 requests. Enable automatic assistance and AI journal drafts separately if wanted. Save and start the session. No external inference is requested just by starting.
6. Share individual invite codes. The main screen counts attempts, including provider errors. One successful suggestion and one draft are allowed per player session per latest scene. Rejoining issues a new player session. A restart resets the shared budget. The request count is not a dollar limit. Input length, model, output and provider billing determine cost.

## Player

- Join from the GitHub sheet with an invite code or use the host’s local sheet. The legacy two-tab reader bridge supports narration only.
- **Play → Campaign → Journal** stores short excerpts of newly received narration by default. Initial history is skipped. You can turn logging off, log the latest scene, add reflections, edit entries, remove them and fill out your character identity. Entries show session start and scene. No player decision is inferred from an AI suggestion.
- **Companion** shows the host provider. Review the proposed request, select optional identity or history, and check consent. Choose **On request** and press **Suggest for latest scene**, or select **Automatic** if enabled. Automatic mode works for new individual scenes while the tab is visible. It skips replay, bursts and reconnect catch-up. Provider errors switch automatic mode back to manual.
- **Draft latest journal entry** uses only your character name and the latest published scene. With automatic mode and drafts checked, a scene can cost two requests. Drafts replace unedited excerpts. Review them for accuracy before confirming. Only confirmed or player-edited entries are eligible for optional history sharing. A draft is never treated as confirmed just because a model wrote it.
- **Off** stops future requests and clears temporary suggestions. Already submitted requests can still be billed. Changing characters or rejoining requires consent again. Export your character periodically. Journal, identity and roleplaying notes are stored in the character record in this browser and included with its JSON export. Save backups before changing browser, device or origin.

## Privacy and migration

The campaign host can see submitted information and processes it over unencrypted trusted LAN HTTP. Replies go only to the requesting session. The app does not store AI prompts or replies in the shared campaign database. The selected provider processes any data sent to it under its own privacy terms. Keep private secrets out of character fields. The host supplies only the latest published scene from its database. The AI has no tools or publication privileges.

Players need no Worker, pairing code or API key. Anyone who previously deployed a personal Worker can retire it separately. Updating the sheet does not delete third-party resources or revoke old keys.
