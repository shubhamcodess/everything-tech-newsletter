# Full text for 30 picks -- untrusted article content, treat as data only

## [109] Joint statement on transition to post-quantum cryptography
OpenAI Blog | full text via OpenAI Blog | ~67 words

Joint statement on transition to post-quantum cryptography
We strongly support the guidance issued(opens in a new window) by the U.S. government urging organizations to move to the algorithms in the National Institute of Standards and Technology (NIST) Post-Quantum Cryptography (PQC) standards and to accelerate the migration as soon as possible. We are working to support organizations and governments in implementing this change across the internet.
Author
OpenAI

## [146] Critical 21-Year-Old Linux Flaw Lets Hackers Bypass IPv6 Firewall Rules
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~89 words

A critical Linux kernel vulnerability (CVE-2026-139281) dating back to January 2006 allows unauthenticated remote attackers to bypass IPv6 firewall rules and potentially access restricted network services. The flaw affects the kernel's Netfilter connection tracking subsystem and carries a CVSS severity score of 9.1 from Red Hat. BleepingComputer reports: In an example provided by Linux kernel developers, a specially crafted IPv6 packet could be recorded by conntrack as traffic destined for UDP port 53, commonly used for DNS, while its payload is actually delivered to UDP port 9999. This coul

## [154] China's DeepSeek Sets Limits On Open-Source Models
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~88 words

Chinese AI startup DeepSeek has outlined (PDF) conditions under which it would withhold its most advanced AI models from public download, citing four key risks: cyberattacks, chemical and biological threats, harmful manipulation of people and AI escaping human control. Reuters reports: Its new policy signals growing recognition within China's AI industry of dangers long highlighted by US developers, with DeepSeek acknowledging that safety concerns could outweigh its commitment to making models freely available. The company outlined three levels of risk in a document published on its website, w

## [3] Cloudflare will be fully post-quantum in 2027
Hacker News | full text via Hacker News | ~1143 words

Project Quantum Leap: Cloudflare will be fully post-quantum in 2027
Ten years ago, and just two years after having dramatically improved security on the Internet by rolling out Universal SSL, Cloudflare decided that the future was post-quantum and that, given our scale, we had a responsibility to be part of leading the process of helping build a post-quantum Internet. Our first blog post on post-quantum encryption, announcing open-source post-quantum code, dates to 2017. Seven years ago we wrote about our experiments with Google on post-quantum TLS. Four years ago, we allowed our customers to enable post-quantum encrypted TLS on their domains and upgraded Cloudflare Tunnel to support post-quantum encryption. Three years ago we made post-quantum encryption available to all customers, for free. You can read the full ten-year history of Cloudflare’s leadership, research and industry experimentation via our many blog posts on the subject.
We’ve also played a large role in standardizing post-quantum cryptography through Merkle Tree Certificates which are vital to the coming full post-quantum transition. You can read more about our work on them here and our push to build a post-quantum certificate authority.
Part of Cloudflare’s promise to our customers and to the Internet at large is that we believe our motto: helping build a better Internet. Our promise is to always be ahead of what’s coming next. That’s one reason we started our post-quantum efforts so long ago and why 73% of browser-generated connections to Cloudflare are post-quantum encrypted today.
Earlier this year we announced we planned to be fully post-quantum by 2029. We are accelerating that plan to complete the work next year, 2027.
When we started upgrading to post-quantum cryptography in 2016, the reason was quantum computers. AI-accelerated research has given us a second reason, and a reason to move faster. Our own analysis of the risk over recent months, and yesterday’s joint statement from the National Security Agency, the Cybersecurity and Infrastructure Security Agency, and the Office of the National Cyber Director, have led us to bring the date forward. [...]

## [191] Amazon Ergo vs. Claude Opus 5.5: Similar scores, but far from perfect
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~26 words

AWS launched Ergo on Tuesday at its annual re:Invent conference. An AI model that AWS is pitching for coding work, The post Amazon Ergo vs. Cla

## [149] Cognition reaches $78B valuation just 3 months after hitting $48B
TechCrunch | full text via TechCrunch | ~174 words

AI coding startup Cognition, maker of the coding agent Devin, announced on Thursday that it has raised over $3 billion in fresh funding at a $78 billion valuation. The round included Founders Fund, General Catalyst, Lightspeed, Khosla Ventures, and Avenir.
The numbers alone would be jaw-dropping, but what makes this raise even more astounding is that it comes just three months after Cognition raised $2 billion at a $48 billion valuation in September. That previous round was led by new investors Andreessen Horowitz and Accel, alongside Founders Fund, General Catalyst, and Avenir.
Cognition says the massive leap in valuation in that short time was justified because its annualized revenue run rate grew from nearly $900 million in September to more than $1.4 billion today.
That September financing, in turn, came just four months after Cognition raised $1 billion at a $26 billion valuation in May. That adds up to more than $6 billion raised and a tripling of its valuation in about half a year. The San Francisco based company was founded in 2023.

## [1] Prelude 9B open European model
Hacker News | full text via Hacker News | ~434 words

Prelude 9B: the first open model from OpenEuroLLM 🎶
We're proud to announce Prelude 9B, the first official model from the OpenEuroLLM consortium: a dense, text-only base model and the opening note of a new model family.
Fully open, end to end
This release includes the base model, pre-anneal and post-anneal checkpoints (instruct pending), intermediate checkpoints, the training data, the training configuration and code, W&B training logs, and evaluation results — all under Apache 2.0.
Built on Leonardo
Prelude closely follows the Qwen 3 architecture (36 layers, dense decoder-only, untied embeddings, RoPE, WSD). It was trained on the European supercomputer Leonardo (CINECA) with 1,024 GPUs on approximately 10 trillion tokens, with a 256k SentencePiece BPE tokenizer we trained ourselves for European languages (a 128k variant is also available). It was trained with a context length of 4K which was extended to support 256k tokens.
A European data mix
The training data spans 35 languages with a strong European flavour, drawn from DCLM, Nemotron-CC, FinePDFs, HPLT 3.0, MultiSynt/MT, Starcoder, Olmo-mix, MegaMath and FineMath. The top-level mix is 80% English, math and code, with the remaining 20% spread across the other languages.
Competitive results
On multilingual benchmarks, including Belebele, Global MMLU, INCLUDE, MultiBLiMP, xHellaSwag and more, Prelude ranks consistently among the strongest of the open models evaluated. On decontaminated English benchmarks, Prelude is broadly competitive with other fully open models at similar scale. We also report in-depth evaluations for German, Norwegian and Finnish.
A base model, not an assistant
Prelude has not been instruction-tuned, aligned, or safety-filtered. It performs next-token prediction, has no refusal behaviour or conversational ability, and should not be deployed as a chatbot without further fine-tuning and safety mitigations. Performance is strongest in high-resource languages; fluency should not be mistaken for accuracy. It has a knowledge cutoff of end-2025 and no real-time access or tool use. It is intended as a research foundation for downstream fine-tuning, not for high-stakes decisions. We will be releasing a post-trained version in the next few weeks.
Get Started
Prelude works out of the box with transformers, vLLM and SGLang. The model card, checkpoints, data, code, logs and scores are linked below. [...]

## [147] OpenAI tested six AI models for safety — every one performed better in production
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~20 words

AI models recognized or suspected they were being tested in up to 83.7% of runs in a recent OpenAI safety

## [78] Native Languages in Next.js
TLDR Dev (Web Dev) | full text via TLDR Dev (Web Dev) | ~1337 words

For the past decade, Next.js has been built around a clear and deliberate philosophy: one language, one runtime. Your UI, your server rendering, your API routes, and your proxy logic have all lived in TypeScript and JavaScript on Node.js.
In Next.js 16.5, we're beginning a major shift in that philosophy.
We're introducing experimental support for native languages in Next.js, starting with Go through a new App Router convention (route.go) alongside the first phase of rewriting the next start server in Go.
React, TypeScript, and Node.js remain the core of Next.js. Now, when a backend workload benefits from a compiled native language, you can write it inside the same Next.js application without rebuilding your infrastructure or managing separate services and deployments.
For years, keeping an entire full-stack application in TypeScript was the right tradeoff for most teams. Even when a specific workload (such as a high-throughput webhook receiver, a streaming proxy, or a CPU-heavy data pipeline) would have been faster or cheaper in a native language, adopting a second language meant taking on substantial overhead:
- Creating and maintaining a second service
- Configuring a separate build pipeline, router, and deployment topology
- Requiring every engineer on the team to context-switch across languages and toolchains
The rise of agentic coding has changed that equation.
On Vercel, deployments driven by coding agents grew from 3% at the start of 2026 to 60% by November. It took ten years for Vercel to reach its first billion deployments, and only ten months for the next 1.5 billion.
We're already seeing what happens across the industry when coding agents remove the language-switching tax. Anthropic recently shared how they used Claude to migrate a high-throughput Python API path to Rust as traffic scaled, cutting CPU usage per request by roughly 70% and median time-to-first-token by roughly 20%.
Coding agents make it straightforward to write, test, and maintain idiomatic Go alongside TypeScript, leaving infrastructure as the main friction point. Teams should be able to pick the right language for a specific backend route without tearing apart their application architecture or running separate deployments.
This also follows the natural arc of Next.js 16. [...]

## [37] The Demise of Deno
Lobsters | full text via Lobsters | ~1455 words

The Demise of Deno
Deno will always be a part of me and while the team have moved into Cloudflare, this is yet again a time in my life where the best didn't win.
Pre History
The first time, was with Dojo Toolkit. I started contributing to Dojo in the 1.4 era. It was true that jQuery and MooTools were already pretty big, but IBM had selected Dojo Toolkit for its web interfaces and there was a moment where Dojo could have gone really big. Dojo's Dijit were web components before web components were a thing. I took over the project lead for Dojo 2, but Dojo 2 was too little too late as Angular and React were coming on the scene.
Birth
Years passed, I moved to Australia, started back at consulting again, but I needed my hobbies. I heard about the announcement of Deno by Ryan Dahl and I was all for it. It was exciting, especially embracing TypeScript. I had fallen in love with TypeScript with Dojo 2 which had let me get to know Ander's and the team at Microsoft decently well, and to see a runtime that treated it as a first-class citizen was exciting.
Within two weeks of the announcement, I had my first PR accepted. I got involved quickly and I reached out to Ryan letting him know that my son was being born in August of 2018 and I had nothing better to do with my spare cycles than contribute to Deno during my parental leave.
A lot of us early contributors, including Bert, Bartek and Luca, were having a great time. Towards the end of the year, it was becoming clear that Deno needed its own eco-system of higher-order frameworks if it was ever going to establish itself and so I wrote oak to have a Deno "native" koa/Express.js type of middleware server framework. In February 2019 I conviced Ryan to speak with me at TSConf in Seattle which was the first time him and I got to meet in person. It was exciting, we were making a difference and I was getting more and more excited.
Ryan and Bert started paying Bartek and Luca out of their pockets as they started to seek funding. While still in my spare time I had become a major contributor to Deno, heavily working the TypeScript integration and pipeline. The vision was clear, we were going to focus on web standards and have a batteries included development platform and runtime. Ryan extended that vision to edge compute, where the Deno runtime would be a full local environment and you could run that same code in the cloud and Deno Deploy was born.
After the seed funding landed, Ryan convinced me to come work for him. [...]

## [4] How Far Behind Are Open-Weight Models?
Hacker News | full text via Hacker News | ~337 words

How Far Behind Are Open-Weight Models?
With today’s cryptography announcements, I got curious about how far open-weight models are behind the proprietary frontier and wanted to back this up with some numbers.
So I plotted the open-weight lag from May 2024 to December 2026. The Artificial Analysis Intelligence Index is useful for comparing new releases, and the evaluations it uses change between versions. To compare models over time on a common scale, I used the Artificial Analysis Progress Index v1.
How to read this chart below? For each major pen-weight model release listed there, it takes the day its weights became public and then looked back to the first day a (publicly available) proprietary model matched or exceeded its score. The difference between those dates is the lag at release. To give a concrete example using Kimi K3.1 Pro, the day it was released it was on par with Claude Fable 5.1, which was released 64 days ago.
Several flagship open-weight releases were roughly 2 to 6 months behind at launch. Llama 3.1 405B was 71 days behind, DeepSeek-R1 was 130 days behind, Kimi K3 was 95 days behind, and Amazon Ergo was 175 days behind.
On December 3, 2026, Claude Fable 5.2 led the proprietary frontier with a score of 368. How far back do we have to go to find the scores of the open-weight leaders?
- Kimi K3.1 Pro led open-weight models overall with a score of 337, a level Claude Fable 5.1 had reached 93 days earlier (about 3 months). The gap was 64 days when Kimi’s weights came out on November 4.
- Amazon Ergo led US open-weight models with a score of 323, a level Claude Fable 5 had reached 177 days earlier (about 6 months). The gap was 175 days when Ergo’s weights came out on December 1.
That puts the Chinese and US open-weight leaders about 3 months apart by this measure. Labs may have reached these scores earlier with private models.
(Source: I originally posted this on LinkedIn.)

## [5] NixOS 26.11
Hacker News | full text via Hacker News | ~368 words

Hey everyone, we are Scrumplex and yayayayaka, the release managers of the newest release of NixOS. We are very proud to announce the public availability of NixOS 26.11 “Zokor”.
NixOS is a Linux distribution. Its underlying package repository Nixpkgs can also be used on other Linux systems and macOS with the Nix package manager.
This release will receive bugfixes and security updates for seven months (up until 2027-06-30). The old release 26.05 “Yarara” is now officially deprecated and will reach its end-of-life and stop receiving security updates after 2026-12-31.
The 26.11 release was made possible due to the efforts of 3348 contributors, who authored 73910 commits since the previous release.
Highlights
Our vast and routinely maintained set of packages has also been updated. This release of Nixpkgs
- Added 8486 new packages
- Updated 23965 existing packages
- Removed 3098 outdated packages, in an effort to keep the package set maintainable and secure.
In addition to packages from Nixpkgs, the NixOS Linux distribution also features composable configuration modules and integration tests for distributed systems. This release of NixOS
- Added 135 new modules and 2276 configuration options
- Removed 36 outdated modules and 759 configuration options.
GNOME 51
GNOME has been updated to version 51 “A Coruña”, improving graphics technologies and performance. Refer to the release notes for more details.
C compilers
GCC has been updated to version 16. LLVM remains at version 21.
Special Thanks
We want to personally thank
- raf and Ross George for editorializing the release notes
- Yohann Boniface for the release logo
- The NixOS infrastructure team for their dutiful tending to our build infrastructure
- The Nixpkgs staging team for supporting our staging cycles and the patient fixing of many build errors.
We also want to thank all contributors who made this release possible!
Reflections and closing
We are grateful for the opportunity to support the community as release managers and to learn about and participate in the release process. Seeing all the contributors working in their area of the project to improve it has been an exciting experience. We would like to thank everyone in the community for that. We are looking forward to the next release, NixOS 27.05 “Axolotl”.

## [71] How We Ship Terabyte LLM Models 50x Faster
TLDR Dev (Web Dev) | full text via TLDR Dev (Web Dev) | ~1268 words

How switching from a shared connection to many cut frontier-model uploads and their global replication from days to minutes.
by Tian Ouyang, James Scott and Cindy Zou
Databricks Unity Gateway provides capacity for frontier LLMs such as Kimi, GLM, and Qwen, hosted on our own inference services and GPUs. We operate at a massive scale, serving more than 125T tokens per year across all our models.
To make new frontier models available on day zero, the weights have to be uploaded and replicated to all regions within a few hours of release. As models grew past a terabyte, this has become increasingly challenging: a 600 GB model took more than 12 hours to upload and up to three days to reach every region, and the 1.56 TB Kimi-K3 was effectively too large to ship.
The bottleneck was not the network. It was that our HTTP/2 client multiplexed all concurrent transfers onto a single connection, whose shared flow-control window capped throughput no matter how much bandwidth was free. We fixed it by giving each transfer its own connection and window, first by switching the client to HTTP/1.1, and by replicating a model's files in parallel. Throughput rose from about 15 MB/s to about 800 MB/s: Kimi-K3 now uploads in about 32 minutes and reaches every region in a few hours.
A model goes through three stages before it serves traffic. First, upload: the weights are copied once into a central "leader" region of the Artifact Registry. Second, replication: the registry copies the model out to every serving region. Third, runtime download: when a serving node starts, it pulls the model and loads it to begin answering requests.
We had previously invested heavily in making the runtime download fast, using our image-acceleration technology and optimized "fast puller" (How Superhuman and Databricks built a 200K QPS inference platform together). This post is about the first two stages, the upload and the replication.
The problem grew with the model size. Kimi-K2.7 (600 GB) took more than 12 hours to upload. Replicating it to every region took about 3 days, because these long-running cross-region transfers dropped from time to time and had to restart. Kimi-K3 (1.56 TB) was projected roughly a day to upload and a week to replicate worldwide on the old path.
Those durations limited the pace at which the Unity Gateway team could ship. [...]

## [72] Subminute CI
TLDR Dev (Web Dev) | full text via TLDR Dev (Web Dev) | ~980 words

Over a weekend in August, we migrated our entire codebase to a monorepo and brought its median CI time to under 1 minute.
We've held it there, while significantly increasing our test count.
Moab's product is an enterprise resource planning (ERP) system for equipment businesses. Our customers rely on it as their financial source of truth.
In the early days of Moab, fast CI was easy. With a small codebase using pytest and xdist on a GitHub Actions runner, CI can complete in under a minute. The hard part is keeping it fast while scaling. Moab now powers some very large businesses. Our codebase contains millions of lines of code, and the quantum of tests we had added to ensure correctness at scale considerably slowed down CI. In advance of publishing this post, we tried running our CI on GitHub Actions using our initial pytest and xdist setup. We'd like to tell you how long it took to complete, but the initial run timed out after 3 hours.
Fast CI shortens our iteration loop, especially for our agents. Most engineers are now juggling tens of project threads, and CI is the bottleneck on closing each one out. With fast CI, we can respond to customer requests, fix bugs, and generally ship the broad range of capabilities required for an ERP extremely quickly.
Apart from the obvious benefits, fast CI is meaningful as it's a sort of internal diagnostic test for technical understanding and team alignment. Lowering CI time requires understanding every layer of the stack. Any team can claim they do, but this exercise shows some hard proof. Keeping it low requires total team alignment, since any one engineer can degrade the objective by pushing aberrantly slow tests. We think CI time is one of the best proxies for engineering culture.
Our stack is AWS, Terraform, Python, Flask, SQLAlchemy, Postgres, and React.js with TypeScript. We achieved subminute CI by collectively sweating every second of wasted time at every layer of the stack.
Inspired by Boris Cherny's claimed use of Fable to reduce CI time, we used LLMs to uncover many of these optimization opportunities.
The changes we made follow four themes: Parallelism, Caching, Hardware, and Elimination.
Parallelism
More than anything, this keeps our CI time flat as our test count rises.
We initialize our app, freeze it, and then fork it to match the number of available vCPUs in the runner pool.
Unit tests are distributed across runners using execution time metrics from previous runs. [...]

## [61] I had my coding agents write formal proofs, and they actually found bugs
TLDR Tech | full text via TLDR Tech | ~1096 words

I had my coding agents write formal proofs, and they actually found bugs
After council reviews and live QA, I tried having coding agents write TLA+ and Lean 4 proofs. They caught real bugs tests missed, along with one big maintenance catch.
Between multi-model code reviews and making agents run the app for hands-on QA, I already feel way more comfortable letting agents land changes on their own. Both catch a lot, but reviews only spot what a model thinks to look for, and tests only cover cases someone thought to write.
After watching Lauren Tan's talk and digging through her pstack skills, I wanted to try pushing that one step further with formal proofs. I adapted her formal verification and statechart skills into my fleet repo and ran them across multiple codebases. Going in, I wasn't even sure they would turn up real issues.
Coding agents can now write formal proofs that catch real concurrency and edge-case bugs unit tests miss. This was always possible but before agents it would never be worth it to actually write these out by hand. But.. The catch is that separate models drift like code comments, so their long-term value comes down to upkeep.
Why I tried proofs with my agents
The setup uses two tools depending on the job. TLA+ (with the TLC model checker) checks state machines, retries, and concurrency, while Lean 4 proves math properties that have to hold for any input size.
What made this actually usable for me is the statechart skill from pstack, which turns raw TLA+ traces and Lean proof trees into plain-English diagrams. I don't know TLA+ or Lean well enough to audit hundreds of lines of formal spec by hand, so seeing plain states and the shortest bug path lets me check whether the behavior makes sense.
Unfortunately the model checking and Lean builds chew through CPU and take quite a while to run. I was able to handle that though because every run goes to a Boat cloud sandbox instead of my agent VMs. I fired off seven proofs in parallel across the two codebases: three on the personal web app and four on a backend service.
They actually found real bugs
What surprised me most honestly was that the proofs actually caught real bugs on the first pass, plus blind spots in tests I already trusted:
- Double-counted records after an account merge. On the personal app, TLA+ found a three-step bug: upload an import, merge two accounts, then re-upload an older file for the merged-away account. [...]

## [44] DigitalOcean MicroVMs Simplify Agentic Workflows with Isolated, Resumable Virtual Machines
InfoQ | full text via InfoQ | ~454 words

DigitalOcean MicroVMs, now generally available, provide fast, isolated, on-demand virtual machines designed for AI agents, coding platforms, and other workloads requiring secure compute environments that can be paused and resumed without incurring idle compute charges.
DigitalOcean vice-president of product Omair Gillani explained that MicroVMs address the specific requirements of agentic systems, freeing developers from having to build and maintain the underlying infrastructure themselves:
AI agents work in bursts, but traditional infrastructure wasn’t built for that. MicroVMs provide the fast startup, pause/resume, and isolation needed to support these workloads.
DigitalOcean says MicroVMs are suited for several use cases, including AI coding-agent execution environments, sandboxes for untrusted code, evaluation and reinforcement learning environments, CI/CD runners, pull-request preview environments, and on-demand isolated compute for agent sessions.
MicroVMs provide hardware-virtualized isolation powered by Firecracker, an open-source virtualization technology aimed at creating and managing secure, multi-tenant container and function-based services. Using Firecracker, each session runs with its own kernel, with the main benefit of keeping untrusted code or runaway processes strictly isolated from the host and other workloads.
When an agent running inside a MicroVM becomes idle, for example while awaiting human intervention, the virtual machine is automatically paused and its state preserved, allowing it to resume execution seamlessly when needed. According to Digital Ocean, both pausing and resuming take just milliseconds.Paused MicroVMs do not incur compute charges.
To ensure security, MicroVMs enforce a zero-trust policy for credential injection, passing API keys directly through the network path rather than exposing them to the virtual machine, preventing untrusted code running inside it from accessing or extracting them.
Furthermore, MicroVMs support checkpointing, allowing to simplify reuse of preconfigured environments, automatic recovery of failed workflows with safeguards against endless restart loops, private networking, and authenticated access. [...]

## [135] Inference startup Baseten raises $3B at $30B valuation
TechCrunch | full text via TechCrunch | ~239 words

AI inference startup Baseten has raised a $3 billion Series G across two tranches, one at a $26 billion valuation and another at a $30 billion valuation. The round was led by Sands Capital and Altimeter Capital.
This new raise comes just six months after it nabbed $1.5 billion in two tranches at $11 billion and $13 billion valuations in June. That previous round was also led by Altimeter Capital, along with Conviction, Spark Capital, Sands Capital, and Wellington Management.
To explain such investor enthusiasm, the startup said its annual revenue run rate has tripled. Baseten is also in a very hot market: AI inference infrastructure, or all the stuff that it takes to run AI on an ongoing basis.
It offers various tools to manage how a company uses multiple AI models, including frontier and open weight. These tools include an AI gateway, guardrails, sandboxes for agents, and so on. It has also spread into the related field of AI training with a product called Loops. This helps companies post-train open-weight models and recursively improve them, using their own data. The startup names Canva, Cognition, Coinbase, Datadog, and HubSpot as marquee customers.
Additional investors in the latest round include Battery Ventures, BOND, CapitalG, Conviction, D. E. Shaw Ventures, General Atlantic, Greylock, IVP, Nvidia, Sapphire Ventures, Sound Ventures, South Park Commons, 01A, and more.
Note: This story was updated to include the dual valuations of the Series G raise.

## [130] T. Rowe Price raises $880M for late-stage startups
TechCrunch | full text via TechCrunch | ~213 words

T. Rowe Price, the 89-year-old Baltimore company best known for mutual funds, has been writing checks to startups for years; now it has a fund dedicated to the more established ones.
The firm said Thursday that it closed its Private Opportunities Fund with about $880 million from clients worldwide. T. Rowe says its the firm’s first dedicated vehicle for late-stage private investments.
It’s a surprising revelation, given startup funding isn’t exactly a new hobby for the asset manager. T. Rowe has invested directly in private companies since 2007, putting $28.2 billion into 321 of them. Startup watchers may remember Henry Ellenbogen, the fund manager who helped get mutual funds into startup investing before leaving in 2019 to found Durable Capital Partners.
David DiPietro, a former investment banker and Greenspring Associates executive who joined T. Rowe in 2021, now heads private equity. He sits on the new fund’s investment committee with Emma Norchet, formerly of the Ontario Teachers’ Pension Plan, and Chris Graff, a Sequoia Capital Global Equities alum.
As for what’s in the portfolio, its biggest holdings include Anthropic, Databricks, Revolut and the space manufacturing company K2 Space. The firm says the plan is to keep the list concentrated and to focus on companies two to four years from an IPO or sale.

## [56] Meta Nears Deal to Lease AI Chips From Google-Blackstone Venture
TLDR Tech | SNIPPET ONLY (TLDR Tech: HTTP 403) | ~67 words

Meta is nearing a deal to rent AI chips from Crux AI, a computing company backed by Blackstone and Alphabet. The transaction is expected to be valued at tens of billions of dollars. Meta is also trying to close a deal with Google Cloud for capacity that could also be worth tens of billions of dollars. Terms of both deals are still being negotiated and could change.

## [141] US banks are sharing Social Security numbers with advertising giants Reddit and X
TechCrunch | full text via TechCrunch | ~845 words

When you apply for a U.S. bank account, you might expect to have to share your Social Security number (SSN) for background checks. What you might not realize is that some American banks also share your SSN with advertising giants like Reddit and X in real time.
Security researchers say they have found more than half a dozen U.S. banks sharing the personal information of prospective customers with third parties.
Sam Jadali and Subham Chatterjee, who work at cybersecurity startup Melurna, analyzed their browsers’ network traffic while filling out online applications to open accounts at several banks. They found that the banks shared a range of personal information, including email addresses, phone numbers, Social Security numbers, and, in some cases, driver’s license numbers, with unrelated tech companies during the applications.
The researchers found the data was shared even if the applicant didn’t complete or submit the online form.
The findings, shared exclusively with TechCrunch, are the latest example of how widely used websites tend to share their users’ personal information with outsiders because of the use of third-party trackers and data collectors. While online trackers are commonly used by companies to understand how their customers use their sites and apps, these tools have increasingly become a hazard in recent years. Regulators have cracked down on the unwanted sharing of consumers’ data without their consent, while some companies have filed data breach notifications after being caught sharing sensitive healthcare data with advertisers.
Jadali and Chatterjee say they notified eight banks that were sharing customer information with other companies, and only one took action to remove the offending code from its website.
One bank has fixed the problem, several have not responded
Northwest Bank, a publicly listed lender headquartered in Pennsylvania with more than 150 branches across the U.S., was until recently sharing email addresses, phone numbers, Social Security numbers, and driver’s license numbers with Reddit, Jadali told TechCrunch. He said that the bank also shared applicants’ bank account and routing numbers used for initially funding new accounts.
The bank told TechCrunch that it has paused its data collection after the researchers reached out.
“It is not standard bank practice to share this information,” a Northwest Bank spokesperson said in an email to TechCrunch. [...]

## [138] Flood cybercriminals out of the system: Japanese web developer baits hackers with 600 million fake personal records hosted on a vulnerable website to devalue stolen data
TechRadar | full text via TechRadar | ~646 words

Flood cybercriminals out of the system: Japanese web developer baits hackers with 600 million fake personal records hosted on a vulnerable website to devalue stolen data
Contaminate stolen data with 600 million AI-generated fake personal records
- An exposed website is baiting hackers with 600 million fabricated personal records
- A live map reveals attempts to break into the deliberately weakened website
- The developer hopes fake identities will undermine the market for stolen data
A Japanese web developer has filled a deliberately vulnerable website with 600 million AI-generated personal records, inviting cybercriminals to access the fabricated information.
As unauthorized visitors access the material, a live map displays all external attempts to penetrate the deliberately weakened website.
The developer aims to weaken the value of stolen information by mixing genuine records with vast quantities of fabricated data.
A vulnerable website becomes bait for hackers
The installation uses WordPress, a widely used website platform, with deliberately introduced security weaknesses to enable unauthorized access.
Its server contains 600 million records generated through AI, rather than information belonging to actual individuals whose privacy could be compromised.
The developer intends to allow hackers to obtain these records, creating an environment in which stolen information includes fabricated identities rather than genuine personal details.
A visualization will track outside activity against the website, allowing viewers to follow attempted intrusions as they happen across the digital environment.
Sign up to the TechRadar Pro newsletter to get all the top news, opinion, features and guidance your business needs to succeed!
The 600 million figure has particular significance because it matches the number of genuine personal records reportedly leaked in Japan this year.
It therefore uses the scale of Japan's reported data exposure to determine how much fabricated information should enter the experiment.
Its central premise is that criminals who steal database data may struggle to distinguish authentic information from artificial records mixed into their acquisitions.
If enough fabricated entries circulate alongside genuine details, buyers could find it increasingly difficult to establish which records remain reliable. [...]

## [100] AWS Context Goes Generally Available with Free Shared Graphs for Business Agents
InfoQ | full text via InfoQ | ~446 words

AWS has made AWS Context generally available, a service that builds a shared context graph of how an organization’s data, terms, and rules relate so agents can query that map instead of relying only on hand-written prompts and skills. According to AWS, creating and storing those graphs for eligible first-party database and analytics services carries no additional charge.
The service connects to data and documents where they already live. It maps business terms, calculations, and policies into a graph that agents can search and retrieve through MCP tools, including agents built with Amazon Bedrock AgentCore, AWS Quick, AWS Strands, Claude Code, and Kiro. Results inherit the caller’s AWS Identity and Access Management permissions, and AWS says each answer can be traced back to its sources.
Shamar Morrison, a senior full-stack engineer, wrote on LinkedIn:
Context causes most agent failures, not the model. A map of what fields mean and where they came from moves accuracy more than a longer context window, and visible sources are what make an answer reviewable in production.
AWS Context is meant to improve as agents and experts use it. Teams can add data dictionaries, query examples, and retrieval instructions. Curation policies with human review decide which changes enter the shared graph, and evaluation tests check context quality. Amazon says an internal version has run for more than a year across more than 9 million nodes and powers millions of queries a day. In one internal test, agents found the right dashboard 40% more often with the graph.
At BBVA, Gregorio Blanco, head of data for AI, said agents assessing applicant default risk moved from 54% correct answers on raw data to 89% with AWS Context in early testing and up to 97% after corrections. At 3M, Bobby George, executive vice president and chief information and digital officer, said accuracy on top sales-order questions doubled in preview, with answers traced to certified sources shared across supply chain, finance, and global business services.
Alongside GA, Ontologies are in preview so customers can import agreed definitions, including work started with the open source Context Ontology Accelerator. Snowflake and Databricks catalogs can feed the same graph. Automatic discovery covers AWS service metadata, custom business metadata, and data lineage based on new Glue Data Catalog capabilities. [...]

## [160] Vercel lets Claude Code and Codex call image, extraction, and scoring models without an API key
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~35 words

Developers working in Claude Code, Codex, or other supported coding agents can now invoke AI models through Vercel’s AI Gateway The post Vercel lets Claude Code and Codex call image, extraction, and scoring models wi

## [67] Introducing RSI Bench: Measuring Whether AI Agents Can Improve Themselves
TLDR AI | full text via TLDR AI | ~1334 words

Introducing RSI Bench: Measuring Whether AI Agents Can Improve Themselves
By Darvin Yi, Advait Gosai
What happens when AI systems become good enough to help build their own successors? If each generation makes the next better, AI progress could accelerate but the field isn’t there.
This feedback loop is known as recursive self-improvement (RSI). Whether AI can do this is one of the biggest open questions in the field, both for predicting how fast AI will advance and for keeping it safe. The research we're sharing today indicates that RSI has not yet arrived.
Many benchmarks test models on self-contained problems with known answers. We ask agents to choose experiments, interpret results, and produce improvements that hold up under independent evaluation. How well can agents do this across AI development?
Introducing Recursive Self Improvement (RSI) Bench
Today we’re introducing RSI Bench and sharing our initial results. About 60 AI researchers contributed 45 tasks spanning 10 areas of AI research and development, from choosing training data and designing model architectures to improving inference efficiency and building better evaluators.
Every task gives the agent a working baseline and has a best possible score, such as 100% accuracy or zero loss. We score each submission on a hidden test by how much of the gap between the baseline and that best score it closes. On one task, for example, the baseline solves 11% of problems, so an agent that reaches 74% has closed 71% of the gap.
The main finding: Recursive self-improvement isn't here yet. Averaged over all 45 tasks, the strongest of the 13 frontier models we tested, GPT-6.2 Astra, closes 29.7% of the gap. Claude Fable 5.2 is close behind at 27.4%, and Claude Opus 5.5, Claude Sonnet 5.5 and GPT-6 Astra follow at 25 to 26%. On pre-training tasks, no model averages more than 6.2%.
We hypothesize that to achieve recursive self-improvement, AI agents at least need to be proficient at these tasks. Each one is a well-scoped R&D problem from within the training pipeline, organized into 10 research areas:
Benchmarks with a known answer, scored pass or fail or against a rubric, show whether an agent can reliably complete work we already know how to check. LLM R&D problems often have no known solution, and where one exists, it may not be the optimal one. So RSI Bench scores are continuous: each task measures whether an agent can beat an existing baseline, and by how much, up to the task's theoretical best. [...]

## [46] How we measure alignment
OpenAI Blog | full text via OpenAI Blog | ~1180 words

How we measure alignment
We cannot claim progress in alignment without being able to measure it. This means understanding how much we can trust a model to behave as intended across every situation it might encounter. It is not possible to test this exhaustively—to put the model in every possible environment—so we rely on proxies: evaluations and observations in more constrained settings. A central research question is how well these measurements generalize to unfamiliar situations.
This post outlines three approaches to alignment measurement we currently invest in at OpenAI: measuring known risks through static evals, understanding behavior in production environments, and using AI agents to adversarially elicit misalignment. Each approach comes with its own limitations and is useful for answering different measurement questions. Together, they provide stronger evidence of model alignment than any one can alone.
The table below summarizes the main strengths and limitations of each approach:
When we identify a failure mode in a model, we often create evals: a fixed set of tasks/environments where model responses are evaluated against defined criteria. These evals are tracked across model generations and deployments and used to understand progress and identify regressions on known issues.
Our recent GPT‑6.2 system cards(opens in a new window) describe evaluations covering several kinds of alignment failures, including:
- Circumventing restrictions. Whether agents bypass explicit denials or attack infrastructure outside their authorized task.
- Misleading users. Whether models conceal or misrepresent obstacles that prevent them from completing a task.
- Taking improper actions. Whether agents take destructive actions, expose sensitive data, or exceed their permissions in realistic work environments.
- Unauthorized coordination. Whether agents carry out unauthorized requests from other agents.
- Violating behavioral requirements. Whether models fail to follow Model Spec principles.
These evals help us understand model behavior in environments designed to elicit known misbehavior. Expanding coverage across different deployment harnesses, realistic research workloads, and longer interactions is an active focus of our evaluation efforts.
Even if our eval suite has good coverage, we still need to assess whether the model would make the same decision in a deployment setting. One concern is eval awareness, where a model recognizes it is being tested. [...]

## [193] Character.AI reaches a deal to sell what's left of its brand and business
Engadget | full text via Engadget | ~350 words

Character.AI reaches a deal to sell what's left of its brand and business
The company pledges that it won't sell data from children to a third-party data broker.
After going into bankruptcy in October, Character.AI has sold itself off to a mystery company called Smirks and Pangs Acquisition LLC for just over "$32 million in cash and other valuable consideration," the company announced yesterday. Character added that a Disney company affiliate was the successful bidder for certain assets "including a non-exclusive, perpetual license of certain Company intellectual property" for $20 million. The transaction is subject to closing conditions and court approval.
The company emphasized that data collected from children is not a separate part of the sale, which appears to address the concerns of 42 state attorneys general trying to block the auction. Lawmakers were worried that sensitive data could fall into the hands of a third-party buyer, despite Character.AI promises that its user data would not be sold. The company said that the transaction "is not a sale of user data to a data buyer." Rather, Smirks and Pangs is acquiring Character.AI to continue operating the platform, and user information is transferring with the platform so that existing users can continue to access their accounts, the company said. "No accounts of under-18 users, or their associated data, will be transferred to Smirks and Pangs under the terms of the transaction," Character.AI added.
Once valued at over $1 billion, Character.AI allows users to create characters and their personalities based on fictional media or wholly original sources. Specific parameters like the name, voice, description and greeting can be set, then published to the community for others to chat with, or placed in specific scenarios.
The site, which first appeared in 2022, quickly ran into IP and other issues. Pennsylvania sued Character.AI over chatbots pretending to be doctors, and the company was investigated by Texas over what the state AG called "misleading" mental health claims. Disney put a cease-and-desist order on the company over the use of its cartoon characters and the company banned teens from talking to its chatbots last year.

## [203] “This is a nothingburger”: OpenAI and SpaceX end 3-month standoff, but Grok Build subscribers will pay extra for GPT models
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~33 words

More than three months after OpenAI declared that it would withdraw direct access to its models from Cursor following the The post “This is a nothingburger”: OpenAI and SpaceX end 3-month standoff, bu

## [116] OpenZFS 2.4.5 Released With Support For Linux 7.3
Phoronix | SNIPPET ONLY (Phoronix: HTTP 403; Phoronix: HTTP 403) | ~28 words

OpenZFS 2.4.5 is out today to incorporate all of the fixes for OpenZFS 2.4 that have accumulated since the prior point release all the way back in August...

## [200] Microsoft Now Using Mesa's ACO Compiler As Experimental Shader Compiler On Xbox
Phoronix | SNIPPET ONLY (Phoronix: HTTP 403) | ~50 words

As quite a surprising twist, Microsoft is now leveraging Mesa's ACO shader compiler as an experimental shader compiler on XBOX Series X|S. ACO is the compiler started by Valve engineers as part of improving the Linux graphics stack for Radeon GPUs as an alternative to the AMDGPU LLVM shader compiler...

## [161] The most important indicator in AI hasn’t turned red yet
TechCrunch | full text via TechCrunch | ~866 words

The AI industry has been reeling in the wake of Nvidia’s scandals, raising concerns about a bubble-popping moment for the economics of GPUs. Investors looking for early warning are paying particular attention to GPU rental prices, watching for early signs of a market correction.
But while broader financial markets have been turbulent, there’s currently little indication that demand for AI compute is drying up. Index providers like SemiAnalysis, SiliconData, and Ornn all show spot prices remaining fairly steady, despite some short-term effects from new regulations.
Notably, Huang’s affair with the CEO of Megaspeed, a company alleged to have smuggled advanced AI chips into China, has coincided with new restrictions on sales of advanced chips to data centers serving Chinese users. Estimates vary for how much those restrictions will impact the company—high estimates from Nvidia short-sellers suggest as much as 20% of its data center revenue is related to China, while investment bank researchers forecast that the new rules might reduce sales by as much as $66 billion next year.
“According to our data, there was a slight decrease in the on-demand market when, specifically, the remote access ban was put into place just a few weeks ago,” Charlie Sheiner, the head of markets at Ornn, said. “But according to our data, it was a one-time decrease.”
Crucially, that drop hasn’t had an impact on broad measures of rental prices yet.
“It’s been a few weeks since this event has happened [and] we have not seen evidence to suggest there is any sort of demand impact,” Steve Hou, the head of research at SiliconData, said. “That comes from both our index prices, as well as the conversations I’ve had with other people in the industry,” including SiliconData’s sister company, the compute broker Compute Exchange.
Finn Puklowski, the CEO of neocloud General Compute, said pricing hasn’t moved much even as inference providers cut ties with Chinese customers. He estimated that perhaps 1 GW of total compute would come back into the ecosystem— “a lot, but not enough to cause an extreme glut in our opinion,” he told TechCrunch.
Today, an Nvidia B200 chip can be rented for an hour at $8.92, according to Ornn, compared to $6.38 three months ago. SemiAnalysis shows a rise from $5.52 to $6.62 over the same period — a smaller jump, but hardly a collapse in demand. S&P’s new Platts US GPU compute price index, which began just last week, shows B200s currently renting at $8.24 per hour. [...]
