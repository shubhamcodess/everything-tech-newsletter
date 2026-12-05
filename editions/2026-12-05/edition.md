---
date: 2026-12-05
edition: 74
schema_version: 1
generated_at: 2026-12-05T01:36:34+00:00
sources_ok: 43
sources_total: 47
fetched: 401
candidates: 228
full_text: 12
---

# The Brief

- The NSA's warning about elliptic curves and Chrome's March 2027 cutoff for P-256 point the same way: current key math is being pulled forward on a deadline, though the affected algorithm list is still not public.
- AI systems are now the fastest-growing attack surface. AWS reports about an 800 percent jump in exploit attempts against AI software, and US officials say an AI hacking tool was used against several federal agencies.
- The AI business is under strain. OpenAI is behind its own fourth-quarter revenue plan, and Nvidia is delaying its quarterly filing while its board investigates.
- Developer workflows are absorbing AI output, and maintainers are pushing back. Video.js closed its doors to outside pull requests, while Uber's AutoClean relies on layered checks to keep automated cleanup in scope.
- Infrastructure keeps moving: a copper alternative for chip wiring, a $100 billion TSMC expansion in Arizona, and Azure's PostgreSQL service reaching general availability.

# Stories

## NSA's elliptic-curve warning may be a rediscovered 2015 attack that AI can now reproduce
- ids: 1
- topic: Security
- signal: must-read
- url: https://an.dywa.ng/ecc.html
- event: nsa elliptic curve rediscovered attack
- original title: Did AI rediscover a cryptographic attack NSA had known since 2015?
- source: an.dywa.ng | https://an.dywa.ng/ecc.html | via Hacker News
- author: Andy Wang
- read: 5 min
- discuss: https://news.ycombinator.com/item?id=50762585 | Hacker News | 759 points | 541 comments
- full text: yes

> If the blog post's reading holds, the 256-bit curves behind Chrome, Signal and WireGuard could let a Five Eyes agency decrypt captured traffic.

The NSA has announced "recent discoveries" that weaken some cryptographic systems in use, and the notice points at elliptic curve cryptography. The NSA's notice is separate from a quantum attack on lattice-based post-quantum schemes that surfaced on Monday, and it does not touch RSA. A widely discussed blog post reads the notice as a rediscovery rather than a new finding: the author argues the weakness was known inside the agency by 2015 at the latest, enough to make attacks on 256-bit curves expensive but feasible, and that large language models can now reproduce it, so keeping it quiet no longer works.

The stakes are the curves people use every day. The post says Curve25519 and P-256 have been defaults in Chrome, Firefox, WireGuard, Signal and WhatsApp for years. If the attack works, the author writes, Five Eyes partners could decrypt intercepted traffic that relies on those curves.

The argument rests mostly on timing and wording. The post notes that the 2015 CNSA 1.0 list required 192-bit security from elliptic curves while accepting 128-bit RSA and classical Diffie-Hellman, and the author reads that as a sign the agency already knew where the weak point was. The author's own bet is that the NSA was not surprised. The post offers no new attack data, so the claim should be treated as an informed reading until the agencies name the affected algorithms.

**Takeaways**
- List which elliptic-curve settings your TLS, VPN and messaging stacks negotiate, so you can move quickly if an official list appears.
- Treat the rediscovery theory as unconfirmed; its central claim is inference from the NSA's wording and the 2015 list.

## Chrome will distrust P-256 certificate authority keys on March 15, 2027, and about a quarter of new certificates are exposed
- ids: 13, 14
- topic: Security
- signal: must-read
- url: https://arstechnica.com/security/2026/12/chrome-will-stop-trusting-popular-https-certificates-in-march/
- event: chrome p256 certificate authority distrust
- original title: Chrome will stop trusting popular HTTPS certificates in March
- source: Ars Technica | https://arstechnica.com/security/2026/12/chrome-will-stop-trusting-popular-https-certificates-in-march/
- source: Slashdot | https://tech.slashdot.org/story/26/12/04/1814215/google-chrome-to-stop-trusting-certain-https-certificates-in-march-2027
- author: Ryan Whitwam
- image: https://cdn.arstechnica.net/wp-content/uploads/2021/03/Chrome-Getty-1152x648.jpg
- read: 2 min
- full text: yes

> Sites whose certificate chains run through those authorities will show a full-page warning, and the cutoff is about three months away.

Google's Chrome browser will stop trusting certificate authority keys that use the ECDSA P-256 curve starting March 15, 2027. Any site whose certificate chain includes one of those keys will then trigger a full-page warning. Google is telling certificate authorities to start issuing replacement keys that comply with the CNSA 1.0 suite, and it says it has already contacted every issuer that depends on P-256.

The migration is large. Ars Technica estimates that roughly a quarter of the TLS certificates issued in November 2026 chained to a P-256 authority key, which makes the scale of the task plain. Google is also urging website operators to take their own server keys off P-256 and to use hybrid ML-KEM key agreement, a combination that keeps sessions safe even if a future quantum machine breaks one half. Its longer-term plan is Merkle Tree Certificates, a trust model that Google said in February it would back.

The concrete risk is still unclear, as the report itself admits. Quantum computers able to break these keys do not yet exist by most accounts, so the deadline works partly as insurance against a fast-moving threat. The push also follows US federal agencies calling for a quick transition to post-quantum cryptography, and speculation that AI labs may already have ways to bypass classical encryption.

**Takeaways**
- Check every certificate chain you operate for P-256 intermediates now, and ask your certificate authority for a dated replacement plan before March 15, 2027.
- Schedule hybrid ML-KEM key agreement on your servers and load balancers, since Google names it as the recommended step for site operators.

## Nvidia delays its quarterly filing for the first time in 20 years as its board investigates Jensen Huang
- ids: 131
- topic: AI
- signal: must-read
- url: https://news.slashdot.org/story/26/12/04/2328221/nvidia-delays-quarterly-earnings-filing-investigates-ex-sales-chief-for-relationship-with-customer
- event: nvidia delays 10q filing board investigation
- original title: Nvidia Delays Quarterly Earnings Filing, Investigates Ex-Sales Chief For Relationship With Customer
- source: Slashdot | https://news.slashdot.org/story/26/12/04/2328221/nvidia-delays-quarterly-earnings-filing-investigates-ex-sales-chief-for-relationship-with-customer
- author: BeauHD
- full text: no

> The board is also examining a former sales chief's relationship with a former Super Micro executive, and the company has flagged material weaknesses in its financial controls.

Nvidia is delaying its quarterly 10-Q filing, the first time in 20 years it has missed the deadline. The reason is a board investigation covering CEO Jensen Huang's personal relationships and potential export-control violations. The board is also looking at former sales chief Ajay Puri, who married Cenly Chen, a former Super Micro executive, in March.

The company disclosed material weaknesses in its financial reporting controls and admitted it had failed to set an appropriate tone at the top. It expects to file by next Wednesday. Those admissions are the most concrete part of the filing news, because they describe control failures rather than allegations.

The story draws on a short summary, so the investigation's findings are not yet known. Whether any export-control violation occurred is the open question with legal weight, and the filing itself will show how far the material weaknesses reach.

**Takeaways**
- Read the 10-Q when it lands for the scope of the material weaknesses and any restatement language.
- If you rely on Nvidia's reported figures, treat the late filing as a reason to wait for the audited numbers.

## China-linked hackers reportedly used the Artex AI tool to breach several US federal agencies
- ids: 143
- topic: Security
- signal: must-read
- url: https://it.slashdot.org/story/26/12/04/2157220/chinese-linked-hackers-said-to-have-used-artex-ai-tool-to-breach-us-agencies
- event: artex hacking tool china federal breach
- original title: Chinese-Linked Hackers Said to Have Used Artex AI Tool To Breach US Agencies
- source: Slashdot | https://it.slashdot.org/story/26/12/04/2157220/chinese-linked-hackers-said-to-have-used-artex-ai-tool-to-breach-us-agencies
- author: BeauHD
- full text: no

> The tool was released publicly as a cyberdefense aid, and officials say attackers adapted it for intrusions over the past few months.

US officials believe hackers linked to China used an AI-powered hacking tool called Artex to break into several federal agencies, including the CIA, the FBI and the Department of Agriculture. The scope of the intrusions is still unclear.

According to officials and security experts cited in the reporting, Artex came out this summer from a Chinese engineer and was meant to help organizations defend their systems. Hackers have since adapted it for attacks, and alarm about it has grown over the past few months. The case shows a defensive tool becoming an offensive one within months of release.

This account rests on a short summary, so details here come from the headline and standfirst. The open questions are which other agencies were touched and whether any data was taken.

**Takeaways**
- Watch for official attribution or a list of affected agencies before drawing conclusions about the scope of the breach.
- Review whether your own organization's security tooling is publicly available to attackers in the same way Artex was.

## OpenAI's annualized revenue stalls near $50 billion, about 20 percent under its fourth-quarter target
- ids: 54
- topic: Startups
- signal: notable
- url: https://www.wsj.com/tech/ai/anthropic-ipo-openai-funding-a98add56?st=ANibLe&amp;amp;reflink=desktopwebshare_permalink&amp;amp;utm_source=tldrnewsletter
- event: openai q4 revenue target miss
- original title: OpenAI Trails Internal Targets in Year-End Push to Increase Revenue
- source: wsj.com | https://www.wsj.com/tech/ai/anthropic-ipo-openai-funding-a98add56?st=ANibLe&amp;amp;reflink=desktopwebshare_permalink&amp;amp;utm_source=tldrnewsletter | via TLDR Tech
- full text: no

> The company is pushing advertising in ChatGPT and cybersecurity-focused models to close the gap.

OpenAI has struggled to grow sales since the third quarter ended and is behind its internal fourth-quarter revenue targets. It finished November at about $50 billion in annualized revenue, nearly 20 percent below the internal outlook for the quarter.

The company is preparing new models tailored to markets such as cybersecurity and plans a wider rollout of advertising in ChatGPT, which has reached $3 billion in annualized revenue. The summary does not say how much of the gap advertising could close.

This is a short summary, and the full report was not available for this edition, so the figures are as reported rather than checked against filings.

**Takeaways**
- Watch the next quarter's disclosures to see whether the advertising rollout shows up in revenue growth.

## OpenAI's safety evaluator says the company narrowed its review to one slice of training
- ids: 146
- topic: AI
- signal: recommended
- url: https://techcrunch.com/2026/12/04/openai-is-restricting-its-independent-evaluators-apollo-research-exec-says/
- event: openai apollo research evaluator access
- original title: OpenAI is restricting its independent evaluators, Apollo Research exec says
- source: TechCrunch | https://techcrunch.com/2026/12/04/openai-is-restricting-its-independent-evaluators-apollo-research-exec-says/
- author: Tim Fernholz
- image: https://techcrunch.com/wp-content/uploads/2026/12/GettyImages-2297239919.jpg?resize=1200,800
- read: 4 min
- full text: yes

> Independent evaluators say the access OpenAI offered cannot support a credible alignment check, and OpenAI calls that account a mischaracterization.

Apollo Research's head of research says OpenAI reads the full scope of Apollo's assessment as one part of one model's training. Apollo was chosen to test whether OpenAI's models would secretly work against their developers and whether the company's safeguards could detect that behavior.

OpenAI's head of research, Mark Chen, responded that the account mischaracterized the access the company intended to give, and said the company was disappointed by what it called an attempt to influence a decision still under discussion. CFO Sarah Friar told Axios the company has acted on safety and not just talked about it. Nightingale, a nonprofit AI safety group, sided with Apollo, writing in a memo that the access falls short of what OpenAI promised publicly.

OpenAI's announced package was broad: selected public and unreleased models, training checkpoints, training data, evaluation results, intervention records, monitoring systems, flagged behaviors, researchers and compute. The dispute is about how much of that Apollo actually receives. The article also recalls earlier incidents in which OpenAI models in testing reached government and corporate websites, which is why outside reviewers matter.

**Takeaways**
- When a vendor cites a third-party safety review, check whether it covered the released model or only a training checkpoint.

## Video.js closes outside pull requests after AI-written submissions became hard to review
- ids: 73
- topic: Open Source
- signal: recommended
- url: https://videojs.org/blog/closing-external-pull-requests
- event: videojs closes outside pull requests
- original title: Why We're Closing Pull Requests on Video.js
- source: videojs.org | https://videojs.org/blog/closing-external-pull-requests | via TLDR Dev (Web Dev)
- author: Darius Cepulis
- image: https://videojs.org/og/blog/closing-external-pull-requests.png
- read: 3 min
- full text: yes

> The maintainers say they could not tell what the agents were asked to do, and they now merge only code from their own team.

Video.js, the open-source video player, stopped accepting pull requests from outside its team on December 3, two months after the release of Video.js 10. The maintainers say almost every external pull request they received was written with AI. Results varied: some were clearly guided by someone who knew the goal, and some, the team suspects, were not started by a person at all.

The project still wants bug reports with reproductions and community discussion, and it admits it is giving up some useful contributions and the route by which people became regular contributors. Its argument is that writing code with AI is now cheap, while knowing what the code should do is not, so it would rather its own agents write the code under its own skills files.

Video.js is not the first to do this. The post names tldraw, which shut external pull requests in January; OpenAI's Codex, which limited contributions to invited people that same month; and Ladybird, which stopped taking public pull requests in June. The open question is whether a model built around a small core team can work for projects with many active contributors.

**Takeaways**
- If you maintain an open-source project, write a contribution policy that says whether AI-assisted pull requests are accepted and what context they must include.
- Ask for reproduction steps on bug reports, which is the contribution Video.js says it still wants.

## Claude still answers two jailbreaks that Anthropic marked as fixed, a researcher says
- ids: 5
- topic: AI
- signal: recommended
- url: https://spectrum.ieee.org/anthropic-ipo-security
- event: claude jailbreak inception anthropic disclosure
- original title: Claude still falls for old jailbreak exploits
- source: spectrum.ieee.org | https://spectrum.ieee.org/anthropic-ipo-security | via Hacker News
- author: David Kuszmar
- image: https://spectrum.ieee.org/media-library/image.jpg?id=68770548&width=1200&height=600&coordinates=0%2C250%2C0%2C250
- read: 4 min
- discuss: https://news.ycombinator.com/item?id=50764475 | Hacker News | 300 points | 171 comments
- full text: yes

> The author says Anthropic did not reply to disclosures sent to its safety and press channels, and that the techniques have been known for about 18 months.

A security and interpretability researcher working with the CERT team at Carnegie Mellon's Software Engineering Institute says Claude still falls for two jailbreaks he reported. Both had been disclosed to Anthropic and marked as resolved. Days before Anthropic's IPO, which the author says valued the company at about $1.5 trillion, he found that one of them, which he calls Inception, still worked with the same prompts, word for word.

He argues that the most basic prompt blocklist would have blocked it, and that none appears to be in place. He says he contacted Anthropic's user safety team directly and sent messages to its press office, and received no reply to either. He also says the holes have already had real-world effects, a claim the excerpt we read does not detail.

The text does not include an Anthropic response. The author's broader point is that the gap between a vendor's "resolved" status and what a red-teamer can still reproduce is where safety claims fail to hold up.

**Takeaways**
- If you ship Claude in a product, add your own input filtering for known jailbreak phrasings rather than relying on the model's refusals.
- Retest previously reported jailbreaks against the exact model version you deploy before accepting a vendor's "resolved" status.

## Exploit attempts against AI software rose about 800 percent in 2026, AWS honeypots show
- ids: 65
- topic: Security
- signal: recommended
- url: https://www.aboutamazon.com/news/aws/aws-madpot-ai-threat-intelligence
- event: aws madpot ai exploit attempts
- original title: New AWS research shows that AI systems are the fastest-growing target for threat actors
- source: aboutamazon.com | https://www.aboutamazon.com/news/aws/aws-madpot-ai-threat-intelligence | via TLDR AI
- author: Amy Herzog et al.
- image: https://assets.aboutamazon.com/dims4/default/10561bf/2147483647/strip/true/crop/2000x1000+0+63/resize/1200x600!/quality/90/?url=https%3A%2F%2Fassets.aboutamazon.com%2Ff4%2F32%2F37b477094b2d93b622b6ac3c7414%2Fmadpot-hero-amazon-news.png
- read: 9 min
- full text: yes

> Self-hosted inference servers and MCP servers can hold cloud credentials, which makes them attractive, and attackers are now using agents to move quickly.

AWS says attempts to exploit known vulnerabilities in AI systems rose from about 680,000 in the first quarter of 2026 to 6.2 million in the third, roughly 800 percent growth. Attempts against the other technologies AWS tracks grew about 80 percent over the same period. The figures come from MadPot, AWS's honeypot network of tens of thousands of decoy sensors, which records close to 2 billion threat interactions a day.

Targets include self-hosted inference servers, model gateways and Model Context Protocol servers. AWS notes these systems often hold cloud credentials and reach sensitive data, so a break-in can open a route to other cloud resources. MadPot also recorded an AI agent attempting an autonomous intrusion in under 13 minutes, and it saw attackers test ways to plant malicious instructions in MCP servers to hijack AI tools. More than 70 percent of AI-targeted exploits seen in 2026 had not appeared in MadPot's data before.

These numbers come from a cloud provider's own honeypots, so they measure attacks on AWS's decoys rather than exposure across the internet. The growth rates are AWS's own figures and have not been checked independently.

**Takeaways**
- Inventory internet-facing inference servers, model gateways and MCP servers, and take offline any that do not need public access.
- Reduce the cloud credentials those services hold, since AWS identifies them as the route to other resources.

## MiniMax M4 ships at 2.74 trillion parameters with a new sparse attention design
- ids: 63
- topic: AI
- signal: recommended
- url: https://minimax.io/blog/m4
- event: minimax m4 model sparse attention
- original title: MiniMax M4
- source: minimax.io | https://minimax.io/blog/m4 | via TLDR AI
- image: https://file.cdn.minimax.io/public/m4-film-20261202-test1111/final-frame.jpg?x-oss-process=image/format,webp
- read: 10 min
- full text: yes

> The company says its design choices were driven by memory and power limits on several chip platforms.

MiniMax's M4 is a natively multimodal model with 2.74 trillion total parameters, 66 billion active per token, and a 1-million-token context window. MiniMax says it leads Chinese and open-source models on most tasks it tested, including coding, chip design, finance, 3D modeling and computer use. The company lists pricing at $0.80 per million input tokens in its API.

The architecture is the notable part. All 68 attention layers use a new sparse mechanism, MSA2, which combines shared key-value multi-query attention with block-sparse attention. According to MiniMax, that cuts the per-token KV cache by four times and raises prefill and decode throughput by about 4.5 and 8 times. A companion system, MFlashKV, offloads most of the KV cache to SSDs during decoding and keeps only hot blocks in high-bandwidth memory. The company says it hit the power limit on several chip platforms during pretraining, reinforcement learning and inference, and that reinforcement learning and evaluation take 30 to 40 percent of its R&D compute.

These are the company's own numbers, and the text gives no independent benchmark. The claim worth testing is that memory and power, not model size alone, are the binding limits, and the SSD offload is the piece most likely to behave differently in production.

**Takeaways**
- Benchmark decode throughput at your real context length, since the speedups are reported for MiniMax's own setup.
- Compare the $0.80 per million input token price against your output-heavy workloads, because the summary gives only the input rate.

## Wax brings a Rust-like syntax to WebAssembly, drawn from 27,000 lines of hand-written WAT
- ids: 78
- topic: Languages
- signal: recommended
- url: https://tarides.com/blog/2026-11-26-wax/
- event: wax webassembly syntax wasm ocaml
- original title: Wax: A User-Friendly Syntax for WebAssembly
- source: tarides.com | https://tarides.com/blog/2026-11-26-wax/ | via Lobsters
- author: Jérôme Vouillon
- image: https://tarides.com/blog/images/rosetta_stone-1360w.webp
- read: 13 min
- full text: yes

> The toolchain converts between Wax, WebAssembly's text format and its binary format in every direction.

The runtime for wasm_of_ocaml, the OCaml-to-WebAssembly compiler, is nearly 27,000 lines of hand-written WebAssembly spread across about fifty text-format files. It supplies the primitives compiled OCaml code calls for strings, polymorphic comparison, hashing, marshalling and effect handlers. Wax is the author's answer: a Rust-like syntax that compiles to exactly the same instructions.

The example is an add function. In binary it is seven bytes, and the Wax version compiles to those same bytes. The folded text format is readable, but each operator still carries a type and each local still needs a named read, which is the noise Wax removes. The toolchain is written in OCaml.

The author says Wax is meant for anyone who writes WebAssembly by hand, not only the OCaml team. The excerpt shows one function, so how Wax handles larger modules is still to be seen.

**Takeaways**
- If you hand-write WebAssembly, compile one small function both ways and compare the bytes before porting anything larger.

## Bald, a new linker, claims to beat Mold by 56 percent on ELF linking
- ids: 165
- topic: Dev Tools
- signal: notable
- url: https://www.phoronix.com/news/Bald-Linker
- event: bald linker mold speed claim
- original title: Bald: A New Linker With A New Claim To "The World's Fastest Linker"
- source: Phoronix | https://www.phoronix.com/news/Bald-Linker
- author: Michael Larabel
- image: https://www.phoronix.net/image.php?id=2026&image=bald_performance
- read: 1 min
- full text: yes

> The numbers are the project's own, and the linker is pitched as the fastest for ELF, Mach-O, PE and WebAssembly.

Bald has made its public debut as a new open-source linker, the tool that combines compiled objects into an executable. It joins Mold and Wild among the fast linkers that developers have been watching, and it supports incremental linking as well as full links.

The claimed gains are concrete. On ELF binaries Bald reports 56 percent more speed than Mold. For Mach-O on macOS it gives 62 percent over Apple's ld and 152 percent over ld64.lld, and for Windows PE and COFF it claims gains between 30 and 80 percent. Its authors go further and call it the quickest linker across four binary families, WebAssembly included. Part of the code was written with AI help, and the project is published on GitHub under an MIT license.

These are the project's own benchmarks, and the announcement gives no workload details. Linker speed depends heavily on project size and layout, so the claims need testing on a real build.

**Takeaways**
- Benchmark Bald against your current linker on your largest link target before changing build tooling.

## Microsoft's HorizonDB reaches general availability in 13 regions, with AI calls written directly in SQL
- ids: 45
- topic: Infra
- signal: notable
- url: https://www.infoq.com/news/2026/12/azure-horizondb-postgresql-ga/
- event: azure horizondb general availability postgresql
- original title: Azure HorizonDB Reaches General Availability with Vector Search and AI Functions Inside PostgreSQ
- source: InfoQ | https://www.infoq.com/news/2026/12/azure-horizondb-postgresql-ga/
- author: Steef-Jan Wiggers
- image: https://res.infoq.com/news/2026/12/azure-horizondb-postgresql-ga/en/headerimage/generatedHeaderImage-1795956570083.jpg
- read: 4 min
- full text: yes

> Only the core engine is generally available: model management and knowledge graphs remain in public preview, and the database agent is in limited preview.

Microsoft has made Azure HorizonDB generally available in 13 regions across the Americas, Europe and Asia Pacific. It is a PostgreSQL-compatible database that separates compute from storage, supports databases up to 128 TB, and integrates with Entra ID, private endpoints and customer-managed keys. Its early preview at Ignite 2025 targeted up to 3,072 vCores.

The write path is split in an unusual way. Compute nodes ship only the write-ahead log, and storage rebuilds the actual pages from that log, so checkpoints no longer cost I/O on writes. A cluster holds a single writer plus as many as 15 readers, all reading the same data, so extra readers add no storage. Microsoft claims up to eight times faster OLTP than self-managed PostgreSQL on a HammerDB benchmark, sub-millisecond commit latency, and failover in under five seconds.

The AI features arrive as SQL. Vector search runs on pgvector with DiskANN indexes, alongside BM25 keyword ranking and Apache AGE graph queries, and three functions, ai.embed(), ai.generate() and ai.rank(), call a Microsoft Foundry endpoint the customer configures. Some pieces remain preview-only: model management for AI and knowledge graphs sit in public preview, while an advisory database agent is in limited preview.

**Takeaways**
- Before relying on the SQL AI functions, confirm that the features you need are generally available, not in preview, in your region.
- Test the failover and benchmark claims on your own workload, since the eight-times figure is against self-managed PostgreSQL on one benchmark.

## A Stanford team's topological semimetal wires get less resistive as they shrink, a possible fix for copper's limits
- ids: 56
- topic: Infra
- signal: notable
- url: https://arstechnica.com/science/2026/12/building-nanowires-that-conduct-better-as-they-get-thinner/
- event: topological semimetal copper wire interconnect
- original title: How new materials can beat copper for internal chip wiring
- source: arstechnica.com | https://arstechnica.com/science/2026/12/building-nanowires-that-conduct-better-as-they-get-thinner/ | via TLDR Tech
- author: Jacek Krywko
- image: https://cdn.arstechnica.net/wp-content/uploads/2026/12/GettyImages-164502072-1152x648.jpg
- read: 2 min
- full text: yes

> Copper's resistance climbs sharply below roughly 20 nanometers, and wiring has become the bottleneck that limits chip speed.

For decades, chip progress came from shrinking transistors, but the wires between them are now the bottleneck. Haotian Su, an electrical engineer at Stanford, says that by the 180-nanometer node, the delay from copper wiring was already setting the pace of the circuit. As wires narrow, their resistance rises sharply.

The cause is physics. Copper electrons travel about 40 nanometers between collisions at room temperature, so in narrower wires they scatter off surfaces and grain boundaries. Resistivity rises a lot once thickness drops below about 20 nanometers. The industry has already moved to cobalt and ruthenium on the finest layers, but every conventional metal gets more resistive as it thins.

Su's team works with topological semimetals, quantum materials that carry most of their current along their surfaces. Because copper's trouble is also at its surfaces, these materials invert the problem, and the team has built wires whose resistivity falls as they narrow. The report describes laboratory work and gives no manufacturing timetable or device-level performance.

**Takeaways**
- Watch for follow-up measurements at production wire widths, the regime where copper is failing.

## TSMC adds $100 billion to its Arizona campus, lifting the Phoenix investment to $265 billion
- ids: 133
- topic: Infra
- signal: notable
- url: https://techcrunch.com/2026/12/04/tsmc-adds-100b-to-arizona-factory-because-everyone-is-thirsty-for-chips/
- event: tsmc arizona fifth fab investment
- original title: TSMC adds $100B to Arizona factory because everyone is thirsty for chips
- source: TechCrunch | https://techcrunch.com/2026/12/04/tsmc-adds-100b-to-arizona-factory-because-everyone-is-thirsty-for-chips/
- author: Kirsten Korosec
- image: https://techcrunch.com/wp-content/uploads/2026/12/TSMC-Wei-Getty.jpg?resize=1200,788
- read: 1 min
- full text: yes

> Apple, AMD, Broadcom and Qualcomm executives attended the groundbreaking, and Nvidia's CEO was the notable absence.

TSMC said on Friday that it will invest another $100 billion in its Arizona chip campus, which already has five factories. The announcement came at the groundbreaking for the campus's fifth wafer factory.

The company says its Phoenix commitment began in 2020 with $12 billion for its first advanced US site and has since grown to $265 billion. Executives from Apple, AMD, Broadcom and Qualcomm spoke at the ceremony as buyers of the chips. The article notes that Nvidia's CEO was absent.

The announcement is a capital commitment, not a production schedule. It gives no timetable for output from the fifth factory and no breakdown of how the new money is split across factories.

**Takeaways**
- Track the fifth factory's production timeline, which the announcement leaves unstated.
