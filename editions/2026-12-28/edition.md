---
date: 2026-12-28
edition: 97
schema_version: 1
generated_at: 2026-12-28T01:36:45+00:00
sources_ok: 42
sources_total: 47
fetched: 391
candidates: 107
full_text: 16
---

# The Brief

- Labs are drawing lines around what their models may be used for. Google now blocks Gemini from helping break widely used cryptography, and one developer argues that recent Anthropic and OpenAI limits are pulling up the ladder on competition.
- Attacks on financial and telecom systems dominate the security news. More than 50 Chinese payment firms were reportedly hit by AI-assisted intrusions, Vodafone disclosed a breach, and Japan and South Korea reported incidents of their own.
- Hardware capacity is the real bottleneck. Epoch estimates that Nvidia's chips now take a large share of the world's EUV lithography capacity, and Intel reports Chinese commitments for its own accelerators while Nvidia's shipments there are paused.
- Open-source projects are adopting AI tooling with limits. GCC developers built personal LLM skills outside the project's policy, Google's Android CLI now gives agents crash data, and Asahi Linux brought KVM to every M3 Mac.

# Stories

## Google blocks Gemini from helping break widely used cryptography
- ids: 16
- topic: Security
- signal: must-read
- url: https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/
- event: google gemini cryptography safeguards prohibited use
- original title: Dedicated cryptanalysis safeguards for Gemini
- source: Google DeepMind Blog | https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/
- image: https://lh3.googleusercontent.com/_nRi1Tr2FTHrOZxsCUoUH1NBvNd4-6ph8apqgWi0tMMhOOdam5LFB5M3mCwf_mcaZg_iLcKGE79BsKkPjDstGhu0rYjLgY9AWw3sTykZ1sRMLczYPFA=w1200-h630-n-nu-rw
- read: 3 min
- full text: yes

> The guardrails follow a December 2 US government advisory urging faster migration to post-quantum encryption, and Google says defensive security work stays allowed.

Google says it has started rolling out safeguards on its latest Gemini models, currently Carbon and Neon, to stop them from being used to break widely deployed cryptographic schemes, weaken the mathematical assumptions cryptography depends on, or narrow the gap between complexity classes in ways that affect cryptography. The company is also adding an explicit clause to its Generative AI Prohibited Use Policy, alongside existing bans on cyberattacks and chemical, biological, radiological and nuclear misuse. The move follows an advisory from the National Security Agency, the Cybersecurity and Infrastructure Security Agency and the Office of the National Cyber Director, which pushed for faster migration to post-quantum encryption. Google says it joined seven other AI labs and internet companies in pledging support for that migration.

The company says it tried to keep the guardrails narrow. Defenders can still use Gemini to port code to post-quantum cryptography, choose and configure cryptographic libraries, run security reviews, rewrite parts of a system for stronger security and carry out defensive operations. Students and researchers keep access to textbook material on cryptography and cryptanalysis algorithms. Google expects the rules to catch a limited number of very specific requests, but the text available here does not say how the safeguards tell a textbook question from a working attack.

That boundary is where developers will run into refusals first, and it is the part of the policy that will decide whether researchers trust the system. For the security community, the practical effect is that AI assistance for cryptanalysis now has a vendor-imposed limit, and that limit will be tested the first time a legitimate researcher hits it.

**Takeaways**
- If your team uses Gemini in code review or security tooling, run your cryptography-related prompts against the newest models now, so refusals show up before they break a pipeline.
- Post-quantum porting stays allowed under the policy, so plan migration work around Gemini and keep a record of which libraries it helped port.

## Researchers find practical collisions in 37- and 38-step SHA-512
- ids: 4
- topic: Security
- signal: must-read
- url: https://eprint.iacr.org/2026/3595
- event: sha512 collision attacks reduced steps
- original title: New Collision Attacks on SHA-512
- source: eprint.iacr.org | https://eprint.iacr.org/2026/3595 | via Hacker News
- author: Sitong Yuan and Hongbo Yu
- image: https://eprint.iacr.org/img/iacrlogo.png
- read: 2 min
- discuss: https://news.ycombinator.com/item?id=51072633 | Hacker News | 548 points | 170 comments
- full text: yes

> The authors also lower the theoretical cost of a 39-step collision to about 2^93 compressions, while the full 80-step function lies outside the paper's results.

A preprint by Sitong Yuan and Hongbo Yu, posted to the IACR Cryptology ePrint Archive as paper 2026/3595 and approved on December 25, claims the first attacks that find collisions in practice for the 37- and 38-step versions of SHA-512, using standard initial values. SHA-512 has 80 steps, and before this work the best practical collision covered 36. The authors estimate roughly 2^52.4 compressions for 37 steps and 2^53.6 for 38 steps, and say both were verified with concrete colliding message pairs. Those two cases were previously only theoretical, at about 2^75 and 2^99 compressions.

The method has three parts. The authors built message-difference structures that end one step earlier than prior work, used a SAT solver to search for differential characteristics while fixing some early word differences to zero, and wrote dedicated message-modification and table-matching algorithms. At 37 steps, early-abort filtering on the first chaining value does most of the rejecting; at 38 steps, cache-grouped matching does the work. For 39 steps, the paper extends a two-word pinning technique to full 64-bit words, reducing the theoretical cost from about 2^101 to about 2^93 compressions.

None of this reaches the full 80-step function, so systems that use SHA-512 today face no new practical break from this paper. What moved is the reduced-step frontier, and designers watch that distance when deciding how much headroom to trust. An ePrint listing is not peer review, so the complexity figures are the authors' claims until other cryptanalysts check them.

**Takeaways**
- Before citing these numbers in a security review, check the ePrint page for later versions and any independent verification.
- Keep SHA-512 in threat models as a full 80-step function; this result does not change any deployed use.

## Nvidia's AI chips now use 6–9% of the world's EUV lithography capacity
- ids: 7
- topic: Infra
- signal: must-read
- url: https://epoch.ai/data-insights/nvidia-euv-capacity-share
- event: nvidia euv lithography capacity share
- original title: Nvidia's AI chips use 6–9% of world EUV capacity, up from 1% in 2023
- source: epoch.ai | https://epoch.ai/data-insights/nvidia-euv-capacity-share | via Hacker News
- author: Luukas Heydemann
- image: https://epoch.ai/assets/images/data-insights/nvidia-euv-capacity-share/t-nvidia-euv-capacity-share.png
- read: 11 min
- discuss: https://news.ycombinator.com/item?id=51073598 | Hacker News | 351 points | 280 comments
- full text: yes

> Epoch's figures rest on Nvidia's guidance for the next fiscal year, so the recent quarters are closer to measured while the later ones are forecasts.

Epoch estimates that wafers for Nvidia's flagship AI chips needed between 6 and 9 percent of world EUV lithography capacity in recent quarters, up from about 1 percent in 2023. An EUV exposure is one wafer passing once through an EUV scanner, and Epoch counts exposures for both logic dies and high-bandwidth memory, including repeated exposures and those on defective dies. Each quarter's share is a mean estimate divided by the midpoint of Epoch's low and high figures for world capacity, and the brackets run from the 5th to the 95th percentile.

The estimate multiplies exposures per chip by the number of chips sold. Epoch assumes each exposure happens two quarters before the chip is sold, so exposures from the second quarter of 2026 onward rest partly or wholly on forecasts. For 2027 it converts Nvidia's guidance of about 75 percent revenue growth for fiscal 2028, using a range of 70 to 100 percent, and assumes that Rubin makes up 50 to 82 percent of units while prices rise 4 to 17 percent from February 2027. Sales for 2027 are spread evenly across quarters because Epoch found no quarterly data to refine them.

EUV scanners come from a single supplier, ASML, so the share of that capacity consumed by one customer's accelerators is a rough measure of how much leading-edge output is left for everyone else. The figure is an estimate, and its largest sensitivities are the Rubin mix and the price path, which are the parts of the forecast most likely to move.

**Takeaways**
- If you forecast 2027 accelerator supply, track Rubin's share of Nvidia unit sales and whether price increases start in February 2027, since the estimate depends on both.
- Quote the bracket rather than the midpoint for the recent quarters, because the ranges combine uncertainty in exposures and in world capacity.

## AI-linked attacks reportedly hit more than 50 Chinese payment firms over Christmas
- ids: 74
- topic: Security
- signal: must-read
- url: https://techcrunch.com/2026/12/27/asia-pacific-ends-2026-on-high-cyber-alert/
- event: china payment firms ai cyberattack christmas
- original title: Asia-Pacific ends 2026 on high cyber alert
- source: TechCrunch | https://techcrunch.com/2026/12/27/asia-pacific-ends-2026-on-high-cyber-alert/
- author: Kate Park
- image: https://techcrunch.com/wp-content/uploads/2023/10/GettyImages-1310129244.jpg?resize=1200,646
- read: 3 min
- full text: yes

> The attackers are believed to have used banking connections in corporate software to start unauthorized transfers, and Japan and South Korea reported their own breaches the same week.

Caixin reports that over 50 payment companies in China, which operate as outside providers to businesses, were reportedly struck by intrusions with AI involvement in the week of Christmas, and at least one of them lost hundreds of thousands of dollars. The report calls these the first such cases in China since a wave of AI-linked attacks on financial systems worldwide in late September. Chinese financial authorities reportedly called for stronger safeguards the week before.

The affected companies used enterprise resource planning software from vendors including Kingdee, along with services that connect corporate systems directly to banks. The attackers are believed to have compromised internal business systems and then used those bank connections to start unauthorized transactions. It is not known whether a flaw in the software played a part, or which AI tools the attackers used.

The same week, Japan's Digital Agency flagged a breach of Mynaportal, a public-services portal, that might have exposed records of 300,000 people. Separately, Japan Post Bank pulled its international money-transfer service offline over a breach of customer records, but it reports no unauthorized transfers, which sets its incident apart from the Chinese cases. In South Korea, the customs service believes an attack with suspected AI links may have reached the personal records of around 860,000 travelers.

**Takeaways**
- Review which bank-connection APIs and payment permissions your ERP and accounting systems hold, and require a second approval for payments to new destinations.
- Check service accounts that link corporate systems to banks for recent logins from unfamiliar addresses, since those connections were the reported route to transfers.

## Claude Desktop on macOS keeps 23.6 GB locally, most of it a pre-downloaded Linux VM
- ids: 24
- topic: Security
- signal: must-read
- url: https://www.infoq.com/news/2026/12/claude-local-machine/
- event: claude desktop macos virtual machine
- original title: Do You Know What Claude Installs on Your Local Machine While You’re Not Looking?
- source: InfoQ | https://www.infoq.com/news/2026/12/claude-local-machine/
- author: Olimpiu Pop
- image: https://res.infoq.com/news/2026/12/claude-local-machine/en/headerimage/claude-1798269403127.jpeg
- read: 4 min
- full text: yes

> Session history and memory notes, at about 1.8 GB, are the only tier a user would really miss, and the rest is device credentials, regenerable binaries and browser caches.

Giorgio Natili found more than 23.6 GB inside the macOS application support folder for Claude Desktop while trying to share custom instructions and Model Context Protocol configurations across AI tools. Roughly 19 GB is an Ubuntu 22.04 ARM64 virtual machine that the app downloads quietly for Cowork mode, a feature that runs agent work in a persistent workstation under Apple's Virtualization framework instead of a remote sandbox.

The audit sorts the folder into four tiers. Cryptographic identity, such as device IDs and OAuth token caches, is bound to the account and device and cannot be moved. Runtime binaries, including the VM and a 617 MB copy of Claude Code, can be regenerated. Session data, including chat history, skills and memory notes, is the one tier that is irreplaceable user data. Chromium profiles and caches make up the rest and are disposable. Inside the VM, the session disk held about 6.1 GB of live data, and most of that was reinstallable packages, including roughly 3.8 GB of CUDA and PyTorch libraries from a single transcription session.

The VM's network is tightly restricted: an allowlist proxy passes traffic only to the Anthropic API, PyPI and npm, and an in-VM proxy checks OAuth tokens so the guest never holds them directly. The footprint question is separate from the security one. The audit is one person's inspection of one Mac, and it shows how much disk a feature can take before a user has used it.

**Takeaways**
- On a Mac, check the size of the vm_bundles folder under ~/Library/Application Support/Claude, and remove it only if you do not use Cowork.
- Back up the session folder before clearing anything, since it is the only tier you cannot regenerate by reinstalling.

## Armin Ronacher argues open-source communities must stay in the agentic-engineering debate
- ids: 21
- topic: AI
- signal: recommended
- url: https://simonwillison.net/2026/Dec/27/endings-and-beginnings/
- event: armin ronacher endings beginnings agentic engineering
- original title: Endings and Beginnings
- source: Simon Willison's Blog | https://simonwillison.net/2026/Dec/27/endings-and-beginnings/
- author: Simon Willison
- read: 2 min
- full text: yes

> His year-end essay says models trained on open code are closing the doors that early open-source projects opened, and that skeptics are needed in the discussion.

Armin Ronacher's year-end essay reviews where agentic engineering stands and what has to come next. Simon Willison, who linked to it, shares its central worry: many experienced developers have stepped back from this shift, and their experience is what the field most needs. The essay argues the change will affect Python, Rust and JavaScript alike, so no language community is exempt.

The sharpest part is about openness. The free and open-source movements won the fight for freely available software under permissive licenses, the essay says, but now models are trained on open information while the companies that arrived first close the doors behind them. Ronacher writes that many open-source communities see this as a threat to their existence, and that they are not wrong about the risks. He also argues that much of what is happening fits the values those communities fought for in the first place.

The practical request is that people who have opted out return to the conversation. The moral questions are unsettled, and the essay expects a real reshaping of labor, so the people most affected need a seat in deciding how it goes.

**Takeaways**
- If you maintain an open-source project, write down what your license and contribution rules say about model training and generated code before a contributor asks.

## Developer argues AI labs' usage limits are pulling up the ladder on competition
- ids: 3
- topic: AI
- signal: recommended
- url: https://joshstrange.com/2026/12/27/pulling-up-the-ladder-locking-down-the-future/
- event: ai labs usage restrictions competition
- original title: Pulling up the ladder, locking down the future
- source: joshstrange.com | https://joshstrange.com/2026/12/27/pulling-up-the-ladder-locking-down-the-future/ | via Hacker News
- image: https://joshstrange.com/2026/12/27/pulling-up-the-ladder-locking-down-the-future/hero_hu_d742049834cbf8a0.jpg
- read: 7 min
- discuss: https://news.ycombinator.com/item?id=51074546 | Hacker News | 1020 points | 467 comments
- full text: yes

> The essay links recent Anthropic and OpenAI announcements to a fear that model makers will decide which technical work outsiders may do with their models.

The author, who has built software since high school, argues that AI tools have so far let small teams work with the same technology as large companies, and that this equality is now at risk. The essay reads recent announcements from Anthropic and OpenAI as limits on using their models to build competing systems. Its clearest example is a ban on pre-training, and it asks where the line goes next, into agentic tools in general.

The author lists other examples: Anthropic blocking agent access to Amazon without explanation, models refusing to help build an LLM, and safeguards that stop people from finding or fixing bugs in their own code. The author accepts that safety is a fair argument but does not trust a handful of private companies or governments to decide what is acceptable. The core claim is that the labs want to keep knowledge to themselves under the label of safety.

The argument rests on the author's reading of the announcements rather than on the policy text itself, and it is opinion. Teams planning competitive work on a model should read the current terms on training and security-related use rather than rely on either side's account.

**Takeaways**
- Before starting a project that uses a model's outputs for training or security testing, read the provider's current usage policy and save the version you relied on.

## Bend 2 compiles Python-like code to CPUs and GPUs and checks AI-written changes against laws
- ids: 20
- topic: Languages
- signal: recommended
- url: https://www.infoq.com/news/2026/12/bend-formal-autoresearch-loops/
- event: bend 2 compiler lean proofs
- original title: Bend 2: A New Fast Language for LLMs With Lean-Like Proofs That Compiles Seamlessly to CPUs and GPUs
- source: InfoQ | https://www.infoq.com/news/2026/12/bend-formal-autoresearch-loops/
- author: Bruno Couriol
- image: https://res.infoq.com/news/2026/12/bend-formal-autoresearch-loops/en/headerimage/generatedHeaderImage-1798356344545.jpg
- read: 5 min
- full text: yes

> Only the proof kernel is verified in Lean 4, while the everyday compiler is largely AI-written TypeScript that has not been verified.

Victor Taelin presented Bend 2 at an SF Lean Meetup. The language looks like Python and parallelizes code once a call is marked as safe to run concurrently, emitting CPU binaries or GPU kernels. On a self-reported set of 16 programs, Bend's average run time was 3.62 seconds, compared with 2.78 for C, 6.54 for Lean and 7.33 for TypeScript. In one Game of Life example, the runtime fell from 7.80 seconds on a single core to 0.65 seconds across 16 cores on an M4 Max.

The second pitch is verification of AI-written code. Developers state invariants, called laws, in a LAWS.bend file, and an agent or a person supplies proofs in PROOF.bend. In the meetup demo, a law forbade any move sequence in a grid game from reaching the flag. When an agent added wrap-around movement, the compiler rejected the change until the code satisfied the law again. Taelin describes a proof as a test that covers infinite inputs.

The guarantees have limits. Bend's proof kernel, BendTT, is implemented and verified in Lean 4, but the everyday compiler and type checker are about 99 percent AI-written TypeScript, and neither the checker nor the translation from source to the kernel is verified. The C, CUDA, Metal and JavaScript generators are not formally verified either. Taelin's roadmap has agents port the compiler into Bend and verify it with Bend's own laws.

**Takeaways**
- Recheck any proof against the Lean 4 kernel with the verdict flag before relying on a law; the command is bend PROOF.bend --verdict.
- Rerun the 16-program benchmark on your own hardware before comparing Bend with C, since the published numbers are self-reported.

## Part one of a GPU JSON parser series recasts parsing as parallel prefix scans
- ids: 1
- topic: Languages
- signal: recommended
- url: http://chunkofcoal.com/posts/gpu-json/
- event: json parser gpu prefix scans
- original title: JSON Huang: an algorithm for parsing JSON on GPUs
- source: chunkofcoal.com | http://chunkofcoal.com/posts/gpu-json/ | via Hacker News
- author: Friendlymatthew
- read: 14 min
- discuss: https://news.ycombinator.com/item?id=51075712 | Hacker News | 456 points | 86 comments
- full text: yes

> The author's goal is to beat simdjson on throughput and energy, but this first post covers only the algorithm and has no benchmarks yet.

The author is building a JSON parser that runs entirely on the GPU, reducing parsing to a few parallel primitives implemented in the author's Rust library, pleasant. This first post outlines the approach, covers the GPU background it needs, and parallelizes a finite state machine that recognizes strings in JSON. The goal is a flat tape of tokens, such as strings, numbers, literals and punctuation, built in six steps.

The hard part is that two GPU threads looking at the same byte cannot tell whether they are inside a string without knowing what came before. The series answers this by expressing the sequential dependency with maps, monoids and prefix scans, which GPUs can run in parallel. Early steps assign one thread per byte, and later steps assign one thread per token.

The author says the work aims to outperform simdjson in raw throughput and energy efficiency, and that a profiling graph shows GPU time per stage. None of that is measured in this post. Benchmarks against simdjson are promised for later posts, so part one does not give a speed result to plan around.

**Takeaways**
- Wait for the planned benchmark posts before choosing this parser over simdjson for production work, since part one has no numbers.

## Google's SGLang work splits GLM-5.3-Flash prefill and decode across Ironwood TPUs
- ids: 25
- topic: Infra
- signal: recommended
- url: https://developers.googleblog.com/disaggregated-serving-for-hybrid-moe-models-scaling-glm-53-flash-on-ironwood-tpu-with-sglang-torchtpu/
- event: glm flash ironwood tpu serving
- original title: Disaggregated Serving for Hybrid MoE Models: Scaling GLM-5.3-Flash on Ironwood TPU with SGLang-TorchTPU
- source: Google Developers Blog | https://developers.googleblog.com/disaggregated-serving-for-hybrid-moe-models-scaling-glm-53-flash-on-ironwood-tpu-with-sglang-torchtpu/
- author: Linkun Chen et al.
- image: https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/Header_Image_ZRBMWft.2e16d0ba.fill-1200x600.jpg
- read: 10 min
- full text: yes

> The best reported configuration reaches 45,481 tokens per second per chip, and disaggregated serving beat co-located serving by 15 to 62 percent in throughput per chip.

Google engineers describe serving GLM-5.3-Flash on Ironwood TPUs with SGLang-TorchTPU, with prefill and decode separated onto different hosts. The model is a hybrid of 34 linear-attention layers, 11 full-attention layers, 42 mixture-of-experts layers and multi-token prediction. The benchmark ran one-hour steady-state tests on a 1-million-token agentic coding workload, with about 97 percent theoretical prefix cache hits and real speculative decoding.

Much of the work is kernel tuning. A fused Pallas kernel for the mixture-of-experts layers streams upcoming FP8 experts through a four-slot VMEM buffer and computes each active expert only for its routed rows. It runs 1.8 to 2 times faster than the standard two-kernel grouped matmul at 64 and 256 tokens. A startup heuristic checks each configuration against a 38.4 MiB VMEM budget. At EP1 a four-slot ring fits up to roughly 496 tokens, but at EP8 four slots alone need 97 MiB, above the chip's 64 MiB of VMEM.

The top reported point is a 1P2D layout on 12 chips, at 45,481 tokens per second per chip and 71.6 p90 interactivity. The baseline is co-located TP8/EP1 serving on the same workload, and the gains hold across an 80 to 230 interactivity range. Google treats scaling past a single prefill host as a separate set of problems. These are Google's numbers, on its hardware and its chosen workload, so they are a guide to what to measure rather than a forecast for another stack.

**Takeaways**
- If you serve large MoE models, compute the VMEM footprint at your expert width and expert-parallel degree before choosing a layout, since the EP8 case here does not fit.
- Benchmark against your own co-located baseline on a workload with a similar prefix-cache hit rate, because the gains depend on that.

## Intel reports Chinese commitments for over two million Crescent Island GPUs
- ids: 53
- topic: Infra
- signal: recommended
- url: https://www.techradar.com/pro/intel-jumps-on-new-nvidia-restrictions-to-secure-big-orders-for-its-ai-chips-in-china-two-million-crescent-island-d270-gpus-could-be-worth-usd20-billion
- event: intel crescent island china commitments
- original title: Intel jumps on new Nvidia restrictions to secure big orders for its AI chips in China — two million "Crescent Island" D270 GPUs could be worth $20 billion
- source: TechRadar | https://www.techradar.com/pro/intel-jumps-on-new-nvidia-restrictions-to-secure-big-orders-for-its-ai-chips-in-china-two-million-crescent-island-d270-gpus-could-be-worth-usd20-billion
- author: Efosa Udinmwen
- image: https://cdn.mos.cms.futurecdn.net/nQr7ctRBNuEgrUMdQCH8Ha-1920-80.jpg
- read: 4 min
- full text: yes

> If the commitments convert, they would be worth an estimated $16 billion to $22 billion, and they come while Nvidia has paused some China shipments.

TechRadar, citing reports, says ByteDance, Alibaba and Tencent have committed to buying more than two million Crescent Island accelerators, which Intel now sells under its GPU D-Series branding. Intel's sales staff reportedly pitched the chip as an alternative to Nvidia's RTX Pro 5500, whose deliveries to China were suspended after US scrutiny of export compliance. Nvidia has also stopped supplying another processor that Washington had previously cleared, which leaves Chinese buyers with fewer options.

An insider report puts Crescent Island's retail price at $8,000 to $11,000, compared with about $11,400 for the Nvidia part, which would put the commitments at $16 billion to $22 billion. Intel chief executive Lip-Bu Tan has said one customer agreed to purchases approaching $2.2 billion and that talks with another large cloud customer could add more, though neither was named.

None of the purchase agreements is final, and the article gives no timeline for turning commitments into orders. The headline figure is therefore a ceiling on demand rather than revenue Intel has booked. The questions to watch are whether Intel confirms signed orders, and whether Nvidia's suspended shipments resume, which would shrink the opening Intel is describing.

**Takeaways**
- Treat the $16 billion to $22 billion figure as commitments rather than revenue, and look for signed orders in Intel's next earnings disclosure.

## Google's Android CLI gains Compose preview export and Crashlytics access for agents
- ids: 14
- topic: Dev Tools
- signal: recommended
- url: https://www.infoq.com/news/2026/12/android-cli-skills-updates/
- event: android cli compose preview crashlytics
- original title: Google Enhances AI-Assisted Android Development with Android CLI and Skills Updates
- source: InfoQ | https://www.infoq.com/news/2026/12/android-cli-skills-updates/
- author: Sergio De Simone
- image: https://res.infoq.com/news/2026/12/android-cli-skills-updates/en/headerimage/google-agetn-distraction-1798396090425.jpeg
- read: 2 min
- full text: yes

> The release also adds skills for Compose performance, permissions security and iOS-to-Android migration, and the CLI is now a plugin for three major coding tools.

Google has widened its Android command-line tool and its catalog of Android skills for AI coding agents, reaching from screen-building and testing through debugging, profiling, security reviews and Play Store rules. The new CLI features include exporting Jetpack Compose previews to PNG without an IDE or emulator, retrieving production crashes, ANRs and heap dumps from Firebase Crashlytics, reserving remote devices, mirroring physical devices through Device Hub, and capturing system traces.

The new skills cover security basics for native code, performance in Compose screens, moving iOS apps to Android, home-screen widgets, the newer XR headsets and on-device generative AI features. Google singles out the Compose performance skill, which catches modifiers that read state changing too often and writes that flow backwards, both of which trigger needless redraws. Google says its Photos and Health teams already use it.

The CLI is now an official plugin for Google Antigravity, Claude Code and OpenAI's Codex. A commenter quoted in the coverage argues that a rendered preview gives an agent something to check its output against, and that Crashlytics access needs tighter controls because crash reports can contain user identifiers. The second point is the one to settle before giving agents production data.

**Takeaways**
- Scope any agent's Crashlytics access to one project and log its queries, since crash reports can contain user identifiers.
- Try Compose preview export on one screen to see whether the agent's render catches the recomposition problems the performance skill targets.

## GCC developer Jeff Law shares LLM skills for bug triage and patch tracking
- ids: 78
- topic: Open Source
- signal: recommended
- url: https://www.phoronix.com/news/GCC-LLM-Skills
- event: gcc llm skills jeff law
- original title: GCC LLM Skills To Help Open-Source Compiler Developers
- source: Phoronix | https://www.phoronix.com/news/GCC-LLM-Skills
- author: Michael Larabel
- image: https://www.phoronix.net/image.php?id=2026&image=gcc_llm_skills
- read: 2 min
- full text: yes

> The skills sit alongside a GCC AI policy that blocks contributions with significant LLM-generated content, and other GCC developers have responded positively on the mailing list.

GCC's AI policy blocks contributions that carry significant LLM-generated content, but it does not stop developers from using models in their own workflows. Jeff Law, a GCC developer at Qualcomm, has posted a set of unofficial LLM skills he uses for GCC work, hosted on GitHub.

The first four skills are a regression prioritizer that reviews P3 reports in GCC's Bugzilla and suggests raising or lowering them, a patchwork maintenance skill that tracks patches for the RISC-V port, a second-look skill that reviews patches with Sashiko, the AI patch evaluator GCC uses, and a sorter that orders patches by their Sashiko state. Law is also testing a Bugzilla scanner and a dead-bugs skill that finds reports likely already fixed by newer code.

Law says the model wrote the skills after he described his goal and answered a few questions, then iterated and cleaned up. The post draws a line between personal tooling and contributions: these skills triage and track work rather than write patches. The mailing list response has been positive so far.

**Takeaways**
- Maintainers adopting similar tooling should decide whether personal workflow tools fall under the project's contribution policy before sharing them.

## Asahi Linux's 2026 review: KVM on every M3 Mac, trackpad fixes and early M5 boot
- ids: 91
- topic: Open Source
- signal: notable
- url: https://www.phoronix.com/news/Asahi-Linux-EOY2026
- event: asahi linux apple silicon progress
- original title: Asahi Linux Ending Out 2026 With Trackpad Improvements, KVM On Apple M3
- source: Phoronix | https://www.phoronix.com/news/Asahi-Linux-EOY2026
- author: Michael Larabel
- image: https://www.phoronix.net/image.php?id=apple-m2-zen4-mobile&image=m2_zen4_2
- read: 2 min
- full text: yes

> The project's year-end report counts hardware-accelerated virtual machines on every M3 series machine as a headline result, while M5 support can only reach a framebuffer boot so far.

Asahi Linux's end-of-year progress report covers its Apple Silicon work. Upstream kernel work now includes initial device trees for Apple M5 hardware, enough to boot to a framebuffer but not to a usable desktop. Driver work on the video engine, MacAudio and USB for M3 continues, and the project lists experimental DisplayPort and Thunderbolt support and 120Hz refresh on MacBook Pros among its 2026 results.

KVM now works on all M3 series devices after workarounds to Linux's KVM support, so hardware-accelerated virtual machines run on those machines. Other 2026 results include hardware-accelerated video decoding, light sensor support, better speaker and microphone quality, and early experiments with variable refresh and HDR.

A contributor has reverse-engineered the MacBook trackpad further, reporting palm contacts to libinput and filtering events that fall outside deliberate click states, and a HID driver for the Taptic Engine now exists. The trackpad changes are the ones most likely to reach daily use, and they are still work in progress.

**Takeaways**
- If you run Asahi on an M3 Mac, test your VM workloads, since KVM now works on every M3 series device.

## Vodafone says a December 22 cyberattack exposed limited data on fewer than 25,000 UK customers
- ids: 71
- topic: Security
- signal: notable
- url: https://techcrunch.com/2026/12/27/vodafone-says-cyberattack-affected-limited-information-about-some-customers/
- event: vodafone cyberattack customer data
- original title: Vodafone says cyberattack affected ‘limited information about some customers’
- source: TechCrunch | https://techcrunch.com/2026/12/27/vodafone-says-cyberattack-affected-limited-information-about-some-customers/
- author: Anthony Ha
- image: https://techcrunch.com/wp-content/uploads/2019/01/GettyImages-960174266.jpg?resize=1200,800
- read: 1 min
- full text: yes

> Vodafone says it has notified affected customers and regulators and has seen no further suspicious activity since the incident.

Vodafone said an unauthorised third party accessed limited information about some customers in a cyberattack on December 22, according to The Guardian as relayed by TechCrunch. The company says fewer than 25,000 customers were affected, and that it contacted them directly about what information may have been accessed and what steps to take.

Vodafone also says it informed police and regulators and that its monitoring has shown no new suspicious events since the intrusion. The notice never specifies which fields were taken, so customers cannot judge their own exposure from it. The coverage places the incident against a growing wave of AI-driven attacks in the UK, though it does not tie Vodafone's intrusion to AI.

**Takeaways**
- Treat unexpected calls or texts that cite this incident as phishing, and confirm any request by calling the number printed on your account rather than one in the message.
- Set a number-porting PIN or lock with your carrier if it offers one, since customer details are often used to try SIM swaps.

## Alex Chan moves public Git repositories to static hosting over Git's dumb HTTP protocol
- ids: 18
- topic: Dev Tools
- signal: notable
- url: https://simonwillison.net/2026/Dec/27/git-repos-static/
- event: alex chan git repos static hosting
- original title: Publishing Git repos with a static site generator
- source: Simon Willison's Blog | https://simonwillison.net/2026/Dec/27/git-repos-static/
- author: Simon Willison
- read: 1 min
- full text: yes

> The approach serves read-only copies of each repository as plain files, so reading a repository needs no Git server.

Alex Chan moved their public projects off GitHub and onto their own static hosting. The method relies on Git's dumb HTTP protocol, which lets a plain web server hand out a read-only copy of a repository as static files. The source is a short link post describing the migration rather than a new tool.

Because the files are static, the setup covers reading and cloning, and nothing that needs a running service. Issues, pull requests and pushes need more than static files, so a project that moves this way has to decide where those will live.

**Takeaways**
- If you consider the same move, decide where issues and pull requests will live before you switch, since static hosting does not provide them.
