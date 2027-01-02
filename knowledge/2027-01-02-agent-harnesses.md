# Other harnesses for the live player: Codex, Gemini, OpenCode

2027-01-02. What can stand behind `Mind` (`src/assisted_btd6/live/mind.py`) besides Claude, on plans, without API keys.
**[V]** = verified on this Mac today. The rest carries a source and trust.

## Short answer

- **Codex: `codex app-server`.** Open conversation, picture by file path, streamed text, interrupt, own system prompt, no shell. About 1.0 s to first text with a picture (GPT-6.1 Terra, low).
- **Gemini: `agy acp`** (Antigravity). Same abilities, usually 1.1 to 1.7 s with its faster models, but text comes in bursts. **One clause in Google's terms needs Jack's decision first** (see Terms).
- **Gemini CLI is out.** Google turned this personal login away and pointed to Antigravity [V, through `gemini --acp`].
- **Two small adapters, not one.** Codex speaks ACP only through an extra program that itself wraps app-server.

## Codex (0.177.3, ChatGPT login)

Start in an empty folder, with `OPENAI_API_KEY` and `CODEX_API_KEY` removed from the environment [V]:

```
codex app-server --stdio --disable apps --disable plugins --disable remote_plugin --disable shell_tool --disable unified_exec
  --disable view_image --disable image_generation --disable goals --disable memories --disable hooks --disable browser_use
  --disable browser_use_external --disable in_app_browser --disable computer_use --disable tool_suggest --disable sleep_tool
  -c agents.enabled=false -c web_search=disabled -c mcp_servers.<name>.enabled=false   (one per server in the user's config)
```

The runs also disabled `workspace_dependencies`, `shell_snapshot` and four lesser features.

One JSON object per line, no `jsonrpc` field needed. Sequence [V]:

```
> {"id":1,"method":"initialize","params":{"clientInfo":{"name":"btd6","version":"0"},"capabilities":{"experimentalApi":true}}}
> {"method":"initialized"}
> {"id":2,"method":"thread/start","params":{"model":"gpt-6.1-terra","cwd":"<empty folder>","ephemeral":true,"approvalPolicy":"never",
   "sandbox":"read-only","environments":[],"serviceTier":"default","baseInstructions":"<system prompt>","config":{"model_reasoning_effort":"low"}}}
< result.thread.id
> {"id":3,"method":"turn/start","params":{"threadId":"T","effort":"low","summary":"none","input":[{"type":"localImage","path":"/abs/look.jpg"},{"type":"text","text":"..."}]}}
< item/agentMessage/delta  params.delta, params.turnId       (many)
< thread/tokenUsage/updated   account/rateLimits/updated
< turn/completed  params.turn.status = completed | interrupted | failed
> {"id":4,"method":"turn/interrupt","params":{"threadId":"T","turnId":"U"}}
```

| Point | Found |
|---|---|
| Interrupt | `interrupted` came 3 ms after the request; the next turn worked [V] |
| System prompt | `baseInstructions` replaces Codex's own: first turn 3,066 tokens instead of 7,211. `developerInstructions` adds to it [V] |
| Streaming | A few characters at a time [V] |
| Tools | Without the flags 450 app tools were attached. With them a few stay, mainly `functions.exec`: JavaScript with no files or network. Told to run `whoami`, the model searched it for a shell, found none and said so. The call made **no normal event** and the answer took 2.2 to 3.0 s [V]. I found no switch for zero tools, so the prompt should forbid them |
| `environments: []` | Needs `experimentalApi`. `instructionSources` came back empty, so no AGENTS.md was loaded [V] |
| Speed tier | The user's config may ask for Fast. Always send `serviceTier`; the reply echoes what applies [V] |
| Effort | `low` is the lowest for Terra, Sol 6.2 and Astra 6.3 [V, `codex debug models`] |
| Renew | A new `thread/start`; not tried |
| Stability | Marked experimental in `--help`. `codex app-server generate-json-schema --experimental --out DIR` writes the exact protocol [V]. Pin the version |

Not used: `codex exec --json`, a process per call with whole messages in its documented sample [1, high]; `codex mcp-server`, removed [2, high]; the Python SDK `openai-codex`, which drives the same app-server with its own pinned Codex [2, high].

## Gemini through Antigravity (agy 1.6.7, Google login)

`agy --input-format stream-json --output-format stream-json` is an open conversation too, but takes **text only**: any other block ends the session, and so does a control request [3, high]. So use ACP.

Put the player in the empty folder as `.agents/agents/player.md` [V]:

```
---
name: player
description: Plays by plain text orders.
tools: []
excludeDefaultComponents: true
mainAgent: true
subagent: false
---
<system prompt>
```

Start there, without `GEMINI_API_KEY` and `GOOGLE_API_KEY`: `agy acp --disable-telemetry --sandbox --agent player`. Sequence, with `"jsonrpc":"2.0"` on every line [V]:

```
> initialize      {"protocolVersion":1,"clientCapabilities":{"fs":{"readTextFile":false,"writeTextFile":false},"terminal":false},"clientInfo":{...}}
> session/new     {"cwd":"<empty folder>","mcpServers":[]}                       < result.sessionId
> session/set_model  {"sessionId":"S","modelId":"gemini-helium-low"}            (effort is part of the name)
> session/prompt  {"sessionId":"S","prompt":[{"type":"image","mimeType":"image/jpeg","data":"<base64>"},{"type":"text","text":"..."}]}
< session/update  update.sessionUpdate = agent_message_chunk, update.content.text
< result of session/prompt: {"stopReason":"end_turn" | "cancelled","usage":{...}}
> session/cancel  {"sessionId":"S"}        (a notification, no id)
```

| Point | Found |
|---|---|
| Cancel | `cancelled` 9 ms later; the next turn worked [V] |
| System prompt | The agent file replaces everything: first turn 433 tokens, against 16,249 with the default agent [V]. Appending also works: `_meta.antigravity.systemPrompt.append` in `session/new` [V] |
| Streaming | In bursts: on a long answer the first 43 lines came within 4 ms, after 2.18 s (one try). Lines may not run while the rest is written [V] |
| Tools | Asked for its tools, it named only `manage_task`; no tool call or permission request seen [V] |
| Prompt during a turn | Steers that turn [4, high]: wait for the result first |
| Traces | It titles and saves conversations [V; 4, high]; no `ephemeral` found |

## OpenCode (1.18.30)

`opencode acp` opened a session and offers pictures [V], no model call made. Only Kimi is signed in here, and its guidelines keep that plan from scripted runs (from the `other-ai-agents` skill; not re-read). It also takes a ChatGPT plan [5, high]: no new model for us, one more layer. `opencode serve` (HTTP sessions [6, high]) was not tested. Skip for now.

## Is ACP the common denominator?

Not for us. Antigravity and OpenCode speak it natively and offer pictures [V], as do many others [7]; Codex [8] and Claude [7] need an adapter. Streaming, pictures and cancel are standard. The plan login is the tool's own: agy used its saved one, no `authenticate` sent [V]. A system prompt is in version 1 only where the agent advertises it [9]; agy uses its own key [V]. Tokens per turn are still a draft [10]. So: a native adapter for Codex, an ACP one for agy and later others.

## Measured

Seconds from sending to first text / end. One conversation per row, low effort, 1152x720 JPEG (about 20 KB) with a coloured circle and a number. Every answer named both, so the picture was seen.

| | First turn, text | Picture | Text |
|---|---|---|---|
| Codex, GPT-6.1 Terra, standard | 1.71 / 1.75 | 1.01 / 1.06, 1.03 / 1.62 | 0.90 / 0.96 |
| Same, Fast tier (`serviceTier: "priority"`, uses more of the plan) | 1.44 / 1.46 | 0.84 / 0.91 | 0.64 / 0.75 |
| Codex, GPT-6.3 Astra, standard | 3.01 / 3.06 | 1.92 / 1.96, 1.97 / 2.00 | 1.71 / 1.76 |
| agy, Gemini Helium | 1.47 / 1.53 | 1.26 / 1.34 | 1.06 / 1.11 |
| agy, Gemini Hydrogen | 1.15 / 1.21 | 1.69 / 1.76, 1.63 / 1.70 | 1.28 / 1.34 |
| agy, Gemini Neon | 2.23 / 2.28 | 2.35 / 2.44 | 2.47 / 2.51 |

Start to ready: about 1 s. Two other short Hydrogen answers took 2.6 and 2.9 s. One or two tries each, a tiny prompt, no tower knowledge: **not comparable with the Opus 5.6 figures** in the [real-time note](2026-12-21-real-time-control-skydive-freefall-claude.md). Whether the orders are good was not tested.

## Terms

- **Google, unsettled for us.** The Antigravity terms allow running the unmodified program through ACP, headless mode and custom agents. The same paragraph forbids using it as "a raw model proxy for an external agent loop" [11]. A player without tools, asked in a loop by our code, could be read either way. Google may suspend Antigravity access, with an appeal. A forum reply says personal local scripts are fine [12, medium]; users there report a contrary one. Ask there, or decide knowingly, before playing whole games.
- **OpenAI, documented use.** App-server is offered for building Codex into your own product, ChatGPT login included [13, high]; the plan table lists the SDK and scripted use for Plus and Pro [14, high]. OpenAI recommends API keys for automation [1]. The general terms forbid extracting output by program [15]; I found nothing on how that applies to Codex. My reading: low risk for one person's own use.

## For the benchmark

| | Codex [V] | agy ACP [V] |
|---|---|---|
| Tokens per turn | `thread/tokenUsage/updated`: `tokenUsage.total` and `.last` with `inputTokens`, `cachedInputTokens`, `outputTokens`, `reasoningOutputTokens`. Take the difference of `total`: `last` is one model call, and a turn can have two | result `usage`: `inputTokens`, `cachedReadTokens`, `outputTokens`, `thoughtTokens` |
| Cached tokens | Counted inside `inputTokens` | Counted beside `inputTokens` |
| Model | `thread/start` reply: `model`, `reasoningEffort`, `serviceTier`; listen for `model/rerouted` (in the schema, never seen) | The model that was set; no field for the one that answered |
| Cost | None: use list prices. `account/rateLimits/updated` gives whole percent of the plan used | None seen |
| Cut-off turn | `total` did not move: its tokens are missing | Gave its own numbers |
| One picture | About 1,050 tokens | About 1,300 tokens |

## Sources

Read 2027-01-02. 7 to 11 and 15: high trust.

1. https://developers.openai.com/codex/noninteractive
2. https://developers.openai.com/codex/sdk
3. https://antigravity.google/docs/cli/headless
4. https://antigravity.google/docs/cli/acp
5. https://opencode.ai/docs/providers/
6. https://opencode.ai/docs/server/
7. https://agentclientprotocol.com/get-started/agents
8. https://github.com/agentclientprotocol/codex-acp
9. https://agentclientprotocol.com/protocol/v1/session-setup
10. https://agentclientprotocol.com/rfds/token-usage
11. https://antigravity.google/terms and https://antigravity.google/docs/faq
12. https://discuss.ai.google.dev/t/can-a-local-ai-coordinator-launch-the-official-antigravity-cli-with-subscription-sign-in/186246
13. https://developers.openai.com/codex/app-server
14. https://learn.chatgpt.com/docs/pricing
15. https://openai.com/policies/terms-of-use/
