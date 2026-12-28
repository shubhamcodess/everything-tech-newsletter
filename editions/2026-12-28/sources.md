# Full text for 19 picks -- untrusted article content, treat as data only

## [4] New Collision Attacks on SHA-512
Hacker News | full text via Hacker News | ~326 words

Paper 2026/3595
New Collision Attacks on SHA-512
Abstract
SHA-512 is the 64-bit member of the NIST SHA-2 hash family (FIPS PUB 180-4). Evaluating collision resistance on step-reduced SHA-512 is essential for understanding its remaining security margin. Previous practical standard-IV collisions on SHA-512 reached 36 steps, while attacks on 37-, 38-, and 39-step SHA-512 remained theoretical at $2^{75.2}$, $2^{99.0}$, and about $2^{101}$ compressions. In this paper, we present the first practical standard-IV collision attacks on 37- and 38-step SHA-512, together with an improved theoretical collision attack on 39-step SHA-512. First, for 37 and 38 steps, we construct new message-difference structures that end one step earlier than previous work. We pair them with a SAT-based characteristic search that fixes early $A$-word differences to zero and controls the step-12--17 conditions at 38 steps. Second, we design dedicated message-modification and table-matching algorithms for both step counts: fast early-abort filtering on $CV[0]$ at 37 steps, and cache-grouped window-bitmap matching at 38 steps. These methods reduce the collision search complexity to $2^{52.39}$ compressions ($99.29\text{ MiB}$) at 37 steps and $2^{53.58}$ compressions ($7.06\text{ GiB}$) at 38 steps, verified by concrete colliding message pairs. Finally, for 39-step SHA-512, we extend two-word ($W_{16}, W_{17}$) pinning to 64-bit words by pairing a targeted SAT characteristic search with a free $A_3$ choice and a bucketed bit-by-bit search, reducing the collision complexity to $2^{93.01}$ compressions ($40\text{ MiB}$, zero precomputation), verified by a concrete 39-step semi-free-start collision matching the exact fixed intermediate state of our attack.
Metadata
- Available format(s)
- Category
  Attacks and cryptanalysis
- Publication info
  Preprint.
- Keywords
  SHA-512Collision AttackDifferential Characteristic SearchSATMessage ModificationTime-Memory Tradeoff
- Contact author(s)
  
        yuanst23 @ mails tsinghua edu cn
yuhongbo @ mail tsinghua edu cn
- History
  2026-12-25: approved
  2026-12-23: received
  See all versions
- Short URL
  https://ia.cr/2026/3595
- License
  CC BY
BibTeX
@misc{cryptoeprint:2026/3595,
      author = {Sitong Yuan and Hongbo Yu},
      title = {New Collision Attacks on {SHA}-512},
      howpublished = {Cryptology {ePrint} Archive, Paper 2026/3595},
      year = {2026},
      url = {https://eprint.iacr.org/2026/3595}
}

## [16] Dedicated cryptanalysis safeguards for Gemini
Google DeepMind Blog | full text via Google DeepMind Blog | ~469 words

Dedicated cryptanalysis safeguards for Gemini
Preventing the use of Gemini for breaking widely used cryptographic schemes
Modern cryptography underpins the security of the internet, protecting everything from private communications and financial systems to software updates and cloud infrastructure. However, recent progress in cryptanalysis, the field studying attacks on cryptographic schemes, shows that some widespread cryptographic schemes are not as secure as previously thought against an attacker using AI or a quantum computer. In particular, the use of AI in cryptanalysis is rapidly accelerating the risk of breaking widely used cryptography.
Earlier this month, such progress prompted a December 2 advisory from the National Security Agency, Cybersecurity and Infrastructure Security Agency, and Office of the National Cyber Director, urging an accelerated migration to post-quantum encryption. We joined seven other AI labs and internet companies in pledging our efforts to support this critical transition.
After extensive discussions with defenders and engagement with the U.S. government, and consistent with our existing restrictions on risks such as cyberattacks and chemical, biological, radiological, or nuclear (CBRN) misuse, we will be updating our Generative AI Prohibited Use Policy to make it even more explicit that using our models to reduce the security of widely used cryptography is prohibited.
In line with this policy update, we have started rolling out safeguards on our latest Gemini models (presently Carbon and Neon) intended to prevent using Gemini to break widely used cryptographic schemes, weaken hardness assumptions underlying cryptography, or reduce the gap between computational complexity classes in ways that impact cryptography.
We know how important it is for developers and researchers to have uninterrupted access to Gemini. That’s why we’ve taken great care to minimize the impact of our new safeguards on defensive security, education, and other parts of science. With these steps, we expect the guardrails to affect a limited number of very specific requests.
In particular, defenders engaging in cybersecurity work can still use Gemini to port their code to post-quantum cryptography and to secure their software with cryptographic libraries. Going beyond cryptographic use, they can continue securing their software and systems similarly to before - for example, conducting security reviews, rewriting parts of a system for stronger security, or performing defensive security operations.
When it comes to academic research, Gemini continues to support educational and textbook study of cryptography and cryptanalysis algorithms. [...]

## [7] Nvidia's AI chips use 6–9% of world EUV capacity, up from 1% in 2023
Hacker News | full text via Hacker News | ~2370 words

Epoch's work is free to use, distribute, and reproduce provided the source and authors are credited under the Creative Commons BY license.
Learn more about this graph
The chart shows the estimated share of the world’s EUV lithography capacity that was needed to make Nvidia’s flagship AI chips, by the quarter in which their wafers were exposed, from 2023 to mid-2027, split into the chips’ logic dies and their high-bandwidth memory (HBM). Each bar is our mean estimate of the exposures for Nvidia’s chips in that quarter, divided by the midpoint of our low and high estimates of world EUV capacity. The brackets show the 5th to 95th percentile of the share and combine the uncertainty in the exposures with the uncertainty in world capacity. Our assumption is that these exposures take place two quarters before the chips are sold — this means that exposures from the second quarter of 2026 onward are based partially or wholly on forecasts of Nvidia’s chip sales. One exposure is a single wafer passing through an EUV scanner one time. Exposures from defective dies or chips are also included in the totals, and so are exposures that need to be repeated.
We multiply the estimated exposures per chip by the number of each chip sold, as estimated in our AI Chip Sales database. Specifically, we use median estimates of chips sold each quarter and Nvidia guidance to estimate sales for the rest of Q4 2026. The H100 and H200, which are reported together in the AI Chip Sales database, are split using reported shipment shares.
The sales forecast for 2027 is based on Nvidia’s guidance of about 75% revenue growth for FY2028. We use an uncertainty range of 70–100% and convert the guidance for FY2028 to CY2027. We assume that Nvidia’s compute revenue in 2027 will be accounted for by the B300 and Rubin, that Rubin makes up 50–82% of units sold, and that Nvidia raises chip prices by 4–17% from February 2027 onward. The sales forecast for CY2027 is spread across its quarters in a straight line, as we found no data to refine this forecast by quarter.
The per-chip inputs describe each chip’s dies and memory (die areas, memory per chip, and memory suppliers) and how they are made (EUV exposures per wafer for each logic and memory process, defect densities, memory and packaging yields, the share of exposures that are repeated, and the share of dies with defects that are still sold). They come from company statements and presentations, die measurements, analyst estimates, trade press, and our AI Chip Components data. Each input has a low and a high value, and a central value where sources allow. The full list, with sources and quotes, is available here. [...]

## [3] Pulling up the ladder, locking down the future
Hacker News | full text via Hacker News | ~1399 words

Pulling Up the Ladder, Locking Down the Future
Technology, to me at least, has always been a sort of equalizer. I’ve always believed that I could, with enough time and effort, figure out how something was done and replicate it. I wrote a tiny Facebook clone back in high school just to see how it worked and I remember a friend asking me “how do you know how to do this?” and I told them “I don’t, but Facebook is doing it so it’s possible”. While larger companies have more resources, we all used about the same technology to create on. The CPUs their engineers were using and the CPUs I was using weren’t all that different, albeit with a massive difference in scale and size. Perhaps it was naive of me to think this allowed a path to competition, but that’s what I did and largely still do think.
I believe that AI (aka LLMs) is one of the most transformational technologies we have ever invented. Their ability to handle squishy human input, understand it, and complete long complicated tasks is nothing short of magical. Yes, I know models are a box of numbers, I understand they don’t understand anything really, I get all of that. But unless you’ve had your head buried in the ground, you’ve seen the amazing things that can be accomplished with agents. You’ve also seen some of the horrible things.
The Darios and Sams of the world have decided that they will be the arbiters of what is allowed, what you can use models for. Already we’ve seen models serving their companies’ interests over the user’s. Things like Anthropic blocking agent access to Amazon with zero explanation or even acknowledgment. Things like preventing a model from helping create an LLM or anything related to creating one. Or the infuriating “safeguards” that prevent you from finding or even fixing bugs in your own code.
With Anthropic’s and OpenAI’s newest announcements the writing is on the wall. They are pulling up the ladder behind them. Under the guise of safety they won’t let you use their models to create competition. I’m not trying to dismiss the safety argument out of hand, but I have very little trust in a handful of private companies or the government being the right people to decide what is acceptable. They want to treat knowledge as dangerous. In reality, knowledge is power and they want to keep it all for themselves. Today that means banning “pre-training”, tomorrow is it any agentic tool? That would be like Intel detecting when someone was doing chip design and shutting down the CPU. You might, if you were particularly stupid, be willing to forgive these labs for that.
But we don’t have to speculate on where this is headed, we have examples, cybersecurity being top of mind. [...]

## [24] Do You Know What Claude Installs on Your Local Machine While You’re Not Looking?
InfoQ | full text via InfoQ | ~823 words

While investigating how to reuse custom instructions and Model Context Protocol (MCP) configurations across AI tools, Giorgio Natili, Head of AI Engineering and VP at ISSNAF, uncovered over 23.6 GB of data inside Claude Desktop's macOS ~/Library/Application Support/Claude directory. Roughly 19 GB of that footprint consists of a full Ubuntu 22.04 LTS ARM64 virtual machine quietly pre-downloaded and promoted for Claude Desktop's Cowork mode.
The finding highlights an architectural shift in agentic AI: desktop chat clients increasingly operate as local infrastructure managers rather than lightweight UI wrappers. Instead of using remote sandboxes or containers, Cowork mode runs a persistent virtual workstation under Apple's Virtualization.framework hypervisor.
The disk audit broke the 23.6 GB folder into four distinct tiers with sharply different risk and portability profiles:
- Cryptographic identity: Device IDs, OAuth token caches, and link keys bound to the account and device (never portable).
- Runtime binaries: The 19 GB VM bundle (vm_bundles/) and Claude Code builds (claude-code/ at 617 MB), representing regenerable infrastructure.
- Session data: Host-side chat history, skills, and memory notes (local-agent-mode-sessions/ at 1.8 GB), representing the primary irreplaceable user data.
- Chromium state: Disposable preview-browser profiles (Partitions/ at 1.1 GB) and caches (Cache/ at 867 MB, Code Cache/ at 256 MB).
Image Source: Natili's Original Blog Post
Inside the VM, the root filesystem ships as a pre-configured agent workstation containing Python 3.10, Node 22, Ruby, TypeScript, ffmpeg, git, pandoc, ImageMagick, ripgrep, jq, and data libraries such as pandas, numpy, matplotlib, camelot, pdfminer, and OpenCV. Security relies on four nested isolation layers: the macOS Virtualization.framework hypervisor, a per-session bubblewrap sandbox, seccomp BPF syscall filtering, and the agent runtime itself.
Network egress passes through an allowlist proxy permitting only three destinations: the Anthropic API, PyPI, and the npm registry. All other outbound traffic, including DNS, is blocked, while an in-VM MITM proxy validates OAuth tokens so credentials never reach the guest OS directly.
The VM bundle houses two 10 GB disk images: a stock root filesystem (rootfs.img) and a mutable session disk (sessiondata.img). Inspecting the 10.3 GB sessiondata.img, a plain ext4 filesystem containing a home directory per session, revealed roughly 6.1 GB of live data.
Most of that live data consisted of reinstallable package exhaust rather than user outputs. A single transcription session held 3.8 GB of CUDA/PyTorch libraries, while a music-library organisation task left behind 500 MB of JIT-compiler libraries and caches. [...]

## [21] Endings and Beginnings
Simon Willison's Blog | full text via Simon Willison's Blog | ~347 words

27th December 2026 - Link Blog
Endings and Beginnings. Armin Ronacher's end-of-year review of the current state of agentic engineering and what needs to come next. There's a lot to think about in this one.
I share Armin's concern that the people who have opted out of this new world are the people who's voices and experience are most needed to help guide us all in the right direction:
Many of the people I worked with, learned from and spent time with have made the opposite choice. To many of my former colleagues I have lost the plot, and some of what I’m writing will look silly to them. I’m writing it anyway, because this technology is about to have a painful impact on the communities I call my home. It does not matter if it’s Python, Rust or JavaScript, all of them will be affected. [...]
The fight of the Open Source and Free Software communities for freely available software under liberal licenses was an important one. And we won it. Now our view has to shift to a dramatically different environment where large language models are trained on information in the open, but the doors are being closed behind the companies that came first.
Many of our communities see this change as a threat to their existence, and they are not wrong about the risks. But much of what is happening is also aligned with the values we fought for in the first place.
And precisely because there are moral challenges and because we might see a complete reconfiguration of labor I wish many of the people who are currently opting out of that conversation were part of it.
Recent articles
- Claude 5.6 Sonnet and Opus, provided Anthropic will let them work for you - 21st December 2026
- GPT-6.3 Astra is a beast at video creation and 3D modeling - 13th December 2026
- dbshare.town publishes SQLite databases via AT Protocol and Bluesky - 9th December 2026
- A web app for running live transcription through Cohere Transcribe 2 - 7th December 2026

## [1] JSON Huang: an algorithm for parsing JSON on GPUs
Hacker News | full text via Hacker News | ~3038 words

JSON Huang: an algorithm for parsing JSON on GPUs Part 1: maps, monoids, and prefix scans
Editor's note. I've received quite a few requests for benchmarks against simdjson. The motivation behind this series is to share the underlying algorithm for parsing JSON on the GPU and, admittedly, show off pleasant a little.
I've been working locally on getting this parser to outperform simdjson in both raw throughput and energy efficiency. And it's very promising (I swear). To guide the optimizations, I'm using graph.profile() to see how much GPU time each stage of the computation graph takes.
My plan is to dedicate a post to each stage of the algorithm, followed by a series of posts documenting the optimizations, profiling results, and benchmarks against simdjson.
In the meantime, I'd love for you to give pleasant a spin and let me know what you think!
GPUs can achieve enormous computational throughput on problems that can be parallelized, meaning the work can be divided into smaller tasks that run simultaneously. Originally designed for computer graphics, GPUs now accelerate everything from matrix multiplication to neural network training.
But what about problems like parsing? Consider the following JSON document:
["hello, world", 28]
There are 2 commas in this document, but only the second separates values. Imagine assigning a GPU thread to each comma. Both threads see exactly the same byte, and yet each needs to know what came before it to determine whether it’s inside a string.
The name of the game is figuring out how to express seemingly sequential problems like this in terms of parallel operations. The GOAT himself, Raph Levienraphlinus.github.io
, calls these problems Raph Levien: I want a good parallel computer - UCSC Colloquium. Me personally, I’d call them blushingly parallel on account of how excited I get when I discover parallelism where I least expect it.
In this series, I’ll show how we can parse JSON entirely on the GPU by reducing the problem to a handful of parallel primitives. Along the way, we’ll implement each step using pleasant, a Rust library I’ve been building that brings the ergonomics of Rust iterators to GPU programming.
In this first post, we’ll outline the algorithm, cover some background on GPU programming, and parallelize a finite state machine to identify strings in JSON.
The algorithm
Our goal is to transform a sequence of bytes into a tape, a flat array of JSON tokens that captures the structure of the original document.
A token is the smallest meaningful unit of JSON. Things like strings, numbers, literals true, false, null, and punctuation {, }, [, ], :, , are all tokens.
We build the tape in 6 steps. Initially, each thread works on 1 byte. Once we’ve identified the tokens, each thread works on 1 token. [...]

## [25] Disaggregated Serving for Hybrid MoE Models: Scaling GLM-5.3-Flash on Ironwood TPU with SGLang-TorchTPU
Google Developers Blog | full text via Google Developers Blog | ~2265 words

In this post, we walk through the end-to-end engineering journey for serving GLM-5.3-Flash (45 layers: 34 KDA linear-attention layers, 11 DSA full-attention layers, 42 MoE layers, plus multi-token prediction) on Ironwood TPU with SGLang-TorchTPU: from runtime kernel heuristics and XLA fusions, to prefill and decode topology choices, capacity-matched P/D ratios, and the unique challenges of scaling past a single prefill host.
Across 1-hour steady-state benchmarks on a 1M-context agentic coding workload (~97% theoretical prefix cache hit rate, real speculative decoding), disaggregated serving on Ironwood TPU reaches 45,481 tok/s/chip at 71.6 p90 interactivity on 1P2D (12 chips) and outperforms co-located TP8/EP1 serving by +15% to +62% throughput per chip across the 80–230 interactivity range. All production configurations
The chart below summarizes all 11 evaluated 1-hour disaggregated operating points across our five topologies, labeled by layout and concurrency.
Before diving into kernels and topologies, it helps to map GLM-5.3-Flash's hybrid architecture directly to the serving bottlenecks we encountered on Ironwood TPU:
Manual kernel tuning does not scale when a single model spans multiple parallelism layouts, hybrid attention types, and variable speculative decode depths. Our first priority was replacing fragile hand-tuned parameters with runtime cost-model heuristics, then fusing the highest-leverage latency hotspots on both prefill and decode.
Fused MoE ring kernel with adaptive VMEM-budgeted ring depth
Under EP1, each decode step touches many distinct experts with only a few rows each; standard two-kernel grouped matmul (gmm_v2) round-trips intermediate routed rows through HBM between its gate_up and down projections. Our fused Pallas MoE ring kernel keeps 3 upcoming FP8 experts streaming asynchronously through a 4-slot VMEM DMA ring while computing the active expert once for only its routed rows and accumulating weighted outputs on chip—delivering a 1.8x to 2.0x speedup over gmm_v2 (454 to 240 us at 64 tokens; 623 to 330 us at 256 tokens) with bit-identical per-(token, expert) outputs. Because wider experts under higher EP consume more VMEM per slot, a runtime VMEM heuristic evaluates the exact tiled VMEM footprint at startup against a usable budget of 38.4 MiB (counted bytes × 1.25 ≤ 75% of Ironwood TPU's 64 MiB VMEM):
where each tensor is padded to TPU's (sublanes × 128-lane) VMEM tile layout and resident_rows holds input x [T, H], quantized activations, and the f32 accumulator acc [T, H] (~52 KiB/token). At EP1 (H=4096, F=256), a 4-slot ring takes 12.56 MiB and fits up to ~496 tokens; at EP8 (F=2048), 4 slots alone need 97.0 MiB (>64 MiB hardware wall). [...]

## [79] Prompt Injection Detectors in Practice: Testing Three Models on a Support Inbox
Towards Data Science | SNIPPET ONLY (Towards Data Science: HTTP 403) | ~32 words

A practical comparison of three open-source detectors and a local LLM, based on 79 emails to a made-up customer support inbox. And why the polite attacks are the ones that get through.

## [74] Asia-Pacific ends 2026 on high cyber alert
TechCrunch | full text via TechCrunch | ~478 words

More than 50 third-party payment firms in China were reportedly hit by AI-assisted cyberattacks during Christmas week, with at least one business suffering losses of hundreds of thousands of dollars.
The latest attacks in China mark the first reported cases in the country since a rise in AI-linked cyberattacks targeting financial systems worldwide in late September, according to the Caixin report.
The incidents in China highlight potential security risks in enterprise resource planning (ERP) software, which businesses use to manage operations, including accounting and payments. Many of the affected companies used software from providers such as Kingdee and Yony, as well as services that connect corporate systems directly to banks. The AI-linked cyberattackers are believed to have compromised internal business systems and used these banking connections to initiate unauthorized transactions.
It remains unclear whether vulnerabilities in the software itself played a role in the attacks, or which AI tools were used. Chinese financial authorities reportedly called for stronger cybersecurity safeguards last week, according to the report by Caixin.
The cyberattacks came amid mounting cybersecurity concerns across the Asia-Pacific region, where government agencies, banks and healthcare providers have recently disclosed data breaches. Apart from China, recent incidents in Japan, South Korea, Singapore and Australia show a broader cybersecurity challenge that extends beyond the financial sector.
Cyberattacks across Asia-Pacific
Japan also disclosed two separate cybersecurity incidents on Christmas Day, involving its digital government infrastructure and banking sector. Japan’s Digital Agency said a security breach involving Mynaportal, an online platform for public services, could have exposed data on 300,000 people, including national identification numbers and bank account numbers. Japan Post Bank, meanwhile, took its international remittance website offline following a breach involving customer information. The bank said it had not detected any unauthorized money transfers.
South Korea’s customs authorities also said on December 25 that a suspected AI-linked attack may have compromised the personal information of roughly 860,000 travelers. State-owned power company KEPCO said on Christmas Eve that a November breach had exposed more than 460 documents, including six sets of classified military documents linked to an infrastructure project with Korea’s Air Force, per a report. In addition, Korea’s Yonsei University announced on December 24 its security incident involving personal records, including government-issued identification numbers, banking details and military service information. [...]

## [71] Vodafone says cyberattack affected ‘limited information about some customers’
TechCrunch | full text via TechCrunch | ~130 words

Mobile carrier Vodafone announced that a cyberattack on December 22 compromised “limited information about some customers,” according to The Guardian.
Fewer than 25,000 customers were affected, said Vodafone, which operates the largest mobile phone network in the United Kingdom.
“Our investigation confirmed that an unauthorised third party accessed limited information about some customers,” the company said. “We notified affected customers directly about the incident, the information that may have been accessed, our response and steps they can take to protect themselves.”
The company also said that it notified law enforcement and regulators, and that it has “detected no further suspicious activity since the incident.”
The U.K. has faced a growing wave of AI-driven cyberattacks in recent months, while the Asia-Pacific region also seems to be dealing with a holiday surge.

## [53] Intel jumps on new Nvidia restrictions to secure big orders for its AI chips in China — two million "Crescent Island" D270 GPUs could be worth $20 billion
TechRadar | full text via TechRadar | ~757 words

Intel jumps on new Nvidia restrictions to secure big orders for its AI chips in China — two million "Crescent Island" D270 GPUs could be worth $20 billion
Intel is latching onto Nvidia's woes in China
- Chinese technology giants commit to more than two million Intel AI chips
- Intel could secure up to $22 billion from reported Chinese commitments
- Nvidia's suspended China shipments create an opening for Intel's AI processors
Intel could secure billions of dollars in Chinese artificial intelligence hardware sales as Nvidia's export difficulties create an opening for competing semiconductor manufacturers.
Major Chinese technology companies, including ByteDance, Alibaba and Tencent, have reportedly committed to purchasing more than two million Crescent Island processors.
The reported agreements involve Intel's Crescent Island accelerator, which the company now markets under its GPU D-Series branding.
Nvidia's export difficulties create an opening for Intel in China
Intel representatives have reportedly approached Chinese customers with the processor as an alternative to Nvidia's RTX Pro 5500, deliveries of which to China have been suspended following increased American scrutiny of its compliance with restrictions governing advanced semiconductor exports.
Nvidia has also temporarily stopped supplying another processor previously cleared by Washington, leaving Chinese technology companies with fewer purchasing options.
The timing allows Intel to compete in a market that Nvidia chief executive Jensen Huang values at approximately $50 billion annually.
Chinese cloud computing companies had previously shown considerable interest in Nvidia's RTX Pro 5500, including purchases reportedly exceeding 3 million cards worth more than $35 billion.
Sign up to the TechRadar Pro newsletter to get all the top news, opinion, features and guidance your business needs to succeed!
Intel's proposed pricing could strengthen its appeal among customers seeking alternatives to Nvidia's available hardware.
According to an insider report, Crescent Island will retail between $8,000 and $11,000, compared with approximately $11,400 for Nvidia's competing processor.
At those prices, the reported commitments could generate between $16 billion and $22 billion for Intel.
However, there are no finalized purchase agreements, meaning the potential revenue remains dependent on customers completing their commitments.
Intel chief executive Lip-Bu Tan recently disclosed that one customer had agreed to purchases approaching $2.2 billion, and that discussions with another major cloud computing customer could produce additional business, although neither organization received public identification. [...]

## [20] Bend 2: A New Fast Language for LLMs With Lean-Like Proofs That Compiles Seamlessly to CPUs and GPUs
InfoQ | full text via InfoQ | ~1052 words

Victor Taelin, a functional programming researcher, presented Bend 2 at the SF Lean Meetup. Bend 2 is a Python-like language with automatic parallelism that compiles straight to native machine code or GPU kernels with minimal engineering effort, e.g., no threads, locks, mutexes, CUDA, Metal abstractions in the code.
Taelin focused in his talk on a concrete developer promise: writing ordinary high-level code once and letting the compiler target both CPUs and GPUs without using low-level concurrency and hardware abstractions, or manually managing memory. The compiler produces executables that can run at C-like speed, with no garbage-collection pauses.
In Taelin’s self-reported 16-program benchmark, Bend averaged 3.62 seconds, close to C (2.78 seconds) and faster than Lean (6.54 seconds) and TypeScript (7.33 seconds). The exact same Game of Life source code dropped from 7.80 seconds on 1 core to 0.65 seconds on 16 cores on an M4 Max (and 0.063 seconds on the GPU in upstream benchmarks). Taelin also showed a pure-Bend ray tracer and a 3D renderer running at 120 FPS on a Mac without any external game engine or shader code. Parallelism requires only a lightweight syntax marking two calls as safe to run concurrently (GUIDE.md).
Bend 2’s second major promise targets automated verification for AI-assisted coding. Developers declare invariants (which Bend 2 calls laws) in a LAWS.bend file, while AI agents (or humans) supply matching proofs in PROOF.bend. Taelin described a formal proof in plain terms as “a test that covers infinite amounts of inputs,” thus making clear the distinction from standard unit tests or example-based tests. In his meetup demo, a small grid game carried a law forbidding any move sequence from reaching the flag. When an agent modifies the code to add wrap-around movement to the board, the compiler rejects the change until the code satisfies the invariant again.
Bend’s compiler compiles source code down to native C and CUDA/Metal targeting BendRT, Bend’s parallel runtime, for CPU and GPU execution. Bend’s core proof kernel (BendTT) is implemented and verified in Lean 4. Because the Lean kernel is slower and meant for strict verification, Bend’s everyday compiler and type checker are 99% AI-written in TypeScript, with the subsequent downside that both the TypeScript checker and the source-to-BendTT translation are unverified. Taelin explained in a post that his roadmap includes having AI agents port the compiler directly into Bend itself and using Bend’s own formal laws to verify the compiler.
Laws are proven against Bend’s theoretical semantics (run bend PROOF.bend --verdict to recheck proofs with the formally verified Lean 4 kernel). The C, CUDA, Metal, or JavaScript code generators are not formally verified. [...]

## [11] Windows 3.1 source code leaked
Lobsters | SNIPPET ONLY (Lobsters: HTTP 403; Slashdot: HTTP 403) | ~0 words



## [91] Asahi Linux Ending Out 2026 With Trackpad Improvements, KVM On Apple M3
Phoronix | full text via Phoronix | ~275 words

Asahi Linux Ending Out 2026 With Trackpad Improvements, KVM On Apple M3
Asahi Linux is marking the end of 2026 with a fresh progress report on their Apple Silicon efforts and highlighting their accomplishments of the year.
Some of their recent Linux kernel upstreaming work included initial Device Trees for Apple M5 hardware that is "enough to boot to penguins in a framebuffer" but not much more yet on Asahi Linux for making a usable Linux laptop/desktop. They also continue working toward upstreaming other drivers like for AVD, MacAudio, USB on M3, and more.
Asahi Linux developers have also been working on speaker/audio fixes for different Mac models. Another area of recent focus has been on their AVD support for video acceleration.
An Asahi Linux user has also been further reverse-engineering Apple's trackpad support on MacBooks to improve the Linux support there. This led to reporting of palm contact to libinput and filtering out of events that are not in one of the deliberate click states to help reduce noise. There is also now a HID driver for the Taptic Engine.
The Apple M3 series is also seeing workarounds/fixes for Linux's KVM virtualization support for now allowing hardware-accelerated VMs on all devices with M3 series hardware.
Some of the overall accomplishments of 2026 being celebrated by the Asahi Linux project include Apple M3 series support, hardware accelerated video decoding, experimental DisplayPort and Thunderbolt, 120Hz refresh support for MacBooks Pros, light sensor support, improved speaker and microphone quality, experiments with VRR and HDR, and direct scan-out support for video playback and games.
More details on these Asahi Linux initiatives via the latest progress report on AsahiLinux.org.

## [78] GCC LLM Skills To Help Open-Source Compiler Developers
Phoronix | full text via Phoronix | ~334 words

GCC LLM Skills To Help Open-Source Compiler Developers
While the current GCC AI policy blocks any "legally significant" code contributions having LLM-generated content to the GNU Compiler Collection, it doesn't stop GCC developers from making use of AI/LLMs in their own personal workflows for enhancing their development experience. Posted this week were some unofficial new GCC LLM skills for helping developers.
GCC developer Jeff Law at Qualcomm posted a set of large language model skills he began making use of for his GCC development tasks.
The initial set of LLM skills for GCC include "gcc-p3-prioritize" as a skill for looking at reported P3 regressions and helping to prioritize the ones that belong at higher P1 / P2 status or demoted to the lower priority P4 / P5 items. This skill interacts directly with the GCC BugZilla.
Another skill is "gcc-patchwork-maintenance" to interface with Patchwork for helping track patches for the GCC RISC-V port.
With GCC also leveraging the Sashiko AI software for evaluating patches, the "sashiko-second-look" skill is introduced for providing a second look at patches. 
The fourth and final for now is "sashiko-sort" for sorting GCC patches based on their Sashiko state to help in prioritizing patches.
Jeff Law is also experimenting with a Bugzilla scanner to help identify bugs that he'd personally care about as well as a "dead-bugs" skill for finding bug reports that are likely already resolved by newer GCC code.
"Just to be 100% clear, the skills themselves were LLM generated based on interactions with me.  Essentially I described the key goal, went back and forth as the LLM asked a few questions, then let it loose, usually interactively.  I'd then iterate a bit with the LLM to make it behave more like I wanted, then a round of cleanup from the LLM.  Voila."
Those interested can find more details on the GCC mailing list with positive reception so far from other GCC developers about these new AI skills. The skills for now at least are hosted on GitHub.

## [18] Publishing Git repos with a static site generator
Simon Willison's Blog | full text via Simon Willison's Blog | ~122 words

27th December 2026 - Link Blog
Publishing Git repos with a static site generator (via) Lovely piece of work by Alex Chan, who migrated their public projects from GitHub to their own static hosting by taking advantage of Git's "dumb protocol", which supports serving a read-only copy of a repository using static file served over HTTP.
Recent articles
- Claude 5.6 Sonnet and Opus, provided Anthropic will let them work for you - 21st December 2026
- GPT-6.3 Astra is a beast at video creation and 3D modeling - 13th December 2026
- dbshare.town publishes SQLite databases via AT Protocol and Bluesky - 9th December 2026
- A web app for running live transcription through Cohere Transcribe 2 - 7th December 2026

## [14] Google Enhances AI-Assisted Android Development with Android CLI and Skills Updates
InfoQ | full text via InfoQ | ~424 words

Google has expanded the Android CLI and the Android skills repository to enhance AI-assisted Android development across the whole development lifecycle, from UI implementation and testing to debugging, performance analysis, security, and Google Play compliance.
New capabilities supported by the Android CLI include Compose previews rendering, enabling fast export of Jetpack Compose previews to PNG files without requiring an IDE or an emulator; Firebase Crashlytics integration, enabling retrieval of production crashes, ANRs, sample events, stack backtraces, and heap dumps; remote device discovery and reservation; Device Hub integration, enabling to mirror and control physical Android devices; gesture-based UI interaction, supporting action such as tapping, scrolling, swiping, etc.; performance profiling, enabling to capture system traces, JVM heap dumps, and to manage profiling sessions; and artifact analysis, enabling to inspect APK, AAB, AAR, and JAR files while reducing output token consumption.
Google has also extended the suite of skills available on its Android skills repository:
Even the most capable models aren't trained on yesterday's API releases or every platform change. Android skills close that gap by grounding it in official, evaluation-backed guidance from developer.android.com.
New and updated skills cover permissions and JNI security, Jetpack Compose performance optimization, iOS-to-Android migration, Wear OS and Glance widgets, Android XR hardware, ML Kit GenAI embeddings and decision-making, and more. Google highlights the Jetpack Compose performance optimization skill, which has been adopted by the Google Photos and Google Health teams to catch invalidation scopes and backwards writes:
Your phone gets about eight milliseconds to draw a frame— miss it and you’ll definitely notice. Subtle pitfalls like non-lambda modifiers reading frequently changing state or accidental backwards writes are an easy way for AI-generated UI code to trigger unnecessary recompositions and drop frames.
Commenting on the new release on LinkedId, user Prikshit K Chaudhary remarked that Compose Preview rendering is a key feature, as:
an agent can only confirm that the UI code compiles. A rendered preview gives it an actual screen to compare against the design before marking the change complete.
He also argues that Crashlytics access requires stricter access control, since crash reports can contain user identifiers.
With this release, the Android CLI is also available as an official plugin for Google Antigravity, Claude Code, and OpenAI's Codex, simplifying its integration into existing AI-assisted development workflows. [...]

## [101] Perplexity’s AI agents audit its code every morning — session switching is now 37% faster
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~36 words

While investigating the reason why Perplexity’s web app was running slower in Safari, one of the company’s coding agents exposed The post Perplexity’s AI agents audit its code every morning — session switching is now 3
