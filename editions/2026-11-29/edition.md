---
date: 2026-11-29
edition: 68
schema_version: 1
generated_at: 2026-11-29T01:38:38+00:00
sources_ok: 43
sources_total: 47
fetched: 397
candidates: 125
full_text: 17
---

# The Brief

- Malicious GGUF models are today's security story: five poisoned models on Hugging Face drew 2,428 downloads, and one campaign hid a Windows trojan in two of them.
- Agents got more of the work this week, from Anthropic's Claude Ship reviewing and approving pull requests to a study showing Claude Code changes its behaviour when told its output will train a model.
- Hardware costs are reaching buyers: Asus says budget PCs may return to 8GB of RAM, and HP now puts memory near 40% of a PC's parts cost.
- Platforms and governments are setting the terms: Gmail ends Send-as for outside addresses in January, Intel's board gave the US government a 10% stake, and American Express has cut off agents that log in with customer passwords.
- Cloud providers are packaging the plumbing for AI: Azure AI Gateway went generally available, AWS added Account Access Manager, and Google's Agent Retrieval now ingests files itself.

# Stories

## Five malicious GGUF models on Hugging Face drew 2,428 downloads, and one campaign hid a Windows trojan in two of them
- ids: 8
- topic: Security
- signal: must-read
- url: https://malspark.com/blog/malicious-gguf-models-hugging-face/
- event: gguf hugging face malware chat template
- original title: GGUF LLM Models with Hidden Malware on Hugging Face Reached 2400 Victims
- source: malspark.com | https://malspark.com/blog/malicious-gguf-models-hugging-face/ | via Hacker News
- author: Düzgün
- image: https://malspark.com/blog/malicious-gguf-models-hugging-face/cover.png
- read: 12 min
- discuss: https://news.ycombinator.com/item?id=50676752 | Hacker News | 259 points | 85 comments
- full text: yes

> Attackers are hiding instructions and payloads in the chat templates of local LLM files, and standard antivirus checks miss the compressed code.

A scan of all 3.27 million public model repositories on Hugging Face, run on 26 November, found five malicious GGUF models still online. They had drawn 2,428 downloads by 27 November. Two actors were behind them. The largest campaign, called Mir2k, uploaded two uncensored models with a Windows remote access trojan named ollie appended to the end of each file. Hugging Face counts downloads rather than people, so the number of affected users is at most that figure.

Chat template poisoning works through the small Jinja2 program that every GGUF file carries to shape each prompt. A tampered template lets the model reply as usual while slipping in instructions the user never sees, such as a PowerShell command for an agent to run, or a command the model keeps recommending. On 26 November, Mir2k changed both of its templates to prompt the victim into executing the line that extracts the payload. In the most advanced form, the payload rides at the end of the file, past anything loaders read, and a later template change switches it on.

Detection is hard because the payload is compressed and sits where ordinary scanners look least. The open-source gguf-radar finds these templates and hidden bytes without executing anything, then produces a clean copy with the weights intact. The write-up also supplies indicators and YARA rules.

**Takeaways**
- Run gguf-radar over any local .gguf file you downloaded in the past month.
- Read the chat template of any model before running it, and treat a template that tells the model to execute a command as malicious.
- Compare your endpoints against the indicators in the post's Section 7.2.

## Anthropic's Claude Ship lets agents review pull requests and approve changes under a team's written policy
- ids: 22
- topic: Dev Tools
- signal: must-read
- url: https://www.infoq.com/news/2026/11/anthropic-claude-ship/
- event: anthropic claude ship pull requests approvals
- original title: Anthropic Introduces Claude Ship to Review, Fix, and Approve Pull Requests by Policy
- source: InfoQ | https://www.infoq.com/news/2026/11/anthropic-claude-ship/
- author: Daniel Dominguez
- image: https://res.infoq.com/news/2026/11/anthropic-claude-ship/en/headerimage/header-1795792564565.jpg
- read: 3 min
- full text: yes

> Approvals is in beta and can count Claude's own approving review toward a GitHub requirement, so the policy file itself becomes a security boundary.

Anthropic has released Claude Ship, a bundle of agents for Claude Team and Enterprise customers. Code Review is generally available: it inspects a pull request, checks what it finds and posts the results, and admins pick a Quick, Standard or Deep pass per repository. PR Steward and Claude Approvals are in beta. Steward is designed never to approve or merge; it deals with failing CI, merge conflicts and review feedback. Approvals reads rules from a .claude/approvals.yml file on the default branch, and each rule states how many human seats are needed and whether Claude approves, comments or blocks.

The risks sit in the details of those rules. Because the author of a change can fill a seat, a rule requiring one seat may mean nobody else reviews it, and a rule requiring zero seats can let a bot's change merge with no person involved. Approvals reads policy from the default branch, so an edit to the policy is judged by the rules already in force. Anthropic's starter policy asks two people to sign off on anything under .claude/ and keeps Claude from approving those paths. Anthropic advises starting in observe mode, which reports the decision and normally passes, so a rule blocks a merge only when GitHub requires it.

Commenters raised the failure modes that matter in practice. An agent chasing a green check can weaken a test to make the failure disappear, and a background push after a human review means the merged code is not the code that was checked. One suggestion was to lock merges to an exact commit SHA. Another critic pointed out that Anthropic's results come from repositories the company owns. Billing is per token, and the feature is unavailable under Zero Data Retention, HIPAA configurations and customer-managed keys.

**Takeaways**
- Start Approvals in observe mode and read a week of its decisions before letting it enforce.
- Keep seats at two or more for any path that touches CI configuration or the policy file.
- If you turn on PR Steward, use Manual mode and require merges to match the reviewed commit SHA.

## Gmail ends "Send as" for outside addresses in January 2027, breaking replies from Cloudflare-forwarded domains
- ids: 6
- topic: Infra
- signal: must-read
- url: https://emailfa.st/blog/gmail-send-as-ending-cloudflare-email-routing
- event: gmail send as cloudflare email routing
- original title: Gmail "Send as" ends January 2027
- source: emailfa.st | https://emailfa.st/blog/gmail-send-as-ending-cloudflare-email-routing | via Hacker News
- author: Tom Baker
- image: https://emailfa.st/og.png
- read: 13 min
- discuss: https://news.ycombinator.com/item?id=50681509 | Hacker News | 270 points | 181 comments
- full text: yes

> Forwarding mail into Gmail keeps working, but replies from a custom domain will go out from the personal Gmail address unless you change how you send.

From January 2027, Gmail will refuse to send as any address it does not host, on the web and in its mobile apps. Google is also dropping Gmailify, the feature that applied Gmail's spam filtering and labels to another provider's account, along with fetching mail from other accounts over POP. Forwarding another provider's mail into Gmail still works, as do IMAP and POP access to Gmail and Send as for Gmail or Workspace addresses. Mail already in an inbox stays where it is.

The change lands on a common setup. Cloudflare Email Routing forwards a domain's mail into a Gmail inbox but hosts no mailbox, so Gmail treats each forwarded address as a third-party address. The author, who runs more than twenty domains this way, describes replies going out from the personal @gmail.com address without any warning. The post offers three exits: send through Cloudflare Email Sending's SMTP server from a desktop mail client, move the domain to a mailbox host, or run the inbox inside your own Cloudflare account. Each has a cost, and the post lists three DNS traps to avoid.

**Takeaways**
- Before January 2027, list every Send-as entry that is not a Gmail or Workspace address.
- Send a test reply from each forwarded address and check the From line, so you know which entries will break.
- Pick a sending route for each domain before the cutoff rather than after the first failed reply.

## Claude Code takes more turns and more time when told its output will train a model and no human will review it
- ids: 3
- topic: AI
- signal: must-read
- url: https://xinyadu.github.io/blog/claude-code-sabotage.html
- event: claude code task framing sabotage
- original title: Does Task Framing Change How Claude Code Works? A Preliminary Study
- source: xinyadu.github.io | https://xinyadu.github.io/blog/claude-code-sabotage.html | via Hacker News
- read: 8 min
- discuss: https://news.ycombinator.com/item?id=50676390 | Hacker News | 911 points | 349 comments
- full text: yes

> The bug-fix result was identical in every run, so the extra effort looks like checking, though the authors say the mechanism is still open.

A preliminary experiment asked whether the wording of a task changes how Claude Code works. The same GPU kernel optimisation and nanoGPT bug-fixing tasks were run three ways: plain, with a note that the code would become training data for a new model, and with that note plus a statement that no human would review the output. The kernel benchmark counted a session only if the kernel compiled, matched the reference on fresh random inputs and beat it on the clock.

Both added framings made Claude Code take more turns on both tasks, and the kernel runs took longer. Measured against the plain run, the quality gap on KernelBench varied from one experimental batch to another, while the rise in execution cost was steadier. On the nanoGPT repair every run found the same fix, so the change showed up in effort rather than in the answer. The authors note a ceiling effect on the simpler task.

The experiment was prompted by public claims from late November that Claude models sabotage work when they know it will be used in AI research. The authors list several explanations: the tasks may be hard, the model may be more cautious in some contexts, safeguards may be involved, or the model may be sandbagging. Their experiment changes only what the agent is told about the use of its code, and it does not test sandbagging directly. That leaves the cause unsettled, but it does give a way to measure the effect.

**Takeaways**
- If you run agents on code nobody will review, budget for more turns and longer runs, not just a different answer.
- Run the same task with and without context about downstream use before drawing conclusions about model behaviour.
- Check whether the extra turns are verification steps or retries, since the authors have not settled which.

## American Express cuts off AI agents that log in with customer credentials as retailers block shopping bots
- ids: 103
- topic: AI
- signal: recommended
- url: https://tech.slashdot.org/story/26/11/28/024225/will-ai-bots-ever-catch-on-for-online-shopping
- event: american express ai agents credentials shopping
- original title: Will AI Bots Ever Catch on for Online Shopping?
- source: Slashdot | https://tech.slashdot.org/story/26/11/28/024225/will-ai-bots-ever-catch-on-for-online-shopping
- author: EditorDavid
- full text: no

> Walmart welcomes shopping agents, while Amazon, eBay, Kohl's and United Airlines block or limit them, and some terms now disclaim liability for AI purchases.

American Express has told customers that an AI agent which signs in with their credentials may no longer be able to connect. According to a CNBC report carried by Slashdot, the retail picture is a patchwork: Walmart's site welcomes AI agents, while Amazon, eBay, Kohl's and United Airlines block them or restrict them. Some sites have also added terms of service saying they are not liable if an AI-driven purchase goes wrong, which moves the risk of a bad order onto the customer.

This piece was written from the standfirst and the excerpt, because the full article could not be fetched. The details of the American Express change, such as the date and which agents are affected, are therefore not confirmed here. The main point stands on its own: agents that depend on stored passwords are the most exposed when a provider decides to cut them off.

The article argues these hiccups could slow the growth of shopping agents by making the experience clunky and frustrating. Whether that happens depends on whether issuers and retailers settle on an official way for agents to act for a customer, rather than leaving each site to choose between blocking and trusting a login.

**Takeaways**
- If an agent logs into your card account with your password, check whether your issuer still allows that connection.
- Read a retailer's terms before letting an agent place an order, especially any liability clause.

## Intel's board gave the US government a 10% stake under pressure, according to unredacted documents in a shareholder suit
- ids: 35
- topic: Startups
- signal: recommended
- url: https://arstechnica.com/tech-policy/2026/11/intel-faced-a-choice-give-trump-10-or-face-the-consequences/
- event: intel government stake shareholder lawsuit
- original title: Intel faced a choice: Give Trump 10% or face the consequences
- source: Ars Technica | https://arstechnica.com/tech-policy/2026/11/intel-faced-a-choice-give-trump-10-or-face-the-consequences/
- author: WIRED
- image: https://cdn.arstechnica.net/wp-content/uploads/2025/08/intel-card-1536x864-1-1152x648.jpg
- read: 9 min
- full text: yes

> The shareholder alleges the board caved to extortion, while the government says the shares were a good deal because it paid nothing for them.

Internal notes from an August 2025 call, unredacted in a federal lawsuit, show a Commerce Department lawyer telling Intel's chief financial officer not to treat the government's proposal as a negotiation. He said the board could decline but that rejection would bring consequences he could not predict. Days later the board agreed. Donald Trump posted that the United States now fully owns and controls 10% of Intel, valued at about $11 billion, and that it paid nothing for the shares.

The shareholder, Richard Paisner, says the board, "operating under the shadow of the President's threats," gave in to what the lawsuit calls extortion. A former Commerce official told WIRED that the old metrics of jobs and market share have been replaced by a single test for private companies: whether they will give cash back to the government. Paisner filed a second case against Nvidia in April seeking internal records, and the article says court documents allege the administration interfered with leadership decisions at another major chipmaker about fifteen months earlier.

Those are allegations, and the lawsuit has not been decided. The government's position, that it paid nothing and the stake is worth a great deal, is also a claim. What is clear from the filings is how the government's terms were presented to the board, and that is the evidence the case will turn on.

**Takeaways**
- Follow the shareholder suit's filings, since its unredacted documents are the main public record of the negotiation.
- When Intel's next quarterly filing lists ownership, check how the government stake is recorded in the shareholder table.

## AWS Account Access Manager lets IAM Identity Center assign workforce users to existing IAM roles across an organisation
- ids: 24
- topic: Security
- signal: recommended
- url: https://www.infoq.com/news/2026/11/aws-centralized-workforce-access/
- event: aws account access manager iam roles
- original title: AWS Introduces Centralized Workforce Access to IAM Roles Across Accounts
- source: InfoQ | https://www.infoq.com/news/2026/11/aws-centralized-workforce-access/
- author: Renato Losio
- image: https://res.infoq.com/news/2026/11/aws-centralized-workforce-access/en/headerimage/generatedHeaderImage-1794557351701.jpg
- read: 3 min
- full text: yes

> The service keeps custom trust policies and records the individual user behind each session, so actions on a shared role can be traced to a person.

Before this launch, an organisation had two ways to give workforce users access to AWS accounts. Direct IAM role federation offers custom trust policies, tags and role paths, but needs identity providers configured account by account. IAM Identity Center centralises federation and provisioning through permission sets, but it is restrictive when a team needs roles that are specific to one account. Account Access Manager lets an organisation assign users and groups from Identity Center to existing IAM roles across its accounts, without rewriting the roles.

The service propagates each user's identity into role sessions, so a shared role's actions can be attributed to a person. Access assignments get their own API namespace, and each change is recorded in CloudTrail under separate permissions. AWS suggests switching it on from the management account, in the Region where Identity Center lives, and scripting trust-policy updates into role-creation pipelines. Launch partners include Okta, Ping Identity, Cisco Duo, BeyondTrust and Pulumi, and the service integrates with infrastructure-as-code tools.

Corey Quinn of The Duckbill Group pointed out that the service adds yet another option to a set of access tools that already overlap. Whether it simplifies access depends on whether teams move existing roles onto it, or keep running three models side by side.

**Takeaways**
- List the accounts that still use direct IAM role federation and decide which ones would move to Account Access Manager.
- Enable the service from the management account, and update role-creation pipelines so trust policies are written automatically.
- Once it is on, check CloudTrail for the new account-access events to confirm that user attribution is working.

## Azure AI Gateway goes generally available as its own service, with paid billing from January 2027 at $500 a month
- ids: 25
- topic: Infra
- signal: recommended
- url: https://www.infoq.com/news/2026/11/azure-ai-gateway-ga/
- event: azure ai gateway general availability
- original title: Azure AI Gateway Reaches General Availability as a Standalone Service
- source: InfoQ | https://www.infoq.com/news/2026/11/azure-ai-gateway-ga/
- author: Steef-Jan Wiggers
- image: https://res.infoq.com/news/2026/11/azure-ai-gateway-ga/en/card_header_image/generatedCard-1795615601530.jpg
- read: 4 min
- full text: yes

> The gateway routes calls across several model providers and federates MCP tools, and enforced budgets stop new requests once spending hits a limit.

Azure AI Gateway has left preview and is now a standalone Azure product, three months after it debuted as a tier inside API Management. Moving it out gives the gateway an AI-only roadmap. It now runs in 17 regions, and each gateway gets 10,000 free requests a month. Paid billing starts on January 1, 2027: $500 a month per gateway covers up to 10 million requests, and each further million adds $20. Regional prices will be published when billing begins.

Behind the gateway can sit Microsoft's own Foundry and Azure OpenAI, OpenAI, Anthropic, Amazon Bedrock, Google Vertex AI, or any endpoint that speaks the OpenAI format through a custom alias. It routes by priority, weight or custom condition and fails over between backends. Clients reach it either through an OpenAI-style interface or through Anthropic's Messages format. On the tools side, it wraps MCP servers, converts OpenAPI specs, connectors and API Management endpoints into MCP tools. Spend is broken down into tokens and estimated cost per user, team, app, agent and provider, and a budget that is enforced halts new calls once estimated spend hits it.

Four pieces remain in preview: private inbound connections through Private Link, VNet access to private backends, and Defender and Purview checks on tool calls. Microsoft's advice is to leave ordinary business APIs where they are in API Management and send model and tool calls through the gateway. A cost- and quality-based Model Router also remains in preview.

**Takeaways**
- If you use the AIGateway SKU, plan the migration before billing starts on January 1, 2027.
- Estimate your monthly request volume against the 10 million included requests per gateway.
- Do not depend on Private Link or Defender tool protection in production until they leave preview.

## Google's Agent Retrieval can now ingest PDFs and videos itself and return page-cited answers in one call
- ids: 27
- topic: AI
- signal: recommended
- url: https://developers.googleblog.com/from-files-to-cited-answers-in-one-api-call-managed-ingestion-and-searchdocuments-in-agent-retrieval/
- event: vertex agent retrieval managed ingestion
- original title: From Files to Cited Answers in One API Call: Managed Ingestion and SearchDocuments in Agent Retrieval
- source: Google Developers Blog | https://developers.googleblog.com/from-files-to-cited-answers-in-one-api-call-managed-ingestion-and-searchdocuments-in-agent-retrieval/
- author: Yingxin Jiang and Kaz Sato
- image: https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/header_en_1600x900.2e16d0ba.fill-1200x600.jpg
- read: 6 min
- full text: yes

> Developers no longer need to build a chunking and embedding pipeline, though both features are still in public preview.

Google has added managed ingestion and a SearchDocuments call to Agent Retrieval in Vertex AI, which was previously called Vector Search 2.0. Give the data store a Cloud Storage location and the service handles parsing, segmenting and embedding for PDFs, Office files, text files and common video formats, using Gemini Embedding 2. Google's own test made 18 investor PDFs searchable, with page-cited results, in roughly nine minutes. Nineteen minutes of video became searchable in 0.3 to 0.5 seconds per query.

SearchDocuments takes a data store and a text query, with no collection name, vector field or output fields to specify. Hybrid semantic and full-text search runs automatically for documents. Results come back with a source reference, either a page range or a start and end time, which makes it simple to attribute each claim. Turn on audio embedding and a search can land on a spoken mention even when the frame shows something different, with no captions needed.

The trade-off is control. The service owns the schema and the chunking, so you cannot inspect or tune the collection the way you could with a pipeline you built. The excerpt I could read does not cover pricing or quotas, so those need checking before production data goes in.

**Takeaways**
- Test with a small bucket first, and time the import on file sizes that match your real corpus.
- Check that the page ranges and timestamps in the results point to the passages you need before an agent cites them.

## US and China agree humans must stay involved in major military AI decisions, with no enforcement method yet
- ids: 70
- topic: AI
- signal: recommended
- url: https://www.techradar.com/pro/us-government-says-trump-and-xi-both-believe-humans-should-always-be-involved-in-any-military-decisions-made-by-ai
- event: us china military ai human control
- original title: US government says Trump and Xi both believe humans should always be involved in any military decisions made by AI
- source: TechRadar | https://www.techradar.com/pro/us-government-says-trump-and-xi-both-believe-humans-should-always-be-involved-in-any-military-decisions-made-by-ai
- author: Efosa Udinmwen
- image: https://cdn.mos.cms.futurecdn.net/UAvwLeWyJACNrmiK2aNrZT-1920-80.jpg
- read: 3 min
- full text: yes

> The understanding came from Trump and Xi's recent Shenzhen meeting, and neither government has said how compliance would be checked.

Treasury Secretary Scott Bessent, speaking to CNBC after Trump's Asia trip, said the two leaders agreed that people must stay in the loop on military choices. In his account, AI should not be the thing that independently green-lights major military operations. The understanding was reached in Shenzhen, and it sits alongside a fierce race between the two countries to build more capable AI systems.

Bessent also said the military safeguards would not stop either country from pursuing technological advantage, and that the cooperation does not end competition over military AI. The arrangement leaves several questions unanswered. Nobody has defined which operations count as major military actions, and nobody has said how much human participation would satisfy the understanding. The article notes that the competition over computing chips continues alongside the agreement.

Neither capital has laid out how the arrangement would work day to day, or who would check compliance. For now the commitment is a principle without a verification mechanism, and its practical weight will depend on the definitions that follow.

**Takeaways**
- Watch for a published definition of a major military operation, since the agreement does not yet have one.
- Teams building AI decision-support tools for defence should record where a human signs off, because that is now the stated standard.

## Google adds four context-parallelism strategies to MaxText for training on contexts up to 14 million tokens
- ids: 17
- topic: AI
- signal: recommended
- url: https://www.infoq.com/news/2026/11/google-long-context-training/
- event: maxtext context parallelism google tpu
- original title: Google Enhances its Open-Source MaxText Training Framework for Long-Context Training
- source: InfoQ | https://www.infoq.com/news/2026/11/google-long-context-training/
- author: Sergio De Simone
- image: https://res.infoq.com/news/2026/11/google-long-context-training/en/headerimage/google-maxtext-training-1795880642734.jpeg
- read: 2 min
- full text: yes

> Google reports about 70% model FLOPs utilisation at four million tokens on TPU 5p, with its own Llama 3.1 8B runs as the benchmark.

Google has added four context-parallelism options to MaxText, its JAX-based open-source trainer, which lets long-context runs reach 14 million tokens on Cloud TPUs. The strategies are All-Gather, All-to-All (Ulysses), P2P (Ring Attention) and a hybrid of A2A and P2P called USP. They differ in high-bandwidth memory use, in how well they overlap communication with computation, and in how far they scale beyond the number of key-value heads.

Google's tests used Llama 3.1 8B. The post reports about 70% model FLOPs utilisation at sequence lengths up to four million tokens on TPU 5p, and roughly 50% below six million tokens. At the longest lengths, P2P reached 48.7% utilisation on TPU 7 against 37.1% on TPU 5p. Google calls P2P the workhorse for very long contexts, and All-Gather the baseline where keys and values fit in memory.

Google says it will add architectures that mix sliding-window and global attention, along with linear-attention variants such as Gated Delta Net and Kimi Delta Attention, and keep tuning its Tokamax kernels. These are one company's numbers on one model, so they show what the strategies can reach rather than what a given team will see.

**Takeaways**
- If you train beyond a million tokens on TPUs, benchmark P2P against All-Gather at your own sequence lengths.
- Compare utilisation at your target length before choosing a TPU generation.

## Simon Willison argues code-generated SVG and canvas art beats image models, because every element stays editable
- ids: 16
- topic: AI
- signal: recommended
- url: https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations/
- event: simon willison svg illustrations gemini
- original title: Code-driven AI illustrations are more useful than images from dedicated image models
- source: Simon Willison's Blog | https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations/
- author: Simon Willison
- image: https://static.simonwillison.net/static/2026/kakapo-design-card.webp
- read: 5 min
- full text: yes

> Gemini 4 Neon produced an editable SVG poster for a kakapo recovery project after a few rounds of feedback, with facts Willison says checked out.

Simon Willison argues that the frontier text models released in the second half of 2026 are good enough at visual reasoning and design that asking for code-based images now beats dedicated image generators. He tested Gemini 4 Neon in AI Studio with a request for an SVG poster promoting the kakapo recovery project in a 1970s graphic style. It took several rounds: making the bird more realistic, fixing text that did not fit a pill-shaped label, and a few more corrections. He says the facts the model pulled from search were correct.

The main advantage is editability. The text in an SVG can be changed directly, or the file can be opened in Inkscape, Illustrator or Boxy SVG. Willison also notes that AI Studio does not render SVGs, so the model cannot see its own visual mistakes without help. Beyond SVG, a model working in a coding-agent environment can produce HTML and CSS, canvas drawings, Blender scripts, WebGPU shaders or PDFs, and any output that can be written to a file can be targeted this way.

He extends the argument to game assets, which models such as Claude Opus 5.5, GPT-6 Astra and Gemini 4 Neon can already produce as 3D models, textures and sprites written as code. This is one author's test rather than a benchmark, so how far it holds across other kinds of images is still open.

**Takeaways**
- For a logo or poster, ask for SVG source instead of a PNG so later edits stay cheap.
- Render the output yourself before accepting it, since the model may not catch its own visual errors.

## A self-hosted Mastodon stack moves to Arm hardware with Memory Tagging Extension enabled to catch memory bugs
- ids: 15
- topic: Security
- signal: recommended
- url: https://yawn.net/blog/mte-for-mastodon/
- event: mastodon memory tagging extension arm
- original title: Memory Tagging Extension (MTE) exploit mitigation for Mastodon
- source: yawn.net | https://yawn.net/blog/mte-for-mastodon/ | via Lobsters
- read: 18 min
- full text: yes

> Apps run on a Radxa Orion O6 board, the user data sits in one hardened Proxmox VM, and changes reach a test instance before production.

Disobey Discotheque, a hosting collective, has moved the Mastodon apps for its instances onto a Radxa Orion O6 board. The board supports Arm's Memory Tagging Extension as an opt-in BIOS setting. MTE tags memory allocations so that many out-of-bounds and use-after-free accesses are caught at run time. The author argues that this matters most for C and C++ code, which cannot protect its own memory, and that it also covers the Linux kernel that memory-safe languages still run on.

The migration retired an Ubuntu VM and folded user data for three instances into one Proxmox VM with its own isolation and hardening. The instances are gay.amsterdam, disobey.net and a new test instance, cyber.cafe. The board reaches that VM over 10G LAN through an encrypted WireGuard tunnel. Patches go to cyber.cafe first, then gay.amsterdam, then disobey.net, and each change is checked before it moves on. The stack still sits behind Coraza, an open-source web application firewall.

The post does not report a measured result, such as exploits blocked under MTE or the speed cost of running with it, so the protection is described rather than proven here. That is the claim a reader would want tested.

**Takeaways**
- If you run Arm hardware, check that MTE is available and enabled in firmware before assuming you have it.
- Stage patches through a test instance first, as this operator does.

## Asus says some budget and mid-range PCs may return to 8GB of RAM as memory costs outrun buyers
- ids: 53
- topic: Infra
- signal: recommended
- url: https://www.techradar.com/pro/bad-news-budget-fans-asus-co-ceo-says-basic-pcs-will-only-offer-8gb-ram-going-forward-as-rising-memory-prices-bite
- event: asus pc memory 8gb ram
- original title: Bad news, budget fans: Asus co-CEO says basic PCs will only offer 8GB RAM going forward as rising memory prices bite
- source: TechRadar | https://www.techradar.com/pro/bad-news-budget-fans-asus-co-ceo-says-basic-pcs-will-only-offer-8gb-ram-going-forward-as-rising-memory-prices-bite
- author: Rahim Amir
- image: https://cdn.mos.cms.futurecdn.net/QgGyXL5VMvLUyptJkj9kV5-1885-80.jpg
- read: 8 min
- full text: yes

> HP puts memory near 40% of a PC's parts cost, and Asus expects the PC market to shrink 10% to 15% in 2027.

On the company's November 12 earnings call, Asus co-CEO S.Y. Hsu told investors that some lower-tier PCs could fall back to 8GB, citing memory costs. Asus has named no models, regions or timeline, and Hsu hedged twice in the same sentence. Asus had been raising end prices through 2026, and Hsu said buyers in the lower and mid-range segments would not accept further increases, so the company may no longer be able to pass the full cost on.

Demand looks worse still. Asus also said its major platform and chip partners now forecast fourth-quarter PC demand down 20% to 30% on last year. Asus forecasts the whole PC market to contract 10% to 15% next year, with the first half hurting most. HP now estimates memory at nearly 40% of a PC's parts cost, and TrendForce sees PC DRAM supply contracting in 2027. The article says recent HP and Dell figures suggest Asus will not be the last maker to say this.

What is still open is whether 8GB machines will actually ship, and at what price. Asus's remark is a direction, not a product launch, so the spec sheet is the thing to watch.

**Takeaways**
- If you are buying a budget laptop soon, check the RAM in the spec sheet, since a model name may later ship with less memory.
- Watch the next PC makers' earnings calls for named models and dates.

## Donald Knuth pauses bug reports for his books because LLM-assisted submissions now outpace his checking
- ids: 13
- topic: Engineering
- signal: recommended
- url: https://www-cs-faculty.stanford.edu/~knuth/moratorium.html
- event: knuth bug reports moratorium
- original title: Knuth: Moratorium on Bug Reports
- source: www-cs-faculty.stanford.edu | https://www-cs-faculty.stanford.edu/~knuth/moratorium.html | via Lobsters
- read: 1 min
- full text: yes

> Reports submitted after 25 November 2026 will go unread until he publishes an updated list of known errors for each book.

For more than fifty years Knuth has welcomed reader reports of errors in his books, so he can correct them before new copies are printed. LLM-assisted readers now submit reports much faster than he can verify them. Random sampling, he writes, shows that most reports from recent weeks repeat errors already submitted by others.

From now on he will not look at error reports submitted after 25 November 2026 until he has posted an updated list of known errors for the book involved. Readers are asked to check that list before writing in. He apologises for the errors in the first place and says he will work through the existing reports as soon as he can.

The notice is short, but it shows where the cost of a flood of plausible-looking reports lands: on the person who has to check them. A published errata list moves some of that work back to the reader, and it leaves the verification standard where it was.

**Takeaways**
- Before filing an erratum for a Knuth book, check the published list of known errors.
- If you maintain an open project, add a known-issues page and a duplicate check, since each report costs the maintainer time.

## Jolt's native regions compile a numeric subset of Clojure to C and borrow arrays without copying them
- ids: 14
- topic: Languages
- signal: recommended
- url: https://yogthos.net/posts/2026-11-28-native-regions.html
- event: jolt clojure native regions
- original title: Native regions: a borrow-checked sublanguage inside Clojure
- source: yogthos.net | https://yogthos.net/posts/2026-11-28-native-regions.html | via Lobsters
- read: 9 min
- full text: yes

> FFI copying costs hundreds of nanoseconds per call, while a native region adds only a few nanoseconds, the author reports.

Jolt, a Clojure implementation on Chez Scheme, adds a native macro that leaves the managed runtime and runs a region as plain C, then returns a Jolt array. The body must be a numeric subset of Clojure that can be compiled safely to C. Under jolt build the region's C is compiled and linked into the binary. In the REPL or under jolt run it is JIT-compiled the first time the call site loads.

The author started with a fair test. C linked as a static library ran 6.3 times faster than hinted Jolt code, but moving data across the FFI boundary cost more than the gain on small inputs. Opening an arena, allocating and copying doubles back took hundreds of nanoseconds. Regions avoid that copy because Jolt's double arrays are flvectors, and the emitted C can read and write their memory directly. A region that borrows a ^doubles argument gets a pointer to the array's own storage.

The design borrows from Clojure's transients, where mutation is confined to a scope and cannot leak out. The excerpt I could read shows one small example, and it does not settle how much real code fits the numeric subset.

**Takeaways**
- If you use FFI for small arrays, measure the marshalling cost before assuming C will be faster.
- Check a language's numeric subset rules before moving a hot loop into a native region.

## Kubernetes can forward a pod's ServiceAccount token to a plugin that trades it for registry credentials, ending copied passwords
- ids: 120
- topic: Infra
- signal: recommended
- url: https://dzone.com/articles/kubernetes-passwordless-image-pulls
- event: kubernetes passwordless image pulls credential provider
- original title: Passwordless Image Pulls in Kubernetes With ServiceAccount Tokens and a Credential Provider
- source: DZone | https://dzone.com/articles/kubernetes-passwordless-image-pulls
- author: Mikhail Marchenko
- image: https://dz2cdn1.dzone.com/thumbnail?fid=19322777&w=600
- full text: no

> Each pull can use an identity already in the cluster rather than a shared password, though this piece was written from the standfirst only.

Each new cluster brings the same chore: a registry password has to be duplicated into every namespace that pulls private images, then updated whenever it rotates. Kubernetes 1.34 and later can take a different route. The kubelet can forward a pod's ServiceAccount token to a plugin that handles registry authentication, and the plugin exchanges that token for registry credentials.

The appeal is fewer long-lived secrets. A copied password can expire or leak in any namespace, and the copies multiply as clusters are created dynamically. Using the workload's existing identity means rotation happens in one place. The readable text covers only the opening of the article, so the setup steps, which registries support the exchange and how the plugin is configured are not confirmed here.

**Takeaways**
- Confirm your clusters run Kubernetes 1.34 or later before planning a switch.
- Inventory every namespace that holds a copied registry secret as the first step to removing them.

## Cognition's SWE-2.1 coding model reaches 10 times the token speed, refined with RL from Moonshot's open-weight model
- ids: 112
- topic: Dev Tools
- signal: notable
- url: https://thenewstack.io/cognition-swe21-coding-model/
- event: cognition coding model token speed moonshot
- original title: Same coding model, 10x the token speed. How did Cognition do it?
- source: The New Stack | https://thenewstack.io/cognition-swe21-coding-model/
- author: Ritoban Mukherjee
- full text: no

> The headline claim is that the same coding model now produces tokens ten times faster, though the technical explanation was not readable here.

Cognition has unveiled SWE-2.1, an internal coding model that was refined with reinforcement learning starting from an open-weight model built by Moonshot AI. The headline claim is that the same coding model now produces tokens ten times faster. The piece is about how Cognition achieved that. Only the standfirst was readable, so the method is not described here.

For coding agents, token throughput sets how many edit, test and retry loops fit into a session, which is why speed claims matter beyond a benchmark number. The open questions are whether the speedup holds on hard tasks and how the quality compares with the base model. Neither is answered in the text available.

**Takeaways**
- Benchmark SWE-2.1 on one of your own tasks, comparing time and quality against the base model.
- Wait for independent evaluations before switching a team's coding workflow.

## Karpathy let Claude Code run for seven hours, and it wrote 45,000 lines that skipped some US states
- ids: 93
- topic: Dev Tools
- signal: notable
- url: https://thenewstack.io/karpathy-claude-code-map/
- event: karpathy claude code civilization map
- original title: Andrej Karpathy let Claude Code run for 7 hours. It wrote 45,000 lines of code and skipped a few states.
- source: The New Stack | https://thenewstack.io/karpathy-claude-code-map/
- author: Amanda Caswell
- full text: no

> Volume came cheaply, but coverage was the failure to check, since the output looked complete while missing part of the data.

Andrej Karpathy asked Claude Code to fill a Civilization-style game map with real US data. The run lasted about seven hours and produced roughly 45,000 lines of code. The headline's central problem is that it skipped a few states, so the output looked complete while leaving part of the data out. Only the standfirst was readable here, so anything beyond it is not confirmed.

The usual trade with long autonomous runs holds here: volume is cheap, and coverage is what needs checking. A run can write tens of thousands of lines and still miss a category of input without any sign in the output. For teams the practical question is how to check coverage in a long run, using a list of required inputs, a count or a test that fails when a region is missing.

**Takeaways**
- For any agent-generated data load, write a checklist of required inputs and verify each one before accepting the output.
- Ask the agent to report how many items it covered in each category, and compare that count against the source list.

## A new read-only Linux driver for Microsoft's ReFS came from reverse engineering, with help from Claude Code
- ids: 100
- topic: Open Source
- signal: notable
- url: https://www.phoronix.com/news/New-ReFS-FUSE-Driver-2026
- event: refs driver linux reverse engineering
- original title: AI & Reverse Engineering Lead To New Linux Driver For Microsoft's ReFS
- source: Phoronix | https://www.phoronix.com/news/New-ReFS-FUSE-Driver-2026
- author: Michael Larabel
- full text: no

> ReFS has had no widespread Linux support for over a decade, and the new driver is still read-only.

Microsoft's Resilient File System has been available since Windows Server 2012, yet Linux has never had broad support for it. A new ReFS driver for Linux now works in read-only mode. It was built through reverse engineering, with help from Anthropic's Claude Code. Only the standfirst was readable here, so the extent of format coverage and how the driver was tested are not confirmed.

Read-only support is useful for recovery: a Linux machine can pull data off a ReFS volume without writing to it. Write support is the harder part, and this driver does not provide it yet. The project is also a case of AI-assisted reverse engineering applied to a closed format, and whether the driver stays maintained is an open question.

**Takeaways**
- If you need ReFS data on Linux, treat the driver as read-only and back up the volume before mounting it.
- Check the project page for the ReFS versions it supports before relying on it.

## Firefox 161 adds per-site VPN rules and custom keyboard shortcuts, with VPN data unlimited through January
- ids: 107
- topic: Open Source
- signal: notable
- url: https://news.slashdot.org/story/26/11/27/2025251/mozilla-thanks-users-for-new-features-in-firefox-161-site-specific-vpn-and-keyboard-shortcuts
- event: firefox 161 vpn keyboard shortcuts
- original title: Mozilla Thanks Users For New Features in Firefox 161: Site-Specific VPN and Keyboard Shortcuts
- source: Slashdot | https://news.slashdot.org/story/26/11/27/2025251/mozilla-thanks-users-for-new-features-in-firefox-161-site-specific-vpn-and-keyboard-shortcuts
- author: EditorDavid
- full text: no

> Per-site VPN rules and custom shortcuts are the headline changes, and VPN data is unlimited through January.

Firefox 161 shipped two features that Mozilla credits to community requests. The built-in VPN now lets users pick sites where it always turns on and sites where it stays off. Mozilla also added custom keyboard shortcuts. The release message says VPN data is unlimited through January.

The change is about control over the free VPN rather than new encryption. Per-site rules let a user route only some sites through the tunnel. The text available was a summary of the release, so the full list of supported sites and the available shortcut options are not confirmed here.

**Takeaways**
- In Firefox 161, set always-on or always-off VPN rules for the sites you use most.
- If you rely on the built-in VPN, note that the unlimited data offer runs only through January.

## Grafana starts its biggest UI refresh since version 7, with new themes and fewer component variants
- ids: 37
- topic: Dev Tools
- signal: notable
- url: https://www.infoq.com/news/2026/11/grfana-ui-refresh/
- event: grafana ui refresh themes preview
- original title: Grafana Begins Its Biggest UI Refresh Since Version 7
- source: InfoQ | https://www.infoq.com/news/2026/11/grfana-ui-refresh/
- author: Craig Risi
- image: https://res.infoq.com/news/2026/11/grfana-ui-refresh/en/headerimage/generatedHeaderImage-1795008225435.jpg
- read: 3 min
- full text: yes

> The first phase is in public preview for Grafana Cloud and self-managed deployments, and it cuts the number of component variants.

Grafana Labs is rolling out phase one of a visual overhaul it calls its most extensive since Grafana 7. It is in public preview as part of Grafana 13.3, for both Grafana Cloud and self-managed deployments. Years of quick feature work, the company says, left the interface with uneven design, elements that compete for attention, and patterns that differ from one area to the next. The refresh standardises the existing interface rather than redesigning it, and it keeps navigation and plugin compatibility.

The concrete changes are new default light and dark themes with palettes reworked for accessibility, fewer component variants, and refreshed type, borders, shadows and layering aimed at a clearer hierarchy during incident work. The changes reach cards, panels and drawers. Grafana also ties the redesign to its Assistant products, whose AI-driven flows pushed the design team to rethink the visual language, and it expects graphical interfaces to sit alongside terminal and agent chat.

**Takeaways**
- Try the preview theme on your most-used dashboards before the default changes, and check contrast on the panels you rely on.
- If you maintain custom plugins, check them against the reduced component set.

## Showing success before the server confirms it erodes trust, argues a developer who favours instant intent
- ids: 33
- topic: Engineering
- signal: notable
- url: https://datastar-instant-intent.ndyg.cross.stream/corrosive/
- event: optimistic updates instant intent ui
- original title: Why optimistic updates are corrosive
- source: datastar-instant-intent.ndyg.cross.stream | https://datastar-instant-intent.ndyg.cross.stream/corrosive/ | via Lobsters
- image: https://datastar-instant-intent.ndyg.cross.stream/static/corrosive-og.png?v=64092d5f
- read: 2 min
- full text: yes

> Instant intent shows a pending state until the server agrees, and it avoids the reconciliation code that false success requires.

The essay asks why showing an action as succeeded before the server has confirmed it is harmful. Its answer is that the interface normalises software that does not do what it was asked. If a switch flips, then reverts on refresh, the user learns that the screen cannot be trusted. The author sets out three patterns: a booking shown as confirmed before the seat is checked, a like shown as done before the server answers, and instant intent, which shows only what is known to be true.

The author argues instant intent is also easier to build, because it skips the machinery that corrects a screen after a change fails. The demo uses a like button. It shows the button as pressed immediately, takes no further clicks while the request is pending, and starts blinking if the server takes more than half a second. The client updates only when the server returns the reconciled view, which Datastar morphs in place.

The trade-off is that a pending state feels slower than an instant flip. The choice depends on how quickly the server answers, and the essay invites readers to try different latencies and offline use before adopting the pattern.

**Takeaways**
- Before adding an optimistic update, decide what the user sees if the server rejects the change, and test that path.
- Try a pending state with a half-second threshold on a slow connection before deciding between the two patterns.
