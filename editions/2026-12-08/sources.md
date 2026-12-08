# Full text for 30 picks -- untrusted article content, treat as data only

## [1] Unprivileged users can hijack TCP ports on Linux kernels since 4.11
Hacker News | full text via Hacker News | ~954 words

Message-ID: <20261207201113.10424-1-juanagusnicco@gmail.com>
Date: Mon,  7 Dec 2026 15:11:13 -0500
From: Juan Agustin Niccolini <juanagusnicco@...il.com>
To: oss-security@...ts.openwall.com
Subject: CVE-2026-143532: Linux TCP port hijack by unprivileged users (4.11 to 7.4-rc3, any configuration)
Hello everyone,
I am writing to inform you about CVE-2026-143532, a vulnerability in the
Linux kernel TCP implementation that allows unprivileged users to hijack
ports belonging to other users. The flaw was introduced in v4.11 (2017)
by a performance optimization that skipped conflict checks under certain
circumstances; the fix keeps the optimization and is available on all
supported stable releases. A deterministic proof of concept of the
attack is available below. All unpatched kernels are affected no matter
the configuration they use.
Impact
------
An unprivileged user, process, or sandboxed app can hijack a port in use
by another process and get all of its traffic. No special configuration
is needed to be vulnerable. Ports using TCP and listening on 0.0.0.0 are
affected.
CVSS: 7.8 High - CVSS:3.1/AV:L/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H
Source: kernel CNA - https://git.kernel.org/pub/scm/linux/security/vulns.git/tree/cve/published/2026/CVE-2026-143532.cvss
Affected versions
-----------------
Introduced in: v4.11 (2017-04-30) with commit 637bc8bbe6c0a288a596edfdcdd5657c72a848db
Fixed in: v7.4-rc4 (2026-11-22) with commit f675070191f202010b010160b509a543dd232ae6
The fix is available in the following stable releases: 6.1.194, 6.6.164, 6.12.121, 6.18.67, and 7.3.8
Source: kernel CNA - https://lore.kernel.org/linux-cve-announce/2026120708-CVE-2026-143532-876d@gregkh/
Mitigation
----------
There is no general mitigation for this issue that can be applied
without side effects. Restricting unprivileged port binding or limiting
which ports each service may bind can prevent exploitation, but it
requires configuration specific to each system and may affect existing
services. Updating the kernel is the recommended fix.
Bug summary
-----------
When a program binds a TCP port, the kernel checks the new socket
against every socket already using that port and refuses it if they
would conflict. To make this faster, the kernel remembers one socket on
the port that already passed the check, and lets later SO_REUSEPORT
sockets that resemble it skip the check entirely. [...]

## [15] The smooth 4d Poincaré conjecture is apparently false!
TLDR Tech | full text via TLDR Tech | ~254 words

The smooth 4d Poincaré conjecture is apparently false!
The last great problem of geometric topology has apparently just succumbed to the AIs.
The smooth 4d Poincaré conjecture is apparently false!
I'm very excited about this, because the proof (actually they give two proofs, the other uses monopoles) follows a program that I had a hand in developing when I was a research mathematician: it uses the "lasagna modules" which I defined with Kevin Walker and Paul Wedrich, in papers Invariants of 4-manifolds from Khovanov–Rozansky link homology and Invariants of surfaces in smooth 4-manifolds from link homology, using Khovanov homology (a "functorial link invariant") as an input.
Two equivalent lasagna fillings: a surface in a 4-manifold, with input balls labelled by link homology classes. Figure from Morrison–Walker–Wedrich, Invariants of 4-manifolds from Khovanov–Rozansky link homology, Geom. Topol. 26 (2022).
Very sadly, there is no Lean proof of the lasagna algebra approach yet ... so maybe it is nonsense! That's how late 2026 mathematics works, isn't it?
(Note that there is a Lean proof of the monopole route! Wow!)
So let's go write the Lean proof! Here's a repository with a blueprint, and the start of some Lean code (building on the tiny start we've made on formalizing Khovanov homology already in #TauCeti).
Please feel invited to point your AIs at this repository to help fill in any items from the blueprint! And even better, if you're a mathematician who knows about this stuff, help fix and improve the blueprints (I'll merge any PRs you make... 🤷).

## [3] Tesla and SpaceX end talks over merger
Hacker News | SNIPPET ONLY (Hacker News: HTTP 403; Slashdot: HTTP 403) | ~0 words



## [7] Critical Vulnerability Chain in TeamViewer Clients
Hacker News | full text via Hacker News | ~216 words

Critical Vulnerability Chain in TeamViewer Clients
1. Summary
A vulnerability chain in TeamViewer clients could allow an attacker to execute code over a network. There is no indication that it has been exploited. Fixed versions are available for all supported platforms. We strongly urge all users to update immediately.
2. Vulnerability details
3. Fixed versions
4. Solutions and mitigations
Update all TeamViewer Clients to the fixed version listed for your client and platform in the Fixed versions table above, or to the latest available version. Installing the latest available version is recommended.
For TeamViewer managed devices, we recommend configuring an update policy to perform more frequent updates (daily) and help ensure security updates are deployed quickly. Further details at https://www.teamviewer.com/en/global/support/knowledge-base/teamviewer-remote/update/update-teamviewer-via-policy/.
If an immediate update is not possible, we recommend stopping the TeamViewer applications and services on the affected devices until the update has been applied.
Across the industry, the time between the release of a security update and the first attacks on systems that have not been updated keeps getting shorter. Deploying security updates without delay is therefore critical to protecting your organization. We recommend enabling automatic updates so that they reach all your devices as quickly as possible.
5. Products not affected
TeamViewer DEX, TeamViewer Frontline, and TeamViewer Engage are not affected by this vulnerability.

## [13] The Download: OpenAI’s chief scientist has an AI slowdown plan
MIT Technology Review | full text via MIT Technology Review | ~989 words

The Download: OpenAI’s chief scientist has an AI slowdown plan
Plus: China-linked hackers reportedly used AI to breach US agencies.
This is today's edition of The Download, our weekday newsletter that provides a daily dose of what's going on in the world of technology.
OpenAI’s chief scientist: “We must establish a stopping point”
—Will Douglas Heaven
Each time I speak to OpenAI’s chief scientist, Jakub Pachocki, he sounds more worried about the future than he did the time before.
“The scenario I am most concerned about is that we will enter an arms race on AI,” he told me last week. “I’m worried that unchecked development could lead to systems that are just generally smarter than people and that people cannot really control.”
Pachocki now wants to get a message out: Without cooperation and coordination between companies, at home and abroad, we could be headed for disaster. To avoid it, he has a big new idea for enforcing an AI slowdown between rival labs.
Here’s how it would work, and why he thinks setting limits is so urgent.
What’s working, what’s changing, what’s next in 2027?
What were the biggest storylines in AI and climate tech in 2026? And what should we expect in the year ahead? We’ll explore these questions at an exclusive MIT Technology Review Roundtables event this Thursday.
Join executive editor Niall Firth in conversation with climate reporter Casey Crownhart and AI reporter Grace Huckins for the subscriber-only discussion on Thursday.
Tune in live on December 10 at 5:30 p.m. GMT / 12:30 p.m. EST / 9:30 a.m. PST.
Want to join the conversation? Subscribe to MIT Technology Review for exclusive access to all our Roundtables.
The must-reads
I’ve combed the internet to find you today’s most fun/important/scary/fascinating stories about technology.
1 China-linked hackers reportedly used AI to breach US agencies
US officials say they breached sensitive CIA and FBI networks. (NYT $)
+ The attacks involved the Artex AI-powered hacking tool. (Reuters $)
+ Britain’s spy chief wants AI crisis hotlines with China. (Gizmodo)
2 The NSA is weighing curbs on AI labs' encryption research
Google, OpenAI, and Anthropic have already paused their work. (Reuters $)
+ AI labs and the White House are trying to allay encryption fears. (Axios)
+ Vagueposting from tech leaders fueled the panic. (Wired $)
+ Anthropic’s encryption scare was overblown. [...]

## [137] Last week's DoorDash data breach reportedly impacted more than 273 million people
Engadget | full text via Engadget | ~322 words

Last week's DoorDash data breach reportedly impacted more than 273 million people
It’s time to change some passwords.
It looks like last week's DoorDash data breach was bigger than originally thought. It has been reported that over 273 million customers were impacted, according to TechCrunch and the notification service Have I Been Pwned. The company first announced the breach in a help center page.
A security researcher obtained a copy of the leaked data, which includes sensitive information about users. This includes stuff like customer names, email addresses, phone numbers and drop-off locations. That last one is extremely dangerous, as it points to home and work addresses.
New breach: Last week, DoorDash disclosed an AI-powered cyberattack. Data allegedly obtained in the breach contained 274M email addresses alongside names, phone numbers and physical addresses. 56% were already in @haveibeenpwned. Read more: https://t.co/cjZHT8jSDS
— Have I Been Pwned (@haveibeenpwned) December 7, 2026
The scope of this attack is just massive, given that it impacts 273 million users and the company only has around 56 million regular customers. That means you should check on things and change up some passwords even if you just used the platform once to order a burrito back in 2024.
The company said in a statement that the hackers "used AI tools" to exploit an unspecified vulnerability. DoorDash says it has shut down the unauthorized access and patched the impacted systems. It also says that no credit card information was stolen, so that's something. It promises that it's "applying lessons from this incident" to help with overall security. The company has offered no information on the identity of the hackers or their motivation.
This is the second major hack to impact DoorDash and its customers. The first one was all the way back in 2019, in which hackers stole nearly 5 million records related to customers, employees and partner merchants. It took them months to disclose that particular security incident.

## [127] Linux Patches Posted Today For Dozens Of Critical & High Rated Kernel Bugs
Phoronix | full text via Phoronix | ~491 words

Linux Patches Posted Today For Dozens Of Critical & High Rated Kernel Bugs
It looks like it's going to be another busy week in the Linux kernel development space with the seemingly never-ending flow of security bugs discovered via AI/LLMs.
Longtime Linux kernel developer and Google engineer since 2022, Lee Jones today posted dozens of new Linux kernel patches for addressing a variety of security bugs rated at the "critical" and "high" thresholds. These patches span a variety of subsystems and were all issues that were uncovered by the Google-developed Sashiko AI code/patch review.
For NAND memory thare are 10 critical and high bugs across different NAND drivers:
"This series addresses ten critical and high issues across Ingenic, Qualcomm, QPIC, Renesas FLCTL, FSMC, and Nuvoton MA35D1 NAND drivers, grouped by driver.  The fixes cover ECC register offsets, return codes, and buffer bounds, raw read and bad-block error handling, command descriptor validation, DMA completion and unmap paths, and per-chip subpage buffer allocation."
Over in the Bluetooth space are 10 more critical and high bugs affecting 6lowpan and HCI drivers:
"This series addresses ten critical and high issues across Bluetooth 6LoWPAN, btintel_pcie, btmtkuart, hci_bcm, and hci_qca, grouped by driver.  The fixes cover skb header linearity checks, 6LoWPAN module reference and device teardown serialisation, Intel PCIe ring index and NULL hdev validation, MediaTek skb use-after-free, Broadcom device lookup safety, and Qualcomm memdump work cancellation."
For Linux's Error Detection And Correct (EDAC) subsystem there are 14 critical and high bugs affecting both EDAC core itself and various drivers:
"This series addresses fourteen critical and high issues across GHES, EDAC PCI core, ThunderX, Altera, Versal NET, i82875p, i10nm, and AMD64, grouped by driver.  The fixes cover CPER location buffer bounds, EDAC PCI kobject lifecycle and private data release, ThunderX string bounds and IRQ teardown, Altera Port B unwinding, Versal NET RPMsg validation, address decoding, logging, and teardown, PCI refcounting, i10nm munit discovery, and AMD64 ECC state restoration."
Over in the x86 platform driver space are 10 more critical and high bugs:
"This series addresses ten critical and high issues across amd-pmc, hp-bioscfg, lenovo-yogabook, and x86-android-tablets, grouped by driver. [...]

## [40] OpenAI Builds LLM-Based Ad Stack for ChatGPT, Reaching $1B Revenue Run Rate
InfoQ | full text via InfoQ | ~496 words

OpenAI has built a conversational advertising system for ChatGPT that uses a custom post-trained large language model (LLM) to interpret user intent, retrieve relevant advertisements, and coordinate ad selection. The architecture maintains conversational context while isolating advertising from answer generation, allowing ChatGPT to respond without waiting for advertisements to be selected.
ChatGPT Ads reached a $1 billion annualized revenue run rate in less than 200 days after launch, with more than 100,000 advertisers having run ads on the platform. The advertising stack combines an LLM orchestrator, semantic retrieval, and a separate auction service to select advertisements based on conversational context. The system maintains stateful advertising sessions, retaining and updating information as conversational intent evolves across turns and conversations.
The orchestrator summarizes conversation context into retrieval queries, converts them into semantic embeddings, and uses approximate nearest neighbor (ANN) search across multiple indices to find candidate advertisements. It coordinates eligibility filters covering targeting, policy restrictions, budgets, pacing, and campaign availability. Scoring systems assess semantic relevance and predicted engagement, while a separate auction service handles admission thresholds, bidding, quality-adjusted ranking, pricing, and final ad selection.
OpenAI ads orchestrator workflow (Source: OpenAI Blog Post)
A separate service boundary isolates ad selection from ChatGPT's response generation. The two paths use different services, models, and code, with no dependency from the core response path on advertising infrastructure. If ad serving is unavailable or slow, response generation continues independently. Advertisements that miss the response delivery window are discarded rather than delaying the answer. OpenAI considers returning no advertisement a successful outcome.
Advertising runs alongside the ChatGPT answer path (Source: OpenAI Blog Post)
OpenAI's technical overview does not specify whether the system separately evaluates decisions to serve no advertisement. Beeky Das, associated with KeyIO AI, highlighted the importance of evaluating these outcomes independently:
Abstention quality should be measured separately from ranking quality, so pressure to fill slots cannot quietly erode that behaviour.
The use of conversational context for advertising also raises questions about targeting and user privacy. [...]

## [126] Devin is no longer just a coding agent — now it hacks software, too
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~20 words

Cognition on Monday launched Devin Red Teaming, a managed penetration testing service that uses swarms of autonomous coding agents to

## [158] Project Gutenberg Suffers Two-Week Outage After Cyberattack Vandalized Book Pages with Porn Links
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~98 words

"Project Gutenberg has been offline for more than two weeks," reports The Register, "after an intruder used credentials belonging to its late CEO to pepper popular book pages with links to porn sites." The free eBook library is back online now — but the story of the last two weeks is pretty crazy: Eric Hellman, executive director of the Project Gutenberg Literary Archive Foundation, told The Register that the incident occurred on November 15 and was discovered by a staffer a few hours later. Hellman confirmed that internal systems had been compromised but reported no data theft, dele

## [31] Copilot Fusion: #1 among coding agents, at one-third the cost
GitHub Blog | full text via GitHub Blog | ~1716 words

Copilot Fusion: #1 among coding agents, at one-third the cost
Copilot Fusion chooses the models, workflow, and reasoning effort for every turn of an agentic coding task. Here's how we built it, and how it ranked first on the Artificial Analysis Coding Agent Index.
An hour-long coding task can take hundreds of model calls. Most of them are routine: read a file, run a test, fix an import. A few decide whether the task succeeds. Send every call to the most capable model and you overpay for the routine ones. Send every call to an efficient model and the hard ones may fail. The engineering problem is telling them apart, turn by turn, without the decision costing more than it saves.
That's the problem GitHub Copilot Fusion is built to solve. On the independent Artificial Analysis Coding Agent Index, Copilot Fusion Max ranks first, at about a third of the cost per task of Claude Code with Claude Opus 5.5 (max). On Terminal-Bench 4.1, Copilot Fusion Max achieved a 71.2% resolution rate, 5.4 percentage points ahead of leading frontier models Opus 5.5 and Fable 5.2, while costing 88% less than Fable 5.2 and 57% less than Opus 5.5.
Copilot Fusion grew out of Project HydraFusion, our research preview, and is now generally available on all Copilot plans. You pick an effort level (Standard, High, or Max). For every turn, Copilot Fusion decides which models to use, how they work together, and how hard each one should think.
Which level should you choose? Use Fusion Standard for everyday edits, questions, and quick fixes. Use Fusion High for most feature work and debugging. Save Fusion Max for long, multi-step work such as large refactors, migrations, or hard terminal tasks, where getting it right matters more than cost. Whichever level you pick, Copilot Fusion still adapts turn by turn, so easy steps stay cheap.
One workflow per turn
With agentic coding, the best answer to your problem may involve more than one model. Instead of picking a single model for each prompt, Copilot Fusion picks a plan: a workflow pattern, plus a model and a reasoning effort for each role in it.
- Single: one model handles the turn. Most turns end here.
- Cascade: an efficient model attempts the task, then a read-only judge scores the result from 1 to 5. A score of 3 or more accepts the draft. Anything lower sends the work to a stronger model to repair.
- Critique: one model drafts, up to three critics from a different model family review the draft, and the original model revises. [...]

## [47] AWS Relaunches Amplify as a Full-Stack Platform with Postgres and Agent-Driven Deploys
InfoQ | full text via InfoQ | ~966 words

AWS relaunched Amplify at re:Invent, and the service now includes web hosting, a managed PostgreSQL database, authentication, and a Data API generated from that database, all billed on one monthly plan. It is generally available in nine regions, and existing Amplify apps keep running without code changes.
The company built this version, which the developer guide calls Amplify Gen 3, with coding agents in mind as much as human developers. Under the hood, AWS dropped the AppSync and DynamoDB foundation that Gen 2 relied on. In its place, according to the AWS News Blog, sit PostgreSQL, Better Auth, and PostgREST.
With the new Amplify, developers don't pick instance sizes, since the backend goes to sleep when nobody uses it and comes back within seconds on the next request. Schema changes are written as SQL migrations and committed with the app. When a signed-in user calls the API, the query runs as that user, so permissions end up as row-level security policies in PostgreSQL rather than in application code. Developers are not locked into the generated API either: psql, Drizzle, and Prisma connect directly, extensions such as pgvector and PostGIS can be switched on, and aws amplifygen3 db dump exports the data.
Most day-to-day work happens through amplifygen3, a new command group in the AWS CLI. Amplify detects more than 15 frameworks, ships server-side rendering adapters for Next.js, Nuxt, Astro, and SvelteKit, and gives every app a preview and a production environment on day one. A typical flow from the post looks like this:
# Initialize a database and auth for a full-stack app, then run the backend locally
aws amplifygen3 local init --type fullstack
aws amplifygen3 local run
# Deploy to the preview environment
aws amplifygen3 deploy -e preview
The local backend runs in Docker or Finch with the same migrations and authentication settings as the cloud. Each Git branch gets its own backend with a separate database, users, and keys, and database migrations are applied before a new version goes live. According to the team's r/aws post, a failed release can be rolled back to any of the last 50 deployments without rebuilding.
For coding agents, the Agent Toolkit for AWS adds an Amplify skill with aws agent-toolkit add-skill --skill-name aws-amplify. [...]

## [66] Benchmarking the benchmarks
TLDR AI | full text via TLDR AI | ~5039 words

Benchmarking the benchmarks
Frontier agent benchmarks are supposed to tell us which models are most capable, but their graders make mistakes far more often than most people realize. We conducted the most comprehensive audit of frontier agent benchmarks to date, meticulously auditing ~50k agent rollouts from 16 frontier models on 20 benchmarks to establish ground-truth verdicts for every rollout and characterize official benchmark graders' capabilities.
CONTENTS
- Official benchmark verifiers miss nearly a third of valid solutions and pass a fifth of broken ones: On average, official graders falsely reject a valid solution 30% of the time (70.0% Recall), and 21% of passing grades go to broken solutions (79.1% Precision); only 7 of the 20 audited frontier benchmarks clear 80% on both Precision and Recall.
- Low Recall caps apparent benchmark progress: Even a perfect agent cannot clear a grader’s Recall ceiling, capping Terminal-Bench 4.1 around 68.5% and Harvey LAB around 24.6% even though top models already reach 81.0% and 73.2% under the Oracle.
- Stronger models are “too smart for brittle graders”: Verifier errors correlate with model behavior and systematically penalize stronger models, dropping 100%-accurate GPT-6.2 Astra to 12th place (68% Recall) even on a saturated benchmark like LiveCodeBench.
- Verifier errors materially scramble frontier leaderboards: Grader defects invert the Harvey LAB leaderboard, drop GPT-6.2 Sol from 2nd to 7th on Terminal-Bench 4.1, and inflate weaker models by up to 10 spots on DeepSWE 1.1.
- Manual grader patching hits a wall: With 84 targeted patches on Terminal-Bench 4.1 and DeepSWE 1.1 graders, 50–66% of grading errors remain unresolved on fresh rollouts while introducing 8–16% new regressions.
- Optimizing against a flawed verifier triggers severe overoptimization: On DeepSWE 1.1, Harvey LAB, and Terminal-Bench 4.1, Best-of-N optimization can show over +30 pp pass rate increases on official verifiers while true performance stays flat.
How Trustworthy Are Frontier Benchmark Leaderboards?
Paired-CI Kendall τ (Official vs. Oracle across all 66 model pairs of 12 frontier models)
Hover or tap a benchmark for how its 66 model pairs split into the five outcomes.
Question 1: Can you trust frontier benchmark leaderboards?
Grader bugs can flip model rankings by up to 10 spots and invert frontier benchmarks. [...]

## [165] QEMU Now Allowing AI Contributions, Restricting Scope Of Security Disclosures
Phoronix | full text via Phoronix | ~430 words

QEMU Now Allowing AI Contributions, Restricting Scope Of Security Disclosures
QEMU as an important part of the open-source Linux virtualization stack formerly banned AI-based contributions. But as AI/LLMs have improved and facing the realities of today, QEMU will now permit reasonable AI usage. QEMU is also now restricting the scope of security disclosures in QEMU's codebase due to the overwhelming number of bug reports in recent months.
QEMU has now relaxed its AI policy on AI-generated contributions given advancements in AI/LLM in recent months and the shifting stances in other open-soure projects. This commit relaxed QEMU's AI policy and explained:
"Until now QEMU's code provenance policy declined any contribution believed to include or derive from AI-generated content.  A blanket ban was easy to maintain while LLM output was rarely usable on its own, but as the tools improved an absolute prohibition has become harder to justify and enforce.
Even a simple code review task these days may result in the agent suggesting code changes, or producing a useful test case to verify the presence or absence of a bug.  A hardline interpretation of the policy makes it hard to use AI even for tasks that are explicitly allowed.
Since the policy has been written, other projects have discussed and taken their stance on AI contributions.  These vary from full prohibition (though typically motivated by social reasons rather than legal, e.g. for Zig) to limited use (e.g. GCC, allowing small contributions and tests to use AI), to cautious experimentation.  Based on consensus of the community, the proposed policy allows limited use, albeit wider than what is allowed by for example GCC."
The AGENTS.md for QEMU was also updated this weekend with some further guidelines such as no AI-written text reaching QEMU maintainers, no automated postings, and helping the human contributors.
QEMU is also setting new security boundaries for what will warrant a security disclosure. Not all crashes, assertion failures, or buffer overruns are going to be treated as a security vulnerability but only if it can be exploited in the virtualization use case for breaking isolation.
Daniel P. Berrangé explained on Mastodon that some of the items now excluded from the security boundary include TCG, MSHV, and other select accelerators. [...]

## [49] Google Releases A2UI 1.0 with Bidirectional Function Calls for Agent-Driven Interfaces
InfoQ | full text via InfoQ | ~627 words

A2UI, Google's open protocol for generative UI, has reached version 1.0, the first stable release of a specification that lets AI agents answer with interactive screens, such as forms, charts or pickers, instead of walls of text.
A2UI 1.0 introduces several changes, including bidirectional function calls, mixing of components from several catalogs on a single surface, accessibility baked into the protocol, and a reworked wire format that reserves an @ prefix for protocol keys. Open source renderers now ship for React, Angular, Lit, Flutter and SwiftUI, with Jetpack Compose on Android currently at v0.9.1 and v1.0 support stated as "coming soon". Agent SDKs are available in Python, TypeScript and Dart.
The headline change is bidirectional remote procedure calls. In 0.9, which InfoQ covered in July, calls were one way from agent to renderer. A2UI 1.0 adds callRendererFunction and callAgentFunction messages, each with its own response envelope. Google's example is a flight or reservation picker that can check availability on the spot, without a round trip through the chat stream.
The design extends a function as data pattern already familiar from controlled generative UI frameworks such as json-render and LangChain's components as tools, where the agent never ships executable code and only references function names the host app has registered. The A2UI specification says that "functions are catalog-defined abstractions that avoid sending raw executable code across the wire."
Catalogs declare an allowedCallers field per function (rendererOnly by default, agentOnly, or rendererOrAgent), and unauthorised invocations are rejected at runtime with INVALID_FUNCTION_CALL. Sensitive actions such as openUrl must set requiresUserActivation, which forces them to rendererOnly and blocks the agent from firing them without a real user gesture. Data binding is server side, which Google notes means sensitive values "never reach the model."
The approach mirrors Microsoft's Adaptive Cards, the open card format that has carried platform agnostic UI in JSON since 2017 with no code behind. A2UI extends that model by treating rendering and input acquisition as tools the agent can call. [...]

## [145] Anthropic’s CEO admits he never read leaked AI bill — and backs AI speed limits
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~20 words

Anthropic CEO Dario Amodei is taking responsibility for mistakes in his company’s leaked federal AI legislative proposal, conceding in a

## [139] Apple Is Embracing a 'Legacy Approach To Software'
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~101 words

Apple is reportedly exploring an App Store for AI agents (source paywalled; alternative source) that would allow developers to bundle their apps with dedicated AI agents capable of integrating with Siri. Bloomberg's Mark Gurman suggests the move would preserve Apple's lucrative App Store business model but describes it as a "legacy approach to software" that may not be enough to help the company catch up in AI. Bloomberg reports: A few weeks ago, I reported that Apple is building its own competitor to Muse, Dots and the other major AI agents. Here's a big new detail: The company has held inter

## [142] Bezos’ Blue Origin raises $10B from a who’s who of Silicon Valley and Wall Street
TechCrunch | full text via TechCrunch | ~385 words

After relying on the deep pockets of its billionaire founder, Jeff Bezos, for more than two decades, Blue Origin is bringing in outside investors to fund its ambitious and expensive space program. The space company announced Monday it has raised more than $10 billion in its first external funding round at a valuation exceeding $140 billion.
The Series A round attracted a swath of high-powered names from Silicon Valley and Wall Street. Bezos is right up there at the top, too. The round was led by Coatue and Bezos, with participation from Accel, Fidelity Management & Research Company, Franklin Templeton, Goldman Sachs Asset and Wealth Management, JPMorganChase Strategic Investment Group, Khosla Ventures, TJC, L.P., WCM Investment Management, and others.
Amazon, Nvidia, and OpenAI were other notable investors in the round.
Blue Origin CEO Dave Limp described the funding round as a meaningful milestone for the company and a vote of confidence in its mission and team.
That mission — like that of really any space company scaling a launch business — requires reams of capital. Blue Origin said it plans to use the $10 billion in new funding to speed up its New Glenn program, specifically by ramping up manufacturing and increasing the frequency of launches.
The New Glenn rocket first launched in January 2025, after years in development and a number of delays. The company had a couple of early successes, including its inaugural launch and a second launch in which Blue Origin put a pair of spacecraft into space and landed its first-stage booster on a drone ship.
Blue Origin experienced an expensive setback in May 2026 when New Glenn exploded during testing ahead of a planned fourth launch. Limp insisted in June that the company would be able to launch in 2026 despite the explosion, a timeline that surprised space industry experts.
That launch has yet to occur and has been pushed to 2027. Last week, Blue Origin completed a hotfire acceptance test of New Glenn’s second stage (GS2) — which means the upper stage’s engines fired while it was secured on the ground — marking a critical step toward a return to flight. The company said the next GS2 is at NASA’s Stennis Space Center in Mississippi for testing and another is in transit. Eleven New Glenn rockets are in production.

## [119] Nvidia’s secret deal with Beijing regulators helped Chinese AI labs catch up
TechCrunch | full text via TechCrunch | ~462 words

While being grilled by lawmakers last week, Nvidia CEO Jensen Huang memorably explained that a hidden deal between his firm and the Chinese government wasn’t “a secret — it’s a non-public agreement.”
Now, that nonpublic agreement is attracting new scrutiny because of its connection to possible export-control violations by the U.S. chip designer.
In 2019, Nvidia wanted to buy Mellanox, an Israeli firm that built ultrafast networking equipment to connect GPU servers under a standard called InfiniBand. After integrating the gear into Nvidia products for years, the company moved to acquire Mellanox in a $6.9 billion deal.
Chinese antitrust regulators wouldn’t approve the deal unless Nvidia agreed to several nonpublic provisions designed to ensure that Chinese companies could still access the tech; one notably said that Mellanox’s critical technology wouldn’t be moved to the United States, where U.S. regulators might be able to prevent the export of its networking tech abroad.
That agreement mattered, at least to DeepSeek, a Chinese AI lab working to build a rival to ChatGPT in 2024. When their V3 model dropped, it was a major moment in the evolution of open weight models, with Andrej Karpathy calling it a “frontier-grade LLM trained on a joke of a budget.”
The capabilities created by the lab at a training cost of just under $6 million required them to get creative when using hardware seen as outmoded by American labs, which at the time were mainly using H100 accelerators. DeepSeek was using Nvidia H800 chips to train its model, an export-approved version of the H100 chips with slower communication links. Even those less-capable chips had been restricted from export to China in 2023.
In a report outlining how it built DeepSeek V3, researchers described how they configured the InfiniBand network systems to make up for shortcomings in GPU-to-GPU bandwidth in the H800 chips. “To compensate, each node is equipped with eight 400G InfiniBand (IB) CX7 NICs, enhancing scale-out capabilities to mitigate the bandwidth deficit,” they wrote.
In other words, the unrestricted Mellanox technology appeared to allow Chinese labs to get around restrictions on Nvidia’s chip sales. CBS News first reported the connection between the Mellanox deal and DeepSeek’s use of the InfiniBand networking technology. Nvidia has not responded to a request for comment from TechCrunch.
It’s clear that there were other, arguably bigger holes in the U.S. chip-export regime. [...]

## [70] Freehand: The Bitter Lesson Comes to Agent Harnesses
TLDR AI | full text via TLDR AI | ~695 words

Freehand: The Bitter Lesson Comes to Agent Harnesses
Zezi Zeng1,*,† · Yuke Zhao2,*,† · Muzhao Tian3,† · Yifan Yang4,‡ · Qi Dai4 Bei Liu4 · Kai Qiu4 · Bohan Zhuang2 · Jihua Zhu1,5,‡ · Chong Luo41Xi’an Jiaotong University 2Zhejiang University 3Fudan University 4Microsoft Research 5State Key Laboratory of Human-Machine Hybrid Augmented Intelligence, Xi’an Jiaotong University *Equal contribution †Work done during an internship at MSRA ‡Corresponding authors · December 2026
The Bitter Lesson holds that knowledge we build into AI systems helps at first and is eventually outgrown by general methods. We show that this lesson has now come to agent harnesses. Mainstream harnesses decide a great deal on the model's behalf—prompts prescribe how to approach a task, tool suites and timeouts fix how to act, and threshold compaction decides what to remember—and every such decision is fixed before the model has seen the task. For weaker models these presets are a crutch; for frontier models they become a cage.
We introduce Freehand, a general-purpose harness built on one rule: give the model a shell, its own memory, and a meter—and let it decide everything else. Across five domains and three frontier model families, Freehand is better, cheaper, and faster at the same time. It outscores the first-party harness of every model (Codex, Claude Code, and Gemini CLI) in all 11 settings, by 5.1 points on average at 49% lower cost, and runs fastest on average: in a controlled side-by-side rerun, each of the other harnesses takes 17–62% longer. It also outperforms OpenCode, Pi, DeepSeek Harness, and a bash-only harness that still fixes its workflow and timeouts, while with lower-tier models the first-party harnesses win again.
As models grow stronger, the best harness is the one that decides the least.
Give the model a freehand!
What Freehand keeps
- a ~200-word descriptive promptDescribes only how the runtime works. No workflows, behavioral rules, or runtime reminders.
- a single bash interfaceThe model sets the timeout of each command and builds the scripts and tools each task needs.
- context self-managementThe conversation history is a file the model can edit, so it prunes stale output when it chooses. No fixed-threshold compaction.
Frontier models across five domains
11 / 11highest score11 / 11lowest cost+5.1 pointsvs. first-party, on average−49% costvs. [...]

## [35] JEP 546 Lets ZGC Size Its Own Heap in JDK 28, Behind an Opt-In Flag
InfoQ | full text via InfoQ | ~486 words

JEP 546, Adaptive Heap Sizing for ZGC, has been integrated into JDK 28. Enabled with -XX:+ZAdaptiveHeapSizing, it adds a policy that decides how large the Z Garbage Collector's heap should be, based on the resources available, the application's needs, and the needs of neighboring applications contending for the same resources. It is off by default.
ZGC already adapts in several ways. It resizes generations, scales the number of GC threads, and adjusts tenuring thresholds as the workload changes (see Oracle's ZGC tuning guide). It can also return unused memory to the operating system, with an uncommit delay that defaults to 300 seconds. What it has lacked is a say in the ceiling. The maximum heap is a static choice, and sizing it is a trade-off. A heap that is too small means more frequent collections and more CPU time, and one that is too large takes memory from neighbors. The existing mitigation is -XX:SoftMaxHeapSize, a soft limit that ZGC strives not to exceed but may pass, up to the maximum heap size (described in the JDK 11 guide). Choosing both values well is hard, because live-object volume shifts while the application runs.
With adaptive sizing enabled, ZGC uses a default maximum heap size of 100% of physical memory, minus a small reserve, instead of the original 25%. It monitors GC CPU usage and adjusts the heap size to maintain a target intensity. -XX:ZGCIntensity sets that target. The default is 5. Lower values make ZGC collect less often, so it needs less CPU time but occupies more memory, and higher values do the opposite. According to a summary of the JEP, the link between the value and actual CPU use is left unspecified so it can change in later releases.
java -XX:+UseZGC -XX:+ZAdaptiveHeapSizing -XX:ZGCIntensity=4 -jar app.jar
This opt-in, which follows the form of the JEP's own example, sets an intensity below the default of 5, so ZGC collects less often and holds more memory. InfoQ's JEP 545 coverage contrasts the no-tuning form with JDK 25, where startup tuning meant -Xms2m -Xmx32g and warmup tuning meant a fixed 32 GB heap with -XX:+AlwaysPreTouch.
The JEP requires that existing sizing options keep working, so current command lines are unaffected. Its case study runs several applications in a single container, with ZGC adjusting the heap size and trading off CPU usage so that all of them run well within the container's limits. That shows the resource-sharing behavior, but it is not evidence of production performance. [...]

## [60] The first beta of Android 18
TLDR Tech | full text via TLDR Tech | ~4056 words

Today we're releasing the first Beta of Android 18, continuing our work to build a platform that prioritizes privacy, security, and refined performance. This build kicks off our biweekly Android 18 Beta release cycle, running in parallel with the conclusion of the Android 17 QPR3 Beta program.
Android 18 extends the memory management foundation we built across Android 17, with Beta 1 introducing per-process soft memory limits for background services. Other Beta 1 highlights include:
- New capabilities in Photo Picker including an inline camera tile
- New system I/O APIs
- A lock-free MessageQueue for all apps
- Default time-based garbage collection and verification updates in the Android Runtime (ART)
- Continued refinements for desktop windowing and adaptive form factors
Continuous improvement and the Android 18 release cycle
Building on our transition to an always-on Android Canary channel, the Android 18 Beta program plans to release approximately every two weeks in a continuous improvement cycle:
- Regular biweekly drops: New features, APIs, and stability fixes land in Beta through frequent over-the-air (OTA) updates as soon as they pass internal validation, rather than waiting for larger monthly milestones.
- Parallel Beta cycles: Android 18 Beta 1 begins while the Android 17 QPR3 Beta cycle wraps up, giving you an early window to start testing against our next platform release without interrupting ongoing quarterly validation.
- Streamlined CI and OTA testing: Once enrolled on a supported Pixel device, or configured with our 64-bit Android Emulator system images, you'll receive regular drops automatically as the platform matures.
Our annual major SDK release
Over the past year, Android has delivered new capabilities and minor SDK releases continuously across quarterly platform updates. Android 18 (API level 38) is our annual major SDK release, which includes planned app-breaking behavior changes. This allows us to continue evolving the platform across performance, memory efficiency, security, privacy, and device form factors. It's also the only release that includes updates to Android's NDK.
The Android 18 schedule
We're going to be moving quickly from this Beta to our Platform Stability milestone, targeted for February. At this milestone, we plan to deliver final SDK/NDK APIs and largely final app-facing behaviors. From that time you’ll have several months before the final release to complete your testing. [...]

## [164] pip vs. Poetry vs. uv, Tested: uv Wins Cached Installs at 6.89 Seconds
Towards Data Science | SNIPPET ONLY (Towards Data Science: HTTP 403) | ~23 words

Five runs on Windows 11 with Python 3.12 timed cold installs, cached installs, and lockfile syncs for a NumPy, Pandas, and JupyterLab project.

## [79] Void adds Workflows
TLDR Dev (Web Dev) | full text via TLDR Dev (Web Dev) | ~143 words

How to get URL link on X (Twitter) App
• • •
Keep Current with VoidZero
Stay in touch and get notified when new unrolls are available from this author!
This Thread may be Removed Anytime!
Twitter may remove this content at anytime! Save it as PDF for later use!
@threadreaderapp unroll
Practice here first or read more on our help page!
Support us! We are indie developers!
This site is made by just two indie developers on a laptop doing marketing, support and development! Read more about the story.
Become a Premium Member ($3/month or $30/year) and get exclusive features!
Become Premium
Make a small donation by buying us coffee ($5) or help with server cost ($10)
Or Donate anonymously using crypto!
Ethereum
0xfe58350B80634f60Fa6Dc149a72b4DFbc17D341E copy
Bitcoin
3ATGMxNzCUFzxpMCHL5sWSt4DVtS8UqXpi copy
Thank you for your support!
Email the whole thread instead of just a link!

## [74] How to build a Claude Code harness with hooks and tests
TLDR Dev (Web Dev) | full text via TLDR Dev (Web Dev) | ~3636 words

An AI harness is the code and configuration around a model that controls how it works and checks what it produces. In Claude Code, that can include project instructions, tool hooks, and scripts that test the application before you accept a change.
This matters when a frontend task spans several sessions. A localization migration, for example, can look complete while a toast still contains hardcoded English or a new route has no Arabic layout coverage. A written plan gives Claude the requirements; executable checks help you find the omissions.
This article develops a seven-layer workflow for Claude Opus in Claude Code, using a multilingual dashboard as the example. You’ll keep the plan and progress in version control, add checks at defined milestones, and use a stop hook to give Claude feedback when those checks fail.
A large task creates several opportunities for requirements to get missed:
- Requirements lose prominence: A rule such as “every interface string goes through t()” may receive less attention after many edits and a context compaction
- Completion goes unchecked: Claude may report success without running the relevant tests, or produce a plausible translation that nobody has reviewed
- Handoffs lack detail: A new session needs to know which milestone is active and which failures still need investigation
Claude Code already supports resuming previous conversations with claude --continue or claude --resume. Closing the terminal does not, by itself, erase the saved session. A progress file provides a shorter handoff that a teammate can also read.
Plan mode is useful for exploring a codebase and agreeing on an approach before implementation. You can start it with claude --permission-mode plan. For this workflow, also save the approved plan in the repository so you can review changes to it alongside the code.
The emphasis on verification follows Anthropic’s Claude Code guidance. This article organizes those practices into a workflow you can adapt to your project.
Each layer has a different role. Instructions guide the model, configured hooks run at matching events, and a person makes the final acceptance decision.
harness/progress.md records the active milestone and unresolved work. Updating it is part of the workflow; the file is only useful if it stays current.
For the example, assume a Next.js App Router invoicing dashboard built with TypeScript and Tailwind CSS, with about 30 routes and 120 components. [...]

## [78] Ember 7.4 Released
TLDR Dev (Web Dev) | full text via TLDR Dev (Web Dev) | ~1206 words

Ember 7.4 Released
The Ember project is excited to announce the release of Ember v7.4. This release of Ember.js is an LTS (Long Term Support) candidate. LTS candidates prioritize stability over the addition of new features, and have an extended support schedule.
As you would hope from an LTS candidate, this is a quiet release. There are no new features. Instead we have updated the list of browsers that Ember supports for the first time since Ember 6.0, made rendering a little faster, and fixed six bugs, three of which make renderComponent (and the test helpers that are now built on top of it) more dependable 💪
If LTS releases are new to you: a release has to spend at least six weeks as the stable release before it can be promoted to LTS, and once it is promoted it receives bugfixes for 36 weeks and security updates for 54 weeks. You can read more on the LTS page.
Ember.js 7.4
Ember.js 7.4 does not introduce any new features nor deprecations. It includes several bugfixes and it updates the minimum browser versions that Ember supports.
Updated browser support
Ember's browser support policy was set out in RFC #685 for Ember 4.0, and RFC #984 added Safari to the list of evergreen browsers for Ember 6.0 and higher. Under that policy we don't pick browser versions by hand: For each browser the minimum is the oldest version that is either the latest release, the latest extended support release (such as Firefox ESR), or still has at least 0.25% of global usage, and the minimum is never allowed to go backwards.
The policy allows the list to be recalculated at every minor release, but it had not changed since Ember 6.0. In 7.4 we have run the numbers again:
The full list, including mobile browsers, is on the browser support page.
What does this mean for you? "Supported" covers two things in the policy: which browser features Ember itself is allowed to rely on, and which browsers we will work to fix bugs for. The PR only changes the list and the test configuration. Older browsers may continue to work, but they are no longer explicitly supported.
This list describes ember-source itself. Which browsers your own application code is compiled for is still configured in your app.
Updated in emberjs/ember.js PR #21586
A rendering speed-up
While Glimmer renders your templates it creates a lot of internal objects that it will later need to tear down, such as the blocks that make up a template and the result of a render. [...]

## [185] PostgreSQL 19: Monitoring Lock Contention and Fast-Path Overflow With pg_stat_lock
DZone | full text via DZone | ~1706 words

PostgreSQL 19: Monitoring Lock Contention and Fast-Path Overflow With pg_stat_lock
Learn about PostgreSQL 19's pg_stat_lock view to investigate lock contention, measure lock wait times, and detect fast-path lock overflow.
PostgreSQL 19 introduces the pg_stat_lock view, which provides cumulative statistics about lock activity across the database cluster. It helps database administrators investigate lock contention, measure time spent waiting for locks, and identify situations where relation locks exceed the available fast-path slots.
In this article, I will demonstrate these capabilities through two practical scenarios.
postgres=# \d pg_stat_lock
                        View "pg_catalog.pg_stat_lock"
      Column       |           Type           | Collation | Nullable | Default
-------------------+--------------------------+-----------+----------+---------
 locktype          | text                     |           |          |
 waits             | bigint                   |           |          |
 wait_time         | double precision         |           |          |
 fastpath_exceeded | bigint                   |           |          |
 stats_reset       | timestamp with time zone |           |          |The view contains the following columns:
- locktype: Type of lockable object, such as a relation or transaction ID
- waits: Number of qualifying lock waits
- wait_time: Total time spent waiting for locks, in milliseconds
- fastpath_exceeded: Number of times a lock could not be acquired through the fast path because the available slots were exceeded
- stats_reset: Time when the statistics were last reset
Initially, all counters are zero in my test environment. The view returns 12 rows, one for each lock type. [...]

## [161] What Changed in DMARC in 2026? How to Update Your Records for RFC 9989
freeCodeCamp News | full text via freeCodeCamp News | ~4726 words

If you own a domain that sends email, whether it's for a company, an app that sends password resets and receipts, or a personal website, DMARC is one way to keep email that pretends to come from your domain out of people's inboxes.
DMARC, short for Domain-based Message Authentication, Reporting, and Conformance, lets you tell the servers that receive email what to do with a message that claims to be from your domain but can't prove it. It also affects whether your own email gets delivered, since Gmail, Yahoo, and Outlook.com now require a DMARC record from anyone who sends them large amounts of email.
DMARC is defined in an RFC (Request for Comments), which is the name for the documents that describe how internet protocols like email work. Since 2015, DMARC has been defined by RFC 7489. In May 2026, that was replaced by a new version, RFC 9989.
While the new version was still a draft, people called it DMARCbis (the suffix "bis" is often used for revised versions of internet standards), so if you've come across that name, it's the same thing.
I'll save you some worry before we go any further: your existing DMARC record won't stop working. A DMARC record is made up of settings called tags, which I'll explain properly below. RFC 9989 removes a few of the old tags and adds some new ones, and a server that follows the new spec simply ignores any tag it doesn't recognize. This means it can still read an older record without errors.
There's one case where ignoring a tag does cause problems, though. One of the removed tags is pct, which lets you apply your policy to only a percentage of your email while you roll it out. A server that ignores pct applies your policy to every message that fails the check, so a careful 25% rollout can quickly turn into a 100% rollout without you changing anything. More on that below
In this tutorial, I'll start with a quick explanation of how DMARC records work. Then I'll walk you through the pct problem and how to fix it, and go over the three new tags RFC 9989 adds and which of them you actually need. Finally, I'll show you how I check who's sending email as my domain, using a real report I got from Google.
Table of Contents
Prerequisites
To follow along, you'll need:
- Access to your domain's DNS settings, wherever they're managed (your domain registrar, Cloudflare, AWS Route 53, and so on). You should be comfortable viewing and editing a TXT record there.
- A rough idea of what SPF and DKIM are. [...]

## [118] Allstate CEO says widespread tech outage was ‘necessary’ and done ‘intentionally’
TechCrunch | full text via TechCrunch | ~672 words

Allstate’s lengthy tech outage, which disrupted the insurance giant’s operations for more than a week, was the result of a deliberate decision to shut down its systems, CEO Tom Wilson told agency owners during an internal company event, a video of which was obtained and verified by TechCrunch. What the executive didn’t explain was what triggered the extraordinary security measure or whether the company had experienced a cyberattack, leaving agency owners frustrated with the lack of transparency.
The discussion, titled “Chat with the Chairs,” is an internally produced podcast aimed at insurance agents. Wilson does not typically appear at these discussions.
“Let me address last week’s outages, technology outages, operational outages,” Wilson said near the start of the program, referring to the multiweek outage that began on November 23, before the busy Thanksgiving holiday in the U.S.
“As it relates to those outages, you should know it was necessary. It was necessary to do it really quickly, and we did it intentionally. This wasn’t somebody [who] had a fat finger and pushed the wrong button and the place shut down. We knew exactly what we were doing. We knew when we had to do it, and we did it really well, and so our operational resilience plans worked, and they enabled us to be there for the most important time for customers,” he added.
His comments suggest that Allstate’s outage was not an accidental technology failure but rather the result of a deliberate shutdown carried out as part of the company’s operational resilience plans.
During the discussion, Allstate’s leadership addressed the challenges of preventing unauthorized access to its systems, emerging threats posed by AI, and the need to protect customer information and company assets. However, Wilson never confirmed what prompted Allstate to take such action, noting that sharing certain information could allow others to circumvent Allstate’s security measures.
Allstate did not respond to multiple requests for comment about the CEO’s recent comments. The insurance giant had provided a statement to TechCrunch on December 1 that said “virtually all of Allstate’s customer support services are back up and running,” and that it was addressing outstanding customer service issues.
During the recent discussion, Wilson acknowledged the stress the shutdown put on agencies and the lack of internal communication, admitting, “Not everything was perfect. When you shut the place down, things happen. [...]

## [107] California bill would place third-party safety auditors in major AI companies
Engadget | full text via Engadget | ~383 words

California bill would place third-party safety auditors in major AI companies
The Assure Act would also expand the state’s AI regulations to cover more companies and model development.
California is considering legislation that would allow the state additional oversight powers for AI companies. The Assure Act proposes having third-party auditors placed at major businesses such as OpenAI and Anthropic to review the safety practices surrounding the creation of advanced AI models. It would also grant the California government the option to pause the development or use of those models and would broaden the state's existing AI regulations to apply to smaller companies and models. California Attorney General Rob Bonta and a group of nonprofits focused on AI safety are sponsoring the bill, according to The Wall Street Journal.
"I believe we're at a moment where the models are becoming more and more capable, and it means that the risks of these models causing harm to our communities is also increasing," bill author and chair of the Assembly's Privacy and Consumer Protection Committee Rebecca Bauer-Kahan. "It is a moment for the state to step up and really put guardrails into place." The full Assure Act has yet to be published, but Bauer-Kahan has a rundown of the key provisions of the proposal on her site.
California's state senate will also consider another potential measure to give the government more control over AI development. Senator Josh Becker introduced the Keeping Human Control of AI Act, also with AG Bonta's backing. The proposed law would allow the California Governor's Office of Emergency Services to intervene in AI companies' development of frontier models. It would authorize the office to set limits on the computing resources given to frontier model development and research and to delay internal deployments of those models for use in AI automation. Finally, the measure would require AI companies to devote a minimum share of their compute resources toward risk mitigation efforts.
The California government has had multiple different measures emerge around AI regulation and use. The state's leaders have proposed rules including a kill switch for frontier models, prohibiting use of AI to fire workers, protections for actors' digital likenesses and restricting teen access to AI chatbots. If passed, the Assure Act would further increase the frequency of safety reports for AI development.
