---
date: 2026-12-08
edition: 77
schema_version: 1
generated_at: 2026-12-08T01:37:38+00:00
sources_ok: 43
sources_total: 47
fetched: 403
candidates: 190
full_text: 20
---

# The Brief

- Security takes the top of the paper: an unprivileged Linux port-hijack bug, a maximum-severity TeamViewer chain, a DoorDash breach now counted at 273 million people, and a flood of kernel fixes for AI-found bugs.
- The AI labs are talking about limits while still shipping products. OpenAI's chief scientist wants a slowdown agreed between rival labs, its ChatGPT ad system reports a $1 billion run rate, and an audit finds the graders behind major agent benchmarks are unreliable.
- Developer tooling keeps taking on more of the work: GitHub's Copilot Fusion routes each agent turn to different models, AWS rebuilt Amplify around Postgres and agent-driven deploys, and a new harness study argues models should manage their own context.
- Open source is loosening its AI rules. QEMU now allows limited AI-written contributions while narrowing what counts as a security bug.
- Platform releases with real consequences for operators: opt-in adaptive heap sizing in JDK 28's ZGC, the first Android 18 beta with per-process memory limits, PostgreSQL 19's lock statistics, and DMARC's move to RFC 9989.

# Stories

## Unprivileged users can hijack TCP ports on Linux kernels going back to 2017
- ids: 1, 2
- topic: Security
- signal: must-read
- url: https://www.openwall.com/lists/oss-security/2026/12/07/3
- event: linux tcp port hijack cve
- original title: Unprivileged users can hijack TCP ports on Linux kernels since 4.11
- source: openwall.com | https://www.openwall.com/lists/oss-security/2026/12/07/3 | via Hacker News
- source: agus.red | https://agus.red/writeups/tcp-port-hijack/ | via Lobsters
- read: 5 min
- discuss: https://news.ycombinator.com/item?id=50800677 | Hacker News | 364 points | 75 comments
- full text: yes

> A kernel shortcut added in 2017 lets any local account take over a port another process is listening on, and no special configuration is needed to be exposed.

A kernel flaw tracked as CVE-2026-143532 allows an unprivileged user, process, or sandboxed app to take over a TCP port already held by another process and receive that process's traffic. Juan Agustin Niccolini disclosed it on the oss-security list on 7 December. He says every kernel from v4.11 onward is affected, up to the 7.4 release candidates, and that the exposure is widest for services bound to 0.0.0.0. The kernel CNA rates it 7.8, which is High.

The cause is a performance optimization. When a socket binds to a port, the kernel normally compares it against every socket already using that port. To skip that work, it remembers one socket that passed the check earlier, and it lets later SO_REUSEPORT sockets that look like that one bypass the comparison entirely. That shortcut is what an attacker can abuse. The fix keeps the optimization and closes the gap, and it landed in v7.4-rc4 on 22 November.

Upgrading is the realistic fix, and the advisory names the stable branches that already carry it. Hosts that cannot be updated yet can narrow their exposure through configuration, for instance by limiting which accounts may claim ports or which daemons may bind them. Every machine needs its own tuning for that, and a wrong setting can take down something that relied on the old behavior. Nothing in the disclosure says whether the flaw has been exploited outside testing.

**Takeaways**
- Check your running kernel against the fixed stable branches in the advisory and schedule the update for shared hosts first.
- Prioritize multi-user machines and hosts that run sandboxed or untrusted workloads, since those are where a local account is most likely to exist.
- If patching has to wait, review which services bind to 0.0.0.0 on shared machines and restrict unprivileged binding where the configuration allows.

## An OpenAI preprint reportedly disproves the smooth four-dimensional Poincaré conjecture
- ids: 15, 16
- topic: AI
- signal: must-read
- url: https://kim-em.github.io/blog/2026-12-5-the-smooth-4d-poincar-conjecture-is-apparently-false/
- event: smooth poincare conjecture disproof openai
- original title: The smooth 4d Poincaré conjecture is apparently false!
- source: kim-em.github.io | https://kim-em.github.io/blog/2026-12-5-the-smooth-4d-poincar-conjecture-is-apparently-false/ | via TLDR Tech
- source: github.com | https://github.com/openai/math/tree/main/preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026 | via TLDR AI
- author: Kim Morrison
- read: 2 min
- full text: yes

> The claim is unconfirmed, but one of the two proposed routes already has a Lean formalization that anyone can inspect.

OpenAI has released a preprint that appears to show the smooth four-dimensional Poincaré conjecture is false. The conjecture is one of the central open questions in geometric topology, and a mathematician writing about the result calls it the last major problem of that field to fall to AI systems. The preprint offers two proofs. Neither has been checked by the specialist community yet.

One proof follows a program that the mathematician writing about it helped develop. It uses lasagna modules, invariants of surfaces in four-manifolds that the author built with Kevin Walker and Paul Wedrich from Khovanov homology. The author notes that no Lean proof of this route exists yet, and says the whole idea may be wrong. The second proof uses monopole methods, and that route already has a Lean proof, which means a computer has checked its logical steps against the definitions.

The author has published a blueprint repository for filling in the rest of the formalization and asks mathematicians to help fix it. A mechanically verified proof would settle the question faster than peer review, so the Lean work is the piece to watch over the next few weeks. Until specialists have read the preprint, the claim should be treated as a serious lead rather than a settled result.

**Takeaways**
- Treat the disproof as unverified until mathematicians outside OpenAI have read the preprint and the Lean work.
- Follow the monopole route's Lean development in the linked repository; it is the piece that can be checked line by line.

## TeamViewer warns of a maximum-severity chain that allows code execution over the network
- ids: 7
- topic: Security
- signal: must-read
- url: https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/
- event: teamviewer vulnerability chain rce
- original title: Critical Vulnerability Chain in TeamViewer Clients
- source: teamviewer.com | https://www.teamviewer.com/en/resources/trust-center/security-bulletins/tv-2026-1017/ | via Hacker News
- image: https://www.teamviewer.com/poster.png
- read: 1 min
- discuss: https://news.ycombinator.com/item?id=50793983 | Hacker News | 521 points | 143 comments
- full text: yes

> TeamViewer says it has seen no exploitation, but it is urging immediate updates and suggesting clients be stopped until patched if updating is not possible.

TeamViewer has disclosed a vulnerability chain in its clients that could let an attacker execute code across a network. The company says there is no indication the flaw has been exploited. Other coverage identifies it as CVE-2026-125690, scored 10.0 on CVSS, the top rating, and describes it as reachable by unauthenticated attackers. The advisory itself gives no technical detail on how the chain works, so outside researchers cannot yet judge which configurations are most exposed.

Fixed versions are available for every supported platform. The advisory lists them per client and per platform, and recommends installing the latest release. Organizations that manage TeamViewer through a policy should set updates to run daily so patches reach devices quickly. If an immediate update is not possible, TeamViewer advises stopping its applications and services on affected devices until the fix is in place.

TeamViewer DEX, TeamViewer Frontline and TeamViewer Engage are not affected. Everything else in the TeamViewer client line falls inside the advisory, including copies that employees installed on their own machines.

**Takeaways**
- Find every TeamViewer client on your network, including unmanaged installs on laptops and servers, and compare each version with the vendor's fixed-version table.
- If you manage devices, set the update policy to daily so the fix reaches machines within a day.
- Where a patch cannot be applied right away, stop the TeamViewer services on exposed machines until the update is in.

## OpenAI's chief scientist calls for a stopping point and a slowdown enforced between rival labs
- ids: 13, 14
- topic: AI
- signal: must-read
- url: https://www.technologyreview.com/2026/12/07/1151275/the-download-openai-chief-scientist-ai-slowdown/
- event: openai pachocki ai slowdown
- original title: The Download: OpenAI’s chief scientist has an AI slowdown plan
- source: MIT Technology Review | https://www.technologyreview.com/2026/12/07/1151275/the-download-openai-chief-scientist-ai-slowdown/
- author: Thomas Macaulay
- image: https://wp.technologyreview.com/wp-content/uploads/2026/12/perplexity-threshold3.jpg?resize=1200,600
- read: 5 min
- full text: yes

> Jakub Pachocki now wants cooperation between companies at home and abroad, and he has proposed a way to enforce a slowdown between rival labs.

Each conversation with OpenAI's chief scientist, Jakub Pachocki, leaves him sounding more worried about the future, MIT Technology Review reports. His main concern is an arms race between AI labs that produces systems smarter than people and that people cannot control. He says that unchecked development could lead there, and he wants companies to coordinate with one another, both within the United States and with labs abroad, before that happens.

The proposal at the center of the piece is an enforced slowdown between competing labs. The article presents the mechanism as Pachocki's own idea and explains why he thinks the limits are urgent, but the full description of how the enforcement would work sits in the original story and is not repeated here. That matters for anyone judging the plan, because the piece makes a case for the goal more clearly than it spells out the machinery.

The same day, US officials said China-linked hackers used an AI-powered hacking tool to breach sensitive CIA and FBI networks, according to reporting from the New York Times and Reuters. Reuters identified the tool as Artex. The timing puts the call for coordination next to a live example of AI-assisted intrusion against government systems, which is the kind of concrete risk a slowdown deal would have to address.

## Last week's DoorDash breach now counts 273 million people, and the leaked data includes addresses
- ids: 137
- topic: Security
- signal: must-read
- url: https://www.engadget.com/2338477/last-weeks-doordash-data-breach-reportedly-impacted-more-than-273-million-people/
- event: doordash data breach 273 million
- original title: Last week's DoorDash data breach reportedly impacted more than 273 million people
- source: Engadget | https://www.engadget.com/2338477/last-weeks-doordash-data-breach-reportedly-impacted-more-than-273-million-people/
- author: Lawrence Bonk
- image: https://www.engadget.com/img/gallery/last-weeks-doordash-data-breach-impacted-more-than-273-million-people/l-intro-1796672767.jpg
- read: 2 min
- full text: yes

> The breach reaches far beyond DoorDash's roughly 56 million regular customers, and the exposed drop-off locations can reveal home and work addresses.

The DoorDash breach disclosed last week is much larger than first announced. TechCrunch and the breach-notification service Have I Been Pwned put the number of affected people above 273 million. Have I Been Pwned counts about 274 million email addresses in the leaked data and says 56% of them were already in its database from earlier breaches. DoorDash has only around 56 million regular customers, so most of the people affected have no current relationship with the company.

A security researcher obtained a copy of the data. It includes names, email addresses, phone numbers and drop-off locations. The last category is the most dangerous, because it can point to a person's home and workplace. DoorDash says the attackers "used AI tools" to exploit an unspecified vulnerability, that it has cut off the unauthorized access and patched the affected systems, and that no credit card information was taken.

Several things are still unknown. DoorDash has not said which vulnerability was used, who carried out the attack, or what the attackers wanted. This is the company's second serious breach. The 2019 incident exposed close to five million customer, employee and merchant records, and it took months before DoorDash disclosed it.

**Takeaways**
- Change your DoorDash password and any other account that reuses it, then turn on two-factor authentication for both DoorDash and the email address tied to it.
- Expect phishing that quotes real delivery details, since drop-off locations and phone numbers are now in circulation.

## Dozens of critical and high Linux kernel bugs found by Google's Sashiko AI get patches
- ids: 127
- topic: Security
- signal: recommended
- url: https://www.phoronix.com/news/Dozens-Critical-Linux-Patches
- event: linux kernel sashiko bug patches
- original title: Linux Patches Posted Today For Dozens Of Critical & High Rated Kernel Bugs
- source: Phoronix | https://www.phoronix.com/news/Dozens-Critical-Linux-Patches
- author: Michael Larabel
- image: https://www.phoronix.net/image.php?id=2026&image=sashiko_critical
- read: 3 min
- full text: yes

> The batch spans NAND, Bluetooth, EDAC and x86 platform drivers, and it is one of a steady stream of kernel security fixes now traced to AI review tools.

Lee Jones, a longtime kernel developer who has worked at Google since 2022, posted dozens of patch series for critical and high-severity kernel bugs in one day. All of them came out of Sashiko, a code and patch review tool that Google built and runs with AI. The series group by subsystem. Ten bugs are in NAND drivers, covering ECC register offsets, buffer bounds and DMA unmap paths. Another ten are in Bluetooth, covering 6LoWPAN module teardown, a MediaTek use-after-free, and a Qualcomm memdump work-cancellation problem. Fourteen are in the EDAC memory error reporting subsystem, and ten more are in x86 platform drivers such as amd-pmc and x86-android-tablets.

The volume matters for the people who maintain distribution kernels. Each series still has to pass review before it reaches mainline, and the stable branches will need to absorb every accepted fix. Most of these bugs sit in drivers that a given machine may never load, so the practical urgency depends on hardware. A server with EDAC enabled and a laptop with the affected Bluetooth controller have very different exposure.

**Takeaways**
- Watch your distribution's next kernel update for the NAND, Bluetooth and EDAC fixes, and check whether your hardware loads those drivers before deciding how urgent the update is.

## OpenAI's ChatGPT ad system uses a dedicated LLM to match ads to the conversation
- ids: 40
- topic: AI
- signal: recommended
- url: https://www.infoq.com/news/2026/12/openai-chatgpt-llm-ad-stack/
- event: chatgpt ads llm stack
- original title: OpenAI Builds LLM-Based Ad Stack for ChatGPT, Reaching $1B Revenue Run Rate
- source: InfoQ | https://www.infoq.com/news/2026/12/openai-chatgpt-llm-ad-stack/
- author: Leela Kumili
- image: https://res.infoq.com/news/2026/12/openai-chatgpt-llm-ad-stack/en/card_header_image/generatedCard-1795682162188.jpg
- read: 3 min
- full text: yes

> OpenAI says ChatGPT Ads reached a $1 billion annualized run rate in under 200 days, and it built the system so an ad failure cannot slow down an answer.

OpenAI has described the architecture behind ChatGPT Ads. A custom post-trained LLM interprets what the user is trying to do, summarizes the conversation into retrieval queries, and coordinates the rest of the selection process. Those queries become embeddings and run through approximate nearest-neighbor search across several indexes. The candidates then pass eligibility filters for targeting, policy, budget, pacing and campaign availability, and a scoring stage rates semantic relevance and predicted engagement. OpenAI reports more than 100,000 advertisers have run ads on the platform.

The design keeps the ad path apart from the answer path. A separate auction service decides admission thresholds, bids, quality-adjusted ranking, pricing and the final pick. The two paths use different services, models and code, and ChatGPT's response does not wait for ad selection. If ad serving is slow or unavailable, the answer still goes out, and any ad that misses the response window is dropped. OpenAI counts returning no ad as a successful outcome.

The overview leaves two questions open. It does not say whether the system separately measures decisions to show no ad, which matters because pressure to fill slots could push the system toward weaker ads. It also raises, without answering, questions about using conversational context for targeting and about user privacy.

## GitHub's Copilot Fusion picks a workflow and model for each agent turn
- ids: 31
- topic: Dev Tools
- signal: recommended
- url: https://blog.github.com/ai-and-ml/copilot-fusion-1-among-coding-agents-at-one-third-the-cost/
- event: github copilot fusion coding agents
- original title: Copilot Fusion: #1 among coding agents, at one-third the cost
- source: GitHub Blog | https://blog.github.com/ai-and-ml/copilot-fusion-1-among-coding-agents-at-one-third-the-cost/
- author: GitHub Staff
- image: https://blog.github.com/media/blog/copilot-fusion-1-among-coding-agents-at-one-third-the-cost/header.png
- read: 8 min
- full text: yes

> GitHub says Fusion ranks first among coding agents on an independent index at about a third of the per-task cost of Claude Code with Opus 5.5.

Copilot Fusion has left research preview and is included in every Copilot plan. On each turn of an agent's work it settles which models run, how they cooperate, and how much reasoning each one gets. Developers select Standard, High or Max, and inside that setting the system keeps re-deciding, so simple steps stay inexpensive while hard ones get stronger models.

Each turn gets one of three patterns. Single means one model handles the turn, which is where most turns end. Cascade has an efficient model attempt the task, after which a read-only judge scores the result from 1 to 5, accepting anything scoring 3 or higher and sending anything lower to a stronger model for repair. Critique has one model draft, lets up to three critics from a different model family review it, and then has the original model revise.

The figures are GitHub's own. It says Fusion Max ranks first on the Artificial Analysis Coding Agent Index at roughly one third the per-task cost of Claude Code with Opus 5.5 at max effort. On Terminal-Bench 4.1 it reports a 71.2% resolution rate, 5.4 points ahead of Opus 5.5 and Fable 5.2, at 88% less cost than Fable 5.2 and 57% less than Opus 5.5. The post says Max is for large refactors, migrations and hard terminal tasks, and Standard or High for everyday edits and most feature work.

**Takeaways**
- Run a few of your own tasks at each effort level and compare cost per completed task, since the headline numbers are GitHub's measurements.
- Keep Max for long multi-step work; GitHub's own guidance points to Standard or High for quick edits and debugging.

## AWS relaunches Amplify around managed Postgres, row-level security and agent-friendly deploys
- ids: 47
- topic: Infra
- signal: recommended
- url: https://www.infoq.com/news/2026/12/aws-amplify-relaunch-postgres/
- event: aws amplify relaunch postgres
- original title: AWS Relaunches Amplify as a Full-Stack Platform with Postgres and Agent-Driven Deploys
- source: InfoQ | https://www.infoq.com/news/2026/12/aws-amplify-relaunch-postgres/
- author: Steef-Jan Wiggers
- image: https://res.infoq.com/news/2026/12/aws-amplify-relaunch-postgres/en/headerimage/generatedHeaderImage-1796558753343.jpg
- read: 5 min
- full text: yes

> The new Amplify drops the AppSync and DynamoDB foundation of Gen 2, and every signed-in user's queries run under row-level security policies in Postgres.

At re:Invent, AWS brought Amplify back as a full-stack product. Hosting, a managed PostgreSQL database, sign-in and an API generated from that schema now share one monthly price. Nine regions have general availability, and apps built on the earlier Amplify keep running untouched. Gen 3, as the developer guide calls it, swaps the AppSync and DynamoDB base of Gen 2 for PostgreSQL, Better Auth and PostgREST.

Access control moves into the database. An API call from a signed-in user executes under that user's identity, and row-level security in Postgres enforces the rules instead of the app's own code. Schema changes ship as SQL migrations committed alongside the app. Nothing forces you through the generated API, either: psql, Drizzle and Prisma connect directly, and pgvector and PostGIS can be enabled.

Developers work with a new command group, amplifygen3, in the AWS CLI. The local emulator runs under Docker or Finch and mirrors the cloud's migrations and login settings. Each branch in Git spins up a backend with its own database and credentials, and schema migrations complete before a release takes traffic. If a deploy fails, the platform can return to any of its 50 most recent releases without a rebuild, according to AWS. The company also says it designed the service with coding agents as well as people in mind, and it added an Amplify skill to its Agent Toolkit.

**Takeaways**
- Before exposing the generated Data API, write and test the row-level security policies, since per-user access now depends on them.
- Check whether your Gen 2 apps need migration planning before you adopt Gen 3 features; existing apps keep working in the meantime.

## Audit finds frontier agent benchmark graders reject about 30% of valid solutions
- ids: 66
- topic: AI
- signal: recommended
- url: https://fidian.ai/blog/benchmarking-the-benchmarks/
- event: benchmark grader audit leaderboards
- original title: Benchmarking the benchmarks
- source: fidian.ai | https://fidian.ai/blog/benchmarking-the-benchmarks/ | via TLDR AI
- author: Fidian Research
- image: https://fidian.ai/og-default.png
- read: 22 min
- full text: yes

> Only seven of the 20 audited benchmarks clear 80% on both precision and recall, and grader bugs can move a model up or down by as many as ten places.

The researchers audited about 50,000 agent rollouts from 16 frontier models across 20 benchmarks, and set ground-truth verdicts for each rollout. Official graders falsely reject a valid solution about 30% of the time, which is 70% recall. They also pass about 21% of broken solutions, which is 79% precision. Those are averages, and the figures vary by benchmark.

The errors shape the leaderboards. Terminal-Bench 4.1 tops out near 68.5% even for a perfect agent, because the grader's recall ceiling caps the score, while top models already reach about 81% under oracle grading. Stronger models are also penalized more: GPT-6.2 Astra, which is 100% accurate, drops to 12th place on the saturated LiveCodeBench, because the grader's recall for it is only 68%. Grader defects also invert the Harvey LAB leaderboard.

Patching the graders by hand did not solve the problem. The team made 84 targeted patches to the Terminal-Bench 4.1 and DeepSWE 1.1 graders. On fresh rollouts, 50 to 66% of the grading errors remained, and the patches introduced 8 to 16% new regressions. Optimizing against a flawed verifier also backfires. Best-of-N selection can show gains of more than 30 points on the official verifiers while true performance stays flat.

**Takeaways**
- Do not rank models by a single benchmark score without checking whether its grader's precision and recall were audited.
- If you run your own agent evals, hand-check a sample of passes and failures before you optimize against the grader.

## QEMU drops its blanket ban on AI-written contributions and narrows what counts as a security bug
- ids: 165
- topic: Open Source
- signal: recommended
- url: https://www.phoronix.com/news/QEMU-AI-Changes
- event: qemu ai contributions policy
- original title: QEMU Now Allowing AI Contributions, Restricting Scope Of Security Disclosures
- source: Phoronix | https://www.phoronix.com/news/QEMU-AI-Changes
- author: Michael Larabel
- image: https://www.phoronix.net/image.php?id=2026&image=qemu_bugs
- read: 2 min
- full text: yes

> The virtualization project now permits limited AI use, bars AI-written text from reaching maintainers, and no longer treats every crash as a security issue.

QEMU has loosened a policy that turned away any change suspected of containing or deriving from AI output. Its stated reasoning: a total ban was simple to keep while model output was rarely usable alone, but with better tools the prohibition has become hard to justify and hard to enforce. The new policy allows limited use, which the authors describe as wider than GCC's position, where small contributions and tests may use AI.

The updated AGENTS.md sets guardrails. It forbids AI-written text reaching QEMU maintainers, forbids automated postings, and asks contributors to use AI to help them rather than replace their judgment. The project is also narrowing its security boundary. Crashes, assertion failures and buffer overruns will not automatically get security treatment. Only issues that can be exploited to break isolation in the virtualization use case qualify. Daniel P. Berrangé says some components, including TCG, MSHV and several other accelerators, now fall outside that boundary. The stated reason is the large volume of recent bug reports.

**Takeaways**
- If you report QEMU crashes, check whether the issue breaks isolation before filing it as a security report, because other reports may now go through normal bug handling.
- Projects weighing an AI policy can use QEMU's split between permitted code assistance and banned AI-written communication as a reference point.

## Google's A2UI 1.0 lets agents call functions on the client and get results back
- ids: 49
- topic: AI
- signal: recommended
- url: https://www.infoq.com/news/2026/12/google-a2ui-1/
- event: google a2ui release bidirectional calls
- original title: Google Releases A2UI 1.0 with Bidirectional Function Calls for Agent-Driven Interfaces
- source: InfoQ | https://www.infoq.com/news/2026/12/google-a2ui-1/
- author: Daniel Curtis
- image: https://res.infoq.com/news/2026/12/google-a2ui-1/en/headerimage/generatedHeaderImage-1796402454925.jpg
- read: 3 min
- full text: yes

> Two-way function calls let an agent-built form check availability in place, and catalog rules decide which side is allowed to invoke each function.

Google's open A2UI protocol, which lets an agent answer with a form, chart or picker instead of a paragraph of text, has reached 1.0. Renderers for React, Angular, Lit, Flutter and SwiftUI are available as open source. The Compose renderer for Android sits at 0.9.1, and its 1.0 support is still on the way. Developers can write agents in Python, TypeScript or Dart.

The main change is bidirectional function calls. Earlier versions were one-way, from agent to renderer. Version 1.0 adds callRendererFunction and callAgentFunction, each with its own response envelope. Google's example is a reservation picker that checks availability as the user browses, without a round trip through the chat stream. The approach follows a pattern where the agent references functions the host app has registered and never ships executable code.

Access rules live in the catalog. Every function sets an allowedCallers value (renderer only by default, agent only, or either side), and a call from the wrong side is refused with INVALID_FUNCTION_CALL. Anything sensitive, such as opening a URL, is tagged so it needs a live user gesture and cannot be fired by the agent alone. Google says server-side data binding means private values never enter the model's context.

**Takeaways**
- When you write an A2UI catalog, set allowedCallers deliberately for each function, since rendererOnly is the default.
- Mark any navigation or purchase function with requiresUserActivation so the agent cannot fire it on its own.

## Freehand gives models a shell, memory and a meter, and beats first-party coding harnesses on cost and speed
- ids: 70
- topic: AI
- signal: recommended
- url: https://microsoft.github.io/FreeHand/
- event: freehand agent harness shell memory
- original title: Freehand: The Bitter Lesson Comes to Agent Harnesses
- source: microsoft.github.io | https://microsoft.github.io/FreeHand/ | via TLDR AI
- author: Zezi Zeng et al.
- image: https://microsoft.github.io/FreeHand/social-preview.png
- read: 4 min
- full text: yes

> The Microsoft Research team reports better scores and 49% lower cost than Codex, Claude Code and Gemini CLI on frontier models, but the advantage flips for weaker models.

Freehand is a general-purpose agent harness from researchers at Microsoft Research and several Chinese universities. Its design rule is to give the model a shell, its own memory and a cost meter, and let it decide everything else. Most harnesses fix prompts, tool suites, timeouts and compaction thresholds before the model sees the task. Freehand keeps the descriptive prompt to about 200 words, offers a single bash interface where the model sets each command's timeout, and lets the model prune its own conversation history.

The authors report that Freehand outscored the first-party harness of every frontier model they tested, Codex, Claude Code and Gemini CLI, in all 11 settings. It averaged 5.1 points higher at 49% lower cost. In a side-by-side rerun, each of the other harnesses took 17 to 62% longer. Freehand also beat OpenCode, Pi, DeepSeek's harness, and a bash-only harness that kept fixed workflows. With lower-tier models, the first-party harnesses came out ahead again.

The lesson the authors draw is that a harness should make fewer decisions as models get stronger. The evidence is their own benchmark runs across five domains and three frontier model families, not independent replication. Anyone deciding whether to adopt the approach should run the comparison on their own tasks.

**Takeaways**
- If your agent relies on fixed compaction thresholds, test whether letting the model manage its own history matches the results on your workload.
- Treat the 49% cost figure as the authors' measurement and rerun it on your own tasks before budgeting around it.

## Android 18 Beta 1 adds per-process soft memory limits for background services
- ids: 60
- topic: Infra
- signal: recommended
- url: https://developer.android.com/blog/posts/the-first-beta-of-android-18
- event: android 18 beta
- original title: The first beta of Android 18
- source: developer.android.com | https://developer.android.com/blog/posts/the-first-beta-of-android-18 | via TLDR Tech
- author: Matthew McCullough
- image: https://developer.android.com/static/blog/assets/ABL_178_The_First_Beta_of_Android_18_DESIGN_Header_and_metadata_6c20f654c2_Z2aoDQH.webp
- read: 18 min
- full text: yes

> Google is moving Android to biweekly beta drops, and Platform Stability is targeted for February, which leaves developers a short window to test app-breaking changes.

Google has released the first Beta of Android 18 (API level 38), starting a biweekly beta cycle that runs alongside the tail end of the Android 17 QPR3 beta. The release extends the memory management work of Android 17. Its headline is per-process soft memory limits for background services. Other changes include a lock-free MessageQueue for all apps, time-based garbage collection and verification updates in the Android Runtime, new system I/O APIs, and an inline camera tile in the Photo Picker.

Google says new features and fixes will land in beta over the air as soon as they pass internal validation, instead of waiting for monthly milestones. Android 18 is also the annual major SDK release. It includes planned app-breaking behavior changes and the only NDK updates of the year. Platform Stability, when the final SDK and NDK APIs and most app-facing behaviors are locked, is targeted for February.

**Takeaways**
- Test background services under the new soft memory limits now, since Beta 1 introduces them and they can reclaim work the app expects to keep.
- Review the API 38 behavior changes before the February Platform Stability milestone, when the app-facing behavior becomes effectively final.

## Apple reportedly explores an App Store for AI agents that would plug apps into Siri
- ids: 139
- topic: Startups
- signal: notable
- url: https://apple.slashdot.org/story/26/12/07/1958220/apple-is-embracing-a-legacy-approach-to-software
- event: apple app store ai agents
- original title: Apple Is Embracing a 'Legacy Approach To Software'
- source: Slashdot | https://apple.slashdot.org/story/26/12/07/1958220/apple-is-embracing-a-legacy-approach-to-software
- author: BeauHD
- full text: no

> Bloomberg's Mark Gurman says the model would keep the App Store's business structure, which he calls a legacy approach that may not close Apple's AI gap.

Apple is reportedly exploring an App Store for AI agents. The idea would let developers bundle their apps with dedicated AI agents that can integrate with Siri. Bloomberg's Mark Gurman reports it and says Apple has held internal discussions about it. He frames the plan as preserving the App Store's lucrative business model, while calling that a legacy approach to software that may not be enough for Apple to catch up in AI.

The original report is paywalled, and this summary relies on the standfirst and a short excerpt. Timing, pricing, review rules and which agents would be eligible are not known from what could be read.

## Project Gutenberg is back online after a two-week outage caused by an intruder using the late CEO's credentials
- ids: 158
- topic: Security
- signal: notable
- url: https://news.slashdot.org/story/26/12/07/0645234/project-gutenberg-suffers-two-week-outage-after-cyberattack-vandalized-book-pages-with-porn-links
- event: project gutenberg cyberattack outage
- original title: Project Gutenberg Suffers Two-Week Outage After Cyberattack Vandalized Book Pages with Porn Links
- source: Slashdot | https://news.slashdot.org/story/26/12/07/0645234/project-gutenberg-suffers-two-week-outage-after-cyberattack-vandalized-book-pages-with-porn-links
- author: EditorDavid
- full text: no

> Attackers used the login of the library's late CEO to add links to adult sites across popular book pages, and the foundation says it has found no data theft.

Project Gutenberg was offline for more than two weeks after an intruder used credentials that belonged to its late CEO to add links to pornographic sites to popular book pages. The Register reported the story, and Eric Hellman, executive director of the Project Gutenberg Literary Archive Foundation, confirmed the details. The incident happened on November 15, and a staffer discovered it a few hours later. Internal systems were compromised, but Hellman reported no data theft.

The case shows what happens when a departed leader's login still works. The summary here relies on the report's standfirst and excerpt, so the exact access path and the remediation steps are not covered.

**Takeaways**
- Audit accounts that belong to former staff and leaders, and disable or rotate any credentials that are still active.
- If you run a public content site, watch for bulk edits that add outbound links, which can be a sign of this kind of takeover.

## JEP 546 lets ZGC size its own heap in JDK 28, behind an opt-in flag
- ids: 35
- topic: Languages
- signal: notable
- url: https://www.infoq.com/news/2026/12/jep-546-jdk-28/
- event: zgc adaptive heap sizing jdk
- original title: JEP 546 Lets ZGC Size Its Own Heap in JDK 28, Behind an Opt-In Flag
- source: InfoQ | https://www.infoq.com/news/2026/12/jep-546-jdk-28/
- author: A N M Bazlur Rahman
- image: https://res.infoq.com/news/2026/12/jep-546-jdk-28/en/headerimage/generatedHeaderImage-1796589673429.jpg
- read: 3 min
- full text: yes

> Enabled with -XX:+ZAdaptiveHeapSizing, the collector sizes its heap against its own CPU cost, and the existing sizing options keep working.

JDK 28 includes JEP 546, which gives ZGC a say in its own maximum heap. The feature is disabled out of the box; you enable it with the -XX:+ZAdaptiveHeapSizing flag. ZGC already resizes its generations, scales its GC threads and returns unused memory to the operating system. What it could not do was choose its own ceiling. The maximum heap was a fixed choice, and the existing workaround, -XX:SoftMaxHeapSize, is only a soft limit.

With adaptive sizing on, the default maximum heap becomes 100% of physical memory minus a small reserve, up from 25%. ZGC monitors its own GC CPU use and adjusts the heap to hold a target intensity, set with -XX:ZGCIntensity, whose default is 5. Lower values make ZGC collect less often, which saves CPU but uses more memory. The JEP leaves the link between the value and real CPU use unspecified, so it can change in later releases.

Existing sizing flags still work, so current command lines behave as before. The case study packs several applications into one container and has ZGC balance CPU against memory so each stays inside the limit. The authors frame it as a resource-sharing demonstration, not as production benchmark data.

**Takeaways**
- Test adaptive sizing inside your real container limits before enabling it, since the new default ceiling is most of physical memory rather than a quarter of it.
- Benchmark ZGCIntensity values against your workload, because the setting trades GC CPU for resident memory in a way the JEP does not quantify.

## The Ember 7.4 LTS candidate raises minimum browser versions and ships no new features
- ids: 78
- topic: Dev Tools
- signal: notable
- url: https://blog.emberjs.com/ember-released-7-4
- event: ember release lts browser support
- original title: Ember 7.4 Released
- source: blog.emberjs.com | https://blog.emberjs.com/ember-released-7-4 | via TLDR Dev (Web Dev)
- image: https://blog.emberjs.com/images/logos/e-icon.png
- read: 6 min
- full text: yes

> Ember's first browser floor change since version 6.0 comes with a rendering speed-up and fixes that make renderComponent and the test helpers built on it more dependable.

Ember 7.4 is an LTS candidate, and the release is deliberately quiet. It adds no features and no deprecations. It fixes six bugs, three of which make renderComponent and the test helpers built on it more reliable, and it makes rendering a little faster. The minimum browser list also changes, for the first time since Ember 6.0. Under Ember's policy the floor is the oldest version that is the latest release, the latest extended-support release, or still above 0.25% global usage, and it can never move backward. The release notes name Firefox 121, Edge 149 and Safari 16.6 as the new minimums.

Older browsers may keep working, but Ember will no longer explicitly support them or fix bugs for them. The change applies to ember-source itself. Which browsers your application code compiles for is still set in your own app configuration.

Timing matters for LTS planning. A release must be stable for six weeks before it can be promoted, and after promotion it gets 36 weeks of bugfixes and 54 weeks of security updates.

**Takeaways**
- Compare your analytics with Ember 7.4's new browser floor before upgrading, since you may need to keep compile targets or polyfills for browsers that are now unsupported.

## PostgreSQL 19's pg_stat_lock view exposes lock waits and fast-path overflow
- ids: 185
- topic: Infra
- signal: notable
- url: https://dzone.com/articles/postgresql-pg-stat-lock
- event: postgresql 19 lock statistics view
- original title: PostgreSQL 19: Monitoring Lock Contention and Fast-Path Overflow With pg_stat_lock
- source: DZone | https://dzone.com/articles/postgresql-pg-stat-lock
- author: Vahid Yousefzadeh
- image: https://dz2cdn1.dzone.com/storage/article-thumb/19329961-thumb.jpg
- read: 8 min
- full text: yes

> The new cluster-wide view counts lock waits and their total time, and it flags relation locks that overflow the fast-path slots.

PostgreSQL 19 adds pg_stat_lock, a view of cumulative lock statistics across the whole database cluster. It returns one row per lock type, such as relations or transaction IDs, with five columns: the number of qualifying waits, the total time spent waiting in milliseconds, a count of fastpath_exceeded events, and the time the statistics were last reset. The counters start at zero, and the view returns 12 rows in the author's test environment.

The fastpath_exceeded column answers a question that waits alone cannot. It counts the times a lock could not take the fast path because the available slots were used up, which pushes the work onto the slower lock manager. A rising count on relation locks suggests that queries touching many tables at once are competing for locks. The author uses two scenarios to show how the wait counts and the overflow counts can be read together.

**Takeaways**
- On PostgreSQL 19, track fastpath_exceeded next to waits. A rising count on relation locks points to queries that touch many tables at once.

## DMARC moves to RFC 9989, and a server that ignores the removed pct tag turns a 25% rollout into 100%
- ids: 161
- topic: Security
- signal: notable
- url: https://www.freecodecamp.org/news/dmarc-rfc-9989-changes/
- event: dmarc rfc 9989 pct tag
- original title: What Changed in DMARC in 2026? How to Update Your Records for RFC 9989
- source: freeCodeCamp News | https://www.freecodecamp.org/news/dmarc-rfc-9989-changes/
- author: Furqan Ashraf
- image: https://cdn.hashnode.com/uploads/covers/5e1e335a7a1d3fcc59028c64/35108b2f-fd6f-4ec5-bdd6-e4b8478af772.png
- read: 21 min
- full text: yes

> Existing records keep working because servers ignore unknown tags, but the removed pct tag is the one that can silently widen enforcement.

DMARC, the email standard that lets domain owners tell receiving servers what to do with unauthenticated mail, was defined by RFC 7489 from 2015. In May 2026 it was replaced by RFC 9989. Records written for the old version still work, since a server following the new spec ignores tags it does not recognize.

The exception is pct, the tag that limits a policy to a share of failing mail during a rollout. RFC 9989 removes it. pct only works on receivers that honor it; the rest will enforce the policy against every failing message, which turns a deliberate 25% rollout into a 100% one with no edit on your end. The fix is to rewrite the record so the rollout does not depend on that tag. The author walks through the three new tags RFC 9989 adds and shows how to check who sends mail as your domain using a Google aggregate report.

Deliverability is at stake as well. Major providers now demand a DMARC record from high-volume senders, so an accidental jump to full enforcement can also block legitimate messages.

**Takeaways**
- If a DMARC record still uses pct, rewrite it before a server that ignores the tag applies full enforcement to your mail.
- Review aggregate reports for unfamiliar senders before you tighten your policy.

## Allstate's CEO says a week-plus tech outage was deliberate, but he won't say what prompted it
- ids: 118
- topic: Security
- signal: notable
- url: https://techcrunch.com/2026/12/07/allstate-ceo-says-widespread-tech-outage-was-necessary-and-done-intentionally/
- event: allstate tech outage intentional
- original title: Allstate CEO says widespread tech outage was ‘necessary’ and done ‘intentionally’
- source: TechCrunch | https://techcrunch.com/2026/12/07/allstate-ceo-says-widespread-tech-outage-was-necessary-and-done-intentionally/
- author: Sarah Perez
- image: https://techcrunch.com/wp-content/uploads/2026/11/allstate-GettyImages-2291452807-Medium-1.jpeg?w=640
- read: 3 min
- full text: yes

> Tom Wilson told agency owners the shutdown was intentional and part of the company's resilience plans, without confirming whether a cyberattack happened.

Allstate's tech outage disrupted operations for more than a week, starting on November 23, just before the Thanksgiving holiday. In an internal podcast for insurance agents, which TechCrunch obtained and verified, CEO Tom Wilson said the outage was "necessary," that it was done quickly, and that the company did it on purpose. He said its operational resilience plans worked and kept the company available for customers at the busiest time.

Wilson did not say what triggered the shutdown or whether the company had been attacked. He said sharing certain details could let others get around Allstate's security measures. He also acknowledged that the shutdown strained agencies and that internal communication was poor, saying "Not everything was perfect." Allstate did not respond to requests for comment. On December 1 it had said that most customer support services were back up and running.

**Takeaways**
- If you rely on Allstate services, treat the December 1 statement as the latest official word, since the CEO's remarks did not add a cause.

## California's Assure Act would put third-party safety auditors inside major AI companies
- ids: 107
- topic: AI
- signal: notable
- url: https://www.engadget.com/2338858/california-bill-would-place-third-party-safety-auditors-in-major-ai-companies/
- event: california assure act ai auditors
- original title: California bill would place third-party safety auditors in major AI companies
- source: Engadget | https://www.engadget.com/2338858/california-bill-would-place-third-party-safety-auditors-in-major-ai-companies/
- author: Anna Washenko
- image: https://www.engadget.com/img/gallery/california-bill-would-place-third-party-safety-auditors-in-major-ai-companies/l-intro-1796687050.jpg
- read: 2 min
- full text: yes

> The bill, sponsored by Attorney General Rob Bonta and AI safety groups, would also let the state pause the development or use of models.

A California bill would embed third-party auditors inside large AI businesses such as OpenAI and Anthropic, with a remit to examine how advanced models are built for safety. Under the Assure Act, the state could also pause a model's development or use, and existing AI rules would reach smaller firms and more kinds of models. Attorney General Rob Bonta and a set of AI safety nonprofits back the measure. Its author, Rebecca Bauer-Kahan, chairs the Assembly's privacy and consumer protection committee and argues that rising model capability raises the stakes. The full bill text has not been published yet.

A separate state Senate measure, the Keeping Human Control of AI Act from Senator Josh Becker, would let the Governor's Office of Emergency Services step into frontier model development. It would allow the office to set limits on compute for frontier development, delay internal deployments of those models, and require AI companies to devote a minimum share of their compute to risk mitigation. Together the two bills show the state moving from disclosure toward direct control over how frontier models are built and released.
