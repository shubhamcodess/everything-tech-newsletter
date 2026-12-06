---
date: 2026-12-06
edition: 75
schema_version: 1
generated_at: 2026-12-06T01:36:01+00:00
sources_ok: 43
sources_total: 47
fetched: 403
candidates: 168
full_text: 14
---

# The Brief

- Cryptography dominates the day. Anthropic and OpenAI disclosed weaknesses they found while testing unreleased models, and a long P-256 analysis argues the curve may give far less than the 128 bits it is assumed to offer.
- Trust at the edge of the network: a used 5G router arrived already enrolled in a stranger's Tailscale network, and VK returned to the App Store under a dog-owner app's name.
- Agent safety is moving into enforced rules and gated pipelines, from AWS Greenlight's formal policy checks to Uber's scope-limited cleanup fixers.
- Infrastructure numbers: a crashed MongoDB primary caused about ten seconds of failed writes, while a planned step-down caused none, and Google published utilization figures for DeepSeek-V3 training on up to 8,192 Ironwood chips.
- In Washington, Nvidia's Jensen Huang answered "I do not recall" well over a hundred times in closed-door testimony, and the transcript is now public.

# Stories

## Anthropic and OpenAI disclose cryptography weaknesses they found while testing unreleased models
- ids: 1, 2, 3, 4
- topic: Security
- signal: must-read
- url: https://www.anthropic.com/news/joint-statement-cryptography
- event: anthropic openai cryptography weaknesses unreleased models
- original title: Joint statement from Anthropic and OpenAI on recent advances in cryptography
- source: anthropic.com | https://www.anthropic.com/news/joint-statement-cryptography | via Hacker News
- source: OpenAI Blog | https://openai.com/index/joint-statement-recent-advances-cryptography
- source: Simon Willison's Blog | https://simonwillison.net/2026/Dec/5/joint-statement-from-openai-and-anthropic/
- source: The Verge | https://www.theverge.com/ai-artificial-intelligence/1050928/openai-anthropic-weaknesses-internet-cryptography
- image: https://assets.claude.com/6d4a0d28992ade92d6fa63646fd9c9d318245c6c.jpg
- read: 2 min
- discuss: https://news.ycombinator.com/item?id=50775641 | Hacker News | 881 points | 648 comments
- full text: yes

> Both labs say the flaws sit in the underlying mathematics, leave NIST's post-quantum standards intact, and are pulling their own migrations forward to the first half of 2027.

Anthropic and OpenAI say that while testing unreleased models, their researchers separately found weaknesses in parts of the cryptography that protects the internet. The companies say the flaws are in the underlying mathematics and have always existed, and that they do not affect the post-quantum standards NIST has published. Both say they reported the findings to the US government early and have been consulting with it on what to disclose and when, and that the government referred to them in its December 2 announcement.

The statement also works as a call to act. Both companies say they are moving their own system migrations to post-quantum cryptography from several years out to the first half of 2027, with the most critical systems finishing earlier. They say they have restricted access to the findings, are not publishing their methods or exact discovery timelines, and are adding safeguards so their commercial and internal models do not help build new attacks on widely used cryptography.

What remains open is how far the weaknesses reach. The statement names no affected algorithms, and it argues that slowing legitimate research would not stop adversaries from making similar discoveries, which implies the labs expect comparable work to surface elsewhere.

**Takeaways**
- List which services in your stack use classical key exchange and signatures, and check whether each has a dated migration plan.
- Watch for the NSA and NIST guidance the statement points to, since the migration timelines depend on it.

## P-256, the curve behind much of today's TLS, probably offers far less security than 128 bits
- ids: 11
- topic: Security
- signal: must-read
- url: https://www.int08h.com/post/how-cooked-are-your-keys/
- event: p-256 elliptic curve weakness cryptography
- original title: Yes, P-256 is probably cooked
- source: int08h.com | https://www.int08h.com/post/how-cooked-are-your-keys/ | via Hacker News
- read: 5 min
- discuss: https://news.ycombinator.com/item?id=50775795 | Hacker News | 212 points | 108 comments
- full text: yes

> No public paper yet explains what went wrong with the curve, so the estimates circulating now rest on hints and secondhand reports.

After a week of cryptography news, commentators broadly agree that P-256 likely gives well under the 128 bits of security it has been credited with. The author of this long analysis says no public paper spells out what is happening to the curve or to elliptic curves in general, and that the evidence so far is hints and secondhand reports. The author promises a follow-up that models the damage under several scenarios.

The timeline explains the alarm. On November 30, The Information reported that OpenAI's chief research officer had told staff to stop using the company's AI to solve math problems that could break cryptography. On December 3, Bruce Schneier wrote that he had heard from a reliable source that ECC P-256 was broken, while adding that he did not know the details and that cryptographers use a different meaning of "broken" than most people do.

The open question is scope. The author asks whether other curves are affected, and names the protocols built on elliptic-curve math that would be hit: FROST, VOPRFs, VRFs, BLS signatures and pairings. Until a public analysis appears, teams cannot size their exposure.

**Takeaways**
- Inventory where P-256 is used for signatures or key agreement, including JWT signing, TLS certificates and code signing.
- Avoid choosing P-256 as a long-term security margin in new designs until a public analysis settles how much it has lost.

## Huang told House investigators "I do not recall" 138 times and "I don't know" 122 times
- ids: 101
- topic: AI
- signal: must-read
- url: https://techcrunch.com/2026/12/05/jensen-huang-does-not-recall/
- event: jensen huang house testimony nvidia megaspeed
- original title: Jensen Huang does not recall
- source: TechCrunch | https://techcrunch.com/2026/12/05/jensen-huang-does-not-recall/
- author: Anthony Ha
- image: https://techcrunch.com/wp-content/uploads/2026/12/Nvidia-CEO-Jensen-Huang-Senate-hearings.png?resize=1200,687
- read: 3 min
- full text: yes

> The committee has released the full transcript, and its chairman accused Huang of "willful blindness" over Nvidia's dealings with Megaspeed.

This follows our November 30 preview of the hearings. The closed-door House testimony has now taken place and the transcript is public, and it shows Nvidia's chief executive giving a long run of non-answers. The committee said he answered "I do not recall" 138 times and "I don't know" 122 times. Chairman Brian Mast said Huang repeatedly claimed ignorance when asked basic questions.

The clearest exchanges concern Megaspeed, the Singaporean chip company where Alice Huang was an executive, and the relationship between the two Huangs. Asked about Megaspeed, Huang said Nvidia had run a standard customer screening before approving it as a cloud access partner. When pressed on whether he had seen any diligence materials, he repeatedly said "Not that I recall." He acknowledged an affair with Alice Huang and said he had likely held a government security clearance at the time, but could not give dates for their interactions. He also said he never thought she was a Chinese intelligence asset and that no one in the government had given him a defensive briefing.

Those answers are testimony, not findings. The transcript does not show what the committee will do next, and that is the open question for a company whose chips sit at the center of export policy.

**Takeaways**
- If your work involves partner screening for export-controlled hardware, read the Megaspeed exchange and check that your own diligence records exist on paper.

## A used Telstra 5G router arrived enrolled in a stranger's Tailscale network, with an open root shell
- ids: 28
- topic: Security
- signal: must-read
- url: https://blog.euhe.eu/posts/second-hand-router-backdoor/
- event: telstra 5g router tailscale backdoor firmware
- original title: My second-hand 5G router came with a Tailscale backdoor named after me
- source: blog.euhe.eu | https://blog.euhe.eu/posts/second-hand-router-backdoor/ | via Lobsters
- read: 9 min
- full text: yes

> The router was already acting as an exit node on someone else's tailnet and advertising the author's home LAN, and that node was created the day the buyer first contacted the seller.

The author bought a Telstra 5G Modem 2, a carrier router built around a MediaTek chip, through a Czech classifieds site. On arrival, SSH showed it already joined to a stranger's Tailscale network as an exit node, advertising the author's home LAN subnet with key expiry turned off. The machine was named with the author's surname. The node was created on November 25 at 13:59 Czech time, the day the author first messaged the seller, a full day before the two agreed on the sale.

The firmware was no better. The device runs a vendor build of OpenWrt 19.07.7 on Linux 4.19 with root SSH enabled, and the author found a passwordless root shell listening on every interface. Going by timestamps on the router, a VPN into the seller's network had already been running for 27 hours when the seller offered to set up "practically anything else" on request.

Before looking at anything else, the author made a read-only dump of all 52 eMMC partitions and verified each against SHA-256. A second part of the series covers wiping the device and porting Linux 6.12 with OpenWrt 25.12. The open question for buyers of resold networking hardware is how many units already in circulation still carry someone else's network.

**Takeaways**
- Before connecting any used router, check for unexpected tailscale0 interfaces, unknown exit nodes and advertised subnets.
- Dump and hash the firmware before trusting a device, and look for open root shells on every interface.

## VK returns to Apple's App Store as a dog-owner app, and existing VK logins work in it
- ids: 81
- topic: Security
- signal: recommended
- url: https://www.techradar.com/pro/russian-social-media-giant-vk-sneaks-back-onto-apple-app-store-disguised-as-a-dog-owner-app
- event: vk app store dog app
- original title: Russian social media giant VK sneaks back onto Apple App Store disguised as a dog-owner app
- source: TechRadar | https://www.techradar.com/pro/russian-social-media-giant-vk-sneaks-back-onto-apple-app-store-disguised-as-a-dog-owner-app
- author: Efosa Udinmwen
- image: https://cdn.mos.cms.futurecdn.net/KQvh5GdnGoNGFRmidzP4SB-1920-80.png
- read: 4 min
- full text: yes

> Apple lists the app under a different developer name, and VK's own announcement did not mention it.

Russian social network VK is back on Apple's App Store through an app called Vkusnyashka: Gulyaem Vmeste, which presents itself as a platform for dog owners. The listing names Art ain Concrete Ltd as developer. Users who installed it found a redesigned VKontakte client, and their existing VK credentials worked.

VK announced its biggest mobile update on December 1 and urged iOS users to download it while it was available. The link led to the pet-themed listing. VK later told users who questioned the recommendation that it was endorsing the download and that their accounts remained valid. The company did not explain publicly why the app carried another developer's name.

Meduza reported this as the first publicly known case of VK using an unrelated service identity for an App Store app, though the same approach has appeared among sanctioned Russian financial institutions. Apple had already removed several VK apps, including VKontakte and VK Messenger, from its marketplace. Some users report trouble sending messages and uploading photos, but the available reports do not show how widespread those problems are.

**Takeaways**
- If you manage iOS devices in a regulated setting, check the developer name on any app that presents itself as a different product.

## Chamberlain's new myQ terms claim a perpetual license to user data, including home video
- ids: 135
- topic: Security
- signal: recommended
- url: https://www.theverge.com/tech/1050757/chamberlain-garage-door-smart-home-camera-tos-terms-service-train-ai-license
- event: chamberlain myq terms data license video
- original title: Chamberlain is giving itself a permanent license to your data and may use it to train AI
- source: The Verge | https://www.theverge.com/tech/1050757/chamberlain-garage-door-smart-home-camera-tos-terms-service-train-ai-license
- author: Sean Hollister
- image: https://platform.theverge.com/wp-content/uploads/sites/2/2026/12/ItemImage-104217-fj3v3ps8b7gpc59cxvgkqzk9.jpg?quality=90&strip=all&crop=0,23.821989528796,100,52.356020942408
- read: 6 min
- full text: yes

> The changes take effect January 6, 2027, and any opt-out from AI training depends on options the company may or may not offer later.

Chamberlain, which makes most US garage door openers under the LiftMaster, MyQ and Chamberlain brands, is overhauling the myQ terms of service on January 6, 2027. The new text asks users to grant a "perpetual, irrevocable, freely sublicensable" license to all content their MyQ devices touch, including video, covering storing, modifying, distributing and using it "for any purpose" in any media.

The terms also say Chamberlain will begin using video to train AI and will launch a feature that uses machine learning to recognize when a user and members of their household arrive and leave. The only opt-out mentioned is a choice the company "may provide" from time to time, subject to terms it has not yet presented. The Verge, which is not offering legal advice, said the company had not clarified the terms when it reported on them.

The open question is whether Chamberlain narrows the language before the January date, and whether the training opt-out ever appears in practice.

**Takeaways**
- If you use myQ with video-capable devices, review the app's privacy settings before January 6, 2027, and decide whether to keep those devices connected.

## California will require companies above $500 million in revenue to offer a human agent within 15 minutes
- ids: 18, 19
- topic: AI
- signal: recommended
- url: https://arstechnica.com/tech-policy/2026/12/california-to-chatbot-weary-customers-starting-in-2027-you-can-demand-a-human-agent/
- event: california human agent chatbot law
- original title: California to chatbot-weary customers: Starting in 2027, you can demand a human agent
- source: Ars Technica | https://arstechnica.com/tech-policy/2026/12/california-to-chatbot-weary-customers-starting-in-2027-you-can-demand-a-human-agent/
- source: Slashdot | https://yro.slashdot.org/story/26/12/04/2340251/california-to-chatbot-weary-customers-starting-in-2027-you-can-demand-a-human-agent
- author: Ars Staff
- image: https://cdn.arstechnica.net/wp-content/uploads/2026/12/phone-agent-mannequin-1152x648.jpg
- read: 1 min
- full text: yes

> Chatbots must also disclose that they are artificially generated and may not pose as human.

Starting January 1, 2027, Californians can insist on talking to a human customer service agent. Companies must connect them within 15 minutes of asking, or schedule a call within one business day. The rule applies only to large companies, defined as those with at least $500 million in annual revenue.

The bill was signed in late September by outgoing Governor Gavin Newsom and written by Assemblymember Rick Chavez Zbur. Zbur told Ars Technica that people cannot reach human beings when they need one, and called it probably the most popular bill he had passed in the last cycle.

For engineers building support bots, the requirement is a product constraint, not only a disclosure rule. A bot that cannot hand off inside a short window will not meet it, and the disclosure rules apply to businesses operating in California.

**Takeaways**
- If your support bot serves California customers, build a human handoff path with a 15-minute response target before January 1, 2027.

## Google reports 57% utilization training DeepSeek-V3 on 2,048 Ironwood chips, falling to 45% at 8,192
- ids: 20
- topic: Infra
- signal: notable
- url: https://developers.googleblog.com/benchmarking-moe-training-on-ironwood-part-2-pursuing-peak-performance/
- event: ironwood tpu deepseek moe training
- original title: Benchmarking MoE Training on Ironwood, Part 2: Pursuing peak performance
- source: Google Developers Blog | https://developers.googleblog.com/benchmarking-moe-training-on-ironwood-part-2-pursuing-peak-performance/
- author: Kevin Wang et al.
- image: https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/part_2_header.2e16d0ba.fill-1200x600.jpg
- read: 16 min
- full text: yes

> The second post in the series explains batch-split scheduling, which keeps interconnect links busy when each chip processes only one sequence per step.

Google Cloud benchmarked mixture-of-experts training of DeepSeek-V3, a 671-billion-parameter model, on its seventh-generation Ironwood TPUs. The runs reached 4,997, 4,790 and 3,689 tokens per second per chip at 2,048, 4,096 and 8,192 chips, with effective model FLOPs utilization of 57%, 55% and 45%. These are Google's own figures, published on its developer blog.

The scaling problem is that the global batch is fixed, so adding chips leaves each device with less compute but about the same communication. At 8,192 chips each device processes one sequence per step, and the tensor cores sit idle during communication. The post says weight communication from fully sharded data parallelism and token dispatch for expert parallelism compete, so reducing one tends to increase the other.

The fix the post describes is batch-split scheduling, which keeps the interconnect saturated and hides both kinds of communication under compute. The team also cut high-bandwidth memory use by sizing buffers to the tokens that actually exist, and fused data movement and quantization into its custom matmul and attention kernels.

**Takeaways**
- If you plan large MoE training runs, expect per-chip efficiency to fall as chip count rises at a fixed global batch.

## Uber's AutoClean removes 16,000 stale feature flags and over a million lines of code
- ids: 52
- topic: Engineering
- signal: recommended
- url: https://www.infoq.com/news/2026/12/uber-autoclean-flag-cleanup/
- event: uber autoclean stale feature flags
- original title: Uber Autoclean Removes 1 Million Lines of Stale Code and 16,000 Feature Flags
- source: InfoQ | https://www.infoq.com/news/2026/12/uber-autoclean-flag-cleanup/
- author: Leela Kumili
- image: https://res.infoq.com/news/2026/12/uber-autoclean-flag-cleanup/en/headerimage/generatedHeaderImage-1795671592871.jpg
- read: 2 min
- full text: yes

> Uber says AI agents make the propagation decisions, deterministic tools do the rewrites, and a separate reviewer layer decides what reaches humans.

Uber built AutoClean, an agentic system that removes feature flags whose rollouts are finished. It connects to Uber's flag management system to find flags that are safe to remove, then a cleanup agent edits the code and traces the permanent value through callers, parameters and conditionals. Uber reports more than 16,000 flags and over one million lines of code cleaned across its monorepos.

The design splits the work. Uber says static tools handle deterministic rewrites, such as boolean and conditional simplification through its PolyglotPiranha engine, and AI is used for the propagation decisions. When builds or tests fail, failures go to fixers that try deterministic repairs before agent-based ones, and each fixer has a restricted scope. A test fixer, for instance, is limited to test files, so it cannot turn a red test green by altering the production behavior the test was written to check.

The gate that matters is CodeCourt, an agentic validation layer where each reviewer checks one property, such as semantic preservation or the absence of leftover agent artifacts. A change that fails any check is abandoned, and only the rest go to the owning team. Uber treats CI as the source of truth, but the validation layer exists because passing tests do not prove a cleanup stayed in scope.

**Takeaways**
- Restrict automated repair agents by file scope, so a test-repair agent cannot touch production code.
- Add a check for intent drift alongside tests, since a passing suite does not show that a cleanup stayed within its intended scope.

## AWS Greenlight turns agent rules into formally checked policies that run outside the model
- ids: 56
- topic: AI
- signal: recommended
- url: https://www.infoq.com/news/2026/12/aws-greenlight-agents/
- event: aws greenlight agent policies formal verification
- original title: AWS Introduces Greenlight to Draft and Formally Verify Policies for AI Agents
- source: InfoQ | https://www.infoq.com/news/2026/12/aws-greenlight-agents/
- author: Daniel Dominguez
- image: https://res.infoq.com/news/2026/12/aws-greenlight-agents/en/headerimage/generatedHeaderImage-1796312480405.jpg
- read: 3 min
- full text: yes

> Its proofs are narrower than launch coverage suggests: a verified result means a sequence would not get past the policies, not that the sequence will never happen.

AWS has released Greenlight in preview. It drafts policies for an agent's tool calls, checks them using automated reasoning, and enforces only the ones a person approves, outside the agent. The pitch is that a refund cap can be enforced by the gateway rather than trusted to a system prompt the model might disregard. Nothing is applied until a person approves the policy set, and enforcement continues on the gateway or in the box if the Greenlight service goes down.

Rules are expressed in Dogwood, an open-source language built on Cedar that adds conditions over earlier calls in one session. An LLM drafts the rules, and a solver searches every possible sequence of calls for one that breaks a rule. Results come back as Verified, Not verified or Inconclusive, and checks can time out. The limits are concrete: on an AgentCore gateway, dollar amounts get rounded to four decimal places, and time-based rules usually see only the last 24 hours of a session.

A first-impressions review found those limits in practice. Running AWS's refund sample, the reviewer found the $500 cap verified but a lookup rule not, because a request just outside the 24-hour window still counted. A fourth policy fixed that. The checks then showed that a cap on amounts did not stop a second refund of the same order.

**Takeaways**
- Write rules as the exact invariant you need, such as no duplicate refunds per order, and replay recorded calls against them before enabling.
- Start gateways in log-only mode where available, since a Strands Box has no log-only mode.

## Cloudflare adopts QuePaxa, a consensus algorithm that keeps making progress when its leader fails
- ids: 35
- topic: Infra
- signal: recommended
- url: https://www.infoq.com/news/2026/12/quepaxa-consensus-algorithm/
- event: cloudflare quepaxa consensus meerkat
- original title: Cloudflare Adopts QuePaxa, a Leaderless Consensus Algorithm
- source: InfoQ | https://www.infoq.com/news/2026/12/quepaxa-consensus-algorithm/
- author: Renato Losio
- image: https://res.infoq.com/news/2026/12/quepaxa-consensus-algorithm/en/headerimage/generatedHeaderImage-1794930446597.jpg
- read: 3 min
- full text: yes

> Cloudflare says its Meerkat service has never fully stalled across servers spanning nearly every continent, even when the leader crashed, disconnected or slowed.

Cloudflare has introduced QuePaxa, a consensus algorithm designed to keep progressing without a stable leader. Most consensus systems, such as Raft, Multi-Paxos and Viewstamped Replication, depend on a working leader, and Cloudflare says those algorithms often suffer on wide-area networks with volatile connectivity. Cloudflare uses QuePaxa in Meerkat, an experimental distributed consensus service.

Each round has four phases. Proposers send their current proposals to all recorders and advance after a majority replies. They adopt and spread the highest-priority proposals, check whether there is enough agreement to decide, and otherwise carry the best-known proposal into the next round. A short, configurable timeout lets other nodes take over without waiting to detect that a leader has failed.

The trade-off, as one commentator put it, is that a wrong guess about failure costs throughput rather than availability. The article reports no benchmark numbers, so the performance claims rest on Cloudflare's own experience with Meerkat.

**Takeaways**
- Test your consensus cluster with a slow leader, not only a dead one, since that is the case QuePaxa is built for.

## Killing a MongoDB primary with SIGKILL caused about 10 seconds of failed writes; a planned step-down caused none
- ids: 69
- topic: Infra
- signal: recommended
- url: https://dev.to/alexgeorgiev17/what-happens-to-mongodb-writes-when-the-primary-dies-4c9g
- event: mongodb primary sigkill stepdown write outage
- original title: What happens to MongoDB writes when the primary dies
- source: Dev.to | https://dev.to/alexgeorgiev17/what-happens-to-mongodb-writes-when-the-primary-dies-4c9g
- author: Alex Georgiev
- image: https://media2.dev.to/dynamic/image/width=1200,height=627,fit=cover,gravity=auto,format=auto/https%3A%2F%2Fdev-to-uploads.s3.us-east-2.amazonaws.com%2Fuploads%2Farticles%2Fnlq08zi8dgplppl7e65s.png
- read: 7 min
- full text: yes

> The outage depended on how the primary left, not only on how long the election took.

A developer ran a three-node MongoDB 8.0 replica set in local Docker containers and wrote one document roughly every 100 milliseconds. Killing the primary with SIGKILL, the same as a crash, produced a write outage averaging 10.45 seconds over three trials, with the fastest at 10.03 seconds. During that window every failed write raised a server selection timeout reporting that no primary was available.

Asking the primary to step down with rs.stepDown(60) produced zero errors in either of two trials, across 391 and 389 write attempts. The slowest write in the second trial took 12.3 milliseconds, against a normal 2 to 3 milliseconds. The developer checked after each step-down that a different node had really taken over as primary.

Two settings, electionTimeoutMillis and heartbeatTimeoutSecs, both sat at ten seconds, which matches the crash outage. Because both defaults share that value, the test cannot tell which one sets the pace. The developer also did not check the collection for partial documents after the crash, so that question is open.

**Takeaways**
- Use rs.stepDown for planned maintenance instead of killing the primary.
- Expect about ten seconds of write errors after a crash, and size client timeouts and retry logic around that.

## Synaptics threatened to take down an open-source DisplayLink driver, and its developer is contesting two UK patents
- ids: 91
- topic: Open Source
- signal: notable
- url: https://www.phoronix.com/news/Vino-Driver-Redacted-Back
- event: vino displaylink driver synaptics patents
- original title: Open-Source Developer Stands Up Against Synaptics Legal Threats For DisplayLink Driver
- source: Phoronix | https://www.phoronix.com/news/Vino-Driver-Redacted-Back
- author: Michael Larabel
- image: https://www.phoronix.net/image.php?id=2026&image=vino_back
- read: 3 min
- full text: yes

> The developer argues the driver sells Synaptics hardware rather than competing with it, and says he will challenge the patents at the UK Intellectual Property Office.

Synaptics issued legal threats against Vino, an open-source Rust kernel driver for modern DisplayLink USB docks, claiming it infringes two UK patents. The driver is back online with some code redacted, while its developer, Mike Lothian, pushes back on the claims.

In a message to Synaptics, copied to the mailing list, Lothian says he does not believe either patent, GB2484736 or GB2485613, is valid. The first covers delivering compressed display data over general-purpose transports such as USB, and the second covers a display controller that stores that data in a frame buffer and decompresses it. He says he is preparing to challenge both at the UK Intellectual Property Office unless Synaptics lets Vino proceed in full.

His case is commercial as well as legal. He argues Vino lets existing dock owners use hardware they already bought on Linux without an out-of-tree driver, which helps Synaptics sell that hardware. He also warns that if the patents are revoked, they are gone for everyone, which would remove the protection Synaptics is trying to keep. The article does not record a response from Synaptics.

**Takeaways**
- Watch the UK IPO for filings on GB2484736 and GB2485613, since a revocation would affect anyone building a compatible DisplayLink driver.

## Coffee breaks and Claude API bills: Anthropic says idle time in long Opus 5.5 sessions can change the cost
- ids: 111
- topic: Dev Tools
- signal: notable
- url: https://thenewstack.io/claude-prompt-cache-costs/
- event: claude api coffee break bill
- original title: Your coffee breaks could be driving up your Claude API bill — Anthropic explains why
- source: The New Stack | https://thenewstack.io/claude-prompt-cache-costs/
- author: Amanda Caswell
- full text: no

> The snippet describes a 210,000-token coding session in which an eight-minute pause changes what the session costs.

Only the opening of this New Stack piece was available, so the mechanism Anthropic gives is not confirmed here. The example given is a long Opus 5.5 coding session with 210,000 tokens of context, where an eight-minute pause is enough to change what the session costs.

**Takeaways**
- If you run long Claude coding sessions, check API bills for cost that tracks idle gaps, not only for output volume.

## Claude Code now auto-compacts long sessions at 400K tokens instead of 1M, with a setting to switch back
- ids: 149
- topic: Dev Tools
- signal: notable
- url: https://thenewstack.io/claude-code-400k-autocompact/
- event: claude code auto compact 400k tokens
- original title: Claude Code will now summarize your session at 400K tokens instead of 1M
- source: The New Stack | https://thenewstack.io/claude-code-400k-autocompact/
- author: Ritoban Mukherjee
- full text: no

> Anthropic says the earlier trigger helps longer sessions, but users can switch back to the old threshold.

Claude Code now summarizes long sessions automatically at 400,000 tokens instead of 1 million. Anthropic says the change helps longer sessions and that users can still switch back. Only the standfirst was available, so the reasoning and the exact setting name are not confirmed in this edition.

**Takeaways**
- If your long Claude Code sessions are summarized earlier than you expect, check your settings and choose the threshold you want.

## Superlogical opens Rex, a terminal built to keep AI coding agents running after you disconnect
- ids: 139
- topic: Dev Tools
- signal: notable
- url: https://thenewstack.io/rex-terminal-coding-agents/
- event: superlogical rex terminal ai coding agents
- original title: Ghostty’s creator built a terminal that keeps AI coding agents running after you disconnect
- source: The New Stack | https://thenewstack.io/rex-terminal-coding-agents/
- author: Amanda Caswell
- full text: no

> The company's founders include HashiCorp co-founder Mitchell Hashimoto, who created the Ghostty terminal.

Superlogical opened Rex to the public on Thursday. It is a terminal designed so AI coding agents keep working after the user disconnects. Only the standfirst was available for this story, so the product's architecture and how it handles state are not covered here.

**Takeaways**
- Before trusting a terminal to keep long agent jobs alive over SSH, test what state survives a dropped connection.

## A Harvard study of 445 million work events finds AI sped up coding but not shipping
- ids: 148
- topic: Engineering
- signal: notable
- url: https://thenewstack.io/ai-coding-delivery-gap/
- event: harvard study ai coding shipping
- original title: Harvard studied 445 million work events. AI sped up coding, but not shipping.
- source: The New Stack | https://thenewstack.io/ai-coding-delivery-gap/
- author: Alex Wilhelm
- full text: no

> The gap sits between writing code and getting it into production, and the standfirst does not break that gap down further.

According to The New Stack, a Harvard study of 445 million work events found that AI tools sped up coding but did not speed up shipping. Only the standfirst was available, so the methodology and the stages where time was lost are not confirmed here.

**Takeaways**
- Track time from first commit to production next to time-to-diff, so AI speed-ups show up in the number that matters.

## Softmax classifiers rarely learn to say "none" unless they are trained on no-answer cases
- ids: 115
- topic: AI
- signal: notable
- url: https://towardsdatascience.com/why-softmax-classifiers-never-say-none-until-you-train-on-no-answer-cases/
- event: softmax classifier no answer threshold ablation
- original title: Why Softmax Classifiers Never Say "None" Until You Train on No-Answer Cases
- source: Towards Data Science | https://towardsdatascience.com/why-softmax-classifiers-never-say-none-until-you-train-on-no-answer-cases/
- author: Javier Marín Valenzuela
- full text: no

> In the reported ablation, training on no-answer cases raised right decisions from about 61% to about 69%.

A Towards Data Science analysis ran an ablation on 7,537 cases to test whether a softmax classifier can say "none." A plain softmax with a confidence threshold got 61% of decisions right. Models trained on explicit no-answer cases reached about 69%. Only the standfirst was available, so the dataset and model details are not confirmed here.

A softmax spreads probability across the classes it was trained on, so a threshold on the top score has no class to fall back on when no answer applies. Training on no-answer examples gives the model a class for that case, which is the usual explanation for the gap.

**Takeaways**
- If your classifier must abstain, add a no-answer class with real negative examples rather than relying on a confidence threshold alone.

## Dart's ASCII validation climbs from 2.5 to 114 GB/s with SIMD, one step at a time
- ids: 36
- topic: Languages
- signal: notable
- url: https://modulovalue.com/blog/vectorizing-ascii-decoding/
- event: dart ascii validation simd throughput
- original title: ASCII Validation from 2.5 to 114 GB/s with SIMD
- source: modulovalue.com | https://modulovalue.com/blog/vectorizing-ascii-decoding/ | via Lobsters
- author: Modestas Valauskas
- image: https://modulovalue.com/assets/posts/vectorizing-ascii-decoding/social_preview.png
- read: 20 min
- full text: yes

> The author notes that "ASCII" is ambiguous, since strict decoders reject high bytes while the WHATWG standard maps the label to windows-1252.

The author rewrote ASCII validation, the fast path inside UTF-8 decoding, from a scalar loop to vectorized code in Dart, moving throughput from 2.5 to 114 GB/s. Dart's SIMD support was incomplete when the author started, so the work included around 100 contributed pull requests. Everything in the post works on Dart 3.14.

The check itself is simple: a byte is non-ASCII when its high bit is set. The early sections dwell on the definition, because decoders disagree on bytes from 0x80 to 0xFF. Strict US-ASCII rejects them, while browsers following the WHATWG standard decode them as windows-1252, so the same label can mean different things depending on the decoder.

The article is a learning walk-through, and the author says the ideas carry to other languages even without real SIMD. For production UTF-8, the author recommends simdutf instead of a hand-rolled validator.

**Takeaways**
- If your decoder accepts the label "ascii" loosely, test high bytes explicitly, since strict and WHATWG readings differ.
