# One agent or several, AI partners in co-op, and other BTD6 bots (2026-12-25)

What others do about three questions we face now, and what we should borrow. Ideas only, no code copied.

Trust marks:
- **[read]** - the raw text or source file was read on 2026-12-25.
- **[page]** - the page or paper was fetched, but through a tool that summarizes it. Good for the direction; check the number before leaning on it.
- **[reported]** - only a search snippet, or one author's words about somebody else's work.

While this was being written, commits d204f50 and a1f92f1 built one live player with loadable roles, plus `send` and `collect`. So Question 1 checks that design against the sources, and the other two list only what it does not have yet.

## Short answers

1. **One agent with loadable knowledge, for our size.** Every source says to start there. The split we already have (the main session does menus, records and research; the live player plays) is the kind they do recommend: two jobs that share almost no context. Bank, farmer, defender and teammate are roles of one player, not four agents.
2. **People want a partner they can predict, who leaves them something to do and does what it said.** A good score alone does not make a liked partner. Little talk is better than much: in the closest study, teams that could not talk at all scored highest.
3. **No BTD6 bot found plays co-op by its own judgment.** One active project (BetterBTD) reads the co-op screens, types a lobby code, sends cash and runs scripts beside a person. Three others tell users to stay out of co-op. What breaks bots is popups, moved menus and misread cash.

## Ideas to use, best first

1. **Agree on the job before round 1, and show it by acting.** One role, whose ground is whose, and what the first cash is for. Then be consistent. (Hanabi, Co-Overcooked, shared-kitchen study.)
2. **Never say "ok" without doing it.** An emoji that means yes should be sent when the action is verified, not when it is planned. The most useful complaint about PUBG Ally is an AI that agreed and then did nothing.
3. **Few emojis, mostly answers.** Five or six agreed meanings, no commentary, silence during hard rounds. Warn early about one thing the partner may have missed (camo, lead, first MOAB), then stop.
4. **Give up a spot, do not fight for it.** When a planned spot is taken in co-op, try a few near ones, then drop that tower from the plan and say so in the next look. Never assume that the partner built the same thing. (BetterBTD.)
5. **Aim, wait, look, then click, for the cash button.** BetterBTD moves to the button first, takes a new frame, checks that the partner, button and panel are unchanged and no popup or disconnect mark is there, and only then clicks. Rows move when players join or leave.
6. **Rate the partner, not only the win.** After each co-op game ask Jack three or four fixed questions and store them with the episode (list below).
7. **Test a role like a skill.** Same map, same difficulty, role text on and off, several runs each. Check too that each new block of knowledge earns its place: remove it and see if play gets worse.
8. **Popups belong in the co-op checklist.** Level-up, Insta Monkey, event and reconnect screens are a common reason bots got stuck, and some of them appear mid-round.

## Question 1 - one agent with skills, or several agents

### What the sources say

- **Anthropic, multi-agent guide (Jan 2026)** [page]: start with one agent; teams spent months on several agents and then matched them with a better prompt. Several agents use about 3 to 10 times the tokens. Three reasons to split: a subtask floods the context (over about 1,000 tokens of mostly irrelevant detail), real parallel work, or specialization (about 15 to 20+ tools, or behaviors that conflict). **Split by context, not by job title**: a planner, builder and tester chain loses information at each handoff. Good borders are independent research, clean interfaces and a checker that needs no history. https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them
- **Anthropic, research system** [page]: several agents beat one by 90.2% on broad research, at about 15 times the tokens of a chat. Poor fit when all agents need the same context or depend on each other in real time. https://www.anthropic.com/engineering/multi-agent-research-system
- **Anthropic, context engineering** [page]: recall drops as the context grows, so use the smallest set of useful tokens. Load a little up front and fetch the rest when needed; fetching costs time. https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- **Anthropic, Agent Skills** [page]: three levels - name and description always loaded, the body when it is relevant, linked files only when needed. Split a skill when parts are rarely used together. https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
- **Claude Code, subagents** [page]: use a subagent for noisy side work, tool limits or self-contained tasks; stay in the main conversation for back-and-forth and when latency matters. A subagent starts blank, but its file can name skills to load in full at the start. https://code.claude.com/docs/en/sub-agents
- **OpenAI, practical guide** [page]: get the most out of one agent first. One base prompt with variables covers many cases. Split when the prompt is full of if-then branches, or when tools overlap and better descriptions do not help; overlap matters more than count. https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/
- **OpenAI Agents SDK** [page]: a manager that calls specialists as tools, or a handoff where the specialist takes over. Routing by code is faster, cheaper and more predictable than routing by the model. https://openai.github.io/openai-agents-python/multi_agent/
- **LangChain** [page]: lists "skills" as its own pattern, one agent that loads knowledge and stays in control. For a repeated request: 5 model calls with skills or handoffs, 8 with subagents. Skills cost more tokens when one task needs many domains, since everything stays in one context. https://docs.langchain.com/oss/python/langchain/multi-agent
- **"When single-agent with skills replace multi-agent systems"** (arXiv 2601.04748) [page]: about 54% fewer tokens and 50% less latency at about equal accuracy on three benchmarks. Choosing stays above 90% up to about 20 skills, then falls; **skills that resemble each other hurt more than many skills** (one look-alike each: 7 to 30% worse). It does not work when agents need private information or true parallel work. Synthetic skills and older OpenAI models. https://arxiv.org/html/2601.04748v2

### How the right knowledge is chosen

- **By description**: say what it does and when to use it, third person, key words first, at most 1,024 characters; body under 500 lines; links one level deep [read]. https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
- **"When" only**: superpowers says not to summarize the steps in the description, because agents then follow the summary and skip the file [page]. https://github.com/obra/superpowers/blob/main/skills/writing-skills/SKILL.md
- **By code**: the program names the skills. The Agent SDK takes a list of allowed skills, and a prompt that starts with `/name` loads one for certain [read]. https://code.claude.com/docs/en/agent-sdk/skills
- **By similarity search**: Mindcraft picks examples for its Minecraft bots with embeddings, and by word overlap when there are none [page]. https://github.com/mindcraft-bots/mindcraft

### How it is tested

- Write the test first: run without the skill, note what fails, write three scenarios, add the least text that fixes them, compare with the baseline, repeat on every model used [read, best practices page].
- Test two things apart: is it picked, and is the result better. Anthropic's skill-creator uses about 20 questions, half of them near misses that should not trigger, three runs each, with part of the set held back [page]. https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md
- Superpowers: no skill without a failing test first; at least five runs per wording against a no-guidance control [page].
- About 20 cases are enough at the start, when effects are large; judge the end state, not each step [page, research system].

| Collection or framework | Stars | Last push | Note |
|---|---|---|---|
| [mattpocock/skills](https://github.com/mattpocock/skills) | 357,433 | 2026-12-23 | small skills grouped by kind of work [read] |
| [obra/superpowers](https://github.com/obra/superpowers) | 343,675 | 2026-12-24 | tests its skills with agents |
| [anthropics/skills](https://github.com/anthropics/skills) | 212,206 | 2026-12-22 | the reference format |
| [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | 46,796 | 2026-12-22 | mixes fixed steps and agents |
| [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | 31,566 | 2026-12-25 | manager and handoff patterns |
| [microsoft/autogen](https://github.com/microsoft/autogen) | 62,038 | 2026-11-12 | archived |

### What it means for us (our reading, not a source's)

- About 48,000 characters is roughly 12,000 tokens, with about a dozen orders and one role file today, four more planned. That is below every limit named above. **Size is not a reason to split the player.**
- The role is picked by code (`--role`), which is the predictable way. The advice on descriptions applies to the skills table that the main session reads, not to roles.
- Loading before the game fits a live player, because fetching mid-round costs seconds. For a role the question is what to leave out: a bank does not need every tower, a farmer needs the farm section in depth. Tower knowledge is half of the text, so look there first. No source says how much to cut; test it.
- Do not add a menu agent for its own sake. A subagent is worth it when menu pictures flood the main session, and then it returns only "in the lobby, hero picked" or the error.
- Keep one real difference between roles: allowed orders and what is read. Two roles that read alike are the look-alike problem.

## Question 2 - AI partners for humans

### What was found

- **Overcooked-AI** (Carroll 2019) [page]: agents trained with copies of themselves are strong with copies and weak with people, because they expect habits that people do not have. Adapting to the person is what helped. Repo HumanCompatibleAI/overcooked_ai: 1,052 stars, last push 2025-03-22. https://arxiv.org/abs/1910.05789
- **Hanabi, 29 players** (arXiv 2107.07630) [read]: same score with a rule-based and a learned partner, clear preference for the rule-based one. Players said they could predict it. Experts were hardest on the learned one. The authors ask for readable, predictable behavior and for filters against obvious mistakes. https://arxiv.org/abs/2107.07630
- **Hanabi, 241 players** (arXiv 2503.15516) [page]: score predicts liking only weakly (about 0.2 to 0.35). Moves that look plainly wrong cost the most. https://arxiv.org/html/2503.15516v1
- **Target game, 287 and 93 players** (arXiv 2503.00248) [page]: the AI that scored most for itself was liked least (chosen 20 to 23% of the time). Liked: one that leaves targets to the person and keeps both scores similar. It did not clearly cost the team points. https://arxiv.org/html/2503.00248v2
- **Shared kitchen with an LLM partner, 68 players** (arXiv 2409.08811) [page]: people had 11 preset message buttons. **No communication scored best, two-way talk worst.** Most sent less than one message per game. They judged the partner by what it did: consistent, logical, no double work. https://ar5iv.labs.arxiv.org/html/2409.08811
- **How much to say, 16 players** (arXiv 2412.06808) [page]: little talk fits easy tasks, more helps on hard ones if the model is good enough. The numbers in our copy contradict each other, so take only the direction. https://arxiv.org/html/2412.06808v2
- **Co-Overcooked, 40 players in teams of four** [read]: two people with two AIs (20.8) beat three people with one AI (11.7), and the authors' explanation is that each person took charge of one AI. In the one-minute planning phase 78% of role assignments in those teams were such pairs. https://escholarship.org/uc/item/39n1g8g6
- **PUBG Ally, beta June 2026** (KRAFTON, arXiv 2609.29837) [page]: a language model decides, a fast behavior tree moves and can overrule it to survive. Seen as a tool by 50%, a companion by 31.5%, a teammate by 18.5%. Liked: useful information at the right moment, finishing a multi-step request, remembering favorites from earlier matches. Disliked: weak fighting (2.58 of 5), saying ok and not doing it, talking in tense moments. About 1.6 s against 3.4 s answers decided a blind test more than model quality did. https://arxiv.org/html/2609.29837
- **Escape room, 24 people** (arXiv 2602.17864) [page]: a peer that posts hints raised workload and broke the flow; a facilitator who structured the start scored best. https://arxiv.org/html/2602.17864v1
- **Cicero in Diplomacy** (arXiv 2406.04643) [page]: it won by strategy, not by talk; in Cicero-only games the level of communication made no significant difference. https://arxiv.org/html/2406.04643
- **Minecraft, agents only** (MineCollab, arXiv 2504.17950) [page]: up to 15% worse when agents must talk through detailed plans; they undo each other's work and make things twice. No human partners tested. Repo mindcraft-bots/mindcraft: 6,153 stars, last push 2026-12-14. https://arxiv.org/html/2504.17950v1
- **Pings and emotes in League of Legends, 22 players** (arXiv 2502.17935) [page]: pings carry facts well but are missed, misread or used as blame. Emotes are rare and for big moments; answering one is a habit. Trust comes from actions. A lasting status may work better than a message that fades. https://arxiv.org/html/2502.17935v1
- **BTD6 players on Steam** [page]: emotes are the main way to talk. Example of a combined meaning: piggy bank plus a hero for "saving for that hero". Disliked: emote and cash request spam, thumbs-down, a partner who only farms. https://steamcommunity.com/app/960090/discussions/0/3417685728354503675 and https://steamcommunity.com/app/960090/discussions/0/4364628673432470010/

A study of an AI partner that talks **only** through emojis or pings: not found.

### Which role works (our reading)

A study that compares these roles: not found.

- **Supplier (bank, farmer)** is the safest start: small, easy to predict, leaves the game to Jack. Risk: strangers on Steam dislike pure farmers. Here Jack asked for it, so agree on what the cash is for and when it comes.
- **Follower (defender)** needs one clear owner per job or area. Doing the same job twice is the common failure.
- **Independent (teammate)** is the hardest: the most guessing about the other's plan. The sources support leaving it for last.

### How to measure a good partner

- **Scales exist**: 14 questions on cooperativity and 9 on teaming, tested with 409 people in three studies (arXiv 2604.24461) [page]. No short form was tested. https://arxiv.org/html/2604.24461
- **Reward is not enough**: agents can score high with almost no real reliance on each other (arXiv 2502.06976) [page]. https://arxiv.org/abs/2502.06976
- **For us, after each co-op game, 1 to 5** (our own wording, not a tested scale): I could tell what it would do next. It did what it said. It left me something to do. I would play with it again.
- **From the log**: cash sent each way, time from request to cash, towers refused or given up, leaks on its ground, emojis sent, and promises kept.

## Question 3 - other BTD6 bots and tools

| Repo | Stars | Last push | What it does |
|---|---|---|---|
| [ANRAR4/AutoBTD6](https://github.com/ANRAR4/AutoBTD6) | 54 | 2025-10-03 | replays recorded games, own digit reader |
| [linus-jansson/btd6farmer](https://github.com/linus-jansson/btd6farmer) | 33 | 2024-02-23, archived | runs a written plan, Tesseract |
| [JSpeleers/BloonsTD6Bot](https://github.com/JSpeleers/BloonsTD6Bot) | 24 | 2023-10-03 | Insta Monkey farming, given up by its author |
| [ZiyaoZh/BetterBTD](https://github.com/ZiyaoZh/BetterBTD) | 11 | 2026-12-23 | script tool with local remote control, **reads co-op screens** |
| [gavboi/btd6-farming](https://github.com/gavboi/btd6-farming) | 10 | 2024-08-02 | one map on repeat |
| [blinkywink/rrbtd6](https://github.com/blinkywink/rrbtd6) | 6 | 2026-12-25 | rebuilds the game in Rust, with notes on co-op rules |
| [trqlmao/btd6-bot](https://github.com/trqlmao/btd6-bot) | 1 | 2026-12-20 | reads game memory, has an MCP server, solo only |
| [corwinfontaine-creator/btd6-mcp](https://github.com/corwinfontaine-creator/btd6-mcp) | 0 | 2026-12-20 | a mod that lets Claude play |
| [CameronLyon/btd6_ai](https://github.com/CameronLyon/btd6_ai) | 0 | 2026-12-25 | learns by reinforcement, screen only |
| [kLamAHS/Master_Blooning_Device](https://github.com/kLamAHS/Master_Blooning_Device) | 0 | 2026-07-09 | search and learning, offline solo only |

All rows [read]: README, docs or issue list. Earlier notes: [2026-11-01-lessons-from-btd6-bots.md](../games/btd6/knowledge/2026-11-01-lessons-from-btd6-bots.md).

- **Joining by code** (BetterBTD [read], [remote control doc](https://github.com/ZiyaoZh/BetterBTD/blob/HEAD/docs/developer/robot-control-http-api.md)): one action fills the code field, letters and digits only, and does not submit; a second action presses start. Its "done" means that the field is filled, not that the code is right. One-step create and join actions are still placeholders. Its lobby has a **public** button beside **ready**: anything of ours that clicks in a lobby must never press it (rule 4).
- **Co-op cash** (BetterBTD [read]): the partner is known by the colored player badge, never by row number; no give button is trusted while a disconnect mark shows; the wallet is read after each press. Our `send_cash` reads names and checks wallets, but **takes the first row when no name is given**, which is wrong with three or four players.
- **Running beside a person** (BetterBTD [read]): five tries near a spot, then it yields that tower and skips its later upgrades. Unknown values are reported as unknown, and a frame older than 1.5 to 5 s is not used.
- **Bananas** (CameronLyon [read]): moves every 0.5 s with a small wiggle and goes farm to farm. Ours moves every 2 s. The 0.5 s is that author's choice, no measurement found. Worth timing against real losses before changing it. No other collecting by mouse turned up in the code searched.
- **Farming**: the repeat bots farm XP, Monkey Money or event rewards on one easy or short map (Dark Castle, Infernal). Not our purpose.
- **Reading the screen**: two equal reads before spending; the banana beside the cash read as an extra digit ($186 became 1867) [read]. AutoBTD6 misreads cash on Tree Stump, where the track entrance confuses it (user report in its issues) [read].
- **What broke**: button pictures out of date after each update (why JSpeleers stopped); map order moved by new maps; level-up, Insta Monkey and event popups; resolution other than 16:9 [read, READMEs and issues].

### Ninja Kiwi's rules and bans

- The Steam terms page of BTD6 itself (app 960090) says **last updated 4 March 2025** [page]. AGENTS.md and coop.md cite 5 April 2024, read from another Steam page (2876550), so the date needs a re-check. Autoplaying and botting are still prohibited; modified clients are tolerated in private solo and private co-op, but can still lead to segregation or suspension. https://store.steampowered.com/eula/960090_eula_0
- AutoBTD6, btd6-bot, btd6-mcp and Master_Blooning_Device warn that an account can be flagged or banned; AutoBTD6's author says it had not happened to him [read]. btd6-bot, CameronLyon and Master_Blooning_Device tell users to stay out of co-op, **stricter than our rule 4** [read].
- The [MultiUser mod](https://github.com/Sewer56/BloonsTD6.Mod.MultiUser) (several copies of the game, co-op with yourself; 4 stars, 2024-12-19) says it will likely get you put with flagged players [read].
- btd6-bot says volume and repetition stand out most, and stops on a flagged account [read]. That is its author's opinion.
- A first-hand report of a ban: not found (READMEs, and a search for "ban" words in the issues of five bot repos).

## Game facts to check in play

All from rrbtd6 ([co-op notes](https://github.com/blinkywink/rrbtd6/blob/HEAD/docs/dev/COOP.md) and code), whose author reads the game's own logic [reported]:
- One press sends a fifth of your cash, at least $100, or everything below $100. This agrees with our engine and would settle the $100 to $499 question in coop.md.
- **The emoji panel shows only emotes that the account has bought and switched on.** If so, the agent's account may have few or none, and it may not buy any (rule 3). Open the tab on that account first.
- A new emote replaces the one showing, each stays for a few seconds, and a player can be muted. So a missed emoji is normal; do not build on one being seen.
- Every player's Monkey Knowledge applies to all, except in CHIMPS. Hero XP is divided by the number of heroes. When a player leaves, the cash is split among the rest.

## Not read or not found

- Claude Code's own page on testing skill triggers was cut off. The end of several long papers was not read.
- Portal 2 gesture study, a CMU thesis on leading and following in Overcooked, NeurIPS 2026 "Who Takes the Lead?": seen only as search results, so not used above.
- bloonswiki.com and bloons.fandom.com were skipped, as asked.
- BetterBTD's docs mention an outside "Live Agent" that sends cash after a co-op script. Its code was not found.
