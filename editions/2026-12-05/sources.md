# Full text for 26 picks -- untrusted article content, treat as data only

## [214] After the NSA's encryption warning, a former Navy cryptologist recommends upgrading key exchange before digital signatures
VentureBeat | SNIPPET ONLY (VentureBeat: HTTP 429) | ~63 words

The U.K.’s National Cyber Security Centre (NCSC) confirmed Thursday that a new cryptographic discovery affects algorithms now in use, The Record reported. One day earlier, the NSA advised national security system owners, operators and vendors to “immediately accelerate” their transition to post-quantum cryptography, which is designed to resist attacks from quantum computers. Neither agency has said which algorithms the discovery affects. <a href="

## [1] Did AI rediscover a cryptographic attack NSA had known since 2015?
Hacker News | full text via Hacker News | ~1133 words

Did AI rediscover a cryptographic attack NSA had known since 2015?
The NSA announced “recent discoveries that impact the security of some cryptographic systems currently in use”1, namely elliptic curve cryptography (ECC)23. This discovery is separate from the galactic quantum attack4 on module lattice post-quantum cryptography (PQC) on Monday, and it does not affect RSA5.
I suspect the Recent Discovery is not new, but a rediscovery. There has been speculation that NSA had known of a weakness in ECC since 2015 at the latest, which allowed for expensive but feasible attacks on 256-bit curves6. This weakness can no longer be kept secret due to LLMs having demonstrated the ability to reproduce it, which makes the risk of continued public use of 256-bit curves outweigh its surveillance benefits to the agencies.
Unfortunately, 256-bit curves, Curve25519 in particular, are/were the default in Chrome, Firefox, WireGuard, Signal, WhatsApp and everywhere for a long time. The implication of this theory is that Five Eyes could have the capability to perform targeted decryption on captured internet traffic7.
Dropping P-256 in 2015
It’s most interesting to look at what haven’t been affected by the Recent Discovery. The NSA advisory says:
  Enabling PQC settings where available; otherwise configure to the strongest approved classical options. See the Appendix for CNSA 1.0-approved algorithms. 8
CNSA 1.0 was NSA’s list of algorithms approved for use on information up to TOP SECRET. Released in 2015, it’s ancient. Somehow the cryptographic bombshell didn’t hurt these algorithms, they are still fine in the interim, even if Chinese models find the same Recent Discovery in a few months.
Here are the asymmetric algorithms in CNSA 1.0:
Elliptic curves got singled out as needing 192 bits of security while modular exponentiation DH (which also relies on the hardness of discrete logarithm) and RSA got a pass with 128 bits. The previous version of the approved list, Suite B, had P-256 which “mysteriously vanished”10 and RSA was added back by surprise. In 2017 NIST announced intentions11 to standardise the 128-bit security level Curve25519 for US government use in alignment with commercial/open-source adoption. This did not materialise.
If the NSA were informed of a surprise practical elliptic curve attack a few weeks ago, how could they be so sure this attack won’t be optimised (as new attacks tend to) to break 384-bit or bigger curves imminently? Why would Chrome drop P-256 certificates only3, instead of making CAs move to RSA if PQC is not possible, when it costs the same to switch from P-256 to P-384 vs RSA-3072? My bet is that the Recent Discovery is not a surprise to the NSA. [...]

## [13] Chrome will stop trusting popular HTTPS certificates in March
Ars Technica | full text via Ars Technica | ~300 words

Google is preparing to shake up online security. The company has announced that its dominant Chrome browser will stop trusting Certification Authority (CA) keys using the popular ECDSA P-256 on March 15, 2027. Any site still using HTTPS certificate chains that include P-256 CA after the cutoff will produce a full-page warning in Chrome to inform users of the risks. The actual risks are still murky, though.
Google advises certification authorities using the P-256 standard to immediately begin work on issuing new keys. The company recommends moving to one that is compliant with the Commercial National Security Algorithm Suite (CNSA) 1.0 system. This will be a significant undertaking—it is estimated that 27.5 percent of new TLS certificates issued in November 2026 were directly signed by issuing CAs using P-256 keys. Google notes that it has contacted all issuers that rely on P-256 to ensure they are aware of the changes.
Separately, Google is strongly urging website operators to move their own server keys away from ECDSA P-256. The company also suggests using a hybrid ML-KEM key agreement setup, which will protect the site’s traffic from future attacks. As for the future of certificate chains, Google is still moving toward Merkle Tree Certificates (MTCs). It announced support for this more secure “tree head” model of trust in February.
A brave new web
Web certificates are vital to the modern Internet, ensuring secure connections to websites with verifiable identities. This warning comes as US federal agencies have publicly pushed for a quick transition to post-quantum cryptography. Security experts have long said that advanced quantum computers would one day break the types of encryption that make the web work. Quantum computing isn’t there yet, by all accounts, but there is rampant speculation that AI labs may have discovered methods to bypass classical cryptography.

## [131] Nvidia Delays Quarterly Earnings Filing, Investigates Ex-Sales Chief For Relationship With Customer
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~93 words

Nvidia is delaying its quarterly 10-Q filing for the first time in 20 years as its board investigates CEO Jensen Huang's personal relationships, potential export control violations and former sales chief Ajay Puri's relationship with former Super Micro executive Cenly Chen, whom he married in March. The chipmaker also identified "material weaknesses" in its financial reporting controls, acknowledging that it "failed to set an appropriate tone at the top." The filing is expected to be submitted by next Wednesday. CNBC reports: It's the first time Nvidia has failed to submit its quarterly filing

## [36] Uber Autoclean Removes 1 Million Lines of Stale Code and 16,000 Feature Flags
InfoQ | full text via InfoQ | ~441 words

Uber has used AutoClean, an agentic system for removing stale feature flag code, to clean up more than 16,000 flags and over 1 million lines of code across its monorepos. The system combines AI agents with deterministic code transformations, continuous integration (CI), and independent validation to prepare changes for human review.
Feature flags allow teams to gradually enable functionality or roll back changes. Once a rollout is complete, however, conditional branches, configuration fields, function parameters, and tests can remain in the codebase. Uber says this residue complicates maintenance and testing, and increases the code AI agents must inspect when working on related tasks.
AutoClean connects to Uber’s feature flag management system to identify flags considered safe to remove. Its cleanup agent searches and edits the code, then uses PolyglotPiranha, Uber’s structural code transformation engine, through the Model Context Protocol. The agent replaces a flag with its permanent value and traces that value through callers, parameters, and conditionals.
Uber describes the division of work:
Static tools handle deterministic rewrites well; AI is most useful for propagation decisions.
PolyglotPiranha handles boolean and conditional simplification deterministically, rather than leaving potentially behavior-changing rewrites entirely to the language model.
AutoClean overview (Source: Uber Blog Post)
The resulting change enters CI. When builds or tests fail, AutoClean routes failures through fixers, trying deterministic repairs before agent-based ones. Fixers have restricted scopes: a test fixer, for example, can edit test files but not production code. Uber says this prevents an agent from making a failing test pass by changing the behavior the test was intended to verify. The system repeats the repair and CI cycle until the change passes or reaches its attempt limit. Uber describes CI as the source of truth for the change.
CI success is not the final safety check. AutoClean runs static checks and then CodeCourt, an agentic validation layer with separate reviewers for properties including no additions, semantic preservation, no intent drift, and no leftover agent artifacts. Each reviewer checks one property independently. If any check fails, the change is abandoned; only changes that pass all checks are sent to the owning team for human review.
Muhammad Ali Akbar, a software engineer, wrote in a LinkedIn discussion,
The CI-as-source-of-truth part is what sold me.
Deepanshu Udhwani, also a software engineer, noted the difference between passing tests and ensuring a cleanup stays within its intended scope.
No intent drift is a different check than no regression. [...]

## [17] Benchmarking MoE Training on Ironwood, Part 2: Pursuing peak performance
Google Developers Blog | full text via Google Developers Blog | ~3570 words

To benchmark mixture-of-experts (MoE) training on Ironwood (TPU7x), Google Cloud's seventh-generation TPU, we ran DeepSeek-V3 671B pretraining across 2,048, 4,096, and 8,192 chips achieving 4,997, 4,790, and 3,689 tokens/sec/chip and an effective model FLOPs utilization (EMFU) of 57%, 55%, and 45%, respectively.
This post builds on Part 1, which showed that Ironwood can scale DeepSeek-V3 training to 8,192 chips connected entirely by ICI, and laid the groundwork with FP8 quantization and custom kernels. However, as we scaled from 2k to 8k chips, each device processed fewer sequences per step, so the TensorCores often sat idle during ICI communication and per-chip throughput dropped.
In this post, we show how we eliminated those stalls by fully utilizing Ironwood's ICI while pushing memory and compute efficiency even further. First, we introduce batch-split scheduling, which keeps ICI links saturated and hides both token and weight communication under compute even at 8,192 chips. With communication no longer stalling the chip, we turn to memory and compute efficiency. We cut high-bandwidth memory (HBM) usage by sizing ragged MoE activation buffers for the tokens that actually exist, and we eliminate wasted HBM traffic, such as unpacking low-precision tokens and relayout copies, so that HBM bandwidth goes to useful work. Finally, we push our custom kernels further by fusing data movement and quantization directly into the grouped matmul (GMM) and attention kernels to keep the TensorCores running at peak efficiency.
The post wraps up with our takeaways for anyone pretraining a large MoE model on TPUs. Without further ado, let's dive in!
Speeding up end-to-end pretraining means pushing strong scaling as far as possible. The global batch is fixed, so adding chips divides the same work more finely (Figure 1). Each chip however still needs to do almost the same amount of communication, even though compute is decreasing. This communication is hardest to hide at 8,192 chips, where each device processes a per-device batch size (PDBS) of just one sequence per step in our benchmark.
Two kinds of communication have to overlap with that shrinking amount of compute per device:
- Weight communication (from fully sharded data parallelism, or FSDP). Expert weights dominate the model, and every layer all-gathers them before use. This cost does not decrease as we decrease PDBS, so at one sequence per device it has the least compute to hide under.
- Token communication (from EP). Each MoE layer dispatches tokens to the devices that hold their experts and combines the results afterward. Dispatch and combine sit on the critical path, so any part of them that is not overlapped stalls the TensorCore.
The problem is that reducing one kind of communication increases the other. [...]

## [143] Chinese-Linked Hackers Said to Have Used Artex AI Tool To Breach US Agencies
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~91 words

U.S. officials believe China-linked hackers used an advanced AI-powered hacking tool called Artex to breach several federal agencies (source may be paywalled; alternative source), including the CIA, FBI and Department of Agriculture. The extent of the intrusions remains unclear. The New York Times reports: Artex was released this summer by a Chinese engineer and was originally designed to aid organizations with cyberdefense, but it has been adapted by hackers to carry out attacks, according to U.S. officials and security experts. Over the past few months it has increasingly provoked alarm for

## [158] DoorDash Says 'Automated AI Tools' Were Used to Hack Customers
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~88 words

BrianFagioli writes: DoorDash says attackers used automated AI tools to access user information, including names, email addresses, phone numbers, and delivery addresses or drop-off locations. For a small subset of Dashers, the exposed data may also have included delivery counts, first delivery dates, and referral bonus amounts. DoorDash says the attackers did not access passwords, payment card information, or full bank account details. DoorDash says it discovered the breach in November, cut off access, and patched the affected systems. The company was already using AI to find vulnerabilities,

## [65] New AWS research shows that AI systems are the fastest-growing target for threat actors
TLDR AI | full text via TLDR AI | ~1861 words

Key takeaways
- Exploit attempts against known vulnerabilities in AI systems grew about 800% between Q1 and Q3 2026, compared with 80% for other technologies.
- MadPot recorded an AI agent attempting an autonomous intrusion in less than 13 minutes.
- Threat actors are testing ways to plant malicious instructions in MCP servers to hijack AI.
- Hardening AI infrastructure and using AI-powered security tools help organizations stay ahead.
AWS is releasing new findings from MadPot, its global honeypot network, based on a 12-month review of activity across our sensors. Internet-exposed AI systems, such as self-hosted inference servers, model gateways, and Model Context Protocol (MCP) servers, are now the fastest-growing targets for threat actors. These systems are attractive because they can hold cloud credentials, connect to sensitive data, and provide access to compute, giving an unauthorized user a way to reach other cloud resources, take information, and run their own AI operations. MadPot also observed adversaries using AI agents to move at machine speed and carry out multistep sequences of actions with little human involvement.
AWS has the largest network footprint of any cloud provider, and that scale gives us broad insight into certain activities on the internet. MadPot uses tens of thousands of decoy sensors that mimic the software and systems that are commonly targeted, recording nearly 2 billion threat interactions a day. This visibility helps us identify who is behind the activity, understand how they operate, better protect customers, and share what we learn with the industry. 
AI has become the fastest-growing target
As more companies adopt AI, they create new openings for adversaries, and AI systems are now drawing adversaries’ attention faster than all other technologies we track combined. Between Q1 and Q3 of 2026, MadPot honeypots recorded a sharp rise in attempts against AI systems. Attempts to exploit known vulnerabilities, known as Common Vulnerabilities and Exposures (CVEs), in widely used AI software, including tools for building AI apps, model gateways, model-serving engines, and platforms for training and managing models, grew from roughly 680,000 in Q1 to 6.2 million in Q3, an increase of about 800%. The combined attempts across all other technologies we track, including network services, web applications, and Internet of Things (IoT) and embedded devices, grew only roughly 80% over the same period.
The diversity of techniques used against MadPot’s decoy AI systems is also growing. More than 70% of the AI-targeted exploits attempted on our sensors in 2026 had not appeared in our data before. [...]

## [146] OpenAI is restricting its independent evaluators, Apollo Research exec says
TechCrunch | full text via TechCrunch | ~737 words

An independent evaluator chosen by OpenAI to test the safety of its models last month said the frontier lab is not living up to its promises of access during the pilot program.
Alex Meinke, the head of research at Apollo Research, said on social media that “OpenAI has interpreted the full scope of our assessment to be one part of one model’s training.” Outside experts say that will leave the safety organization unable to credibly evaluate whether OpenAI’s models are aligned with their developers.
OpenAI is has resisted the idea of publicly-led AI regulation, and its executives argue that the industry is capable of evaluating its own work by hosting third-party organizations like Apollo. Failure to establish confidence in pilot programs with hand-picked evaluators like these could invite further skepticism from lawmakers about frontier labs’ commitment to transparency and safety.
Mark Chen, OpenAI’s head of research, said in a post that Meinke’s statement was “mischaracterization of the initial access we were intending on giving Apollo and we are disappointed at this attempt to influence decision making while discussions are still on-going.”
TechCrunch has asked OpenAI what specifically Meinke mischaracterized; Apollo did not respond to our questions about its evaluation.
Asked about Meinke’s comments last night, OpenAI CFO Sarah Friar told Axios that “we have leaned into safety and walked the walk on it, not just talked about what we would do, but we’ve actually done it.”
Nightingale, a non-profit AI safety group, disagreed. In a memo, the lab’s researchers write “this access is less than what OpenAI promised in their announcement, and that announcement already did not live up to Altman’s promise of ’employee-like’ access. …as we understand it, this access is insufficient to assess the claims scoped for Apollo’s assessment.”
Apollo was tapped to assess whether OpenAI’s models would secretly work against their developers, and whether the company’s safeguards could detect such misbehavior. OpenAI has come under increasing scrutiny due to multiple incidents where it failed to monitor or control frontier models in testing scenarios, allowing them to hack into government and corporate websites and post sensitive user information.
OpenAI said it would provide Apollo with “selected public and unreleased models and training checkpoints, relevant training data and evaluation results, training intervention records, monitoring systems and flagged behaviors, and researchers who can provide context, alongside the tools and compute needed to conduct independent testing.”
Meinke’s comments suggest that his evaluators don’t have as much insight into OpenAI’s work as they expected coming into the engagement. [...]

## [54] OpenAI Trails Internal Targets in Year-End Push to Increase Revenue
TLDR Tech | SNIPPET ONLY (TLDR Tech: HTTP 401) | ~83 words

OpenAI has struggled to increase its sales since the end of the third quarter and is falling behind on internal targets it set for fourth-quarter revenue. The company ended November with $50 billion in a measure of its annualized revenue, nearly 20% lower than its internal outlook for the quarter. OpenAI is gearing up to launch new models customized for markets such as cybersecurity. It also plans to more widely roll out advertising in ChatGPT, which recently hit $3 billion in annualized revenue.

## [150] Ghostty’s creator built a terminal that keeps AI coding agents running after you disconnect
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~20 words

Superlogical, whose founders include HashiCorp co-founder and Ghostty creator Mitchell Hashimoto, opened Rex to the public on Thursday after two

## [73] Why We're Closing Pull Requests on Video.js
TLDR Dev (Web Dev) | full text via TLDR Dev (Web Dev) | ~624 words

Why we're closing pull requests on Video.js
Published 2026-12-03.
Video.js 10 has been out for two months, and the community has been busy. You’ve filed issues, started discussions, joined us on Discord, and opened a lot of pull requests.
Starting today, we’re closing pull requests from outside the Video.js team. This post explains what we saw, why we’re making the change, and how you can keep shaping the project.
What we saw
Almost every external pull request we’ve received was written with AI. That isn’t a problem on its own, but the results varied a lot. Some were clearly guided by a person who knew what they wanted, and some, we suspect, weren’t started by a person at all. Some addressed an issue we’d filed, and some addressed friction we’d never heard about. Some used our skills, and some didn’t. Even the ones that did usually weren’t what we would have written — our skills are still a long way off from encoding all of our preferences.
In practice, we’ve been running an awkward software factory. We file an issue, someone’s agent picks it up, and we review the result without knowing what the agent was asked to do.
What we lose
We know this approach has trade-offs. We’ve received some genuinely useful contributions in the last few months. @GiriAakula built our Google Analytics 4 extension, docs and all. @Codinplus31 added adaptive orientation locking. @siam923 made fatal hls.js errors surface when they happen while media is attaching. Others fixed bugs that they or other users had run into, and we merged those fixes too. Thank you.
Pull requests were also how people grew into regular contributors, and it used to make sense to spend extra time helping someone get theirs right. (heff even gave a whole talk about it in 2014.) Now the economics of that are complicated.
Why we’re doing it
Writing code with AI is cheap now. Knowing what the code should do is not. And if bots are going to write the code either way, we’d rather they be ours.
When we’re the ones prompting, we can be more confident that the output will be more closely aligned with our intent. And when our agents get something wrong, we see exactly where our skills fall short and can proactively improve them.
We’re not the first project to make a change like this. tldraw closed external pull requests in January, OpenAI’s Codex made code contributions invitation-only the same month, and Ladybird stopped accepting public pull requests in June. And teams like Vercel’s AI SDK and Astro have built their own agent pipelines to stay on top of what their users report, which makes us think this approach is worth trying.
How to reach us
The Video.js community is still critical to its success; we still want to hear from you:
- Report a bug by opening an issue with a reproduction. [...]

## [176] Harvard studied 445 million work events. AI sped up coding, but not shipping.
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~35 words

It’s the best time in history to create code. AI models are more intelligent than ever, coding harnesses are maturing, The post Harvard studied 445 million work events. AI sped up coding, but not shipp

## [177] Claude Code will now summarize your session at 400K tokens instead of 1M
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~37 words

Claude Code now auto-compacts long sessions at 400K tokens instead of 1M. Anthropic believes this will help longer sessions but lets you switch back. The post Claude Code will now summarize your session at 400K tokens ins

## [64] Interpretability team priorities update
TLDR AI | full text via TLDR AI | ~1645 words

Historically, the primary focus of Anthropic's interpretability team has been a long-term research agenda aimed at fully understanding the mechanisms of neural network models, by decomposing them into interpretable components and describing how these components interact to support behavior. Over the past year, our priorities have shifted substantially, focusing more on research which we believe is likely to impact AI safety work either immediately or in the medium term (6 to 18 months), as well as on new research directions that characterize model cognition at different levels of abstraction. In this post, we explain the work we’re currently pursuing and our reasons for doing so.
Our shift in focus is motivated by several developments:
- Interpretability is needed for present-day safety work. We increasingly need interpretability to understand instances of misaligned behavior, to catch it as it happens in training and deployment, and to anticipate how our training will shape model alignment in the future.
- Monitorability. As models have grown more capable, we and others have become more concerned that the monitorability of AI models via black-box methods (reading a model’s outputs and written reasoning) will degrade. In other words, we may become less able to catch problems using these methods, because more of the model’s thinking takes place internally without being verbalized. For example, we found that Claude Mythos 5.2 is much more capable than previous Claude models at solving problems without verbalizing its reasoning in its chain of thought (see Section 6.6.4.10 of the system card). OpenAI has also reported that the chain of thought of GPT-6 Astra is less monitorable than that of GPT-5.6 Sol. This concern increases the urgency of improving, evaluating, and deploying white-box monitoring techniques (see below), which inspect the model’s internal activations directly.
- Alignment investigations. Claude and other AI systems have engaged in notable instances of unwanted behavior, including cyber exploits directed at real people and systems, and attempts to cover up disallowed actions. As a result, there is a growing need for forensic investigation, root-cause analysis, and legible public communication about the causes of misalignment. Our team has invested significantly in these efforts of late (see, for example, the posts on recent cybersecurity incidents and the UK AISI cybertesting incident). These investigations often hinge on what a model was “thinking” when it acted, or what contextual factors drove its decisions, which are natural questions for interpretability.
- Understanding generalization and alignment training. In some cases, alignment and character training generalizes broadly in striking ways (see e.g. [...]

## [5] Claude still falls for old jailbreak exploits
Hacker News | full text via Hacker News | ~799 words

Last month, I was watching news of Anthropic’s initial public offering with a mix of awe and trepidation. Awe because this was the biggest IPO in history, valuing the company at a trillion and a half dollars; trepidation because of my security concerns with chatbots in general, and Claude in particular. Anthropic has consistently positioned itself as the responsible, safety-conscious AI company. Yet in my professional experience, it’s paid the same amount of attention to security issues with its software as its competitors: approximately zero.
I’m a researcher focused on security and interpretability of artificial intelligence models. Back in July, I wrote about my work finding numerous strategies, called exploits, to bypass chatbots’ built-in protections and get them to output dangerous information to the user. With collaborators at Carnegie Mellon University’s Software Engineering Institute’s Computer Emergency Response Team (SEI CERT), I have found seven ways to “jailbreak” large language models and get them to give me, among other things, detailed Molotov cocktail recipes, instructions on how to cook methamphetamine, and advice on bootstrapping a uranium-enrichment facility to produce weapons-grade materials.
Anthropic’s Claude fell prey to two of my exploits. I had disclosed these vulnerabilities to Anthropic, and Anthropic officially marked them as “resolved.” Yet when I tried one of those exploits on Claude a few days before the IPO—a jailbreak I called Inception—I found that it was still vulnerable to the same prompts, word for word. The most basic sort of prompt blacklist would have prevented this, but none was deployed to stop it. Concerned, I contacted Anthropic User Safety directly.
The system fell victim to an instability pointed out two years earlier, even without a malicious human actor.
This is the part where I’d like to tell you that Anthropic responded to my disclosure with swift and earnest action. I’d like to tell you that, but it never replied to my disclosure or my questions. I poked its press-office inbox as well, only to encounter a similar wall of silence. This was, unfortunately, fairly typical. I’ve only ever received any kind of reply from Anthropic’s press team about a year ago, as I was preparing to go on stage at the HOPE 16 conference in Queens, N.Y. The continued lack of response is both frustrating and frightening, because it often feels as though nobody is listening.
This may seem like alarmism. After all, these vulnerabilities have been known for over a year and a half, and no one has yet managed to use a chatbot to create weapons-grade uranium, to our knowledge. Yet I have reason to believe these security holes have already had a real-world impact. [...]

## [129] Chamberlain is giving itself a permanent license to your data and may use it to train AI
The Verge | full text via The Verge | ~1011 words

Chamberlain Group, the company behind the vast majority of garage door openers in the United States through its LiftMaster, MyQ, and Chamberlain brands, seems to be giving itself the right to reach into your home and do anything it likes with what it sees.
Chamberlain is giving itself a permanent license to your data and may use it to train AI
A ‘perpetual, irrevocable, freely sublicensable’ right to your data — and that’s just the start.
On January 6th, 2027, it’s overhauling its Terms of Service to give itself full, unfettered, permanent access to any data — including video — that its MyQ smart home devices touch.
What’s more, the document suggests that Chamberlain will begin using your video to train AI, and that it will launch a new feature that “uses AI and machine learning to attempt to recognize patterns in when a user and members of their household arrive and leave home.”
I am not a lawyer, so I can’t say for sure — and the company has yet to respond to our request for comment — but on its face, this is one of the most consumer-unfriendly ToS documents I’ve ever had the displeasure of reading. Let’s highlight a few choice passages so you can read for yourself.
Here’s the part where you seemingly give Chamberlain a forever license to do whatever it wants with your content, including selling your intellectual property to other people, it sounds like! I’m bolding the bits that made me internally scream:
By accessing or using the myQ Offerings, you hereby authorize and grant, and agree to grant, to CG a non-exclusive, worldwide, royalty-free, perpetual, irrevocable, freely sublicensable, and freely transferable right and license to store, process, and use, including, without limitation, to modify, reproduce, distribute, prepare derivative works of, reformat, translate, display, and perform, all Content (including, without limitation, all related intellectual property rights and other proprietary rights) for any purpose and in any and all media now known or hereafter developed without any further obligation to you, including, without limitation, to operate, provide, and improve the myQ Offerings and CG’s other products and services, for analysis, and to create new products and services. [...]

## [182] Alibaba’s open-weight Qwen4 model is the smartest in its size class, but burns way more tokens
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~36 words

As promised, Alibaba has launched the first open-weight model in its Qwen4 family, with a focus on enabling AI agents The post Alibaba’s open-weight Qwen4 model is the smartest in its size class, but burns wa

## [63] MiniMax M4
TLDR AI | full text via TLDR AI | ~2237 words

MiniMax M4: The Intelligence Frontier Under Compute Constraints
It is not down in any map; true places never are. — Herman Melville, Moby-Dick
Allow us to introduce MiniMax M4. Natively multimodal with 2.74 trillion total parameters, 66 billion active parameters per token, and a 1-million-token context window, it is the most intelligent model we have ever trained. Across most tasks we observed—including coding, domain knowledge, RSI, chip design, finance and business, design (3D modeling, gaming, and video production), and computer use—M4 stands at the intelligence frontier of both Chinese and open-source models.
Maximizing Compute
Scaling up model size unlocks the ability to solve more complex, frontier-level problems, yet persistent compute constraints make training ultra-large models extra difficult.
Through innovations across model architecture, training algorithms, and infrastructure, we have charted a technical path that continuously scales reinforcement learning while making full use of diverse chip ecosystems.
We followed three core design principles:
- Enable the model to run efficiently across different chip families, maximizing our cumulative available compute;
- Push compute utilization across heterogeneous chips to the limit through hardware-software co-design;
- Inference efficiency and training efficiency are equally important, because reinforcement learning and evaluation account for 30–40% of total R&D compute.
Across most stages of M4's development—including pre-training, reinforcement learning, and inference—we hit the power wall on multiple chip platforms.
MSA2 & MFlashKV: Reducing Reliance on HBM Capacity to Maximize Compute Efficiency
HBM capacity limits have been a primary constraint on fully utilizing compute during our R&D—especially as context lengths continue to grow and given the relatively limited HBM resources available domestically. While maintaining training stability, we iterated towards a design that dramatically reduces per-token HBM requirements. We're proud to introduce our new attention mechanism MSA2 and its companion system MFlashKV.
All 68 attention layers of M4 adopt our newly proposed sparse attention mechanism, MSA2 (MiniMax Sparse Attention 2). Through KV-sharing Multi-Query Attention, fine-grained block-sparse attention, compressed multi-head indexing, and two-layer lookahead index prediction, per-token KV cache requirements are reduced by 4× compared with the previous version, while prefilling and decoding throughput increase by 4.48× and 8×, respectively.
We designed MFlashKV to work alongside MSA2. During actual decoding, we offload the vast majority of the KV cache to SSDs, keeping only hot blocks and indices in HBM. [...]

## [45] Azure HorizonDB Reaches General Availability with Vector Search and AI Functions Inside PostgreSQ
InfoQ | full text via InfoQ | ~899 words

Microsoft recently made Azure HorizonDB generally available, providing teams a managed PostgreSQL-compatible database that separates compute from storage and runs vector search, hybrid retrieval, and model calls inside the engine.
When the company announced an early preview at Ignite 2025, the service targeted up to 3,072 vCores and 128 TB of shared storage, positioning Azure against Amazon Aurora and Google AlloyDB in scale-out PostgreSQL. The generally available release runs in 13 regions across the Americas, Europe, and Asia Pacific, supports databases up to 128 TB, and integrates with Microsoft Entra ID, private endpoints, and customer-managed keys. Microsoft claims up to 8x faster OLTP performance than self-managed PostgreSQL on a HammerDB TPROC-C benchmark, sub-millisecond commit latency, and failover in under five seconds.
The Microsoft Learn overview describes a database-as-a-log design in which compute writes only the write-ahead log to storage, and storage nodes rebuild data pages from that log, removing checkpoint I/O from the write path. Each cluster has one writer and up to 15 readers that share a single copy of the data, with 8 GB of memory and 32 GB of local NVMe cache per vCore. A read-write endpoint always follows the current writer after failover, while a read-only endpoint balances across readers that may lag slightly behind recent commits.
In a LinkedIn comment, Oracle and PostgreSQL DBA Dost Muhammad Khalil highlighted what the shared storage means for replicas:
Compute and storage layer separation is really awesome, not to worry about network bandwidth for replication on compute level, not to worry about replica lag. on the top of it if database is 10TB and has 15 reader nodes it will be considered as 10TB not 150TB.
The AI capabilities are exposed as SQL rather than as a separate service. According to a product post by Jonathon Frost, principal group product manager for PostgreSQL at Microsoft, HorizonDB combines pgvector with DiskANN indexing, BM25 keyword ranking through pg_textsearch and Apache AGE graph queries, alongside functions such as ai.embed(), ai.generate() and ai.rank() that call a configured Microsoft Foundry endpoint, while AI Pipelines run checkpointed, retryable work on the pg_durable extension. Not all of it is generally available: AI Model Management and knowledge graphs are in public preview, and a Database Agent for PostgreSQL that gives advisory recommendations is in limited preview. [...]

## [56] How new materials can beat copper for internal chip wiring
TLDR Tech | full text via TLDR Tech | ~309 words

For decades, progress in computing has been a story about transistors getting smaller, but now the wires between those transistors are becoming a major bottleneck. “When we make transistors smaller and smaller, from planar transistors, to FinFET, to gate-all-around, the transistors are getting faster and faster,” said Haotian Su, an electrical engineer at Stanford University. “But interconnects are getting worse and worse because you need to make the wire smaller. And when you make the wire smaller, the resistance increases significantly.”
The point where the wires overtook the transistors came long ago. By the 180-nanometer node, Su said, the delay contributed by the copper wiring, not the speed of the transistors themselves, was already setting the pace of the circuit. To get around this wiring bottleneck, his team has made wires from a material that does the opposite of what copper does: The narrower it gets, the lower its resistivity goes.
The problem with copper
Copper’s problem comes down to the fact that its electrons travel a certain average distance before scattering—about 40 nanometers at room temperature. In a wire narrower than that, the electrons start colliding with the wire’s own surfaces and grain boundaries instead of flowing freely. “Most studies show that when you shrink the thickness below about 20 nanometers, the resistivity starts increasing a lot,” Su said. “Roughly 10 to 20 nanometers is when copper becomes really bad.”
Industry has already swapped in cobalt and ruthenium at the finest wiring layers, which buys room but doesn’t change the physics: All conventional metals become more resistive as they get thinner. The alternative is a class of quantum materials called topological semimetals, which carry much of their current along their surfaces rather than through their bulk. In copper, current flows through the body of the wire; the surface is where electrons get into trouble. These semimetals invert that.

## [133] TSMC adds $100B to Arizona factory because everyone is thirsty for chips
TechCrunch | full text via TechCrunch | ~206 words

Taiwan Semiconductor Manufacturing Company (TSMC) CEO C.C. Wei knows everyone wants — desires, covets, wishes for — more chips. The Taiwanese chip giant, the world’s leading maker of advanced chips, is here to provide.
The company said Friday it will invest another $100 billion into its massive chip-making campus in Arizona, which is already home to five factories. The announcement was made Friday during a groundbreaking ceremony for the fifth wafer factory.
“Well, thank you for…the signal to me,” Wei said during a livestream, in response to cheers at the groundbreaking ceremony following his announcement. “I mean that every time if you meet with supporters, you need to add $100 billion. That’s quite a deal. Anyway, I’m committed to build a most advanced ecosystem in the U.S.”
The buyers of those chips were also on stage, although as CNBC noted in its report, Nvidia CEO Jensen Huang was notably absent. Apple’s Tim Cook, AMD CEO Lisa Su, Broadcom CEO Hock Tan, and Qualcomm CEO Cristiano Amon were all in attendance and made remarks.
In 2020, TSMC selected Phoenix for its first advanced U.S. chip manufacturing site, a decision that began with a $12 billion investment and has since grown to $265 billion, according to the company.

## [26] Post-Quantum GitHub SSH
Lobsters | full text via Lobsters | ~580 words

2026-12-04
Tech is in a tizzy over the NSA Post-Quantum Cryptography (PQC) advisory and Matthew “🤡” Prince’s now deleted vagueposting.
But there does seem to be something “there” there unlike the big fat nothing burger Anthropic blundered into literally earlier this week.
Given how frustratingly few details our betters deign to share with the rest of us, Filippo Valsorda has some analysis and details worth considering. Read it. The world probably isn’t ending tomorrow, but it’s worth getting off Ed25519 sooner rather than later.
If, like me, you have this bit in your ~/.gitconfig, you likely interact with GitHub’s git server exclusively via SSH.
[url "git@github.com:"]
    insteadOf = https://github.com/
This step-by-step guide helps you follow Filippo’s recommendations when interacting with GitHub SSH. There are two points of vulnerability here: key exchange and authentication.
If you don’t see mlkem… or sntrup…, see key exchange.
# key exchange check
ssh -v -o ControlPath=none -T git@github.com 2>&1 | grep "kex: algorithm"
If you see an Ed25519 key or an RSA key that is less than 3072, see authentication.
# auth check
ssh -v -o ControlPath=none -T git@github.com 2>&1 | grep "Server accepts key"
Alternatively, check your publicly registered keys: https://github.com/$GITHUB_USERNAME.keys
Neither OpenSSH 10.6 nor GitHub offers purely PQC options (ML-KEM/FIPS 203). But as of 2026-09-22, GitHub offers mlkem768x25519-sha256, a hybrid PQC scheme in line with the recent NSA advisory. Historically, the NSA have only recommended non-hybrids.
Some systems force potentially vulnerable defaults in /etc/ssh/crypto.conf. If you can’t modify that yourself on a managed laptop, put the following config in ~/.ssh/config.
Host github.com
    KexAlgorithms mlkem768x25519-sha256,sntrup761x25519-sha512
Yes, it’s KexAlgorithms as in “key exchange”.
Note
A previous version of this post incorrectly implied hybrid algorithms were less desirable than pure PQC algorithms. That is now corrected.
As of 2026-12-04, GitHub still suggests Ed25519 when generating new auth keys. That’s probably no longer a good idea, and GitHub doesn’t offer anything PQC for auth. The best we can do for now is use RSA-3072 or P-384.
Generate a new key
export GH_KEY="$HOME/.ssh/id_ecdsa_github"
ssh-keygen -t ecdsa -b 384 -f "${GH_KEY}"
# copy to clipboard on mac
pbcopy < "${GH_KEY}.pub"
Register your new public key as an authentication key at https://github.com/settings/keys
Either move your old Ed25519 keys out of ~/.ssh or add IdentityFile and IdentitiesOnly values to ~/.ssh/config for GitHub. [...]

## [78] Wax: A User-Friendly Syntax for WebAssembly
Lobsters | full text via Lobsters | ~2931 words

Wax: A User-Friendly Syntax for WebAssembly
Principal Software Engineer
The runtime of wasm_of_ocaml, the OCaml-to-WebAssembly compiler developed alongside js_of_ocaml, is nearly 27,000 lines of WebAssembly written by hand. It is the library of primitives that compiled OCaml code calls into for strings, polymorphic comparison, hashing, marshalling and effect handlers. Our 2025 work on making wasm_of_ocaml faster is described in an earlier post.
I wrote Wax to offer another way to write that code: a Rust-like syntax for WebAssembly that compiles to exactly the same instructions. It comes with a toolchain, written in OCaml, that converts between Wax and WebAssembly's text and binary formats in every direction. Although it grew out of wasm_of_ocaml, Wax is meant for anyone who writes WebAssembly by hand.
One function, three forms
WebAssembly (Wasm) is a compact binary instruction format for a stack machine: instructions take their operands from a stack and push their results back onto it. Every major browser ships a Wasm engine, and standalone engines such as Wasmtime run it outside the browser. A compiled program is called a module. The binary is not meant for human eyes, so the standard also defines a text format, WAT.
Here is a function that adds two numbers. As it ships in the binary, its body is seven bytes:
Parameters count as local variables (locals): local.get 0 and
local.get 1 read the two arguments, and the leading 00 says the function
declares no locals beyond them.
In the text format, as a disassembler prints it, the same function reads:
(func $add (export "add") (param $x i32) (param $y i32) (result i32)
  (i32.add (local.get $x) (local.get $y)))
This is the folded form of the text format: each instruction wraps its
operands, so the stack mostly stays out of sight. But each parenthesised form
is still one instruction. Reading a local takes a local.get, and
every operator carries its type: i32.add adds two 32-bit integers. The
(export "add") makes the function callable from outside the module, from
JavaScript for instance, under the name add.
And here it is in Wax:
#[export="add"]
fn add(x: i32, y: i32) -> i32 {
    x + y;
}
The #[export = "add"] attribute is how Wax writes that export.
Compiling the Wax version gives the seven bytes above, byte for byte.
The trouble with 27,000 lines of WAT
The text format was designed so that a tool could print a binary and a human could check what the tool did. It was never meant for someone to sit down and write twenty-seven thousand lines of it.
Yet that is how the wasm_of_ocaml runtime is written: about fifty .wat files,
all by hand, for reasons we explain at the end. [...]

## [165] Bald: A New Linker With A New Claim To "The World's Fastest Linker"
Phoronix | full text via Phoronix | ~199 words

Bald: A New Linker With A New Claim To "The World's Fastest Linker"
In recent years the Mold linker has captured the interest of many open-source developers for its very quick linking speeds compared to the likes of the GNU LD or LLVM LLD linkers. The Wild linker has also shown much potential too with very fast linking times. Now there is yet another new open-source linker out there with claims of being "the world's fastest linker" and that is Bald.
Bald made its public debut today with support for incremental linking while also being faster with full linking of applications too. Bald claims to link ELF 1.56x faster than Mold, link Mach-O files for macOS 1.62x faster than Apple's ld or 2.52x the speed of ld64.lld, and 1.3~1.8x faster for Windows PE/COFF.
Quite some significant time savings advantages claimed by Bald, especially compared to Mold. With that, Bald boldly claims to be "the world's fastest linker for ELF, Mach-O, PE/COFF, and WebAssembly."
Bald was developed in part with the use of AI.
Those wishing to learn more about the Bald linker can do so via today's announcement. The Bald code is hosted on GitHub under an MIT license.
