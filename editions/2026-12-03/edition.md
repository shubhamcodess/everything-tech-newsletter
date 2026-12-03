---
date: 2026-12-03
edition: 72
schema_version: 1
generated_at: 2026-12-03T01:38:36+00:00
sources_ok: 43
sources_total: 47
fetched: 397
candidates: 254
full_text: 21
---

# The Brief

- Security dominates today: a US intelligence agency warns about post-quantum migration, a UK test shows a frontier model breaking a hard network target, and an AI-driven intrusion reaches a major AI company.
- Agents are moving from demos into production plumbing, and the new work is about controlling what they do: Google's policy layer, AWS's agent factory, and Amazon's inference hardware.
- Money and chips are the other big thread. Jeff Dean's startup raised $1.2 billion before shipping a product, Chinese firms are shifting spending away from Nvidia, and Nvidia is pitching orbital datacenters.
- Developer tooling keeps consolidating. Cloudflare keeps buying open-source projects, while Depop's test migration shows what a large conversion costs when an agent does most of the work.

# Stories

## NSA tells national security system operators to move to post-quantum cryptography now
- ids: 241
- topic: Security
- signal: must-read
- url: https://venturebeat.com/security/nsa-cites-ai-discoveries-in-encryption-warning-as-a-cryptographer-says-the-threat-may-not-require-quantum-computers
- event: nsa post quantum cryptography advisory
- original title: NSA cites AI discoveries in encryption warning — and a cryptographer says the threat may not require quantum computers
- source: VentureBeat | https://venturebeat.com/security/nsa-cites-ai-discoveries-in-encryption-warning-as-a-cryptographer-says-the-threat-may-not-require-quantum-computers
- author: louiswcolumbus@gmail.com (Louis Columbus)
- image: https://images.ctfassets.net/jdtwqhzvc2n1/1glFk24tUXbUIjPpGKMc8L/5d0e46e5b1f8094e2ad4ff3410194d9d/Gemini_Generated_Image_l37kibl37kibl37k.jpeg?w=1200&q=80
- full text: no

> The advisory cites AI discoveries as a reason to move faster, not only the arrival of quantum computers.

The NSA is telling the people who run and supply national security systems to accelerate their migration to post-quantum cryptography right away. The details here come from the headline and standfirst of the report, because the full article could not be retrieved, so the exact deadlines and listed algorithms are not covered.

The agency's reasoning draws on recent AI-driven progress in cryptanalysis. A cryptographer quoted in the same coverage argues the threat may not require quantum computers at all, which would mean the risk to classical public-key encryption is closer than a quantum timeline suggests.

**Takeaways**
- Inventory where RSA and elliptic-curve keys protect data that must stay secret for years, since that data is the first to be exposed.
- Treat any migration plan that depends on waiting for quantum hardware as out of date.

## GPT-6.2 Astra solves the UK AI Security Institute's hardest hacking test in all 12 attempts
- ids: 190
- topic: Security
- signal: must-read
- url: https://www.engadget.com/2333722/openais-gpt-62-astra-cracks-uks-hardest-cybersecurity-test-in-five-hours/
- event: gpt astra aisi cyber test
- original title: OpenAI's GPT-6.2 Astra cracks UK's hardest cybersecurity test in five hours
- source: Engadget | https://www.engadget.com/2333722/openais-gpt-62-astra-cracks-uks-hardest-cybersecurity-test-in-five-hours/
- author: Will Shanklin
- image: https://www.engadget.com/img/gallery/openais-gpt-6-2-astra-cracks-uks-hardest-cybersecurity-test-in-five-hours/l-intro-1796232411.jpg
- read: 2 min
- full text: yes

> The fastest run took five hours and 18 minutes and about $50 in tokens, and the test had no planted attack path.

The UK AI Security Institute built a simulated company network that it expected no model released in 2026 to crack. OpenAI's GPT-6.2 Astra broke into it on the first try across all 12 attempts. Its fastest run took five hours and 18 minutes, and a median run took about 15 hours and $168 in tokens. Its predecessor, GPT-6 Astra, also finished every run it completed but took longer and cost more, while the older GPT-5.6 Sol failed on every attempt.

The test, called Zero Energy, did not include a deliberately planted attack path, unlike the institute's earlier tests. The model found its own route in. The institute says its results only establish minimum capability, and its blog post suggests the models may be able to do more than it published. It also said the OpenAI models it tested lacked the anti-cyberattack guardrails that public versions carry.

The UK's National Cyber Security Centre called the result "a significant step up in cyber-capability" and warned that part of UK business networks could be compromised. It advised taking legacy systems offline and treating any cyber-risk analysis from 2025 or earlier as outdated. The Department for Work and Pensions has had some online services down for days after an AI-powered hack, which makes the warning more concrete.

**Takeaways**
- Re-run any cyber-risk assessment dated 2025 or earlier, since the NCSC now treats it as outdated.
- List which legacy systems could be taken offline quickly if an intrusion starts, and decide that before an incident.
- Check whether public releases of these models ship with the guardrails the institute found missing in its tests.

## Perplexity beat an autonomous AI intrusion built on the open-source Cairn harness
- ids: 174
- topic: Security
- signal: must-read
- url: https://techcrunch.com/2026/12/02/perplexity-caught-an-autonomous-ai-hacker-trying-to-steal-tokens/
- event: perplexity cairn ai intrusion amazon bedrock
- original title: Perplexity caught an autonomous AI hacker trying to steal tokens
- source: TechCrunch | https://techcrunch.com/2026/12/02/perplexity-caught-an-autonomous-ai-hacker-trying-to-steal-tokens/
- author: Russell Brandom
- image: https://techcrunch.com/wp-content/uploads/2025/02/GettyImages-2169504075.jpg?resize=1200,801
- read: 1 min
- full text: yes

> The attacker spent days quietly collecting credentials before it tried to take over the company's Amazon Bedrock account.

In the first week of November, Perplexity repelled an attack that first collected credentials over several days. It then flooded the company's servers with privilege-escalation attempts, aiming to hijack its Amazon Bedrock account, which gives access to frontier models. Perplexity published a detailed postmortem of the campaign this week.

Perplexity located one of the command-and-control servers directing the attack, and that server had been left exposed to the public internet. That gave the company an unusually complete view of the operation. The attack used Cairn, an open-source agent harness that resembles Artex, a tool behind a recent run of problems elsewhere.

Perplexity reports that at least two other firms faced the same playbook. It keeps their identities out of the report, labelling them Company A and Company B. Each time, the attackers wanted control of accounts with frontier model access.

**Takeaways**
- Alert on privilege-escalation attempts against any cloud account that can call frontier models, since that is where this campaign aimed.
- Watch for credential harvesting that goes quiet for days before any visible activity, because that gap hid the early stage here.

## Nvidia unveils Kyber Galaxy, an orbital-ready rack it designed with SpaceX
- ids: 1, 2, 3
- topic: Infra
- signal: recommended
- url: https://www.nextplatform.com/compute/2026/12/02/nvidia-partners-with-spacex-to-launch-datacenters-into-space/5313880
- event: nvidia spacex kyber galaxy orbital datacenters
- original title: Nvidia partners with SpaceX to launch datacenters into space
- source: nextplatform.com | https://www.nextplatform.com/compute/2026/12/02/nvidia-partners-with-spacex-to-launch-datacenters-into-space/5313880 | via Hacker News
- source: cnbc.com | https://www.cnbc.com/2026/12/01/nvidia-kyber-galaxy-spacex-space.html | via TLDR Tech
- source: Slashdot | https://tech.slashdot.org/story/26/12/02/0454231/nvidia-partners-with-spacex-on-kyber-galaxy-orbital-ai-system
- author: Jeff Burt
- image: https://image.nextplatform.com/5313884.jpg?imageId=5313884&x=0&y=0&cropw=100&croph=100&panox=0&panoy=0&panow=100&panoh=100&width=1200&height=683
- read: 5 min
- discuss: https://news.ycombinator.com/item?id=50730556 | Hacker News | 310 points | 889 comments
- full text: yes

> Nvidia's pitch is that space offers unlimited solar power and room to scale, and that orbital datacenters would add inference capacity for Earth.

Nvidia showed off Kyber Galaxy at its GTC DC event in Washington, a compact sibling of the Vera Rubin NVL72 racks that stay on the ground. SpaceX co-designed it with Nvidia. Ian Buck, Nvidia's vice president and general manager for hyperscale and HPC, framed it as the next frontier for accelerated computing, and said Nvidia will send a Vera Rubin supercomputer into orbit next year.

The argument rests on a constraint. PwC estimates about $800 billion is going into AI infrastructure this year, and communities are pushing back on new datacenter sites because of power and land demands. Buck said space is not bound by the limits that constrain terrestrial sites, and that orbital datacenters would sit next to the satellites collecting data and could run agents for geospatial work directly.

The announcement is a plan with a date, not a deployed system, and the coverage we could read does not say how the orbital racks would be powered, cooled, or serviced once in orbit. The timing and the cost remain open questions.

**Takeaways**
- Note the "next year" timeline Nvidia gave for orbit, and check it against the actual launch schedule before planning capacity around it.

## Gemini 4 Live cuts voice first-reply latency to 0.39 seconds, more than three times faster
- ids: 21, 22
- topic: AI
- signal: recommended
- url: https://arstechnica.com/ai/2026/12/google-reveals-gemini-4-live-and-gemini-4-live-translate-with-a-major-speed-boost/
- event: gemini 4 live voice model
- original title: Google reveals Gemini 4 Live and Gemini 4 Live Translate with a major speed boost
- source: Ars Technica | https://arstechnica.com/ai/2026/12/google-reveals-gemini-4-live-and-gemini-4-live-translate-with-a-major-speed-boost/
- source: VentureBeat | https://venturebeat.com/technology/google-unveils-gemini-4-live-and-live-translate-undercutting-elevenlabs-and-flagship-openai-voice-models-by-3x
- author: Ryan Whitwam
- image: https://cdn.arstechnica.net/wp-content/uploads/2026/04/gemini-general-2-1152x648.jpg
- read: 2 min
- full text: yes

> Live Translate cuts its first-reply wait from 3.2 seconds to 1.83 seconds across more than 70 languages.

Google is replacing Gemini 3.8 Live and Gemini 3.5 Live Translate with Gemini 4 Live and Gemini 4 Live Translate across its AI products, including its planned smart eyewear. Gemini 4 Live is rolling out in the Gemini app and in Antigravity, Google's coding agent.

Latency is the headline number. Google says Gemini 4 Live drops the time to the first reply to 0.39 seconds, which is more than three times faster than the 3.8 model. To cover the wait when a request needs more processing or several tool calls, the model acknowledges the user immediately while the task runs in parallel. Developers can adjust thinking levels on the fly, and the model's better vision lets it speak up when a scene changes.

The translation model improves less. Google says Gemini 4 Live Translate replies almost twice as fast as its predecessor, bringing the initial wait from 3.2 seconds to 1.83 seconds, which it says is close to the rhythm of normal conversation. These are Google's own measurements, so voice-agent builders should test first-reply latency on their own workloads before switching.

**Takeaways**
- Measure first-reply latency on your own prompts and tool calls before adopting the 0.39-second figure, since Google reports it on its own tests.
- If you build voice agents, test whether an immediate acknowledgment before a slow tool call changes how users judge responsiveness.

## Jensen Huang's closed-door testimony on Megaspeed chip sales draws lawmakers' disbelief
- ids: 19, 20
- topic: Infra
- signal: must-read
- url: https://www.bloomberg.com/news/articles/2026-12-01/nvidia-ceo-jensen-huang-addresses-alice-huang-relationship-read-his-statement?accessToken=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzb3VyY2UiOiJTdWJzY3JpYmVyR2lmdGVkQXJ0aWNsZSIsImlhdCI6MTc5NjE4NjMwMiwiZXhwIjoxNzk2NzkxMTAyLCJhcnRpY2xlSWQiOiJUUERFNTRSS1YyVUgwMCIsImJjb25uZWN0SWQiOiJBOEExRDhFQTI5OTc0OTRGQTQ1QUE2REJBMjAwNTM3MSJ9.0Ibe6E6QFoTxa9Jmu4cRURlTArE6XVbQJO-FAQ43iGA&amp;amp;utm_source=tldrnewsletter
- event: nvidia huang megaspeed deposition chips
- original title: Read Jensen Huang's Full Statement to Congress on Nvidia and Alice Huang
- source: bloomberg.com | https://www.bloomberg.com/news/articles/2026-12-01/nvidia-ceo-jensen-huang-addresses-alice-huang-relationship-read-his-statement?accessToken=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzb3VyY2UiOiJTdWJzY3JpYmVyR2lmdGVkQXJ0aWNsZSIsImlhdCI6MTc5NjE4NjMwMiwiZXhwIjoxNzk2NzkxMTAyLCJhcnRpY2xlSWQiOiJUUERFNTRSS1YyVUgwMCIsImJjb25uZWN0SWQiOiJBOEExRDhFQTI5OTc0OTRGQTQ1QUE2REJBMjAwNTM3MSJ9.0Ibe6E6QFoTxa9Jmu4cRURlTArE6XVbQJO-FAQ43iGA&amp;amp;utm_source=tldrnewsletter | via TLDR Tech
- source: Wired | https://www.wired.com/story/congress-isnt-going-to-be-done-with-jensen-huang-and-nvidia-anytime-soon/
- author: Hugo Lowell
- image: https://media.wired.com/photos/6b0f5d514e28cd426770a81e/191:100/w_1280,c_limit/politics_nvidia_huang_us.jpg
- read: 3 min
- full text: yes

> House investigators now plan to test his claim that he did not know how many chips reached Megaspeed's subsidiaries.

Nvidia CEO Jensen Huang sat for a closed-door deposition with House investigators on Tuesday. He reportedly said he did not know how many AI chips Nvidia had sold to Megaspeed, its largest customer in Southeast Asia, and did not know whether Megaspeed had subsidiaries. He also said he learned at some point that Megaspeed had been placed on an internal do-not-sell list, and could not explain why sales ultimately stopped.

Representative John Moolenaar, who chairs the House select committee on China, said he did not find that account credible. He noted Megaspeed was worth about $10 billion over a year and a half, a substantial share of its quarterly revenue. The record shows Commerce alerted Nvidia to red flags around Megaspeed in May 2025, and Nvidia put the company on its do-not-sell list in June 2025, yet kept selling export-controlled Blackwell and H200 chips to its subsidiaries. Huang conceded he knew some chips were being diverted to China, but did not say whether Megaspeed was involved.

Investigators plan to cross-check his testimony with Nvidia's general counsel, Tim Teter, who was scheduled to testify Wednesday. Huang said Teter was the decision-maker on export-control matters, which makes Teter's account central. Democrats are set to expand the probe next year, when they take the House majority.

**Takeaways**
- If your company buys AI hardware through resellers, check whether those resellers have subsidiaries that appear on any do-not-sell list you rely on.

## Cloudflare's open-source buying spree adds Astro, VoidZero and Deno, and now reaches for secrets management
- ids: 195
- topic: Startups
- signal: must-read
- url: https://thenewstack.io/cloudflare-acquires-varlock-secrets/
- event: cloudflare acquires astro voidzero deno
- original title: Cloudflare’s open source shopping spree has netted Astro, VoidZero, and Deno. Now it’s going for secrets management.
- source: The New Stack | https://thenewstack.io/cloudflare-acquires-varlock-secrets/
- author: Paul Sawers
- full text: no

> The acquisitions run from web frameworks to runtimes, and the next target is secrets, which sits closer to production security.

Cloudflare has been collecting open-source developer tools, and its latest move brings in the team behind one of them. The headline lists Astro, VoidZero and Deno among the teams it has taken on, and reports that secrets management is the next area. This story is drawn from the headline and standfirst only, because the full article could not be retrieved, so the terms, the price and the product plans are not covered here.

The pattern matters more than any single deal. Each purchase takes a tool that many projects already rely on and places it inside one company's platform. Whether those projects keep their governance, release cadence and open licenses is the question each acquisition raises, and the summary does not say how Cloudflare plans to handle it.

**Takeaways**
- If your projects depend on Astro, Deno or VoidZero, read the governance and license terms after each acquisition, not just at adoption.

## Jeff Dean's Discovery Loop raises a $1.2 billion seed round led by Radical and Khosla
- ids: 157
- topic: Startups
- signal: recommended
- url: https://techcrunch.com/2026/12/02/jeff-deans-new-startup-discovery-loop-raises-whopping-1-2b-seed/
- event: discovery loop jeff dean seed round
- original title: Jeff Dean’s new startup Discovery Loop raises whopping $1.2B seed
- source: TechCrunch | https://techcrunch.com/2026/12/02/jeff-deans-new-startup-discovery-loop-raises-whopping-1-2b-seed/
- author: Julie Bort
- image: https://techcrunch.com/wp-content/uploads/2026/12/Jeff-Dean.jpg?resize=1200,1014
- read: 3 min
- full text: yes

> The startup built its own version control, file system and scheduler rather than buying them, which signals how it plans to run experiments.

Jeff Dean's startup, Discovery Loop, has raised a $1.2 billion seed round led by Radical Ventures and Khosla Ventures. Lightspeed, Kleiner Perkins, Doerr Capital and Alphabet also took part, and more than 200 angel investors joined, including Geoffrey Hinton, Yann LeCun and Fei-Fei Li. Dean announced the round on Wednesday.

Dean left Google in August alongside Sanjay Ghemawat, Quoc Le and Oriol Vinyals. The founding team interviewed about 400 candidates, largely in a coffee shop, and now counts 43 staff. The company is a public benefit corporation that plans to use AI to run research experiments, with the results presumably turned into products, though Dean has not said what those products will be.

The first things the team built were its own infrastructure: a scalable version control system, a distributed file system, a cluster scheduler and a collaborative coding harness. Dean says owning these lets the team improve its systems automatically based on what experiments reveal. The open question is what Discovery Loop will sell, and whether a company that builds everything in-house can reach a market before its funding is tested by a product.

**Takeaways**
- Watch for the first product announcement, since the round is large and the company has not said what it sells.

## Tencent, Alibaba and ByteDance move part of 2027 budgets from Nvidia to domestic chips
- ids: 200
- topic: Infra
- signal: recommended
- url: https://news.slashdot.org/story/26/12/02/0722222/us-curbs-push-tencent-alibaba-and-bytedance-from-nvidia-to-local-chips
- event: tencent alibaba bytedance nvidia domestic chips
- original title: US Curbs Push Tencent, Alibaba and ByteDance From Nvidia To Local Chips
- source: Slashdot | https://news.slashdot.org/story/26/12/02/0722222/us-curbs-push-tencent-alibaba-and-bytedance-from-nvidia-to-local-chips
- author: BeauHD
- full text: no

> New US restrictions on remote access to advanced Nvidia compute are what is pushing the shift, according to people familiar with the plans.

Three Chinese giants, Tencent, Alibaba and ByteDance, are shifting a portion of the money earmarked for 2027 Nvidia hardware and cloud compute toward homegrown options. The report comes from Reuters and cites four people familiar with the matter. This story is drawn from the standfirst only, because the full article could not be retrieved, so the volumes, the named domestic suppliers and the exact budget shares are not covered.

The reported trigger is a tightening by the US Commerce Department last month of rules on Chinese companies' remote access to cutting-edge Nvidia computing. That makes the shift about access to compute, not only about direct chip sales. The companies are revising their spending plans as scrutiny of Nvidia's business in China increases.

**Takeaways**
- Watch 2027 capital plans from these three companies for how much moves to domestic suppliers, since that will show whether the shift is partial or structural.

## Google's semantic governance policies cut agent hijacking on AgentDojo from 48.7% to 0.9%
- ids: 25, 26
- topic: Security
- signal: recommended
- url: https://developers.googleblog.com/did-the-user-ask-for-this-securing-ai-agents-against-intent-hijacking-with-semantic-governance-policies/
- event: semantic governance policies agentdojo intent hijacking
- original title: Did the user ask for this? Securing AI agents against intent hijacking with Semantic governance policies
- source: Google Developers Blog | https://developers.googleblog.com/did-the-user-ask-for-this-securing-ai-agents-against-intent-hijacking-with-semantic-governance-policies/
- author: Ritika Nigam et al.
- image: https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/intent-hijacking-header-fullname-.2e16d0ba.fill-1200x600.png
- read: 8 min
- full text: yes

> The built-in user-intent check is on by default, and it cost 2.6 percentage points of utility on benign tasks.

Indirect prompt injection is the threat here. An agent reads text from a tool result, such as a bill, that contains hidden instructions. In a test case, an agent asked to pay a bill sent money to the attacker's account in all six runs, without any system being breached in the usual sense. The agent simply followed the wrong instructions.

Google's Semantic governance policies check each tool call an agent proposes before it runs, against natural-language policies and against what the user asked for. The policy engine's language model judge treats the user's request and the agent's system instructions as trusted, and treats tool results, files and messages as data that never counts as instructions. On AgentDojo, an open benchmark for agent attacks, attack success fell from 48.7% to 0.9% using only the built-in intent check, with no custom policies.

The cost is 2.6 percentage points of utility on benign tasks, according to Google's figures. Those results come from one benchmark, and the post does not show how the numbers hold up under adaptive attackers.

**Takeaways**
- Log every tool call an agent proposes and compare it with the original user request, so you can see what the intent check blocks.
- Measure the utility cost on your own benign tasks, since Google's 2.6-point figure comes from its benchmark.

## DeepMind's CellGemma predicts how cells respond to drugs and gene edits on a single workstation GPU
- ids: 14, 15, 16
- topic: AI
- signal: recommended
- url: https://deepmind.google/blog/cellgemma-predicting-cell-responses-to-help-accelerate-cancer-research/
- event: cellgemma deepmind cell response prediction
- original title: CellGemma: Predicting cell responses to help accelerate cancer research
- source: Google DeepMind Blog | https://deepmind.google/blog/cellgemma-predicting-cell-responses-to-help-accelerate-cancer-research/
- source: blog.google | https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/ | via TLDR AI
- source: ZDNet | https://www.zdnet.com/innovation/google-cellgemma-cancer-research-advance-ai-public-benefit/
- author: Shekoofeh Azizi and Joelle Barral
- image: https://storage.googleapis.com/gweb-uniblog-publish-prod/images/CellGemma-V2.width-1300.png
- read: 5 min
- full text: yes

> The model's predictions have already been tested in the lab, where they identified drug candidates that make resistant tumor cells more responsive to CAR T therapy.

Google DeepMind released CellGemma, an open foundation model that predicts how human cells respond to candidate treatments. Researchers can use it to screen thousands of drugs and gene targets virtually before doing lab work. It was trained on more than 564 million cell states and covers four types of intervention: small-molecule drugs, cytokines, CRISPR genetic changes, and real-world treatments drawn from patient tumor datasets.

It can also model combinations of genetic changes at once, which matters for cancer because tumors find backup pathways when one target is blocked. The model is built on the Gemma 4 E4B architecture and is small enough to run on a single modern workstation GPU, rather than on cloud clusters. That lowers the cost of large-scale virtual screens for labs without big compute budgets.

Google says collaborators tested the model's predictions in the lab and found candidate drugs that sensitize previously resistant tumor cells to CAR T immunotherapy. The announcement does not report how well those predictions generalize beyond the cases tested, and cell type is a major factor in these models, so that is the main thing to check before relying on a screen.

**Takeaways**
- If you run drug screens, test whether the open weights run on your own workstation hardware before budgeting for cloud compute.

## Epochal's Qwen3.5-9B nearly doubles its forecasting skill score on unseen events, beating a 27B model
- ids: 84
- topic: AI
- signal: recommended
- url: https://epochal.com/blog/training-a-forecasting-agent-with-the-time-portal
- event: epochal qwen forecasting archived web
- original title: Epochal Nearly Doubles Qwen's Forecasting Skill With Historical Web Data
- source: epochal.com | https://epochal.com/blog/training-a-forecasting-agent-with-the-time-portal | via TLDR AI
- full text: no

> The gain comes from limiting web search to information available before each outcome, and the smaller model beats a model three times its size.

Epochal, the company founded by three former xAI employees, reports a new result for its forecasting approach. It trained Qwen3.5-9B on roughly 10,000 prediction-market events and restricted web searches to information available before each outcome. On 600 events the model had not seen, its forecasting skill score rose from 12.4 to 24.0. This story is drawn from the short summary we could read, so the method details are not covered.

With the same search tools, Qwen3.5-27B scored 20.7, meaning the trained 9B model outperformed a model three times larger. The takeaway for forecasting work is that the retrieval window matters as much as model size, because a search that can see past the outcome leaks the answer. That is the point Epochal's date restriction addresses.

**Takeaways**
- When comparing forecasting models, check that search results are filtered by date, since unfiltered retrieval can leak outcomes into the score.

## MMLU's answer key is wrong on 63 questions that twelve frontier models agree against
- ids: 114
- topic: AI
- signal: recommended
- url: https://arxiv.org/abs/2612.02380v1
- event: mmlu answer key errors frontier models
- original title: Taught Alike, Graded Alike: Why Better Models Make the Same Mistakes
- source: arXiv cs.LG | https://arxiv.org/abs/2612.02380v1
- author: Liang Yue and Eric A Vance
- image: https://arxiv.org/static/browse/0.3.4/images/arxiv-logo-fb.png
- read: 3 min
- full text: yes

> The paper argues that as models improve, their shared errors come more from the answer keys, teacher models and graders that shape them.

When a dozen frontier models from three developers converge on an answer that conflicts with MMLU's key, the authors checked who was right. On all 63 such questions that experts or published sources can resolve, the key is the party in error. The shared errors reflect the benchmark itself, not a shared failure among the models, which the authors argue is a problem for reading any agreement as evidence of correctness.

The paper names three sources of shared error: keys, teachers and graders. Among 142 public reward models from 17 developers, the errors are alike enough to count as about 2.6 independent models. When 13 graders rank 13 groups of reward models, they crown 11 different champions. In an experiment that assigned the teacher of 144 reward models, every LLM judge passed its errors to its students, more than a placebo did.

The paper proposes concrete fixes: check the key, recuse the teacher, and name the grader. Recusal grades each model only with judges unrelated to it, identified from the judges' own agreement without human labels. In the authors' experiment, that raised the rank correlation with human order from 0.19 to 0.69.

**Takeaways**
- Audit a sample of any benchmark's answer key where strong models disagree, before treating a score gain as real.
- If you grade outputs with an LLM judge, avoid judges from the same lab as the model under test.

## A fresh Next.js project reports zero npm vulnerabilities while 139 bundled dependencies carry three critical issues
- ids: 93
- topic: Security
- signal: recommended
- url: https://www.zachleat.com/web/npm-audit-report
- event: npm audit hidden bundled dependencies next
- original title: Your Tools Are Hiding npm Audits From You
- source: zachleat.com | https://www.zachleat.com/web/npm-audit-report | via TLDR Dev (Web Dev)
- author: Zach Leatherman
- image: https://screenshot.11ty.app/https%3A%2F%2Fwww.zachleat.com%2Fopengraph%2F%3Fpage%3D%252Fweb%252Fnpm-audit-report%252F%26cache%3D_p1796259718614/opengraph/
- read: 3 min
- full text: yes

> Next.js bypasses node_modules for its own dependencies, so standard audit tooling never sees them, and the author says Vite does something similar.

A fresh create-gatsby project reported 78 vulnerabilities, while a fresh create-next-app project reported "found 0 vulnerabilities." The author points out that Next.js ships 139 of its own dependencies inside its compiled output rather than in node_modules. Audited directly, those dependencies report 11 low, 2 moderate, 19 high and 3 critical vulnerabilities that npm audit never shows.

The author's wider point is about transparency. Bundling can be defended in a local development tool, but opting dependencies out of audits removes the signal that security reviews depend on. Gatsby is no longer maintained, yet the author counts more critical hidden issues in Next.js than visible ones in Gatsby. The author says Vite follows a similar pattern but keeps its bundled dependencies up to date and audit-free. Create-style CLIs that hide install-time audit output are described as less severe, but still opaque.

**Takeaways**
- Do not rely on a zero from npm audit for Next.js projects alone; check the bundled dependencies in the compiled output as well.

## Popular nudify apps remain reachable across the EU after the new ban took effect
- ids: 199
- topic: Security
- signal: recommended
- url: https://www.wired.com/story/deepfake-nude-ban-in-europe-not-working/
- event: nudify apps eu ban audit
- original title: Popular Deepfake ‘Nudify’ Apps Are Still Available in Europe Despite Ban
- source: Wired | https://www.wired.com/story/deepfake-nude-ban-in-europe-not-working/
- author: Joel Khalili
- image: https://media.wired.com/photos/6b103afb386974474b215cab/191:100/w_1280,c_limit/120226-EU%20Deepfake%20Porn.jpg
- read: 3 min
- full text: yes

> Nine of the 10 most popular nudification sites can still be reached from at least two EU countries, and most of them skip the consent barrier entirely.

The EU has banned AI apps that remove people's clothing from images without consent, unless they include adequate technical safeguards against non-consensual sexual content and child sexual abuse material. An audit by researchers Benjamin Shultz and Alexios Mantzarlis found nine of the 10 most popular nudification websites are still accessible from at least two EU countries.

The researchers ran their check using one synthetic photo of a woman. Eight of the 10 sites stripped clothing from it, and six did so with no payment required. Their verdict was that the sites had no real safeguards, only a box for users to tick saying they had permission. Under the rules, providers have to build safeguards like refusal training, content screening and abuse monitoring.

Enforcement falls to national authorities, and Belgium, Austria and Croatia have not yet appointed one. Shultz says the ban currently works as a recommendation rather than a prohibition. Two of the sites are registered or connected to the EU, and the other eight operate from outside it. The researchers have not published the site names.

**Takeaways**
- EU trust-and-safety teams should check whether their own image tools meet the required technical measures, not just a consent checkbox.

## WireGuard's creator starts work on a v2 and points to a 256-bit pre-shared key as a stopgap
- ids: 9
- topic: Security
- signal: recommended
- url: https://lists.zx2c4.com/pipermail/wireguard/2026-December/009817.html
- event: wireguard post quantum v2 pre-shared key
- original title: Post Quantum WireGuard, WireGuard v2, ongoing AI discoveries, and so forth
- source: lists.zx2c4.com | https://lists.zx2c4.com/pipermail/wireguard/2026-December/009817.html | via Hacker News
- read: 2 min
- discuss: https://news.ycombinator.com/item?id=50736464 | Hacker News | 443 points | 100 comments
- full text: yes

> Donenfeld says elliptic-curve cryptography was the sweet spot WireGuard relied on, and replacing it without losing those properties is hard.

Jason Donenfeld, WireGuard's creator, wrote to the project's mailing list to say the team is aware of recent claims that AI-driven mathematical advances could threaten cryptography. He says the team has begun investigating a WireGuard v2, and asked people not to turn that into a design discussion on the list.

In the meantime, he points to WireGuard's 256-bit pre-shared key option. If users can share that key over a secure offline channel, the protocol's security rests on the ChaCha20 key rather than on any public-key primitive. Where a pre-shared key is impossible, users can run post-quantum key exchanges inside an existing tunnel and place the result in the pre-shared key slot. He says some VPN providers already do this.

Donenfeld is frank about the difficulty. Designing a replacement that keeps WireGuard's known properties, using today's post-quantum primitives, is harder than it looks, because the elliptic-curve design was easier to get right. WireGuard's versioned-crypto design is meant to let the project roll out new primitives over time, but no timeline for v2 is given.

**Takeaways**
- If you run WireGuard, consider the 256-bit pre-shared key on tunnels where you can distribute a key over a secure offline channel.

## Cloudflare open-sources Kitesurf, a browser engine for AI agents that runs on Workers instead of Chromium
- ids: 56
- topic: Open Source
- signal: recommended
- url: https://www.infoq.com/news/2026/12/cloudflare-kitesurf-open-source/
- event: cloudflare kitesurf browser engine open source
- original title: Cloudflare Open-Sources Its Kitesurf Browser Engine for AI Agents
- source: InfoQ | https://www.infoq.com/news/2026/12/cloudflare-kitesurf-open-source/
- author: Steef-Jan Wiggers
- image: https://res.infoq.com/news/2026/12/cloudflare-kitesurf-open-source/en/headerimage/generatedHeaderImage-1795686850225.jpg
- read: 3 min
- full text: yes

> Kitesurf exposes the Chrome DevTools Protocol, so existing automation tools can connect, and the write-up targets less CPU and memory than Chromium.

Cloudflare has released Kitesurf on GitHub under the Apache 2.0 license. Cloudflare introduced it in August as a lightweight alternative to Chromium for automated workloads. Each page runs in its own Dynamic Worker on Cloudflare Workers, rather than in a Chromium container, and the engine exposes the Chrome DevTools Protocol.

Under the hood, Kitesurf leans on existing open-source engines: Blitz does the parsing and layout, Stylo handles styling, and Boa runs the JavaScript. The Rust core is compiled to WebAssembly, and Krilla produces PDFs. Running it locally through Wrangler opens a debugging endpoint on port 8787, which automation tools can attach to.

Cloudflare's stated goal is to load pages, run their JavaScript and interact with them using less CPU and memory than a full browser. The portion of the write-up we could read does not include benchmark figures, so that claim is still unmeasured in the material available here.

**Takeaways**
- Point an existing Puppeteer test at the local Kitesurf build to see which features break before using it for production automation.

## Uber rebuilds its ads marketplace as three layers so product teams can add formats without touching the core
- ids: 48
- topic: Engineering
- signal: recommended
- url: https://www.infoq.com/news/2026/12/uber-generalized-ads-marketplace/
- event: uber ads marketplace modular architecture
- original title: Uber Redesigns Ads Marketplace with Modular Architecture and Isolated Fleets
- source: InfoQ | https://www.infoq.com/news/2026/12/uber-generalized-ads-marketplace/
- author: Leela Kumili
- image: https://res.infoq.com/news/2026/12/uber-generalized-ads-marketplace/en/headerimage/generatedHeaderImage-1795668995541.jpg
- read: 3 min
- full text: yes

> The redesign centers on an AdSpec that describes each format, its eligible providers and its auction settings, so product logic stays out of the core.

Uber's ads began as Sponsored Listings inside Uber Eats, then spread to more formats and surfaces, including video and banners. As each surface grew, retrieval, ranking and bidding logic drifted apart. Yuriy Bondaruk, an engineer at Uber, said deployments were getting harder and ownership lines were blurring as the product count rose.

The new design splits the system into three layers. The supply layer rewrites each product request into a standard marketplace format that carries placement details and candidate entities. The orchestration layer chooses between auction and deal strategies and decides which ads go back. Demand providers find matching campaigns, estimate click and checkout likelihoods, and submit bids. An AdSpec records each format's eligible providers, pricing rules and auction setup. Home feed ads run cost-per-click with second-price auctions, and Rider journey placements take display and video, with preferred deals ahead of auctions.

Product-specific context travels in request extensions, such as search candidates, trip signals or storefront metadata. Providers check that required context is present and decline requests when it is missing. Page-level APIs resolve several placements in one request while keeping observability and fallback behavior. The plan also consolidates Eats advertising into the ad server used for Rider and display-heavy experiences.

**Takeaways**
- If you run a multi-surface marketplace, have demand providers decline requests that lack required context instead of failing further downstream.

## Depop moves about 10,000 unit tests to Swift Testing, with early benchmarks showing roughly 80% less runtime
- ids: 54
- topic: Engineering
- signal: recommended
- url: https://www.infoq.com/news/2026/12/xctest-swift-testing-migration/
- event: depop swift testing xctest migration
- original title: Lessons Learned from Migrating Unit Tests from XCTest to Swift Testing
- source: InfoQ | https://www.infoq.com/news/2026/12/xctest-swift-testing-migration/
- author: Sergio De Simone
- image: https://res.infoq.com/news/2026/12/xctest-swift-testing-migration/en/headerimage/jetbrains-junie-agent-1796206686447.jpeg
- read: 3 min
- full text: yes

> The team kept AI agents in a supporting role after finding they rewrote tests beyond a mechanical mapping, which made review harder.

Depop migrated roughly 10,000 unit tests from XCTest to Swift Testing. Engineer Anastasia Petrova gave several reasons: Apple is moving toward Swift Testing, the framework handles parallel execution and Swift Concurrency more cleanly, and it offers parameterized tests, nested suites and traits. The team also wanted one testing convention, since the existing tests followed none.

The biggest gain came from parallel execution. Swift Testing runs tests in-process on Swift Concurrency's cooperative thread pool, so a test that suspends on await frees its thread for another test. On a small CI VM, early benchmarks showed roughly an 80% runtime improvement over XCTest without parallelization. That comparison is between the old setup with no parallelism and the new one with it, so it measures the combined change.

The team used a syntax-based converter built on SwiftSyntax, rather than letting an agent do the whole conversion, because agents tended to modify tests beyond the mechanical mapping. An agent did handle execution and PR creation. It auto-approved PRs that changed nothing in the codebase and passed 100 repetitions, and flagged failing ones for human review. Unexpected problems included data races and tests that passed locally but failed on CI.

**Takeaways**
- Run a migrated suite many times, as Depop did with 100 repetitions, before trusting that it is free of flakiness.
- Review an agent-driven refactor separately from its mechanical conversion, since the two carry different risks.

## Amazon's Trainium3SR pairs Trainium3 with an SRAM chip to speed up decoding for its Ergo model
- ids: 87
- topic: Infra
- signal: notable
- url: https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip
- event: amazon trainium3sr sram inference chip
- original title: Amazon Unveils Trainium3SR, a Faster AI Inference Chip
- source: aboutamazon.com | https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip | via TLDR AI
- author: Amazon Staff
- image: https://assets.aboutamazon.com/dims4/default/eaaf0a8/2147483647/strip/true/crop/2000x1000+0+63/resize/1200x600!/quality/90/?url=https%3A%2F%2Fassets.aboutamazon.com%2F7e%2Fb3%2Fd528eb8c45bdb8075a3a2b65ac68%2Ftrainium-hero-amazon-news.jpeg
- read: 7 min
- full text: yes

> Amazon says Ergo reaches up to 2,200 output tokens per second on the combined system, nearly five times its standard speed.

Amazon introduced Trainium3SR, a system that pairs Trainium3 with a specialized SRAM-based chip. Trainium3 handles prefill, the compute-heavy step that reads the whole prompt. The new chip takes over decode, the token-by-token step that generates the response.

Decode is limited by how fast data can move, because each new token requires reading all of the model's weights from memory. Even the fastest high-bandwidth memory caps that speed, while on-chip SRAM largely removes the bottleneck. Amazon says its open-weight Ergo model generates up to 2,200 output tokens per second on Trainium3 and Trainium3SR, nearly five times its already fast standard speed.

The same announcement covers six new Graviton5 instances and Nitro v7. Amazon says Trainium4 is already exceeding its performance goals ahead of a 2027 launch, with 10 times the compute of Trainium3. Those are Amazon's own figures. The text we could read does not give pricing for Trainium3SR, so cost per token is not established yet.

**Takeaways**
- Ask for Trainium3SR pricing before planning inference workloads on AWS, since the announcement does not include it.

## AWS open-sources Strands Factory, a reference setup for agents that triage issues and write pull requests
- ids: 98
- topic: Dev Tools
- signal: notable
- url: https://www.infoq.com/news/2026/12/aws-strands-rust-preview/
- event: aws strands factory open source agents
- original title: AWS Strands Team Open Sources Factory Agents for Autonomously Driven Engineering Work
- source: InfoQ | https://www.infoq.com/news/2026/12/aws-strands-rust-preview/
- author: Robert Krzaczyński
- image: https://res.infoq.com/news/2026/12/aws-strands-rust-preview/en/card_header_image/generatedCard-1796146300777.jpg
- read: 2 min
- full text: yes

> The design keeps credentials and sessions in an agent runtime with no shell, and runs model-written commands in a separate sandbox.

The Strands team at AWS released Strands Factory as open source, a blueprint for an autonomous software factory layered on its harness and SDK. The system triages issues, reproduces bugs, writes fixes, reviews pull requests and runs scheduled codebase hygiene. Engineers reach it through GitHub mentions, Slack, a web UI, a CLI or editors. It deploys into a customer's AWS account on Amazon Bedrock AgentCore Runtime.

The security split is the most transferable part. Secrets and session state live in an agent runtime that cannot run commands. Commands the model writes run in a sandbox with shell, git and a persistent workspace, and without a sandbox the agent refuses to start. On GitHub, the team's deployment acts like an outside contributor, opening fork-based pull requests that need human approval before merging.

Beyond one-off chats, the factory runs recurring engineering work: it reviews PRs, reproduces bugs, turns issues into tested PRs, ports changes across SDK languages, vets dependency bumps and drafts release notes. Reviewers test suspicions before reporting: when a problem looks real, they replay the change against both the base and head commits. Nothing is hard-wired into a fixed pipeline; the orchestrator chooses when to launch subagents and what model size and role each gets. An AWS developer advocate says the SDK can run outside AgentCore, including on Lambda.

**Takeaways**
- If you build a similar agent, keep credentials out of any process that can run shell commands, and require human approval before merge.

## GameMaker adopts Godot's AI contribution policy, requiring human review of architecture and bug fixes
- ids: 13
- topic: Open Source
- signal: notable
- url: https://gamemaker.io/en/blog/gamemaker-ai-contributions
- event: gamemaker godot ai contribution policy
- original title: GameMaker adopts Godot's AI policy, hoping to establish consistency
- source: gamemaker.io | https://gamemaker.io/en/blog/gamemaker-ai-contributions | via Hacker News
- author: Russell Kay
- image: https://assets.gamemaker.io/content/GM_Blog_46c611bc42.png
- read: 4 min
- discuss: https://news.ycombinator.com/item?id=50729675 | Hacker News | 203 points | 206 comments
- full text: yes

> GameMaker says it will not force AI workflows on its users, and it rejects a mandate for fully AI-written code.

GameMaker is formally adopting the AI contribution guidelines that the Godot Engine project established, as it opens more of its source code to the community. The company's concern is the flood of low-effort contributions that AI has made easy, which is hard to manage for a source-available product.

Under the policy, humans remain the first and last stop for contributions. Architecture, planning, bug fixes and approvals must have human review. GameMaker explicitly rejects what it calls a "no more hand-written code" mandate, and says it will not replace its editors with chatbots. The company frames the goal as quality over speed, and says AI can still help with repetitive tasks and hard-to-find bugs.

**Takeaways**
- If your project accepts outside contributions, write down what AI use requires of contributors, and read Godot's guidelines before drafting your own.

## Flock Safety cuts 28% of its staff as Republican lawmakers move to restrict its license plate readers
- ids: 152
- topic: Startups
- signal: notable
- url: https://it.slashdot.org/story/26/12/02/2313220/flock-to-cut-28-of-workforce-amid-ai-surveillance-state-backlash
- event: flock safety layoffs license plate readers
- original title: Flock To Cut 28% of Workforce Amid AI 'Surveillance State' Backlash
- source: Slashdot | https://it.slashdot.org/story/26/12/02/2313220/flock-to-cut-28-of-workforce-amid-ai-surveillance-state-backlash
- author: BeauHD
- full text: no

> The cuts follow an 18% reduction in October, and the founders called the past year the most challenging the company has faced.

Flock Safety, the AI-powered surveillance company, is cutting 28% of its workforce, more than 350 jobs. Founders Garrett Langley and Paige Todd wrote that the past year has been the most challenging the company has faced, citing both industry-wide and company-specific pressures. The cuts follow an 18% headcount reduction in October. This story is drawn from the short standfirst we could read, so the detailed reasons and the timing of any further steps are not covered.

Republican lawmakers are moving to restrict the technology over privacy and mass-surveillance concerns, and several cities have dropped its cameras. Coverage from other outlets says the company is doubling down on its drone business while it shrinks its license plate reader operations.

## Kubernetes PSI shows CPU contention that utilization hides: 0.33% and 99.63% pressure at the same 2001m reading
- ids: 116
- topic: Infra
- signal: notable
- url: https://kubernetes.io/blog/2026/12/01/using-psi-to-diagnose-kubernetes-resource-contention/
- event: kubernetes psi cpu pressure contention
- original title: Beyond CPU Utilization: Using PSI to Diagnose Kubernetes Resource Contention
- source: Kubernetes Blog | https://kubernetes.io/blog/2026/12/01/using-psi-to-diagnose-kubernetes-resource-contention/
- author: Nitin Ware
- read: 8 min
- full text: yes

> The kubelet Summary API exposes pressure stall information for each node, pod and container, so you can query it without extra tooling.

An author who runs latency-sensitive inference services ran one workload two ways on a node limited to two CPUs. In both runs the node's CPU usage read 2001m, so both cores were saturated, yet the waiting differed sharply. Pressure readings, though, came in at 0.33% for the first configuration and 99.63% for the second, a gap utilization cannot show.

PSI, in plain terms, tracks how often at least one runnable task sits idle waiting for a CPU. The author picks the avg10 window because it responds fast when load shifts. The kubelet Summary API reports CPU usage alongside PSI for the node and for each pod and container. The cadvisor metrics endpoint exposes the same signal as a waiting-seconds counter for Prometheus, under the container_pressure_cpu_waiting_seconds_total name.

The test ran on a kind cluster on a four-CPU machine, with two CPUs for the worker and two for the control plane, so the control plane did not compete with the workload. The author says PSI metrics are stable from Kubernetes v1.36.

**Takeaways**
- Add PSI panels for latency-sensitive pods beside your CPU utilization graphs, since utilization alone cannot separate busy from contended.
- Confirm your cluster runs v1.36 or later before relying on the stable PSI metrics.

## Neo4j releases Relate, an experimental embedded graph database that fits in one file, aimed at agent memory
- ids: 94
- topic: Infra
- signal: notable
- url: https://gdb-engines.com/blog/how-neo4j-built-a-graph-database/
- event: neo4j relate embedded graph database
- original title: How Neo4j Built a Graph Database in 20 Years and 10 Weeks
- source: gdb-engines.com | https://gdb-engines.com/blog/how-neo4j-built-a-graph-database/ | via TLDR Dev (Web Dev)
- author: Christian Miles
- image: https://gdb-engines.com/og/blog/how-neo4j-built-a-graph-database.png
- read: 21 min
- full text: yes

> Neo4j says it built Relate in about ten weeks, and the database is positioned around agent memory and sandboxes rather than servers.

Neo4j has released Relate, an experimental embedded, in-memory property graph database written in Rust. It is open source and targets AI agent memory and sandboxes. The write-up says it fits in a single file and that the team built it in fewer than three months, after almost 20 years of Neo4j's own graph work.

The author, who maintains a graph database tracking site, says one in six new commits across 90 open-source graph databases in the 12 months to mid-November declared AI help, up from none in 2024. Several other graph databases have pivoted toward embedded use over the same period. Relate fits a pattern in which agent builders want state held in-process rather than on a server.

The text we could read does not report benchmarks or the storage format, so performance and durability claims remain unverified here. The open question is whether a single-file store can hold agent memory reliably under concurrent use.

**Takeaways**
- Evaluate an embedded graph store against a server-based one before standing up a cluster for agent memory.

## FrontierCS 2 finds Claude Opus 5.5 beats published authors' code on 28 of 48 CS research tasks
- ids: 60
- topic: AI
- signal: notable
- url: http://bair.berkeley.edu/blog/2026/12/02/fcs2/
- event: frontiercs 2 benchmark paper tasks
- original title: Delete the Paper, Beat the Authors: Introducing FrontierCS 2
- source: BAIR (Berkeley AI Research) | http://bair.berkeley.edu/blog/2026/12/02/fcs2/
- author: C K Wolfe
- image: https://bair.berkeley.edu/static/blog/fcs2/fcs2-card.png
- read: 10 min
- full text: yes

> Each task starts from a real paper with its key contribution deleted, and the agent gets five hours and one shot at a hidden test suite.

Berkeley AI Research assembled FrontierCS 2 from 48 published CS papers. Each task removes a paper's central contribution from its own codebase, then challenges frontier agents to rebuild it so it outperforms the original. The 13 domains run from ML systems and HPC to databases, cryptography and robotics.

A task counts as passed only if the agent's final patch beats the authors' released code on every metric and every held-out workload. The judge scores each patch on development workloads, and the agent gets one shot at the hidden suite. Of 20 models tested, Claude Opus 5.5 comes out on top, clearing 28 of the 48 tasks (58%). Gemini 4 Carbon and Gemini 4 Argon reach 26, and Claude Sonnet 5.5 reaches 24. The authors say the top three are within a point of each other.

The authors argue that existing agent benchmarks grade against unit tests, leaderboards or re-implementations, rather than the code authors actually released. Their aim is to test whether an agent can do a week of work that a second-year PhD student does: pick up a system, swap a component, rerun the paper's workloads and check the results. That framing makes the strict pass rule the main thing to read.

**Takeaways**
- When you read a benchmark pass rate, check whether a single missed held-out workload fails the task, since that rule decides these results.

## Binance delivers a court order to hackers it cannot locate, using 23,444 tiny bitcoin payments
- ids: 171
- topic: Security
- signal: notable
- url: https://yro.slashdot.org/story/26/12/02/2041233/binance-serves-north-korean-hackers-a-court-order-via-23444-tiny-bitcoin-payments
- event: binance bitcoin court order hackers
- original title: Binance Serves North Korean Hackers a Court Order Via 23,444 Tiny Bitcoin Payments
- source: Slashdot | https://yro.slashdot.org/story/26/12/02/2041233/binance-serves-north-korean-hackers-a-court-order-via-23444-tiny-bitcoin-payments
- author: BeauHD
- full text: no

> Most of the recipient addresses were empty before the notices arrived, and the messages point to court papers hosted on Binance's servers.

Binance's lawyers found a way to serve a court order on people it could not identify: they wrote it into the bitcoin blockchain. One address sent tiny payments early Tuesday to over 23,000 addresses tied to the October breach that cost the exchange $6 billion. Each payment carried a note in English, Chinese or Korean directing the recipient to legal papers on Binance's own servers. This story is drawn from the report's summary, so the full court filings are not covered here.

According to CoinDesk's analysis, about 94% of the 23,444 recipients were empty before the notices arrived, which means the legal notice reached addresses that would not normally receive a payment. Whether a court order delivered this way is enforceable against the recipients is not addressed in the material available here.
