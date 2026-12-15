---
date: 2026-12-15
edition: 84
schema_version: 1
generated_at: 2026-12-15T01:38:54+00:00
sources_ok: 43
sources_total: 47
fetched: 397
candidates: 196
full_text: 27
---

# The Brief

- Government networks were hit hard today. A Microsoft IIS flaw (NemesIIS) keeps compromising servers, and a separate intrusion reached 81 US agencies in about 13 hours, with researchers suspecting open-source AI attack tooling in both.
- Agents are moving into everyday products. OpenAI's Skydive gives ChatGPT desktop users voice control of their computer, Google rebuilt Gemini around a proactive agent, and AWS published cost controls for agent fleets that can otherwise run up bills overnight.
- Open weights kept shipping: DeepSeek's new Flash checkpoint is released under an MIT license, Cloudflare's Clef 2 under Apache 2.0, and Buoyant's Kinference is built for running such models on your own Kubernetes cluster.
- Reliability and cost pressure show up in infrastructure. Microsoft 365 went down again in Europe, Wikimedia says memory shortages tripled its hardware bill, and Cloudflare cut DNS rebuild memory by 85 percent.
- Several performance and safety claims come from the authors' own setups, including a Superpowers plugin test, Microsoft's refusal-removal study and Cloudflare's Clef 2 scores, so they need an independent check before anyone budgets on them.

# Stories

## DeepSeek's 1214 Flash update adds stronger computer control under an open MIT license
- ids: 2, 188
- topic: AI
- signal: must-read
- url: https://api-docs.deepseek.com/zh-cn/updates/
- event: deepseek flash 1214 release open weights
- original title: DeepSeek-v4.1-Flash-1214
- source: api-docs.deepseek.com | https://api-docs.deepseek.com/zh-cn/updates/ | via Hacker News
- source: VentureBeat | https://venturebeat.com/technology/deepseek-v4-1-flash-1214-arrives-as-open-weights-under-mit-license-with-autonomous-desktop-control
- image: https://api-docs.deepseek.com/zh-cn/img/deepseek-social-card.jpeg
- read: 5 min
- discuss: https://news.ycombinator.com/item?id=50889013 | Hacker News | 1874 points | 810 comments
- full text: yes

> DeepSeek has refreshed its fast model with a focus on agents that operate a desktop, and the weights are open for anyone to run.

DeepSeek has replaced its V4.1-Flash model with a December 14 build, DeepSeek-V4.1-Flash-1214, across its web app, mobile app and API. The API name and prices stayed the same, so existing integrations pick up the new model without changes. The company reports gains over the October release on several agent benchmarks, including 61.1 on Terminal Bench 4.1 and 83.3 on OSWorld V2.1, and says the model was trained on a mix of Nvidia GPUs and Huawei Ascend chips.

The main change is computer use. Once a user grants permission, the model can run a desktop in the background, read the screen and carry out multi-step tasks. Its computer-use capability can be called from DeepSeek's own harness and from third-party agent frameworks, including Claude Code and OpenCode. DeepSeek also says parallel tool calls cut the number of waits for tool results, which shortens end-to-end task time while keeping output length close to the previous version.

Two caveats matter before anyone relies on these numbers. The coding-agent scores were measured inside Claude Code, not a neutral harness, and the OSWorld figure comes from an 82-question subset with no internet access, so the model could not look up answers. The open-weight release under the MIT license is the bigger practical change for teams that want to self-host, because it removes the need to route sensitive desktop tasks through a vendor API.

**Takeaways**
- If you call DeepSeek's API, confirm which model version your Flash endpoint now serves, since the model name did not change.
- Rerun your own computer-use tasks before trusting the OSWorld figure, which came from a restricted subset.
- Read the MIT license terms on the weights before you self-host them in a product.

## 81 US government agencies breached in 13 hours through a Microsoft IIS flaw, with AI tooling suspected
- ids: 161
- topic: Security
- signal: must-read
- url: https://www.zdnet.com/innovation/us-government-ai-attack-microsoft-iis-vulnerability-nasa/
- event: government agencies iis artex attack
- original title: 81 US agencies hit by AI hack exploiting Microsoft vulnerability – what we know
- source: ZDNet | https://www.zdnet.com/innovation/us-government-ai-attack-microsoft-iis-vulnerability-nasa/
- author: Radhika Rajkumar
- image: https://www.zdnet.com/wp-content/uploads/sites/3/aicapitol-GettyImages-2292320621.jpg
- read: 3 min
- full text: yes

> The attack reached NASA, the Department of Energy and two nuclear research sites, and the intruders took credentials and mailbox files from at least one agency.

Security firms and Reuters report that at least 81 federal, state and local government bodies were compromised in a short burst of intrusions on December 9 and 10. Infrawatch says the attackers planted web-shell backdoors on 81 US government servers in about 13 hours and gained full system-level control on 31 of them. Seven federal agencies, three federal courts and ten state agencies were among the sites it counted. Reuters named NASA, the Patent Office and the Department of Energy, along with the Oak Ridge National Laboratory and the Nevada National Security Site.

The entry point was a critical Microsoft IIS vulnerability that Microsoft patched in an emergency update last week, after saying it was aware of active exploitation. Infrawatch believes the attackers used ARTEX, an open-source agentic AI tool, which it estimates completed about 928 tasks, more than one a minute. The same tool was reportedly part of an attack on the College Board last month. Reuters said it could not immediately establish how severe each intrusion was, and the stolen data it has seen includes credentials and mailbox files from NASA.

The AI attribution is still the researchers' suspicion rather than an official finding, and the tally of 81 comes from a private report that a news agency has checked only in part. What is clear is the pace. Once a patch is public, an automated tool can move from a known flaw to full control of many hosts before most administrators have finished their first round of updates.

**Takeaways**
- Confirm the emergency IIS patch is installed on every web-facing and internal server, not only the public ones.
- Search IIS hosts for unfamiliar web shells in script and application directories, and review credentials reachable from those machines.
- Watch for agency disclosures or a Reuters follow-up that gives the true number of affected systems.

## NemesIIS, a 9.8-severity Windows IIS flaw, keeps compromising servers days after its patch
- ids: 15
- topic: Security
- signal: must-read
- url: https://arstechnica.com/security/2026/12/one-of-the-most-critical-windows-vulnerabilities-ever-keeps-getting-hammered/
- event: nemesiis iis windows vulnerability exploitation
- original title: One of the most critical Windows vulnerabilities ever keeps getting hammered
- source: Ars Technica | https://arstechnica.com/security/2026/12/one-of-the-most-critical-windows-vulnerabilities-ever-keeps-getting-hammered/
- author: Dan Goodin
- image: https://cdn.arstechnica.net/wp-content/uploads/2023/09/code-vulnerability-security-1000x648.jpg
- read: 2 min
- full text: yes

> Researchers now count thousands of affected servers and hundreds of web shells, and defenders are told to treat any server left unpatched for hours as compromised.

The vulnerability, tracked as NemesIIS under CVE-2026-142748 and rated 9.8 out of 10, lets attackers run code on IIS, the web server built into Windows. Attacks started within hours of Microsoft's monthly patch release, and by Thursday Huntress reported more than 3,000 servers across 2,724 customer organizations as impacted. Each new wave has widened the list, and the attacks are continuing.

Over the weekend, reports said attackers planted web shells on as many as 90 .gov websites, and that nearly 600 web shells were found across commercial, educational, government and healthcare networks. The attacker-side workspaces were exposed with no authentication and contained Simplified Chinese text. Those tools reportedly point to Artex, the same agentic offensive framework named in the separate federal breach, used to chain attacks together quickly. Public exploit code and a simple attack path help explain how fast compromises spread.

The advice from defenders is blunt. A server that was not patched within the first few hours of release should be treated as compromised, not merely exposed. That changes the job from patching alone to patching plus a search for implanted access, because a web shell survives after the flaw is closed.

**Takeaways**
- Patch every IIS host for CVE-2026-142748, then hunt for web shells rather than assuming the patch closes the intrusion.
- Treat any public-facing host that stayed unpatched through the first hours of release as possibly compromised, and review its logs.
- Rotate credentials that were reachable from affected IIS servers.

## OpenAI launches Skydive, a voice-driven computer-use mode in the ChatGPT desktop app
- ids: 90, 1, 91, 92, 135, 186
- topic: AI
- signal: must-read
- url: https://techcrunch.com/2026/12/14/openais-skydive-offers-high-speed-voice-controlled-computer-use/
- event: openai skydive voice computer control
- original title: OpenAI’s Skydive offers high-speed voice-controlled computer use
- source: TechCrunch | https://techcrunch.com/2026/12/14/openais-skydive-offers-high-speed-voice-controlled-computer-use/
- source: openai.com | https://openai.com/index/meet-skydive/ | via Hacker News
- source: The Verge | https://www.theverge.com/ai-artificial-intelligence/1055846/openai-skydive-chatgpt-computer-use
- source: Slashdot | https://slashdot.org/story/26/12/14/1958229/openais-skydive-feature-lets-users-control-a-computer-by-talking-to-it
- source: TechRadar | https://www.techradar.com/ai-platforms-assistants/openais-skydive-is-so-much-more-than-voice-control-for-your-mac-and-its-demo-nearly-brought-me-to-tears
- source: VentureBeat | https://venturebeat.com/orchestration/openai-unveils-skydive-a-persistent-audio-visual-agent-that-controls-your-entire-computer-by-voice-in-near-realtime
- author: Tim Fernholz
- image: https://techcrunch.com/wp-content/uploads/2026/12/Hero-Video-Thumnail-e1797274362137.png?w=1024
- read: 3 min
- discuss: https://news.ycombinator.com/item?id=50895017 | Hacker News | 1029 points | 963 comments
- full text: yes

> The feature runs about 17 times faster than ChatGPT's existing voice mode, but it burns through plan allowances quickly and needs a new safety design.

OpenAI launched Skydive as a feature in the desktop ChatGPT app that lets a user control the computer by speaking to its models. The company says it responds about 17 times faster than its existing voice offering. In a live demo on Monday, three OpenAI engineers used spoken instructions to play a number game, write an email and sketch a diagram explaining the product.

Speed comes with a cost. Skydive is limited to Pro users, and it draws heavily on tokens. On the $100 monthly plan, a user gets about five hours of Skydive a week before exhausting the allowance, and the $500 plan gets about 25 hours. In its fastest mode, the feature can click 300 times a minute, which OpenAI says is about 26 times faster than its Terra model in ChatGPT. Those limits suggest the product will be used in bursts rather than all day.

The more novel part is safety. Prompt-by-prompt checks, which OpenAI uses in its other tools, do not work at real-time speed, so the company built a two-stage system. A probe reads the model's internal activations and flags possible misbehavior, and a second reasoning system reviews the flagged actions. Whether that holds up once many people run long sessions on live machines is still unknown.

**Takeaways**
- If you test Skydive on a work machine, log each click and keystroke it performs, because the review path is the main control.
- Plan around the weekly hour caps on your plan rather than the number of prompts you expect to send.

## OpenAI posts an 82-page preprint claiming a proof of the abc conjecture
- ids: 81
- topic: AI
- signal: must-read
- url: https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf
- event: openai abc conjecture proof
- original title: OpenAI Presents a Proposed Proof of the ABC Conjecture
- source: github.com | https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf | via TLDR AI
- full text: no

> The claim is for a stronger form of the conjecture than the usual statement, and it has not yet been checked by mathematicians outside the authors.

OpenAI has posted an 82-page preprint that claims a proof of the abc conjecture, a long-standing open problem in number theory. This story is written from the headline and standfirst of the report, not from the paper itself, so the details below are limited to what those summaries state. The standfirst says the preprint gives an explicit bound where the conjecture only asserts that one exists, and that the bound can be computed for any rational exponent.

The summary also says the paper contains a second proof, independent of the first, and that the result carries over to every fixed number field. OpenAI maintains it reached the result without having seen an earlier Claude-assisted attempt by Alpöge, whose Lean files stated the claims but supplied no proofs. How the two efforts compare in substance is not something the summary addresses.

A preprint is not a proof until specialists have checked it, and a paper of this length needs careful reading before anyone can call the argument complete. Formal verification in Lean would settle the question faster, and the summary does not say whether the OpenAI argument has been machine-checked.

**Takeaways**
- Treat the claim as unverified until mathematicians publish reviews or a formal verification appears.
- Check whether the preprint includes machine-checked proof files, since the summary does not say.

## Cloudflare signs an $8.6 billion seven-year deal to supply compute for AI agents
- ids: 122
- topic: Startups
- signal: recommended
- url: https://tech.slashdot.org/story/26/12/14/2239230/cloudflare-signs-86-billion-ai-deal-raises-revenue-forecasts
- event: cloudflare ai agent compute deal
- original title: Cloudflare Signs $8.6 Billion AI Deal, Raises Revenue Forecasts
- source: Slashdot | https://tech.slashdot.org/story/26/12/14/2239230/cloudflare-signs-86-billion-ai-deal-raises-revenue-forecasts
- author: BeauHD
- full text: no

> The contract is one of the largest single commitments Cloudflare has disclosed, and it lifted the company's full-year revenue forecast.

Cloudflare has committed to a deal lasting seven years and valued above $8.6 billion, with a buyer it has not named beyond saying it is a US AI firm. The bulk is $7.9 billion for CPU capacity, with more than $750 million for cloud services, both aimed at agents that run at scale. This story is written from the headline and standfirst, since the full article was not retrieved, so the breakdown above is what the summary states.

Cloudflare says it will deliver about 45 percent of the CPU capacity by the end of its fiscal second quarter of 2027 and reach full deployment by the end of fiscal 2027. The company raised its full-year revenue forecast to nearly $3 billion. Because the customer is unnamed, the revenue timing and the risk of concentration both depend on how one buyer uses that capacity.

**Takeaways**
- Watch Cloudflare's next earnings for how much of the contract converts into recognized revenue.
- Teams that buy agent compute from edge providers should compare CPU pricing against their current cloud commitments.

## Cloudflare cuts DNS zone rebuild memory by 85 percent with targeted builds
- ids: 20
- topic: Infra
- signal: recommended
- url: https://www.infoq.com/news/2026/12/cloudflare-targeted-dns-builds/
- event: cloudflare dns zone builder targeted builds
- original title: Cloudflare Cuts DNS Build Delay and Memory Use with Targeted Zone Builds
- source: InfoQ | https://www.infoq.com/news/2026/12/cloudflare-targeted-dns-builds/
- author: Mark Silvester
- image: https://res.infoq.com/news/2026/12/cloudflare-targeted-dns-builds/en/headerimage/header-1797195636161.jpeg
- read: 2 min
- full text: yes

> Most zone-setting changes now update only the affected records, and a replay-tolerant scheduler keeps the write path safe.

Cloudflare's DNS Zone Builder can now handle some zone-setting changes by rebuilding only the affected records instead of the full zone. A planning step works out what changed, and a scheduler batches pending work for each zone. Peak memory dropped from 79 GiB to 12 GiB, an 85 percent cut, and average use went from 49 GiB to 7 GiB.

Most of the gain comes from better input data. The event producer now records which fields changed, along with old and new values where available, so the planner can pick the smallest build that is safe. The builder then checks live settings before it runs, because they may have moved while the work sat queued. Over 24 hours, 92.95 percent of builds skipped a full rebuild, and in a side-by-side test the worst p99 delay spike dropped from 14.6 minutes to 1.21 minutes.

The design accepts a trade-off. Because the Kafka offset advances only when earlier messages have finished, a restart can replay completed work. Cloudflare says it prefers repeated work to losing a change. Both measurements stop at the write to Quicksilver, before global distribution, so the end-to-end propagation time for customers is not in these numbers.

**Takeaways**
- Before adopting a similar scheduler, confirm your consumers can handle replayed messages without duplicating side effects.
- When you judge a speedup like this, measure time to global propagation as well as time to the internal write.

## Microsoft 365 outage hits Teams and OneDrive in Europe, a day after an Azure outage
- ids: 155, 10
- topic: Infra
- signal: recommended
- url: https://techcrunch.com/2026/12/14/microsoft-is-investigating-a-new-outage-affecting-microsoft-365-services-including-teams/
- event: microsoft 365 outage teams europe
- original title: Microsoft is investigating a new outage affecting Microsoft 365 services, including Teams
- source: TechCrunch | https://techcrunch.com/2026/12/14/microsoft-is-investigating-a-new-outage-affecting-microsoft-365-services-including-teams/
- source: status.cloud.microsoft | https://status.cloud.microsoft/ | via Hacker News
- author: Sarah Perez
- image: https://techcrunch.com/wp-content/uploads/2026/11/ms-outage-hero-2304360163.jpg?resize=1200,894
- read: 2 min
- discuss: https://news.ycombinator.com/item?id=50891222 | Hacker News | 254 points | 106 comments
- full text: yes

> Microsoft is rerouting traffic around an Azure Front Door routing problem in West Europe, and it has not said when full service will return.

Microsoft is looking into an outage that touches a range of Microsoft 365 products, among them Teams, the SharePoint and OneDrive file services, the web version of Office, its admin center, Defender for Office 365 and the Graph API. Most of the reports come from Europe. At the time of reporting, Outlook was not on the affected list, a contrast with November, when an outage took email and Teams down worldwide for more than a day.

Microsoft says the problem is in the Azure Front Door networking routing layer in West Europe. It is sending requests to alternative infrastructure, which is restoring some service, while the root cause is still under investigation. The company has not said whether this is connected to the Azure outage it resolved the same week. That earlier incident, it said, came from a software component fault and not an attack.

Two incidents close together raise the question of whether one regional routing layer carries too much of the collaboration load. No estimate for full recovery has been given.

**Takeaways**
- If your staff in Europe rely on Teams or SharePoint, confirm your fallback for accessing documents and meetings during outages.
- Follow the Microsoft 365 status page for the root cause, since the company has only said remediation will take time.

## Google rebuilds Gemini around a proactive, always-on agent to answer Meta's Muse
- ids: 102, 103, 160, 6
- topic: AI
- signal: recommended
- url: https://www.wired.com/story/google-takes-on-metas-muse-with-gemini-agent/
- event: google gemini agent muse
- original title: Google Takes on Meta’s Muse With Gemini Agent
- source: Wired | https://www.wired.com/story/google-takes-on-metas-muse-with-gemini-agent/
- source: Slashdot | https://tech.slashdot.org/story/26/12/14/211249/google-overhauls-its-gemini-ai-agent-to-better-compete-with-muse-and-dots
- source: The Verge | https://www.theverge.com/tech/1055733/google-gemini-ai-agent
- source: gemini.google | https://gemini.google/overview/agent/ | via Hacker News
- author: Reece Rogers
- image: https://media.wired.com/photos/6b200a5bf54a8d59471f1e84/191:100/w_1280,c_limit/GettyImages-2266464544.jpg
- read: 3 min
- discuss: https://news.ycombinator.com/item?id=50893169 | Hacker News | 405 points | 208 comments
- full text: yes

> Gemini Agent is free and keeps one continuous thread, and it can start conversations or send briefings without being asked.

Google has reworked Gemini so it behaves more like a proactive assistant. The new Gemini Agent keeps one continuous conversation thread, takes requests by text or email, and can carry out digital tasks. It can send a morning briefing based on the data sources a user connects, and it sits in its own tab inside the Gemini app and desktop site. The agent is free to use.

The launch targets Meta's Muse, which has been downloaded more than 35 million times since its September debut. Google's Josh Woodward said the design aims for simplicity, and he said proactive notifications have to be good enough that users welcome them. Gemini Agent builds on Project Mariner, a browser agent from December 2024, and on Gemini Spark, a beta announced at Google's developer conference in May.

The category is crowded. Startups including Instinct and Poke had early adopters, and OpenAI and Anthropic have competing products. Google is catching up here rather than leading, so its advantage will depend on whether a free assistant keeps people's attention once the novelty fades.

**Takeaways**
- Before connecting a calendar or inbox to Gemini Agent, check which data sources it can read and what it can send on your behalf.
- Use the morning briefing for a week and count how many alerts were useful, to judge whether the proactive notifications are worth keeping on.

## Court filings reveal Meta's Project Vellum, a plan to buy and scan millions of books for AI training
- ids: 134, 158
- topic: AI
- signal: recommended
- url: https://www.engadget.com/2345900/court-docs-detail-meta-plan-to-buy-millions-of-dollars-worth-of-books-for-ai-training/
- event: meta project vellum book scanning
- original title: Court docs detail Meta's plans to buy millions of dollars worth of books for AI training
- source: Engadget | https://www.engadget.com/2345900/court-docs-detail-meta-plan-to-buy-millions-of-dollars-worth-of-books-for-ai-training/
- source: Slashdot | https://news.slashdot.org/story/26/12/14/1653214/inside-metas-secretive-book-scanning-initiative-project-vellum
- author: Karissa Bell
- image: https://www.engadget.com/img/gallery/court-docs-detail-metas-plans-to-buy-millions-of-dollars-worth-of-books-for-ai-training/l-intro-1797281697.jpg
- read: 2 min
- full text: yes

> After courts ruled that training on pirated books was likely illegal, Meta shifted to buying and scanning published books, according to records unsealed in a publishers' lawsuit.

Recently unsealed court documents describe Project Vellum, an internal Meta effort to buy and scan millions of published books for AI training. After a judge ruled last year that training on pirated books was likely illegal, Meta reportedly moved to legally buying them, according to Politico's reporting on the records.

The records describe removing book spines to scan pages. One exchange floated spending up to $80 million on one million books over two weeks. Staff discussed hiring an army of contractors, and also buying bookstores or private libraries. It is unclear whether those targets were met. An internal slide reportedly drew the line sharply: training on books from piracy sites is not acceptable, while buying a book, cutting off the spine and scanning the pages is fine.

Meta's spokesperson pointed to the Anthropic case, where the court found training on copyrighted material to be fair use, and said courts have accepted this practice. The company did not say whether Project Vellum is still active. The question of how the books were acquired is central to the publishers' lawsuit, so the filings may shape how other AI companies source their training books.

**Takeaways**
- If you publish books or license text, review contracts for scanning or resale rights that AI companies might use.
- Watch the publishers' lawsuit for rulings on whether purchased and scanned books count as fair use.

## Microsoft researchers strip AI refusals with weight edits under 0.4 percent, and a defense leaves flaws
- ids: 33
- topic: Security
- signal: recommended
- url: https://www.microsoft.com/en-us/research/blog/small-model-edits-can-remove-ai-refusal-behavior-but-a-training-based-defense-persists/
- event: microsoft research refusal removal weight edits
- original title: Small model edits can remove AI refusal behavior, but a training-based defense persists
- source: Microsoft Research Blog | https://www.microsoft.com/en-us/research/blog/small-model-edits-can-remove-ai-refusal-behavior-but-a-training-based-defense-persists/
- author: Brenda Potts
- image: https://www.microsoft.com/en-us/research/wp-content/uploads/2026/11/FoolsGold-TWLIFB-1200x627-1.png
- read: 10 min
- full text: yes

> Refusal can be removed with edits that barely move benchmark scores, and a training-based defense did not prevent harmful answers from carrying critical flaws.

Microsoft Azure researchers showed that small edits to open-weight models can remove refusal behavior while leaving standard benchmark scores largely intact. An agent built on Claude Opus 5.5, given the weights and tools to inspect activations and edit them, changed 0.04 to 0.39 percent of the weights in Qwen3-14B and Qwen3.5-27B to remove refusals. The larger model did not need a proportionally larger edit.

The comparison point is Heretic, an automated abliteration tool that changed roughly 9 to 15 percent of the stored values in the larger model. The team then tested Fool's Gold, a defense that does not depend on refusal. With the defense in place, between 53 and 96 percent of answers to harmful requests that still looked useful contained a critical flaw. Without the defense, the share was between 0 and 32 percent.

The results suggest that a model's refusal is not the whole safety story, and that benchmark numbers can hide the damage. Teams that publish open weights need tests for harmful answers after any weight edit, because the standard scores here barely moved.

**Takeaways**
- If you ship or fine-tune open-weight models, add harmful-answer tests to release gates, since standard benchmarks barely changed.
- Plan access controls for model files on the assumption that an agent can strip refusals with small edits.

## AWS open-sources a reference framework that caps and tracks token spend for multi-agent apps
- ids: 30
- topic: AI
- signal: recommended
- url: https://www.infoq.com/news/2026/12/aws-tokenomics-agent/
- event: aws agent tokenomics framework open source
- original title: AWS Open-Sources Tokenomics Framework to Control AI Agent Costs
- source: InfoQ | https://www.infoq.com/news/2026/12/aws-tokenomics-agent/
- author: Daniel Dominguez
- image: https://res.infoq.com/news/2026/12/aws-tokenomics-agent/en/headerimage/generatedHeaderImage-1797261966031.jpg
- read: 3 min
- full text: yes

> The Agent Tokenomics Framework enforces per-user and per-session quotas inside the agent loop, because billing data can lag by hours.

AWS has put out the Agent Tokenomics Framework, a reference design for keeping token spend in check for multi-agent apps running on Amazon Bedrock AgentCore. It addresses the cost problems that show up after a pilot, when loops, repeated tool calls and growing context add up across sessions. Billing data can trail by hours, so an out-of-control run can rack up charges before anyone is alerted.

The sample is a customer-support app built on the Strands Agents SDK. A Claude Sonnet 5.5 orchestrator sends questions to Claude Haiku 5.5 specialists. Each turn publishes usage events to EventBridge, which a Lambda function writes to a DynamoDB table. A reporting side then queries that table and breaks spend down by agent, user and time window. Limits are enforced inside the loop: each user gets daily and monthly quotas, and there are also a per-minute throttle, ceilings per agent and a cap per session, all checked before any model call.

Five optimizations are toggled by feature flags: where prompt caches sit, how context gets trimmed, routing simpler prompts to a cheaper model, tuning the system prompt, and using AgentCore Memory as a baseline. AWS does not publish savings for its sample app. The only savings numbers come from SourceFuse, a partner, which reports that its deterministic workflows saved between 30,000 and 45,000 tokens on each run, and lowered revision-related token consumption by 70 to 80 percent in particular workflows.

**Takeaways**
- Add per-user quotas to the agent loop before launch, rather than after the first billing surprise.
- Run the framework's baseline and candidate feature sets on your own traffic before budgeting for any savings.

## Test of 42 coding issues finds the Superpowers plugin lowers solve rates for two Codex models
- ids: 78
- topic: Dev Tools
- signal: recommended
- url: https://www.randalolson.com/2026/12/12/superpowers-plugin-coding-agent
- event: superpowers plugin codex coding benchmark
- original title: The Superpowers plugin is probably making your AI coding agent worse
- source: randalolson.com | https://www.randalolson.com/2026/12/12/superpowers-plugin-coding-agent | via TLDR AI
- author: Dr Randal S Olson
- image: https://www.randalolson.com/assets/2026/12/superpowers-sol-preview.png
- read: 4 min
- full text: yes

> The plugin makes the agent write a spec, a plan and tests before coding, and on this test it solved fewer issues with the two strongest models.

A developer tested the Superpowers plugin for Codex against 42 real coding issues. Thirty came from the hard split of Longtail-SWE, a set of less common languages, and 12 were Python, TypeScript and Go issues from SWE-bench-Live. Every patch had to pass all required checks to count as a solve. The plugin makes the agent write a specification and implementation plan, then test and review its work before handing it back.

With the plugin, Codex running the Sol and Terra models solved fewer issues and took longer, while the smaller Luna model solved more. The author concludes the plugin may suit smaller models better and is best left off when a top-tier model is available. The slowdown comes from the time spent on documents, tests and reviews.

The result comes from one author, one agent setup and a sample of 42 issues per configuration. The benchmark repository includes its methods and rerun instructions, so the claim can be checked rather than taken on trust.

**Takeaways**
- Before keeping a process plugin, run your own task set with and without it on the model you actually use.
- If your agent uses a smaller model, test the plugin there first, since the results favored it on the weakest model.

## Miro removes 12-year-old Angular.js code in 30 working days with coding agents
- ids: 85
- topic: Engineering
- signal: recommended
- url: https://miro.com/articles/engineering/how-miro-got-rid-of-angular-in-thirty-working-days/
- event: miro angularjs removal coding agents
- original title: How Miro got rid of a 12-year-old Angular.js legacy in 30 working days
- source: miro.com | https://miro.com/articles/engineering/how-miro-got-rid-of-angular-in-thirty-working-days/ | via TLDR Dev (Web Dev)
- read: 11 min
- full text: yes

> One engineer and a lot of coding agents finished a migration that had stalled for years, with a human reviewing every change before it merged.

Miro has removed Angular.js from its web client, finishing work that had stalled for years. The client's first commit importing Angular.js dates to 2014, and the framework reached end of life at the close of 2021. In July, one engineer began the work with 166 references in place. By mid-August, with 130 left, a staffing proposal for two to three more quarters of dedicated work had been drafted but not sent. The last pull request merged in early September, after 56 merged pull requests over about 30 working days.

The obstacle was never only the code. Miro had built bridges so React could render Angular.js components and the reverse, which let teams keep shipping and removed pressure to finish. Some removals needed behavior knowledge held by the product teams that own each feature. The author says the agents were confidently wrong more than once, and that one P3 issue came up along the way. The author reviewed every change before it merged.

For a TypeScript monorepo of about 7 million lines, deployed roughly 11 times a day, the case is that agents can finish long-stalled migrations when a human checks each change. It is one team's account, and it does not show what the same work would cost in a different codebase.

**Takeaways**
- Before estimating a migration, count the references and measure what your compatibility bridges cost to keep.
- Keep a human review gate on agent-made changes, since the author found confident errors more than once.

## rqlite v10.9.0 makes every cluster node agree on what the current time is
- ids: 84
- topic: Infra
- signal: notable
- url: https://philipotoole.com/teaching-distributed-sqlite-to-agree-on-what-time-it-is/
- event: rqlite sqlite clock timestamp replication
- original title: Teaching distributed SQLite to agree on what time it is
- source: philipotoole.com | https://philipotoole.com/teaching-distributed-sqlite-to-agree-on-what-time-it-is/ | via TLDR Dev (Web Dev)
- author: Philip O'Toole
- image: https://philipotoole.com/wp-content/uploads/2026/12/vfs-1.png
- read: 5 min
- full text: yes

> Time-dependent SQL like datetime('now') previously gave different results on each node, and the fix takes control of SQLite's clock rather than rewriting statements.

rqlite replicates SQL statements through the Raft log, and each node replays them against its own SQLite copy. A time function such as datetime('now') is evaluated separately on each node, so the nodes can disagree, and a node that joins later receives different data. That risk exists for any write that depends on the clock.

Earlier releases handled this by parsing each statement on the node that received it and rewriting time functions as literal values. That approach had gaps. Parser coverage of valid SQLite syntax was incomplete, and time functions passed as bound parameters could not be rewritten. Applications could avoid all of this by writing literal timestamps themselves, but that put the burden on each client.

Version 10.9.0 instead takes control of SQLite's clock, so every node evaluates CURRENT_TIMESTAMP the same way without rewriting the SQL. This is a correctness fix for replicated data, not a speed change.

**Takeaways**
- Search your writes for datetime('now') or CURRENT_TIMESTAMP, and test them against a node that joins late.
- Upgrade to v10.9.0 and replay an existing Raft log in staging before relying on the new behavior.

## ClickHouse raises $500 million at a $25 billion valuation, led by Goldman Sachs Alternatives
- ids: 139
- topic: Startups
- signal: notable
- url: https://techcrunch.com/2026/12/14/clickhouse-raises-500m-at-25b-valuation-from-goldman-sachs/
- event: clickhouse funding goldman sachs valuation
- original title: ClickHouse raises $500M at $25B valuation from Goldman Sachs
- source: TechCrunch | https://techcrunch.com/2026/12/14/clickhouse-raises-500m-at-25b-valuation-from-goldman-sachs/
- author: Julie Bort
- image: https://techcrunch.com/wp-content/uploads/2026/05/Screenshot-2026-05-27-at-5.53.09-AM.png?resize=1200,788
- read: 1 min
- full text: yes

> The database company's valuation rose from $15 billion in January, and it reports more than 5,000 customers and an acquisition of the Langfuse LLM observability project.

ClickHouse, which sells a database and data services for AI agents, has raised a $500 million Series E at a $25 billion valuation. The round was led by the growth equity arm of Goldman Sachs Alternatives. The company had raised $400 million at a $15 billion valuation in January, led by Dragoneer, so the valuation has risen by two-thirds in under a year.

ClickHouse says it offers managed Postgres, observability and security services, and that its database can scan billions of rows per second while many agents query concurrently. It acquired Langfuse, the open-source LLM observability platform, after its January round. In May it reported a $250 million annualized revenue run rate and 4,000 customers. It now says it has more than 5,000 customers, including Cisco, Meta, Tesla and Visa.

The valuation is a bet that agent workloads will drive database spending the way analytics once did. Revenue figures are not updated beyond the customer count, so the multiple on current revenue cannot be estimated from this announcement.

**Takeaways**
- If you use Langfuse for LLM tracing, confirm its roadmap and licensing terms after the acquisition.
- Watch ClickHouse pricing for agent-heavy, high-concurrency query workloads before committing volume.

## Perplexity closes a round at a $35 billion valuation with Nvidia backing, enterprise now 48 percent of revenue
- ids: 131
- topic: Startups
- signal: notable
- url: https://techcrunch.com/2026/12/14/perplexity-raises-at-35-billion-valuation-with-participation-from-nvidia/
- event: perplexity funding nvidia valuation
- original title: Perplexity raises at $35B valuation with participation from Nvidia
- source: TechCrunch | https://techcrunch.com/2026/12/14/perplexity-raises-at-35-billion-valuation-with-participation-from-nvidia/
- author: Russell Brandom
- image: https://techcrunch.com/wp-content/uploads/2025/01/GettyImages-2181313521.jpg?w=1024
- read: 1 min
- full text: yes

> The round size was not disclosed, so the valuation is the only firm figure, and the company says agent tasks now dominate its token use.

In a LinkedIn post, Perplexity CEO Aravind Srinivas announced a round that values the company at $35 billion, with Nvidia as a significant investor. The round size was left out. Perplexity had raised $200 million at a $20 billion valuation in September 2025.

Srinivas said enterprise accounts for 48 percent of revenue, with 52 Fortune 100 companies as customers, and that the company has processed more than a quadrillion tokens this year, 74 percent of them in agent tasks. The numbers reflect a shift away from consumer AI browsing, which lost interest, toward enterprise agents.

Investors are still funding enterprise agents even as consumer AI products cool, and this round fits that pattern. The undisclosed size means the next filing or interview will be the first detailed check on the numbers.

**Takeaways**
- If you evaluate Perplexity for enterprise use, price it on agent tasks, since the company says most of its tokens now go there.
- Watch for the round size in a filing or follow-up report.

## Oracle reports $638 billion in contracted backlog and says its AI build-out is funded through fiscal 2030
- ids: 112, 109
- topic: Startups
- signal: notable
- url: https://techcrunch.com/2026/12/14/oracle-thumbs-its-nose-at-ai-bears-says-its-fully-funded-through-2030-for-its-ai-build-out/
- event: oracle contracted backlog funded fiscal
- original title: Oracle thumbs its nose at AI bears, says its ‘fully funded’ through 2030 for its AI build out
- source: TechCrunch | https://techcrunch.com/2026/12/14/oracle-thumbs-its-nose-at-ai-bears-says-its-fully-funded-through-2030-for-its-ai-build-out/
- author: Julie Bort
- image: https://techcrunch.com/wp-content/uploads/2025/09/GettyImages-2234339951.jpg?resize=1200,800
- read: 4 min
- full text: yes

> Revenue beat expectations, but a one-time asset sale flattered net income, and the backlog came in below some analysts' estimates.

Oracle told investors its AI build-out has the money it needs through fiscal 2030, leaving aside refinancing of existing debt. It also said its gigawatt-scale campus in Abilene, Texas, is finished, ahead of schedule. Second-quarter revenue rose 38 percent to $22.1 billion, above analysts' expectations of $21.3 billion, and Oracle reaffirmed fiscal 2027 guidance of more than $90 billion in revenue.

The headline profit figure is less clear. Net income fell 19 percent to just under $5 billion, and that figure includes a one-time $2.7 billion pre-tax gain from selling its stake in Ampere. Remaining performance obligations, the contracted revenue not yet recognized, reached $638 billion, up $115 billion from a year earlier, but below some analysts' estimate of $689 billion.

Oracle's backlog depends on building data center capacity on schedule and on OpenAI's ability to pay for its commitments. Oracle's stock has given back earlier gains as investors have worried about OpenAI's finances, the pace of the build-out and local opposition to data centers.

**Takeaways**
- Read Oracle's capex and debt disclosures, since the funding claim excludes refinancing.
- Track whether data center completions keep pace with the backlog, because that conversion drives the revenue.

## The STOP CSAM Act would let survivors sue platforms for reckless hosting, a path critics say penalizes encryption
- ids: 156
- topic: Security
- signal: recommended
- url: https://www.wired.com/story/a-child-safety-bill-would-make-using-encryption-a-liability-for-companies/
- event: stop csam act encryption liability
- original title: A Child Safety Bill Would Make Using Encryption a Liability for Companies
- source: Wired | https://www.wired.com/story/a-child-safety-bill-would-make-using-encryption-a-liability-for-companies/
- author: Dell Cameron
- image: https://media.wired.com/photos/6b1ff9f2cf2c2058bb1136ff/191:100/w_1280,c_limit/GettyImages-2297668313.jpg
- read: 6 min
- full text: yes

> The bill is attached to a defense spending measure, and its recklessness standard is undefined, which leaves courts to decide how much a company must know before it faces a suit.

House Republicans are preparing another attempt to pass a $1.14 trillion defense bill that carries the STOP CSAM Act with it. Under the act, people abused as children could take legal action against platforms and app marketplaces for abuse material that the companies intentionally, knowingly or recklessly host or promote. The bill would also strip Section 230 as a defense in those cases. Plaintiffs would not have to show the company knew the material was on its service.

Someone who wins could collect either actual damages or $300,000 plus legal fees, and judges could add punitive damages and require a company to change its practices. Only intentional hosting and knowing promotion would be crimes, while reckless conduct would expose a company to civil suits alone. Companies would also need to put more detail into their reports to the National Center for Missing & Exploited Children, and the largest would file yearly child-safety accounts with the Justice Department and the FTC.

Critics say the recklessness standard could push companies away from strong end-to-end encryption, or toward scanning encrypted content, to limit exposure. Whether that happens depends on how courts interpret recklessness, which the bill does not define.

**Takeaways**
- If your platform takes user uploads, document your abuse detection and reporting processes now, since courts will judge recklessness on what you knew.
- Watch the defense bill vote this week and any amendments that change the recklessness standard.

## Haiku OS faces a flood of LLM-written bug reports despite banning AI-generated code
- ids: 177
- topic: Open Source
- signal: notable
- url: https://www.phoronix.com/news/Haiku-OS-November-2026
- event: haiku os llm bug reports
- original title: Even With A Policy Against AI Code, Haiku OS Being Bombarded With LLM Bug Reports
- source: Phoronix | https://www.phoronix.com/news/Haiku-OS-November-2026
- author: Michael Larabel
- image: https://www.phoronix.net/image.php?id=2026&image=haiku_r1_beta6
- read: 4 min
- full text: yes

> Haiku has decided that a bug is a bug however it is found, but LLM-written prose is now banned from its bug tracker and forums.

Haiku, the BeOS-inspired operating system, says its November status report shows it is being flooded with bug reports generated by AI agents, despite a policy that keeps AI-generated code out of its source tree. Much of the pressure comes from AI-driven forks, such as RenkuOS, whose fixes prompt developers to file matching reports against Haiku.

The project's answer separates two things. Haiku will act on any real bug, however it was discovered, and it says fixes are still hand-written. But LLM-generated prose is not allowed in bug reports or forum posts. LLM-generated tests are tolerated only when attached to a ticket, and they stay out of the source tree. Reporters are asked to describe problems in their own words, and the team expects December to bring more such reports.

The case is an early look at the triage burden that AI-free rules create. A project can keep its own code clean, but it cannot stop other people from running AI on its software and sending the output back.

**Takeaways**
- If your project bans AI-generated code, write a matching rule for bug reports so triage has a clear test.
- Ask reporters to describe problems in their own words, and close reports that show no practical symptom.

## FreeBSD 15.2 ships post-quantum SSH host keys and cross-building from Linux and macOS
- ids: 111
- topic: Infra
- signal: notable
- url: https://www.phoronix.com/news/FreeBSD-15.2-RELEASE
- event: freebsd release post quantum cryptography
- original title: FreeBSD 15.2 Released With Post-Quantum Cryptography Support, Driver Improvements
- source: Phoronix | https://www.phoronix.com/news/FreeBSD-15.2-RELEASE
- author: Michael Larabel
- image: https://www.phoronix.net/image.php?id=freebsd-141-benchmarks&image=freebsd_141
- read: 2 min
- full text: yes

> FreeBSD 15.2 is the latest stable release, and its SSH update creates hybrid post-quantum host keys automatically on new installs.

FreeBSD 15.2 is now the latest stable release of the BSD distribution. Its OpenSSH update, to version 10.6p2, starts creating hybrid ML-DSA-44 and Ed25519 host keys automatically as part of the rollout of post-quantum cryptography. Clang now uses the LLVM linker by default unless it is overridden, and the release pulls in LLVM 21.1.8.

Experimental tooling can now cross-build the base system from Linux and macOS machines, EC2 desktop images boot into KDE with XRDP enabled, and laptops can save and restore backlight levels across reboots. On the hardware side, network drivers gained faster 2.5G to 10G NIC support, SR-IOV for Intel and Broadcom adapters, and 800 Gb/s Ethernet alongside ConnectX-9 in the mlx5 driver. Many of the security fixes were recovered recently with help from AI and LLM tools. FreeBSD 16.0 is due next December.

**Takeaways**
- Before upgrading, check SSH clients and automation that expect older host key types, since the new hybrid keys are created on fresh installs.
- If you pin older 15.x releases, review the security fixes that were found with AI tools.

## Netflix previews ja, a JDK 25 terminal toolchain for Java modules built for coding agents
- ids: 38
- topic: Dev Tools
- signal: notable
- url: https://www.infoq.com/news/2026/12/netflix-ja-java-module-toolchain/
- event: netflix ja java toolchain
- original title: Netflix Previews ja, a Terminal Development Environment for Java Modules, Maven, and Gradle
- source: InfoQ | https://www.infoq.com/news/2026/12/netflix-ja-java-module-toolchain/
- author: A N M Bazlur Rahman
- image: https://res.infoq.com/news/2026/12/netflix-ja-java-module-toolchain/en/headerimage/generatedHeaderImage-1796593732877.jpg
- read: 3 min
- full text: yes

> The preview treats module-info.java as the complete project description, and it bundles four small tools that coding agents can call in-process.

Netflix has previewed ja, a Java terminal kit assembled from small interchangeable parts. It handles module, Maven and Gradle projects, and for module projects the module descriptor is the whole definition, so a team can build, test and ship straight from module-info.java. It ships under Apache 2.0 and needs JDK 25 or newer.

ja bundles four standalone tools. jig resolves module versions, compiles and assembles, and bridges to Maven repositories. jfmt formats code to a conventions-based style adapted for modern Java. jist searches symbols and sources without an index, a language server or an MCP server. jdocserver serves API documentation locally. Each implements a standard tool interface, so it can run inside a JDK process. Netflix says coding agents struggle to find dependencies and sources, which is why the tools target them.

Existing libraries are the harder obstacle. Netflix surveyed the 1,000 most-used Maven Central artifacts: 232 ship explicit module definitions, 248 declare only automatic module names, and 520 have neither. To fix naming, it suggests a canonical coordinate that ties a verified Maven namespace to the module name, and jig infers coordinates for the rest from module names alone.

**Takeaways**
- If you run Java agents, try jist or jig on a module project and measure whether lookups get faster.
- Check whether your key dependencies have module descriptors before adopting module-first builds, since most popular artifacts do not.

## Lyft builds a fake payment provider so production load tests can cover payment services
- ids: 39
- topic: Engineering
- signal: notable
- url: https://www.infoq.com/news/2026/12/lyft-fake-payment-provider/
- event: lyft fake payment provider load testing
- original title: Lyft Extends Production Load Testing to Payment Services with Fake Provider
- source: InfoQ | https://www.infoq.com/news/2026/12/lyft-fake-payment-provider/
- author: Leela Kumili
- image: https://res.infoq.com/news/2026/12/lyft-fake-payment-provider/en/card_header_image/generatedCard-1795837611191.jpg
- read: 3 min
- full text: yes

> The fake provider carries test scenarios inside payment tokens, so failures like a successful authorization followed by a failed capture can be simulated at scale.

Lyft has built a fake payment provider so its production load tests can include payment services without moving real money. The fake implements the same internal payment-provider interface as its real processor integrations, so services above that layer do not change. Tokenization, authorization, capture, charge, refund and void all pass through it.

Standard processor test cards only succeed or fail, which misses intermediate cases such as an authorization that succeeds and a later capture that fails, or a refund that fails. Lyft encodes a scenario in the payment token, and follow-up operations read it from the parent authorization, so captures and refunds behave consistently. Each scenario can set success or failure conditions, response delays, error codes, retry behavior and random intermittent failures.

For ridesharing, the final charge can differ from the initial authorization, so these partial-failure paths matter. Testing them at scale before a new workflow reaches real riders is the point of the design.

**Takeaways**
- If your payment path is load-tested, add authorization-then-capture failures and retries to the test scenarios.
- Keep scenario state attached to the transaction, so every service sees the same simulated outcome.

## goboscript compiles a text-based language down to Scratch projects
- ids: 57
- topic: Languages
- signal: notable
- url: https://aspiz.uk/goboscript/docs/getting-started/basic-examples.html
- event: goboscript scratch language compiler
- original title: goboscript is a text-based programming language that compiles to Scratch
- source: aspiz.uk | https://aspiz.uk/goboscript/docs/getting-started/basic-examples.html | via Lobsters
- author: Priyanshu Dangare
- read: 4 min
- full text: yes

> The language swaps Scratch's drag-and-drop blocks for conventional syntax, covering numbers, strings, control flow, loops and operators.

Goboscript is a text-based programming language that compiles to Scratch projects, so a programmer can write sprite logic in a source file instead of stacking blocks. Its documentation walks through integers, floats, binary, hex and octal literals, strings with escapes, booleans that compile to 1 and 0, arithmetic, compound assignment, comparisons and logical operators.

It also covers control flow, including if, if-else and if-elif-else blocks, boolean coercion for timers, and repeat loops with counters. Each example is meant to be pasted into a single sprite's source file, with the costume declaration left intact. For people who want Scratch projects in version control or edited in a normal editor, the text form is the main draw.

The documentation is the only source here, so the language's maturity and how complete its compiler is remain unclear.

**Takeaways**
- Teachers who use Scratch can pair block-based lessons with text examples as a bridge to general-purpose syntax.
- If you maintain both block and text sources, keep one as the canonical version to avoid drift.

## Wikimedia says hardware costs have tripled since December 2025 to $13 million a year
- ids: 116
- topic: Infra
- signal: notable
- url: https://news.slashdot.org/story/26/12/14/2249229/wikimedias-hardware-costs-have-tripled-since-december-2025
- event: wikimedia hardware costs memory shortage
- original title: Wikimedia's Hardware Costs Have Tripled Since December 2025
- source: Slashdot | https://news.slashdot.org/story/26/12/14/2249229/wikimedias-hardware-costs-have-tripled-since-december-2025
- author: BeauHD
- full text: no

> The nonprofit blames a global shortage of memory, processors and storage driven by AI data centers, and it runs about 2,500 of its own servers.

Wikimedia reports that its hardware bill has tripled since December 2025, climbing from roughly $4 to $5 million a year to $13 million. It attributes the increase to a global shortage of memory chips, processors and data storage, which it ties to the buildout of AI data centers. This story is written from the headline and standfirst, since the full article was not retrieved, so these figures are the ones the summary gives.

The foundation operates about 2,500 of its own servers. It is also dealing with rising bot and scraper traffic that strains that hardware, and it has warned that the higher costs could have far-reaching effects on its budget in the coming years.

Organizations that run their own servers absorb the memory shortage directly, because no cloud provider is spreading the cost across customers. Wikimedia's numbers are a concrete example of that exposure.

**Takeaways**
- If you budget for on-premises hardware, ask vendors for memory price terms and lock in quotes earlier.
- Plan rate limits or bot filtering for public services, since scraper traffic adds directly to hardware load.

## Tuta opens a post-quantum encrypted cloud drive in public beta, backed by €1.5 million in German funding
- ids: 127
- topic: Security
- signal: recommended
- url: https://www.techradar.com/pro/tuta-takes-on-google-drive-and-microsoft-onedrive-with-quantum-resistant-cloud-storage-backed-by-german-government-funding
- event: tuta drive post quantum storage
- original title: Tuta takes on Google Drive and Microsoft OneDrive with quantum-resistant cloud storage, backed by German government funding
- source: TechRadar | https://www.techradar.com/pro/tuta-takes-on-google-drive-and-microsoft-onedrive-with-quantum-resistant-cloud-storage-backed-by-german-government-funding
- author: Christian Cawley
- image: https://cdn.mos.cms.futurecdn.net/d4oN2QTeNf8QYJDmjZnAKE-1920-80.jpg
- read: 3 min
- full text: yes

> The beta is limited to two paid plans, and the protocol analysis by a university covers the design on paper rather than the shipped software.

Tuta has opened a public beta of Tuta Drive, an encrypted cloud storage service built on post-quantum cryptography. The beta is available to existing subscribers on its Legend and Unlimited plans. The project was developed under the PQDrive program, with €1.5 million from the German government and more than €600,000 of collaboration from the University of Wuppertal. The company expects the work to create 30 jobs in Hannover over three years.

The university examined the TutaCrypt protocol using formal cryptographic security models and concluded that it can withstand attacks from quantum computers. That analysis covers the protocol's design. The article does not say whether the shipping implementation has been audited separately. Tuta is positioning the product against Google Drive and Microsoft OneDrive, and the article says no comparable post-quantum storage from those two has launched.

Post-quantum storage matters because government guidance now urges organizations to move sensitive data protection to post-quantum schemes as early as they can. A formal protocol proof and a tested product are different claims, and buyers should ask for both.

**Takeaways**
- When evaluating post-quantum storage, ask for an implementation audit in addition to the protocol analysis.
- Check plan eligibility before moving data, since the beta is limited to two paid tiers.

## Cloudflare releases Clef 2, an Apache 2.0 decision model that accepts 32 images per request
- ids: 82
- topic: AI
- signal: recommended
- url: https://developers.cloudflare.com/changelog/post/2026-12-11-clef-2-workers-ai/
- event: cloudflare clef 2 decision model
- original title: Introducing Clef 2: our most accurate decision model, now on Workers AI
- source: developers.cloudflare.com | https://developers.cloudflare.com/changelog/post/2026-12-11-clef-2-workers-ai/ | via TLDR AI
- image: https://developers.cloudflare.com/changelog/post/2026-12-11-clef-2-workers-ai/og.png?v=f2a983107bd6a582
- read: 3 min
- full text: yes

> The new open-weight model is faster and more accurate than Clef on Cloudflare's own tests, at the same price per input token.

Clef 2 is Cloudflare's second-generation open-weight decision model, now running on Workers AI, with its weights published on Hugging Face under Apache 2.0. It handles text, JSON and images in one pass. The image limit rose to 32 per request from 4 on the original Clef, which makes it practical to query a batch of product shots or scanned pages in a single call.

The model is built on a mixture-of-experts Qwen4 backbone and responds in about 100 milliseconds on a typical request. It is up to 2.7 times faster than Clef on long inputs. Pricing is $0.24 per million input tokens with no output charge, the same as Clef. On a benchmark shortlist, Cloudflare reports higher scores than Clef and higher than Jev 1.14 on every test, and it reports 7 to 9 points of gain over Clef on workflow evaluations.

All of these scores are Cloudflare's own runs on public test sets, compared with published numbers for other models. Independent evaluation is the next check, especially on classification workloads where the largest leads are reported.

**Takeaways**
- If you evaluate decision models, rerun Clef 2 on your own classification set, since the shortlist is Cloudflare's selection.
- The 32-image limit lets you batch document or product reviews into one call instead of several.

## Buoyant makes Kinference generally available as an open-source inference control plane for Kubernetes
- ids: 52
- topic: Infra
- signal: notable
- url: https://www.infoq.com/news/2026/12/kinference-kubernetes/
- event: buoyant kinference kubernetes inference control plane
- original title: Kinference Adds Policy-Driven Inference Control to Kubernetes
- source: InfoQ | https://www.infoq.com/news/2026/12/kinference-kubernetes/
- author: Matt Saunders
- image: https://res.infoq.com/news/2026/12/kinference-kubernetes/en/headerimage/generatedHeaderImage-1797018285624.jpg
- read: 4 min
- full text: yes

> Kinference sits on top of vLLM and adds routing, load balancing and policy control for self-hosted models, and Buoyant says 66 percent of organizations running generative AI on Kubernetes use it for some or all inference.

Buoyant, the company behind the Linkerd service mesh, has made Kinference generally available. It is an open-source inference control plane for self-hosted models on Kubernetes, sitting on top of the vLLM inference engine. The company cites a 2026 CNCF survey finding that 66 percent of organizations hosting generative AI on Kubernetes use it for some or all of their inference, and it says more companies are moving inference onto GPUs they control to cut token spend and meet sovereignty rules.

Applications connect to one endpoint that speaks both the OpenAI and Anthropic request formats. Behind it, Kinference spreads requests across vLLM instances on local GPUs and external providers. Its four main abilities are cache-aware balancing, a declarative language for routing rules, semantic sorting of prompts, and overflow to cloud providers when local capacity fills. The balancer weighs queue depth, past performance and an estimate of each worker's cache, then picks the worker expected to have the least work to do.

The division of labor is vLLM as the data plane and Kinference as the control plane, which matters once several teams share a cluster and need fairness. Buoyant's performance claims rest on its own design, and the source does not include independent benchmarks.

**Takeaways**
- If several teams share GPU capacity, define routing and fairness policy before adding more hardware.
- Benchmark KV-cache-aware routing against your current load balancer using real prompt traffic.

## Google's JAX-only Splash Attention beats a hand-tuned TPU kernel by 1.15 times on average
- ids: 60
- topic: AI
- signal: recommended
- url: https://developers.googleblog.com/optimizing-splash-attention-with-jax-and-xla-on-ironwood-tpu-v7x/
- event: jax splash attention tpu ironwood
- original title: Optimizing Splash Attention with JAX and XLA on Ironwood (TPU v7x)
- source: Google Developers Blog | https://developers.googleblog.com/optimizing-splash-attention-with-jax-and-xla-on-ironwood-tpu-v7x/
- author: Ignacio Cano et al.
- image: https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/Header_Image.2e16d0ba.fill-1200x600.jpg
- read: 12 min
- full text: yes

> Compiler hints in standard JAX matched the custom Pallas kernel at scale, which may lower maintenance for teams running many attention variants.

Google's team reports that a non-kernel implementation of Splash Attention, written in standard JAX and tuned with XLA controls, can match and in some cases beat a hand-tuned Pallas kernel on TPU v7x, known as Ironwood. The first JAX prototype ran at 0.36 times the custom kernel's speed. After compiler co-design and loop restructuring, it reached 1.10 times the kernel's speed on a 128-head configuration, taking 2,691 microseconds against 2,954.

Across a suite of 20 benchmark configurations, the team reports a 1.15 times geometric mean speedup over the custom kernel baseline. The approach uses ordinary JAX primitives plus compiler controls for layout constraints, fusion boundaries, buffering levels and output windows. The work targeted bottlenecks on longer sequences, which is where the team says the remaining gains came from.

Specialist kernels cost engineering time to write and maintain, and the number of attention variants keeps growing, including grouped-query attention, sliding windows, block-sparse masks and logit soft capping. A compiler-first route trades that effort for tuning inside Google's own toolchain, so portability to other accelerators is the open question.

**Takeaways**
- If you maintain TPU attention kernels, benchmark a JAX version with XLA hints before committing more kernel engineering.
- Check the results at your own sequence lengths, since the team's extra work targeted longer sequences.

## Microsoft previews Windows Remote Recovery to repair unbootable Azure VMs without a separate repair VM
- ids: 53
- topic: Infra
- signal: recommended
- url: https://www.infoq.com/news/2026/12/azure-vm-remote-recovery/
- event: azure windows remote recovery vms
- original title: Microsoft Previews Windows Remote Recovery to Repair Unbootable Azure VMs in Place
- source: InfoQ | https://www.infoq.com/news/2026/12/azure-vm-remote-recovery/
- author: Steef-Jan Wiggers
- image: https://res.infoq.com/news/2026/12/azure-vm-remote-recovery/en/headerimage/generatedHeaderImage-1796374076106.jpg
- read: 4 min
- full text: yes

> A VM that fails to boot can now repair itself from the Windows Recovery Environment, with fixes coming from Windows Update or from customer-authored scripts.

Microsoft has opened a public preview of Windows Remote Recovery for Azure VMs. A Windows machine that will not boot can fix itself from the Windows Recovery Environment, rather than having its OS disk moved to a separate repair VM as the az vm repair workflow requires. Switching the feature on changes nothing right away, since the VM is not rebooted and no repair runs. Azure installs an agent into the recovery environment while Windows and the Azure Guest Agent are still healthy, and after a supported boot failure that agent applies whatever remediation is available.

There are two remediation paths. Quick Machine Recovery, which dates from Ignite 2024 and followed the CrowdStrike outage of July 2024, looks for a fix to broad problems in Windows Update, applies it and restarts the machine. The other route uses scripts that the administrator publishes to Azure Compute Gallery, each carrying its own detection and repair steps for narrower problems such as corrupted boot configuration. Those scripts can be staged on a healthy VM ahead of time or submitted while the VM sits in the recovery environment.

Quick Machine Recovery needs connectivity from the recovery environment to Windows Update, so it may not help a machine that cannot reach it. Custom scripts run against the offline OS disk, so they should be tested on a non-production VM first.

**Takeaways**
- Opt in while the VM and Azure Guest Agent are healthy, since the agent can only be provisioned then.
- Test any custom remediation script on a non-production VM before pre-staging it for your fleet.
