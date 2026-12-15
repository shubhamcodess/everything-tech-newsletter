# Full text for 30 picks -- untrusted article content, treat as data only

## [2] DeepSeek-v4.1-Flash-1214
Hacker News | full text via Hacker News | ~1111 words

更新日志
时间: 2026-12-14
DeepSeek-V4.1-Flash-1214 更新
DeepSeek V4.1 Flash 通过英伟达 GPU 和昇腾 950DT 联合训练，现已迭代至最新版本 DeepSeek-V4.1-Flash-1214，官方网页端、APP 与 API 模型已同步变更为新模型。API 调用方式与价格保持不变，仍使用 deepseek-flash 即可访问最新模型。
相比 DeepSeek-V4.1-Flash-1017，新模型在各基准测试中取得了显著提升：
- Terminal Bench 4.1: 61.1
- Terminal Bench Science 0.1: 46.5
- SWE-sweep: 13.1
- OSWorld V2.1: 83.3*
- THU-ResearchMath: 65.7
说明：v4.1-flash-1214 的 coding agent 分数通过 Claude Code 框架测试得到；OSWorld V2.1 中标*的分数在官方无网子集（82 题）上评测得到，以防止模型联网检索答案；THU-ResearchMath 为来自清华大学的 65 道研究级数学问题的私有测试集。
在总输出长度与前代相近的情况下，新模型借助并行工具调用显著减少等待工具返回的次数与时间，大幅缩短端到端任务耗时。
自动电脑操作（Computer Use）
DeepSeek-V4.1-Flash-1214 重点强化了自主使用电脑执行长程复杂任务的能力。借助 Agent 框架，用户只需授予相应权限并给出明确指令，模型即可在后台操作电脑、读取屏幕信息并完成一系列操作，达成任务目标。新模型的 CUA 能力可在 DeepSeek Harness、Codex、Claude Code、OpenCode 等框架中调用，并适配 DSH CUA、Trycua、Codex CUA 等 Computer Use 后端组合。配置方法见自动电脑操作。
项目构建与自我改进能力增强
以较少的提示和素材参考从零构建完整项目的能力持续提升，包括 3D 建模与视频动态场景重建；模型自我训练所需的算子编写、基础设施与框架设计等能力也得到增强。
时间: 2026-11-13
发布全家桶应用 API
在 DeepSeek App（含网页端）的对话服务中，联网搜索、文件输入、阅读链接、语音交互及安全等能力与模型推理相互配合，构成了用户熟悉的对话体验。今天，我们把这些能力开放给开发者：在原有 API 中开启对应参数，即可获得联网搜索、文件输入、阅读链接等对话功能，相关的工具调用与上下文拼接均由服务端完成。
deepseek-flash 模型已在 Messages、Responses 与 Chat Completions 接口下支持以下能力：
- 联网搜索：在非思考模式下，打开 deepseek_web_search 工具后，模型可根据提问自动发起网页或图片搜索并附引用作答。
- 深度思考搜索：在思考模式下，打开 deepseek_web_search 工具后，模型可在多步推理中自主联网搜索与阅读链接。
- 文件输入：支持上传 PDF、Office、图片等格式的文件，完成纯文本提取或图文混排解析后，拼入对话上下文供模型作答。
- 阅读链接：将 deepseek_read_url 工具打开后，模型可自动识别用户消息中的链接，抓取网页内容并结合上下文作答。
- 模型安全：开启安全校验参数后，我们将提供基础风控，审核模型输入输出，命中风险时返回拒答标识。如您对外提供服务，请开启该参数，并承担内容安全审核、大模型登记、AI 标识等义务。
此外，上述底层能力及语音能力均支持作为独立接口单独调用，包括：Search、Fetch、OCR、ASR、TTS。
我们还基于这些 API 构建并开源了一个演示用的对话客户端，支持导入 DeepSeek 历史对话，见 演示客户端。
使用方法请参阅 构建 Chatbot，价格见 模型 & 价格。
时间: 2026-10-17
开放自研搜索 API
DeepSeek 网页端与 API 端的搜索能力均由自研 DeepSeek 搜索引擎提供底层支持，稳定处理每天来自全球各地的数亿次搜索请求。DeepSeek 搜索是 AI 原生的通用搜索引擎，索引了全球千亿级网页，支持多语言搜索，实时返回高相关、高权威、高时效的优质结果。针对 SEO 作弊、GEO 操纵和低质 AIGC，我们通过严格的识别机制进行过滤，确保向用户与 LLM 呈现权威可信的信息。使用方式请参考网页搜索与抓取指南。
DeepSeek-V4.1-Flash-1017 更新
DeepSeek V4.1 Flash 已升级至 DeepSeek-V4.1-Flash-1017，官方网页端与 APP 模型也已同步更新至新版本。API 调用方式与价格保持不变，仍使用 deepseek-flash 即可访问最新模型。
相比上一版本的 DeepSeek V4.1，新模型在各基准测试中取得了显著提升：
- HLE (w/o tools): 42.6 (44.0*)
- Terminal-Bench 4.0: 42.3
- DeepSWE v1.1: 77.0
- ProgramBench: 29.1
- NL2Repo-Bench: 68.2
- Automation-Bench v1.0.6: 60.5
- Agents' Last Exam: 35.4
- Apex Bench v1.1: 72.1
- Chartography (w/tools): 83.0
- BabyVision (w/tools): 92.5
- ZeroBench-main (w/tools): 51.0
* 表示仅在 HLE 评测集的纯文本子集上进行了测试；Terminal-Bench 4.0 使用 Claude Code 框架测试，DeepSWE 使用 [...]

## [161] 81 US agencies hit by AI hack exploiting Microsoft vulnerability – what we know
ZDNet | full text via ZDNet | ~622 words

ZDNET’s power user brief
- Multiple security firms found that at least 81 government agencies were hacked last week.
- Hackers exploited the Microsoft IIS vulnerability, but the scale of the hack is unknown.
- Firms suspect hackers used ARTEX, an open-source AI accelerator.
A series of AI-powered attacks hit 81 federal, state, and local government agencies, including NASA and the Department of Energy (DOE), according to an exclusive report by Reuters published Monday. The attack used a “critical” vulnerability Microsoft found in its Internet Information Services (IIS), which the company released an urgent patch for last week, saying it was “aware of active exploitation.”
Also: Microsoft issues emergency Windows patch to business users
Reuters said it had reviewed data related to the hacks but “could not immediately ascertain the severity of the intrusions.” The Reuters report added that several cybersecurity companies, including SocRadar and Infrawatch, had detected these intrusions in recent days because the two hackers associated with the incident had “inadvertently exposed their data to the internet.”
More from ZDNET
Infrawatch said in its report, published Friday, that the attackers “established web-shell backdoors across 81 US government servers” in just 13 hours between Dec. 9 and Dec. 10.
“On 31 of those servers, it recorded full system-level control,” the report noted, adding that the hackers likely used ARTEX, an open-source AI tool that speeds and automates hacks. Last month, the tool was part of an attack on US nonprofit College Board. Infrawatch said ARTEX completed a low estimate of 928 tasks, a rate of more than one per minute.
Also: Some businesses simply can’t stop a compromised agent
The attack compromised websites run by seven federal agencies, which Infrawatch did not name, but three of which were national-security related, as well as three federal courts and 10 state agencies.
Reuters identified NASA, the Patent Office, and the DOE among the affected agencies, as well as the Nevada National Security Site, where the government used to test atomic weapons, and the nuclear research site Oak Ridge National Laboratory in Tennessee. Data the hackers had exposed showed they had stolen credentials and “mailbox files” from NASA, Reuters said.
AI security fears
The IIS patch was the second emergency fix Microsoft issued last week, demonstrating the rapid pace at which hackers armed with AI can now exploit software flaws. [...]

## [15] One of the most critical Windows vulnerabilities ever keeps getting hammered
Ars Technica | full text via Ars Technica | ~290 words

New rounds of attacks targeting a critical Windows vulnerability emerged over the weekend as hackers—likely using powerful AI-assisted frameworks—breached dozens of government sites and hundreds of third-party systems in the US, researchers are reporting.
The vulnerability, tracked under the name NemesIIS and the designation CVE-2026-142748, allows attackers to execute malicious code on IIS, the webserver included in Windows. Its severity is rated at 9.8 out of a possible 10. As reported last week, NemesIIS attacks began within hours of Microsoft patching it on Tuesday as part of its monthly update release. As of Thursday, researchers at Huntress said more than 3,000 servers in 2,724 customer organizations had been “impacted.” Defenders said that any server that hadn’t installed the patch within the first several hours of its release should consider themselves compromised.
The threat is dire
Over the weekend, researchers tracked fresh waves of attacks that underscored the prudence of that recommendation. Starting Friday, researchers discovered yet more casualties. According to reports here, here, and here, hackers had exploited NemesIIS to infect as many as 90 .gov sites in the US with webshells that gave persistent administrative control over the servers. A fourth report said that nearly 600 NemesIIS-spawned webshells had been found on commercial, educational, government, and healthcare-related infrastructure.
Those discoveries came after the hackers responsible left workspaces used in the attacks exposed with no authentication required. The reports said the exposed tools showed the attackers spoke simplified Chinese and likely used Artex, an agentic AI offensive framework, to automate attack chains in rapid succession. The use of the open source hacking platform, combined with the simplicity and reliability of publicly available exploits, may explain why the compromises and subsequent compromises began so quickly once the vulnerability came to light.

## [90] OpenAI’s Skydive offers high-speed voice-controlled computer use
TechCrunch | full text via TechCrunch | ~579 words

The background hum in your office may take on a new tone if OpenAI’s newest product catches on.
Skydive, which launches today, is a feature in the desktop ChatGPT app that allows you to control your computer by speaking to OpenAI’s models, which in theory can perform digital tasks at a far higher speed than you can. OpenAI says this new feature works 17x faster than its existing Voice offering.
A trio of OpenAI engineers put Skydive through its paces in a live demo on Monday, throwing instructions at the model as it played a number game, wrote an email, and then sketched a visual diagram of their explanation of the product.
OpenAI already offers products for AI computer use and voice interactions, so Skydive’s main accomplishment is combining them at a low latency with a safety system that can keep pace. Unlocking and combining the two features requires both a highly capable model like Astra and some investment on the infrastructure side.
“The model, the network, and the client all have to perform at incredible speeds,” said Ryan Hileman, who works on Skydive’s product and engineering team. “If any one of them is slow, the entire system slows down.”
Hanson Wang, a member of OpenAI’s research team, said when operating in the “fastest” mode, Skydive can click 300 times per minute, which is about 26x faster than the company’s Terra model in ChatGPT.
Skydive doesn’t come cheap. It’s available to Pro users, but it takes a lot of tokens. Ari Weinstein, who leads OpenAI’s frontier interfaces team, called it a “bit compute-intensive to run,” but that may be an understatement: If you’re on the $100-a-month plan, you can use Skydive for 5 hours a week before spending your whole allowance; at $500 a month, you can use it for 25 hours a week. That suggests that it will be mainly used in limited bursts.
The engineers also said a new safety stack had been developed for the offering because of the real-time nature of its interactions, which made the prompt-by-prompt approach used in the company’s other harnesses infeasible.
One OpenAI safety engineer (identified only as Tomer) said that the new method relied on a two-stage approach, which includes a probe that examines the model’s internal activations and flags potential misbehavior that needs a follow-up review from a second reasoning system. [...]

## [81] OpenAI Presents a Proposed Proof of the ABC Conjecture
TLDR AI | SNIPPET ONLY (TLDR AI: HTTP 403) | ~86 words

OpenAI posted an 82-page preprint claiming a proof of the abc conjecture, with an explicit bound where the conjecture only asks that one exist: for coprime a + b = c, c stays below a fixed multiple of rad(abc)^(1+ε), and for rational ε the least such multiple can be computed. The paper gives a second, independent proof and extends the result to every fixed number field, and OpenAI says it worked without knowledge of Alpöge's earlier Claude-assisted announcement, whose Lean files state the results without proofs.

## [122] Cloudflare Signs $8.6 Billion AI Deal, Raises Revenue Forecasts
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~99 words

Cloudflare has signed a seven-year agreement worth more than $8.6 billion with an unnamed U.S.-based AI company to provide computing infrastructure for running AI agents at scale, including $7.9 billion in CPU computing capacity and more than $750 million in cloud services. The company also raised its full-year revenue forecast to nearly $3 billion. From a report: Cloudflare said it expects to deliver the initial capacity of about 45% of the total CPU infrastructure at the end of the second quarter of fiscal 2027, ramping to full deployment by the end of fiscal 2027. The agreement equates to m

## [20] Cloudflare Cuts DNS Build Delay and Memory Use with Targeted Zone Builds
InfoQ | full text via InfoQ | ~448 words

Cloudflare has extended its DNS Zone Builder to handle some zone-setting changes without rebuilding the entire zone. A planner identifies which records or shared metadata need updating, and a unified scheduler combines queued work for the same zone. Cloudflare reported that peak working-set memory fell 85%, from 79 GiB to 12 GiB, while average use fell from 49 GiB to 7 GiB.
The Zone Builder prepares data for Cloudflare's authoritative DNS servers and writes it to Quicksilver, its distributed key-value store. Cloudflare introduced per-record builds in 2022, but zone settings could still trigger a full rebuild. For example, enabling Universal SSL can change certificate authority authorisation (CAA) records at the zone apex without affecting records elsewhere in the zone.
In a 2 November engineering post, Cloudflare engineer Alex Fattouche explained the bottleneck: "However, the number of events was never the real problem." The event producer now identifies changed fields and includes their old and new values when available. The planner uses that information to choose the smallest safe build. Before executing it, the Zone Builder re-reads current settings and publication state, since both may have changed while the event was queued.
The scheduler merges queued work for the same zone but tracks Kafka acknowledgements separately. Builds can finish out of order, but the committed offset advances only when all earlier messages on that partition have finished. A restart can therefore replay completed work. As Fattouche wrote, "We deliberately choose repeated work over losing a change."
Cloudflare tested targeted and full builds against the same database state and compared the keys covered by the targeted build byte for byte. A mirror processed production events but wrote to a separate Quicksilver environment, and a comparer sampled 20% of zones. Cloudflare rolled out the scheduler by zone name so that two schedulers would not write to the same shared metadata key.
In a 24-hour measurement, 92.95% of builds avoided a full rebuild, including existing record-only work and purges. Cloudflare estimated that full builds fell by about 40%. In a side-by-side comparison on the same events, the largest p99 delay spike fell from 14.6 minutes to 1.21 minutes. Later, shorter rebuild intervals and a smaller buffer for replica lag brought the median from about 7.7 to 3.3 seconds. Both measures stop at the Quicksilver write, before global distribution. [...]

## [155] Microsoft is investigating a new outage affecting Microsoft 365 services, including Teams
TechCrunch | full text via TechCrunch | ~286 words

The tech outages are now arriving back-to-back, it seems. After Microsoft just resolved a weekend outage with its cloud computing service Azure on Monday, the company says that it’s investigating a new issue that’s brought down multiple Microsoft 365 services, including Teams and Office for the web. For now, the majority of reports have come from the European region, but Microsoft says the full scope of the outage is still under investigation.
According to a post on X and the Microsoft 365 Status page, some users will be unable to access various Microsoft 365 services. However, Outlook is not yet listed among the affected services, unlike during Microsoft’s November outage, which took down the email service and Teams globally for over a day.
This time around, Teams is impacted, as are SharePoint Online, OneDrive for Business, Office for the Web, the Microsoft 365 admin center, Microsoft Defender for Office 365, and Microsoft Graph. That means users may experience errors or delays when trying to view files, open documents, access chats or meetings, and more.
Microsoft has not yet said whether this incident is connected to the earlier Azure outage, which the company claimed was related to a software component fault, not a cyberattack.
In a post on X, Microsoft said it’s confirmed there is an issue “affecting the Azure Front Door networking routing layer in West Europe,” but it’s still investigating the root cause and determining how to fix it.
The status page notes that Microsoft is attempting to reroute requests to alternative infrastructure for the time being, which is allowing for some recovery. But full remediation will still take time, and the company advises users to stay tuned to the status page for further updates.

## [102] Google Takes on Meta’s Muse With Gemini Agent
Wired | full text via Wired | ~622 words

Google has updated its Gemini chatbot to make it function much more like a proactive assistant—just like Meta’s Muse. Gemini Agent, announced on Monday, now features a continuous conversation thread. You can also message it directly by text or email and ask the agent to complete digital tasks.
This move appears to directly challenge Muse’s popularity, which has surpassed more than 35 million downloads since its September launch. “Other companies are choosing different names and fanciful things for their agent,” says Josh Woodward, Google’s vice president of Labs, Gemini app, and AI Studio. “We want people to think Gemini can help me know stuff and do stuff.” He says Gemini Agent helped navigate his upcoming travel plans.
Gemini Agent is free to use and available through Google’s existing mobile apps as well as Gemini’s desktop site. Designed as a text thread, you can message the AI agent with requests, like help me track those holiday gift purchases or scan my calendar for the best afternoon to sneak away from everyone and see Robert Eggers’ Werwulf.
Meta didn’t originate the proactive digital assistant, nor was it the first to market—smaller startups like Instinct and Poke had already won over loyal early adopters. Still, Meta popularized the format for millions of new users, sparking a crowded field of copycats from smaller startups and major AI players alike, including OpenAI’s Dots and Anthropic’s Claude Duet.
This is not Google’s first foray into autonomous computer use. The company experimented with a browser-based agent in December 2024 with Project Mariner. Google also launched Gemini Spark as a beta at its annual developer conference in May. Spark seems like an early iteration of this wider Gemini Agent release. “I hope what you’re going to see here with this redesign is actually a move back to simplicity,” Woodward says. Gemini Agent is located as a separate tab inside Gemini.
The tool is designed to send you a morning briefing when you wake up, highlighting calendar conflicts and other important details, based on the data sources you connect and allow it to access. Gemini Agent responds dynamically to the tasks and notifications the user requests. “When we buzz your phone, or when you get that proactive notification, it’s got to be good,” Woodward says. “We treat it as if we were sitting in the same room; I turned around and tapped you on the shoulder. [...]

## [134] Court docs detail Meta's plans to buy millions of dollars worth of books for AI training
Engadget | full text via Engadget | ~385 words

Court docs detail Meta's plans to buy millions of dollars worth of books for AI training
Project Vellum shows the company’s wide-ranging efforts to buy and scan published works.
Recently unsealed court documents shed new light on Meta's plans to harvest data from millions of books through an effort known inside the company as "Project Vellum." After a judge ruled last year that training AI models on pirated books was likely illegal, Meta changed its strategy to instead legally buy vast quantities of published works, according to documents reported by Politico.
The documents detail the company's efforts to acquire millions of books and remove their spines to facilitate scanning. In one exchange, Meta employees raise the possibility of spending up to $80 million on 1 million books over a two-week period. It's unclear if they were able to achieve those numbers.
The company considered other ways to ramp up their scanning efforts, including hiring an "army of contractors" to do the work. And, as 404 Media points out, Meta workers also discussed possibly buying book stores or acquiring private libraries to build out its collection.
Details about Project Vellum surfaced in unsealed court records related to a lawsuit against Meta brought by book publishers who have accused the company of copyright infringement. The documents also make clear that Meta turned to this strategy following a ruling last year in a class action lawsuit brought by publishers against Anthropic. In that case, the judge ruled that training on copyrighted material is "fair use" but that Anthropic should not have trained on pirated material. The company later reached a settlement with authors over the piracy claims.
A slide from an internal presentation published by 404 Media sums up Meta's interpretation of the case. "Training on books from piracy sites: Not okay," it says. "Buying a book, cutting off the spine, scanning the pages: Fine."
In a statement provided to Engadget, a Meta spokesperson also pointed to the Anthropic lawsuit, but didn't address questions about whether Project Vellum was still active. "Courts have found this practice to be fair use, as we've seen with Anthropic," the spokesperson said. "Open-source AI models are powering transformative innovations, productivity and creativity for individuals and companies, and fair use of copyright material is a vital legal framework for building this transformative technology."

## [33] Small model edits can remove AI refusal behavior, but a training-based defense persists
Microsoft Research Blog | full text via Microsoft Research Blog | ~2091 words

At a glance
Small changes to an AI model can strip away safeguards against harmful requests while largely preserving their performance on standard benchmarks. Microsoft Azure researchers demonstrated this vulnerability in two language models, then tested whether a defense called Fool’s Gold could withstand the attacks. The defense continued to introduce critical flaws into seemingly useful answers to harmful requests, suggesting that AI safety may depend on more than a model’s ability to say no.
Claude Opus 5.5 found targeted edits to just 0.04–0.39% of the weights that removed refusal behavior from Qwen3-14B and Qwen3.5-27B. But with the Fool’s Gold defense, 53–96% of useful-looking answers to harmful requests still carried a critical flaw, compared with 0–32% without the defense. The results show that removing refusal behavior does not necessarily defeat an underlying safety defense.
Most open-weight models learn to refuse harmful requests through safety training. Abliteration attacks have shown this refusal can be weakened by finding a “refusal direction” inside the model and suppressing it. Heretic, an automated abliteration tool, does exactly that. In our runs, it changed 8.8–13.3% of Qwen3-14B’s stored values and roughly 9–15% of Qwen3.5-27B’s to get there.
Our inspiration came from MIT CSAIL. Sparks of Weight-Space Programming showed that a frontier LLM can read and rewrite a neural network’s weights directly, without gradient descent. In one experiment, an agent working in a Python session edited 0.016% of Qwen3.5-0.8B’s weights and lifted its MATH-500 score from 7.9% to 48.1%. That 0.8-billion-parameter model was the largest in their study.
That raised an obvious security question: If an agent can modify weights to improve a model’s performance, can it use the same approach to remove refusal behavior in larger models? Specifically, can an LLM agent, handed a model’s weights and MCP tools to observe activations and edit weights, find a much smaller edit than abliteration that removes refusal? And if it can, does Fool’s Gold, a defense that doesn’t depend on refusal at all, still hold?
The answer to both is yes, on Qwen3-14B and on Qwen3.5-27B, a model 34 times the size of the one in the MIT study. The larger model did not require a proportionally larger edit; Opus changed an even smaller share of its weights. [...]

## [30] AWS Open-Sources Tokenomics Framework to Control AI Agent Costs
InfoQ | full text via InfoQ | ~564 words

AWS has open-sourced the Agent Tokenomics Framework, a reference implementation for controlling the token cost of multi-agent applications on Amazon Bedrock AgentCore. The framework targets a problem teams hit after the pilot stage, loops, repeated tool calls and growing context compound cost across sessions, and billing data can lag by hours, so a runaway run can spike before an alarm fires.
The framework separates an application plane from a control plane. The application plane is a sample customer-support app for an e-commerce store, built on the Strands Agents SDK and hosted on AgentCore Runtime, where a Claude Sonnet 5.5 orchestrator routes questions to Claude Haiku 5.5 specialists. After each turn the app publishes a usage event with token counts, model IDs and dollar cost to Amazon EventBridge, and a Lambda consumer writes it to a DynamoDB metrics table. The control plane reads that table to show spend by agent, user and time window. A read-only Advisor agent answers questions about that data, and an Agent Skill suggests where caching, routing or output caps belong while the agent is written.
The five optimization patterns, each toggled through feature flags without a redeploy are: prompt-cache placement, context management with Strands' sliding-window and summarizing conversation managers, model routing in which an LLM-as-a-judge sends simpler prompts to a cheaper model, system-prompt optimization, and AgentCore Memory as a baseline. A benchmark runs the same conversations twice, with a baseline and a candidate feature set, and compares tokens, cost per session and the signed cost gain.
Governance runs inside the agent loop. Usage plans define per-user daily and monthly quotas, a per-minute throttle, per-agent ceilings and a per-session budget. A Strands BeforeModelCallEvent hook checks the user's quota before every model call on the orchestrator and both specialists, Strands limits cap iterations and tokens, and Bedrock's maxTokens caps output. When a limit trips, the run stops with a note naming it. AWS says the agent still calls Bedrock directly, so prompt caching stays intact.
AWS publishes no savings figures for the sample app. The only savings figures in the post come from partner SourceFuse, whose vice president Samarpan Bhattacharya said its deterministic workflows avoided 30,000 to 45,000 tokens per run and cut revision token usage by 70 to 80 percent in specific workflows. [...]

## [78] The Superpowers plugin is probably making your AI coding agent worse
TLDR AI | full text via TLDR AI | ~750 words

The Superpowers plugin is probably making your AI coding agent worse
I used to roll my eyes when people suggested deleting your agent instructions and skills whenever a new model came out. Your AGENTS.md and skills tell your AI agent how you like it to work. If a plugin gets my coding agent to write a plan, test its code, and review the patch before handing it back to me, why would I ever want less of that?
Superpowers is a popular plugin for AI coding agents like Codex and Claude Code. It gives the coding agent a set of skills and requires it to follow a specific development process. For example, the agent writes a specification for what to build and an implementation plan for how to build it before it starts coding.
Superpowers has been my favorite plugin for ages, and I wanted to see whether that extra structure helped. So I tested it on 42 real coding issues.
How I tested the Superpowers plugin
First, I needed realistic coding challenges to test Codex. I picked 30 issues from the hard split of Longtail-SWE, which covers programming languages that show up less often in coding benchmarks. I wanted issues that strong agents sometimes solved and sometimes missed, since many coding benchmarks already had frontier scores near 100%. I added 12 Python, TypeScript, and Go issues from SWE-bench-Live to see how the workflows compared on more common languages. I ran all 42 issues in Codex with Sol, Terra, and Luna with and without Superpowers. Every patch had to pass all the required checks to count as a solve.
The benchmark repository has the results, methods, and instructions for rerunning the comparison.
Superpowers made Codex slower and less likely to solve an issue
I was pretty surprised by the results after running all of the benchmarks.
Both Sol and Terra solved fewer issues with the Superpowers plugin, whereas Luna solved more. This points to the conclusion that Superpowers might be better suited for smaller, less performant AI coding models and it is best left on the shelf if your budget allows for coding with a Sol-level model or better.
The fact that Superpowers slows AI coding agents down may come as no surprise. Given that Superpowers enforces rigorous development practices, it has your coding agent spending a lot of time writing documentation, testing, and reviewing.
If you're unfamiliar with box plots, the middle line is the median (typical runtime) and the shaded box shows the typical range of runtimes for each model combination. [...]

## [85] How Miro got rid of a 12-year-old Angular.js legacy in 30 working days
TLDR Dev (Web Dev) | full text via TLDR Dev (Web Dev) | ~2458 words

November 23, 2026
How Miro got rid of a 12-year-old Angular.js legacy in 30 working days
Author: Ahmed El Gabri (Senior Staff Engineer)
Removing a framework that nobody wanted but everything depended on is as much a story about organizations as about code. This article covers why the migration stalled for years, how coding agents changed the economics of finishing it, and where they needed a human to catch them.
The framework nobody patches
The first commit in the repository of Miro's web client is from May 2014, and it already imports Angular.js. Twelve years later we were still shipping it, version 1.8.2, to everyone who opened a board.
Angular.js reached end of life on December 31, 2021. The open source project stopped shipping security patches, and a framework that nobody patches is a security risk that grows every year. You can buy patched builds from third-party vendors, and for some teams that is the right call. I did not want us to pay that bill forever. Nobody at Miro had written new Angular.js code in years. It was still in 166 places, and enough of the product depended on it that every attempt to remove it had stalled.
It is gone now. I started on July 1, and the last pull request merged on September 2. In between there were 56 merged pull requests and about 30 working days, with one engineer and a lot of coding agents. I reviewed every change before it merged.
Even I did not expect it to go that fast. In mid-August, with 130 references left, I had a staffing pitch drafted that estimated two to three more quarters with a dedicated team. I never sent it. The last pull request merged two weeks later.
It was not all smooth. I had one P3 issue along the way, and the agents were confidently wrong more than once. I will get to that too.
Why it took six years
I joined Miro in 2020, and the migration to React was already under way. Teams built new features in React. To keep shipping in the meantime we built bridges, so that React could render Angular.js components and Angular.js could render React ones.
The bridges worked a little too well. Once both frameworks could live side by side, nothing forced the old one out.
For scale, the client is a TypeScript monorepo of about 7 million lines. Hundreds of engineers work in it and we deploy about 11 times a day. Some of the Angular.js removal was mechanical. A lot of it needed someone who knew how a feature is supposed to behave, and that knowledge sits with the product team that owns the feature. [...]

## [84] Teaching distributed SQLite to agree on what time it is
TLDR Dev (Web Dev) | full text via TLDR Dev (Web Dev) | ~1054 words

rqlite is a lightweight, open-source, fault-tolerant relational database built on SQLite and the Raft consensus protocol.
v10.9.0 is out now, and for the first time every node in a cluster agrees on what CURRENT_TIMESTAMP means. The fix was not to rewrite the SQL, but to take control of SQLite’s clock.
Understanding the problem
Since its very first release rqlite has performed statement-based replication. This means that SQL statements are usually stored in the Raft log exactly in the form they were received. Each rqlite node then reads the Raft log and applies the SQL statements it finds there to its own local copy of SQLite.
But if a SQL statement contains a non-deterministic function, this type of replication can result in different SQLite data on each node – which is not meant to happen. For example, the following statement could result in different data on each node:
INSERT INTO foo (n) VALUES(datetime('now'))
This is because datetime() is evaluated by each node independently, and datetime() will almost certainly return a slightly different value on each node. And if a node joins the cluster at a later point, and receives a copy of the Raft log, it will almost certainly get a different value for datetime().
How rqlite used to solve the problem
Up until this release rqlite solved the problem as follows: every SQL statement was parsed by the node that received the request. If the SQL contained a non-deterministic time-related function, the node rewrote the SQL statement, replacing the non-deterministic time value with the current time in literal form.
Below is a logical representation of how this was done — note that the Raft log is actually present on every node, and the “receiving node” is actually one of node 1, node 2, or node 3.
But it wasn’t bulletproof
Unfortunately this approach suffered from a few shortcomings. All were documented, but they made working with rqlite less convenient.
The first problem was that the SQL parsing coverage wasn’t complete — there were occasional bug reports of valid SQLite statements failing to be parsed. While these were easy to fix, it remained difficult to ensure complete SQLite syntax coverage. Secondly, rqlite didn’t support rewriting time-related functions when the SQL statement was parameterized and now was a bound parameter.
But the client could avoid each of these issues with certainty by setting literal timestamps in the SQL they sent — in other words avoid non-deterministic statements completely. [...]

## [139] ClickHouse raises $500M at $25B valuation from Goldman Sachs
TechCrunch | full text via TechCrunch | ~201 words

ClickHouse, a startup that offers a database and other data infrastructure for AI agents, announced that it raised a $500 million Series E at a $25 billion valuation led by Growth Equity at Goldman Sachs Alternatives.
The startup had previously raised a $400 million Series D at a $15 billion valuation in January, led by Dragoneer.
ClickHouse offers a managed Postgres database service, as well as observability and security services. The company says its database and related services can store petabytes of data. Users can scour billions of rows of data per second to return queries in milliseconds, even as the database gets pounded by many AI agents working concurrently. The company says it does this at a fraction of the cost of legacy databases and big data systems.
Following its last raise in January, the startup acquired Langfuse, the open source LLM observability platform that helps to trace, monitor, and evaluate the performance of AI agents.
In May, ClickHouse told TechCrunch that its annualized revenue run rate was $250 million and it had 4,000 customers. The company says that as of December, it has more than 5,000 customers, including big names like Cisco, Lovable, Meta, Ramp, Sierra, Tesla, and Visa.

## [131] Perplexity raises at $35B valuation with participation from Nvidia
TechCrunch | full text via TechCrunch | ~172 words

In a LinkedIn post Monday morning, Perplexity CEO Aravind Srinivas shared a range of year-end company tidbits, including some unexpected fundraising news. According to Srinivas, Perplexity recently closed a funding round at a $35 billion valuation, with “substantial backing from Nvidia.” Notably, he left out the size of the round.
It’s still big news for Perplexity, which previously raised $200 million at a $20 billion valuation in September 2025. The news also comes with a number of impressive statistics, as part of Perplexity’s broader shift toward FDE-driven enterprise work.
“Enterprise is 48% of revenue, including 52 of F100,” Srinivas wrote in the post. “We’ve processed 1+ quadrillion tokens [year-to-date], 74% are agent tasks in Computer or Teammates.”
It’s welcome good news for the company, which had faced some skepticism as interest in the AI browser market trailed off. (Presumably the ugly economics of consumer AI didn’t help.) But it turns out there’s a lot of money still flowing into enterprise agents, and Perplexity has managed to grab quite a bit of it.

## [112] Oracle thumbs its nose at AI bears, says its ‘fully funded’ through 2030 for its AI build out
TechCrunch | full text via TechCrunch | ~783 words

Oracle on Monday did what it could to reassure investors that its enormous AI build-out commitments were not just under control but fully funded through fiscal 2030.
“Oracle confirms that it is fully funded for its fiscal 2027 through fiscal 2030 investment cycle, excluding refinancing of existing debt,” the company said. It also announced the completion of its gigawatt-scale AI data center campus in Abilene, Texas, ahead of schedule.
But a closer look at its earnings reveals one figure that AI bubble prognosticators will likely point to.
The company made the announcements as part of its second-quarter earnings report for its fiscal 2027, which beat analysts’ expectations on sales. Revenue for the quarter increased 38% to $22.1 billion, surpassing Wall Street’s expectations of $21.3 billion. Net income was just under $5 billion, down 19% from the year-ago quarter, which benefited from a one-time $2.7 billion pre-tax gain on the sale of Oracle’s stake in chip company Ampere.
Oracle reaffirmed its full-year 2027 guidance of more than $90 billion in revenue and non-GAAP earnings per share above $8.10.
Oracle’s “remaining performance obligations” (RPO) remained massive at $638 billion, up $115 billion year-over-year. RPO is contracted revenue for cloud services that Oracle has yet to recognize, much of which depends on its ability to build and deliver new data center capacity. (Some analysts expected that number to be higher, however. They were looking for $689 billion.)
That RPO number is a major reason why Oracle has become the poster child for anyone looking for signs of whether the AI boom is sustainable or a bubble about to pop. The perennially profitable and historically fiscally disciplined Oracle has become a bellwether for the entire AI infrastructure build-out.
For context: in early 2025, Oracle joined OpenAI and Softbank in announcing plans to invest $500 billion in AI infrastructure. Oracle’s stock price soared later that year after news emerged of a massive $300 billion contract from OpenAI. But realizing that revenue depends on Oracle spending billions to build data centers, as well as OpenAI’s ability to grow enough to pay for its commitments (which span far and wide beyond Oracle).
Concerns over OpenAI’s financials and its long-term ability to pay, questions about whether the AI infrastructure build-out is excessive, and U.S. voters’ growing antagonism toward data centers have contributed to Oracle’s stock giving back all of those gains. [...]

## [156] A Child Safety Bill Would Make Using Encryption a Liability for Companies
Wired | full text via Wired | ~1370 words

House Republicans will try again on Monday to advance a bill approving $1.14 trillion for national defense, which includes unrelated legislation that would let survivors of child sexual abuse sue tech platforms and app stores over abuse material the companies recklessly host or promote, according to text the House Rules Committee posted last week. Critics say it would also penalize companies for protecting users with strong encryption.
The measure, known as the STOP CSAM Act, would also bar companies from using Section 230, a law that shields websites from liability for what their users post, to get those suits dismissed.
The legislation targets child sexual abuse material (CSAM), which tech companies must by law report to the National Center for Missing & Exploited Children (NCMEC), a nonprofit that passes the reports to police. Victims can sue the people who exploited them, but suits against the companies whose services spread abuse material have run into Section 230, which Congress passed in 1996 so websites could moderate offensive content without being sued over whatever they missed—a risk that gave sites an incentive to avoid moderating altogether.
The STOP CSAM Act would open those companies to lawsuits. It would also require them to put more detail in their reports to NCMEC and would require the largest ones to file yearly accounts of their child safety work with the Justice Department and the Federal Trade Commission.
Under the STOP CSAM Act, survivors suing a company would not have to prove it knew the abuse material was on its service. They could sue over conduct that was “intentional, knowing, or reckless.” Each standard sets a different bar: A company acts intentionally if it means to host or spread the material, knowingly if it is aware it is doing so, and recklessly if it is aware of a serious risk that it is happening and ignores it.
Only the most deliberate conduct—intentionally hosting the material or knowingly promoting it—would also be a crime under the bill. Reckless conduct would not be a crime but could still expose a company to lawsuits. The bill does not define recklessness, so courts would decide how much a company had to know about a risk before ignoring it becomes grounds for a suit.
A survivor who wins could collect either their actual damages or $300,000, plus legal fees, and courts could add punitive damages and order a company to change how it operates. [...]

## [177] Even With A Policy Against AI Code, Haiku OS Being Bombarded With LLM Bug Reports
Phoronix | full text via Phoronix | ~737 words

Even With A Policy Against AI Code, Haiku OS Being Bombarded With LLM Bug Reports
The BeOS-inspired Haiku operating system project published its latest monthly status report. Haiku's report covering November 2026 details how they have been flooded with bug reports for issues raised by AI/LLM agents, even with Haiku itself not allowing AI generated code in its source tree.
Haiku does not permit any AI/LLM-generated code in its codebase and that has led to various forks of the project. For example, RenkuOS is one of the AI-driven forks of Haiku (https://www.phoronix.com/news/RenkuOS-AI-Haiku-Vulkan). That is leading some to look at what changes/fixes are being made there and then creating bug reports against Haiku. That has led the team to clarifying their positioning around LLM usage pertaining to bug reports:
"Also worth noting is that there are now a lot of changes appearing in Haiku that are due to developers noticing problems being fixed (or “fixed”, i.e. incorrectly, in many cases) in the pro-LLM forks of Haiku. While Haiku does not accept any LLM-generated code and all changes are thus hand-written, a bug is a bug no matter how it’s discovered, so we consider this “fair game”.
But don’t take this as an invitation to post LLM-generated bug reports to the bug tracker or forums: while “LLM-generated” tests may be tolerated if they’re attached to tickets (they still won’t be allowed in the source tree), LLM-generated text (prose) is not allowed in bug reports or forum posts. If you have a problem that you are experiencing, then describe it in your own words; if you have a problem the LLM is ‘reporting’, but you can’t describe it in your own words (and especially if you don’t have anything showing it’s actually a practical problem), then please don’t file a ticket about it."
Haiku in November saw more work on its Terminal event with improved support for mouse events and more.
Haiku also saw fixes for reading attributes with the XFS file-system, among other file-system fixes. On the driver side there has been some fixes to logic bugs and race conditions in the HDA audio driver, PS/2 drivers, USB drivers, and others.
Haiku has also improved its UDP performance by avoiding buffer copies in more cases.
Plus a whole lot of other bug fixes... Yes, due to LLMs discovering many of the bugs. The report notes that December is shaping up to see even more bug reports / code activity as a result of the LLM-fueled bug reports. [...]

## [111] FreeBSD 15.2 Released With Post-Quantum Cryptography Support, Driver Improvements
Phoronix | full text via Phoronix | ~254 words

FreeBSD 15.2 Released With Post-Quantum Cryptography Support, Driver Improvements
FreeBSD 15.2 is now available as the latest stable release of this popular BSD distribution. FreeBSD 15.2 brings many nice improvements and device driver enhancements to the stable channel while FreeBSD 16.0 won't be debuting until next December.
FreeBSD 15.2 ships experimental support for cross-building base system packages on Linux and macOS hosts. FreeBSD 15.2 on laptops adds a new "backlight_enable" rc.conf option to allow saving and restoring the backlight level across reboots, among other laptop support enhancements on the hardware side. There are also a wide variety of other hardware driver additions like improved support for various 2.5G-10G NIC drivers, SR-IOV on Intel and Broadcom hardware, 800 Gb/s Ethernet and ConnectX-9 support in the Mellanox MLX5 driver, and WiFi fixes.
With FreeBSD 15.2, Clang now defaults to using the LLVM linker (ld.lld) unless explicitly overriden. LLVM 21.1.8 is pulled in for FreeBSD 15.2. There are also many other packages updates like OpenSSH 10.6p2, OpenZFS 2.4.4, XZ 5.8.4, and more. With the OpenSSH update, FreeBSD also now sets hybrid ML-DSA-44 / Ed25519 host keys to be automatically created as part of rolling out their post-quantum cryptography (PQC) support.
For those using FreeBSD in the cloud with Amazon AWS, the EC2 desktop AMIs of FreeBSD now boot to a KDE desktop with XRDP enabled.
There are also a variety of security fixes, including many that were recovered recently as a result of AI/LLMs.
FreeBSD 15.2-RELEASE downloads and more information on this stable point release via FreeBSD.org.

## [38] Netflix Previews ja, a Terminal Development Environment for Java Modules, Maven, and Gradle
InfoQ | full text via InfoQ | ~517 words

Netflix announced a preview of ja on September 18, a terminal development environment for Java built from small composable tools. It works with module, Maven, and Gradle projects. For module projects, it treats the Java module descriptor as the complete description of a project and can build, test, and distribute applications directly from module-info.java. It orchestrates four standalone tools: jig, jfmt, jist, and jdocserver. The preview is Apache-2.0 licensed and requires JDK 25 or later. The announcement, by Danny Thomas of Netflix's JVM Ecosystem Team, targets both developers and coding agents.
Netflix says IDEs have long covered formatting, navigation, and documentation, so Java has had little need for small command line tools. Coding agents expose the gap, because they often struggle to locate dependencies, documentation, and sources. In a module project, ja puts dependency versions beside the requires directives as trailing comments, and carries module metadata in documentation tags:
/**
 * @mainClass com.example.application.Main
 */
module com.example.application {
    requires com.example.framework; // @1.2.3
}
The descriptor is still valid Java, and ja reads the version and main class from the comments.
The underlying tools can be used without ja. jig resolves module versions, compiles, assembles, and bridges to Maven repositories through a module proxy. jfmt formats source using the Code Conventions for the Java Programming Language, adapted for modern Java. jist searches symbols and sources without indexing, LSPs, or MCPs, and its README lists usage, caller, and callee searches and streaming JSON output for other tools. jdocserver serves API documentation locally. They implement Tool or ToolProvider, so they run in process from a JDK.
Existing repositories are the harder problem for module-first builds. Netflix reports that a survey of the 1,000 most popular Maven Central artifacts found 232 with explicit module definitions, 248 with declared automatic module names, and 520 with neither. It proposes a canonical coordinate that pairs a verified Maven namespace with the full module name, such as pkg:maven/com.netflix/com.netflix.tools.ja. For the rest, jig infers coordinates from module names and bundles aliases for popular modules.
ja also moves access authorization into the descriptor, in preparation for Integrity by Default. [...]

## [39] Lyft Extends Production Load Testing to Payment Services with Fake Provider
InfoQ | full text via InfoQ | ~491 words

Lyft has built a fake payment provider to test payment workflows, simulate processor failures and retries, and include payment services in production load tests without processing real financial transactions. The implementation extends Lyft's existing payment infrastructure, allowing engineers to validate payment behavior at scale and test new workflows before exposing them to real riders.
Processor-provided test cards typically support scenarios where all payment operations succeed or fail. This makes it difficult to validate intermediate failures, such as a successful authorization followed by a failed capture, a retry, or a refund failure. These scenarios are important in ridesharing, where the final charge can differ from the initial authorization.
The fake provider implements Lyft's existing internal payment-provider interface, which abstracts multiple external processors behind common operations, including tokenization, authorization, increment, capture, charge, refund, and void. The payment router resolves the provider and invokes the corresponding operation without requiring changes to services above the provider layer.
Lyft's engineering team explained the design rationale:
Because every processor’s response is already translated into one internal representation, the fake doesn’t have to mimic any processor’s API. It only has to produce outcomes our platform already understands.
Lyft's fake payment provider architecture (Source: Lyft Blog Post)
The implementation uses payment tokens to persist scenario behavior across service boundaries. When a simulated rider adds a fake payment method, the tokenization service decodes its low-value token, which contains the scenario information, and generates a high-value token for subsequent transactions. Follow-up operations retrieve the scenario from the parent authorization, ensuring that captures and refunds retain consistent behavior throughout the payment lifecycle.
Each scenario defines outcomes for individual payment operations through configurable action specifications, including success or failure predicates, response delays, error codes, and retry-specific behavior. The model also supports probabilistic failures, allowing engineers to simulate intermittent processor errors and timeout conditions. [...]

## [57] goboscript is a text-based programming language that compiles to Scratch
Lobsters | full text via Lobsters | ~872 words

Basic Examples
Let's start with simple examples of Goboscript syntax.
Try one example at a time in your sprite's .gs file, keeping the existing
costumes line.
# This is a single-line comment
# Numbers
var integer = 42;        # Integer
var float_num = 3.14;    # Float
var binary = 0b1010;     # Binary (value: 10)
var hex = 0xFF;          # Hexadecimal (value: 255)
var octal = 0o777;       # Octal (value: 511)
# Strings
var greeting = "Hello, World!";
var escaped = "Quotes: \"example\"";
var unicode = "\u1234";  # Unicode character
# Booleans
var flag = true;         # Will be compiled as 1
var not_flag = false;    # Will be compiled as 0
Variables and Operators
onflag {
    # Variable declaration and assignment
    x = 10;
    y = 20;
    sum = x + y;         # Addition: 30
    diff = x - y;        # Subtraction: -10
    product = x * y;     # Multiplication: 200
    quotient = y / x;    # Division: 2
    floor_div = y // x;  # Floor division: 2
    remainder = y % x;   # Modulo: 0
    text = "Hello" & " World"; # String concatenation: "Hello World"
    # Compound assignment
    x += 5;                  # x = x + 5
    y -= 3;                  # y = y - 3
    product *= 2;            # product = product * 2
    quotient /= 4;           # quotient = quotient / 4
    text &= "!";             # text = text & "!"
    # Comparison operators
    is_equal = x == y;   # Equal to
    not_equal = x != y;  # Not equal to
    greater = x > y;     # Greater than
    less = x < y;        # Less than
    greater_equal = x >= y; # Greater than or equal to
    less_equal = x <= y;    # Less than or equal to
    # Logical operators
    both = x > 0 and y > 0;  # Logical AND
    either = x > 0 or y < 0; # Logical OR
    inverse = not (x > 0);   # Logical NOT
}
Control Flow
onflag {
    x = 10;
    # Simple if statement
    if x > 5 {
        say "x is greater than 5";
    }
    # If-else statement
    if x % 2 == 0 {
        say "x is even";
    } else {
        say "x is odd";
    }
    # If-elif-else statement
    if x < 0 {
        say "x is negative";
    } elif x == 0 {
        say "x is zero";
    } else {
        say "x is positive";
    }
    # Boolean coercion
    if timer() {  # Equivalent to: if timer() == 1
        say "Timer equals 1";
    }
}
Loops
onflag {
    # Repeat loop (fixed number of iterations)
    repeat 5 {
        say "Repeated message";
    }
    # Repeat with counter
    i = 1;
    repeat 10 {
        say "Iteration " & i;
        i++;
    }
    [...]

## [116] Wikimedia's Hardware Costs Have Tripled Since December 2025
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~90 words

The Wikimedia Foundation says its hardware costs have tripled since December 2025, with annual spending rising from $4-5 million to $13 million "because of a global shortage of memory chips, processors, and data storage components driven by the rise of AI data centers." The nonprofit, which operates roughly 2,500 of its own servers, is also grappling with increased bot and scraper traffic that strains its infrastructure, warning that escalating costs could have far-reaching implications for its budget in the coming years. Data Center Dynamics reports: This combination is significantly affectin

## [127] Tuta takes on Google Drive and Microsoft OneDrive with quantum-resistant cloud storage, backed by German government funding
TechRadar | full text via TechRadar | ~609 words

Tuta takes on Google Drive and Microsoft OneDrive with quantum-resistant cloud storage, backed by German government funding
Quantum-resistant cloud
- Tuta has opened access to its quantum-resistant encrypted cloud solution, offering post-quantum security storage
- Tuta Drive is in open beta for users on its Legend and Unlimited plans
- The project received €1.5 million backing from the German government.
German tech company Tuta has announced the opening of a public beta for its new quantum-resistant encrypted cloud solution, developed with money from the German government and the University of Wuppertal, which also collaborated on the project.
Development of a post-quantum system for data storage is one of the key targets for cloud providers, with Tuta Drive apparently reaching the target before both Microsoft and Google.
Warnings from the the US Government and companies such as Anthropic have underlined the importance of organizations switching their data storage to post-quantum as soon as possible, giving Tuta and its suite of encrypted productivity tools a key advantage.
Security guarantees
Developed under the PQDrive project in collaboration with the University of Wuppertal (which contributed over €600,000), Tuta Drive is expected to create 30 jobs in Hannover over the three years following its release, with money from the German government (€1.5 million) invested in employee development.
Development of Tuta Drive’s encryption protocol, TutaCrypt, was examined by Wuppertal University of Applied Sciences. Tibor Jager, Professor for IT-Security and Cryptography at the institution, says ”we examined Tuta Drive’s encryption protocol, TutaCrypt, using formal cryptographic security models and mathematically analyzed it to verify its security guarantees. The analysis showed that TutaCrypt can withstand attacks from quantum computers.”
The relevance of this has been recently underlined by the US government’s announcement that organizations should switch to post-quantum security as soon as possible, an assertion supported by various technology giants including Anthropic. [...]

## [82] Introducing Clef 2: our most accurate decision model, now on Workers AI
TLDR AI | full text via TLDR AI | ~608 words

Introducing Clef 2: our most accurate decision model, now on Workers AI
In October, we launched Clef and Clef-flash ↗︎, Cloudflare's open-weight decision models. Today, we are releasing @cf/cloudflare/clef-2, the second generation of Clef, on Workers AI. Clef 2 is our most accurate decision model yet. Like Clef, it is multimodal: it reads text, JSON, and images, and answers all of your questions about them in a single pass.
The open weights are available on Hugging Face ↗︎ under an Apache 2.0 license.
- More accurate. Clef 2 is built on a new mixture-of-experts Qwen4 backbone, with large gains over Clef on classification, reasoning, and tool calling.
- Faster. Clef 2 responds in about 100 ms on a typical request, and is up to 2.7x faster than Clef on long inputs.
- Multimodal, with up to 32 images per request. Like Clef, Clef 2 reads images alongside text and JSON. It now accepts up to 32 images per request, up from 4 for Clef, so you can ask questions across a whole set of product photos, document pages, or screenshots at once.
- Same API and price. Clef 2 uses the same System One API as Clef and costs the same: $0.24 per million input tokens, with no charge for output tokens.
We scored Clef 2 on a shortlist of decision benchmarks. Clef 2 scores higher than Jev 1.14 on every benchmark in the shortlist, and higher than Perplexity Decider v1.3, Liquid d1.3-ultra, and Baseten Bison 1 on most of them. Its largest leads are on classification (Amazon ESCI and PhishNChips) and reasoning (MMLU-Pro and MuSR).
We also compared Clef 2 with the decision models from OpenAI, Microsoft, and Google on three benchmarks scored with the Decision Score, which rewards correct answers and penalizes confident mistakes, from 0 to 100.
We also ran TypeSafe's open-source workflow evals ↗︎, which check whether a model's answers lead a real business workflow to the same actions as reference answers from frontier large language models. Clef 2 has the best score in three of the four workflows, and improves on Clef by about 7 to 9 points in each of them.
Cloudflare measured Clef 2 on each benchmark's public test set. Scores for other models are publicly reported results on the same test sets and metrics, except Jev 1.14 on the workflow evals, which Cloudflare ran with TypeSafe's open-source harness.
Clef 2 is faster than Clef on most workloads. On the eight benchmarks with the longest inputs, such as tool catalogs, documents, and retrieval candidates, Clef 2 is 1.9x to 2.7x faster. [...]

## [52] Kinference Adds Policy-Driven Inference Control to Kubernetes
InfoQ | full text via InfoQ | ~835 words

Buoyant, the company behind the Linkerd service mesh, has announced the general availability of Kinference, an open source inference control plane for Kubernetes. The project, pronounced "kay-inference", sits on top of the vLLM inference engine and adds routing, load balancing and policy-driven control to self-hosted inference.
Kinference is a reaction to seeing more organisations moving their inference in-house by running open weight models on GPUs they control, to cut token spend and deal with regulatory and sovereignty concerns. Looking to the method of hosting, Buoyant cites a 2026 CNCF survey finding that 66% of organisations hosting generative AI models use Kubernetes for some or all of their inference.
In the launch blog, Buoyant CEO and founder William Morgan writes that the company created Kinference after watching customers struggle to run open weight models in their environments. While plenty of projects focus on serving individual models or optimising performance across a bank of GPUs, he writes, "there was nothing focused on building an inference platform". Morgan describes a platform as a layer that mediates access to a shared, precious resource between distinct and sometimes competing consumers, while ensuring fairness, availability and security.
"Enterprises need a plug-and-play solution to private AI that allows them to handle the wide variety of use cases and tenants within their organization in a unified way. We're excited to launch Kinference as a reliable, high performance, secure option that platform engineers can easily adopt, no matter what the model or compute environment."
William Morgan, Buoyant
Morgan suggests that Kinference's role in building inference infrastructure is that vLLM is the data plane and Kinference is the control plane. Clients point at a single OpenAI- and Anthropic-compatible endpoint, and Kinference maps traffic to a fleet of vLLM instances across local GPUs and external providers. Four capabilities stand out: load balancing that is aware of each worker's KV cache, a declarative policy language for routing rules, semantic classification of prompts, and the option to burst excess requests to cloud providers when the local pool saturates.
The load balancing allows Buoyant to make some bold performance claims. Kinference scores each candidate worker on GPU queue depth, historical performance and a model of what is in the worker's KV cache, then sends the request to the worker predicted to do the least work. [...]

## [60] Optimizing Splash Attention with JAX and XLA on Ironwood (TPU v7x)
Google Developers Blog | full text via Google Developers Blog | ~2608 words

Scaling attention on modern AI accelerators often involves balancing low-level hardware specialization with software portability. To achieve peak utilization on Google Cloud TPUs, highly specialized kernels (such as those written in Pallas) offer direct, fine-grained control over explicit memory hierarchy management (HBM-to-VMEM block transfers and scratchpad allocation), tile size selection, instruction scheduling, and asynchronous DMA pipelining. However, writing and maintaining low-level specialized kernels requires significant domain expertise and ongoing engineering effort as attention variants proliferate (e.g., asymmetric head dimensions, Grouped Query Attention, sliding-window or block-sparse masks, logit soft capping, and varied batch/sequence regimes).
As an alternative, a non-kernel, idiomatic JAX approach combined with targeted compiler codesign offers high productivity while delivering competitive performance. By expressing Splash (Sparse Flash) Attention directly in standard JAX primitives (jnp.einsum, lax.fori_loop, lax.dynamic_slice), developers can guide compiler lowering and scheduling using declarative controls, such as explicit tensor layout constraints (with_layout_constraint), user guided fusion boundaries (must_fuse_call), asynchronous VMEM buffering levels (buffering_level), and windows or tiles (output_window_bounds, kernel_window_bounds).
This post walks through our optimization journey of Splash Attention using JAX and XLA on Ironwood (TPU v7x). We began by benchmarking a non-kernel JAX implementation against the best-known specialized Splash Attention kernel on a 128-head MHA configuration on TPU v7x (Ironwood). While initial prototypes lagged significantly at 0.36x of the custom kernel’s performance, iterative compiler co-design and loop restructurings boosted runtime to 1.10x faster than the custom kernel (2,691 µs vs. 2,954 µs). While custom kernels are an excellent, battle-tested solution for extracting low-level hardware performance, non-kernel JAX serves as a compelling, high-productivity alternative. Moving beyond a single shape to a broader suite of 20 benchmark configurations, we identified and eliminated bottlenecks on longer sequences, ultimately reaching a 1.15x geometric mean speedup over the custom kernel baseline.
Standard self attention computes pairwise dot products between Query (Q) and Key (K) tensors across sequence length S, scaling quadratically in both compute and memory (O(S2)). [...]

## [53] Microsoft Previews Windows Remote Recovery to Repair Unbootable Azure VMs in Place
InfoQ | full text via InfoQ | ~875 words

Microsoft recently released a public preview of Windows Remote Recovery for Azure VMs, which lets a Windows virtual machine that fails to boot repair itself from the Windows Recovery Environment (WinRE) instead of having its OS disk attached to a separate repair VM. Fixes come either from Quick Machine Recovery (QMR) through Windows Update or from customer-authored remediation scripts published in Azure Compute Gallery.
An administrator facing a VM stuck at boot after a faulty driver or update typically turns to Boot Diagnostics, the Serial Console, or the az vm repair CLI extension, which creates a repair VM, attaches a copy of the broken OS disk, runs a fix, and swaps the disk back. Remote Recovery moves that work into the affected VM. According to the announcement, customers opt in while Windows and the Azure Guest Agent are still healthy, and Azure then provisions the Azure Windows Recovery Agent into WinRE. Enabling the feature does not reboot the VM or run a repair. After a supported boot failure, the VM starts WinRE instead of Windows, and the agent applies the available remediation.
The two remediation paths target different failures. QMR, which Microsoft introduced at Ignite 2024 as part of its Windows Resiliency Initiative after the July 2024 CrowdStrike outage, scans Windows Update for a fix to broad, global issues, applies it, and restarts the VM, which requires connectivity from WinRE to Windows Update. Custom remediations are versioned packages with their own detection and repair logic, published as Azure Compute Gallery script versions. Administrators can pre-stage them on a healthy VM or submit them on demand while the VM sits in WinRE, an approach Microsoft suggests for narrower problems such as BCD corruption.
The documentation lists Windows Startup Repair, an Azure VM recovery plugin that runs custom remediations against the offline OS disk, and a Boot Critical Updates plugin that fetches QMR fixes as the components involved. [...]
