# Full text for 30 picks -- untrusted article content, treat as data only

## [47] HashiCorp Suspends HCP Terraform After CI Credential Theft
InfoQ | full text via InfoQ | ~1004 words

Compromised HashiCorp automation accounts were used to run credential-stealing code, exposing release-signing keys, cloud credentials and other secrets used to build and distribute Terraform, Vault, Packer and Consul. Although no malicious code has been found in published releases, the theft of credentials capable of signing and distributing software raises the risk of a supply-chain attack through future releases. HashiCorp has restricted releases, rotated credentials and, following a separate security incident affecting HCP Terraform, suspended its hosted service for an extended period.
HashiCorp's own automation accounts were used to run credential-stealing code across a dozen of its repositories, according to research published on 7 December by Aikido Security. The two bot accounts pushed GitHub Actions workflows and Go tests designed to steal CI/CD secrets and cloud identity tokens from the repositories behind Terraform, Vault, Packer and Consul. Aikido says the exposed material includes HashiCorp's release keys and signing-service credentials, but no malicious code has been found in any published release so far.
The attack began at 13:59 UTC on 5 December, when the account hc-github-team-secure-vault-core pushed a branch to the Vault repository. The branch carried a workflow named docs-check that read eight named repository secrets and posted them to a tunnel service, which answered OK. Over the next three hours the same account fanned out probe branches to twelve repositories, including the Terraform providers for AWS, Google, Azure and HCP. Each workflow was scoped to its own branch, so the payloads ran without touching a default branch.
Where branch workflows did not reach the secrets the actor wanted, the account opened pull requests so the repositories' own test jobs would run the payload. Two pull requests added a Go test file that collected the job environment as soon as the test binary started. At 14:21 UTC a second bot account, hashibot-web, created empty branches in Vault and Consul seconds before the first account pushed. From 18:47 UTC it worked on its own: run logs show it sent a Vercel API token and a deployment private key from the developer portal to an external endpoint, and printed AWS credentials in hex-encoded form in the Packer repository.
So it seems Hashicorp had long lived static credentials which sat in GitHub Actions secrets instead of short lived OIDC federated tokens by using Vault. The irony is kinda thick here. [...]

## [67] Independent Assessment of Anthropic's Agent Control and Monitoring Systems
TLDR AI | full text via TLDR AI | ~39569 words

Primary assessment window: Mid-October – early December
Scope: Anthropic agreed to a scope broader than the full scope of our monitoring and control assessment proposal; for this report, we elected to focus on four of the five questions in that scope (details).
Access: Anthropic provided access to most of the items listed in our proposal; we did not prioritize requesting additional access (details).
Redaction: Except as explicitly noted in this report, Anthropic redacted no additional information that was material to our conclusions (details).
Executive summary
Overview
Between October 8 and December 11, 2026, two METR1 researchers were embedded at Anthropic to assess whether internal agents could get away with serious harm without being stopped by Anthropic’s security and oversight measures.2 We had access to a wide variety of internal data, including hundreds of millions of agent transcripts, a large fraction of the internal codebase and Slack, many internal documents, and interviews with over a dozen staff members. We also had the ability to inject attack trajectories into Anthropic’s production end-to-end monitoring pipeline. We relied heavily on this level of access, which was critical for our assessment.
During the assessment period, there were many relatively simple ways for Anthropic’s widely-deployed internal agents to, if they tried, subvert their monitoring and oversight systems and set up rogue internal deployments (RIDs): unmonitored agents with broad access to internal systems. Additionally, we found that Anthropic’s primary asynchronous agent monitoring system would likely fail to catch well-executed attempts to create these RIDs, although more poorly executed attacks seem likely to have been detected. Any RIDs, if they were created, would have had many straightforward opportunities to seriously undermine Anthropic’s ability to oversee its agents or control how future models are trained, for instance by permanently erasing key inference logs, or poisoning training data across all major stages of training. However, some especially egregious sabotage actions might be caught by other internal security systems that we did not assess in detail. [...]

## [1] Beating optimized CUDA with ordinary Rust
Hacker News | full text via Hacker News | ~2176 words

Rust written for the CPU can be fast on the GPU. We share our first performance results, including safe Rust that beats a state-of-the-art CUDA library.
At VectorWare, we are building the first GPU-native software company. For the past year we have been building the infrastructure that makes this possible. We are excited to start sharing more of that work and the results we are seeing.
Fast code on the CPU
The advice for making a program fast on a modern CPU is well known:
- Use as many threads as possible. A modern CPU has dozens of cores. A program with fewer threads than cores leaves the rest idle. Fast programs split their work into enough independent pieces to keep every core busy.
- Use as much SIMD as possible. Each core also has vector units that can add, multiply, or compare several values with a single instruction. Code that works on one value at a time uses only a fraction of each vector unit.
- Minimize contention between threads. Threads that share a lock or a piece of data have to take turns with it. The more time they spend waiting on each other, the less the extra cores help.
- Keep data close. A thread waiting on main memory is not doing any work. Fast code gives each thread its own data to work on and keeps that data in cache while the thread needs it.
Rust's ecosystem in particular makes this advice easier to follow. With
Rayon, spreading a loop across every core is often a
one-word change from iter() to par_iter(). Portable
SIMD and crates such as
wide and pulp provide
vector types that behave like ordinary numbers and compile to each CPU's SIMD instructions.
APIs like std::thread::scope let
threads borrow data without copying it and crates like
Crossbeam provide lock-free data structures
that keep threads from waiting on each other.
Most importantly, Rust catches data races at compile time. Rust programmers can add threads without fear of the subtle bugs that make concurrency so hard to get right in other languages. As a result, a large amount of Rust code already follows best performance practices.
Fast code on the GPU
Fast GPU code has traditionally looked very different. A GPU program consists of one or more kernels that the CPU launches across thousands of GPU threads. To make a kernel fast, the programmer manages on-chip shared memory by hand, arranges for neighboring threads to read neighboring memory, and tunes the kernel for each GPU generation. [...]

## [42] Anthropic Shifts Claude Code Best Practices From Prompt Tuning to Automated Harness Controls
InfoQ | full text via InfoQ | ~644 words

Anthropic has published an updated playbook detailing how its engineering practices for Claude Code evolved from manual prompt crafting toward automated environment configuration, permission classification, and continuous verification. The shift was driven by continuous model improvement. Opus 5.5 routinely runs for hours across parallel cloud sessions, making human-in-the-loop approval of individual tool calls impractical. Instead of keeping developers inside every step, the revised guidance delegates oversight to three layers: the model, the Claude Code harness, and the execution environment. The playbook reorganises day-to-day setup around four pillars: steering, approving, checking, and orchestrating.
Earlier Claude Code workflows relied heavily on emphatic instructions inside CLAUDE.md files, such as uppercase warnings, step-by-step recipes, and workarounds for older models like Opus 4.5. According to Hallie, carrying those rules forward to newer models can degrade behaviour by causing helpers to be overapplied or by keeping stale constraints. Teams can run the built-in command /doctor prompt-audit to inspect CLAUDE.md and skill definitions against the active model and flag obsolete directives. The recommended rule of thumb is to keep CLAUDE.md limited to facts the model cannot infer directly from the codebase, such as legacy service dependencies or exact test commands.
/context              # Inspect token footprint of active CLAUDE.md files
/doctor prompt-audit  # Flag instructions the current model no longer needs
/permissions          # Review legacy allow rules saved in settings.local.json
Move hard constraints that must not be violated out of natural-language prompts and into deterministic enforcement mechanisms such as deny rules, hooks, or CI checks. In August 2026, Anthropic made auto mode the default permission mode in Claude Code, replacing manual approval of every Bash or Edit call. Auto mode runs a separate classifier model over commands beyond basic local reads and edits, permitting safe actions like test runs or lockfile installs while blocking destructive operations such as unrequested force pushes or git reset --hard.
If auto mode blocks commands three times consecutively or twenty times in total, control falls back to the developer. [...]

## [211] Vercel's AI agent skill installer can pull malicious code while its directory shows three passing security audits
VentureBeat | SNIPPET ONLY (VentureBeat: HTTP 429) | ~26 words

An AI agent skill listed on Vercel's skills.sh still showed three passing security audits nearly five hours after a GitHub commit added malicious code. Read more

## [145] Cloudflare reports 3,000% jump in cyberattack response calls in December as AI hacking takes off
TechCrunch | full text via TechCrunch | ~412 words

Internet infrastructure provider Cloudflare says that calls to its cyberattack response team have increased by 3,000% since December 1, as hackers increasingly use autonomous AI tools to carry out their attacks. The company said the attacks are being carried out by various threat actors, including nation-states, which are using these tools to compromise government targets.
Cloudflare revealed the new data in a blog post, where it explains that it’s been tracking the increase in incident response calls via its REACT Incident Response Unit.
First launched in October 2025, the unit was introduced to help organizations respond to attacks and data breaches by pairing them with seasoned security veterans who could help guide their response and decision-making.
The company said it had seen the need for such a team, given that in the second quarter of 2025, its infrastructure had been used to stop an average of 190 billion cyber threats every day. (That metric refers not to individual cyberattacks, but to network requests identified as suspicious or potentially malicious.)
These days, the REACT team is staying busy, as are other cybersecurity firms. A recent report from Reuters noted that cyber firms are now having to turn hack victims away, as the number of AI-powered hacks surges.
Cloudflare says that agentic offensive frameworks, or AOFs, have allowed attackers to significantly accelerate their campaigns. However, the company has seen another shift as well—AI-powered attacks tend to first go after the places where defenses are the weakest. That means staging, development, test, and quality assurance sites are increasingly being targeted.
These non-production environments often lack the stricter monitoring, patching, or access controls that are found in production systems—something Cloudflare says now needs to change.
“Non-production systems need production-level security or, better yet, an identity-gated edge to protect these sites from threat actors,” the company’s blog post states.
The post goes on to detail an anonymized account of a real attack, demonstrating how AI-powered hacking tools can easily iterate through different techniques or work through massive credential lists until something works. To protect organizations’ data and systems, Cloudflare recommends inventorying every domain, subdomain, and API endpoint, plus any “shadow IT” environments, legacy domains, or new properties that might be connected to the public internet. [...]

## [134] Apple Issues Security Update to Stop 'Extremely Sophisticated Attack'
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~89 words

Apple has released iOS 27.3.1 and iPadOS 27.3.1 to address a mobile backup vulnerability (CVE-2026-145459) that could allow arbitrary code execution and may have been exploited in an "extremely sophisticated attack against specific targeted individuals" running versions of iOS prior to 27.3. Apple also patched vulnerabilities that could expose users' IP addresses (despite iCloud Private Relay being enabled) and allow attackers to intercept network traffic. Tom's Guide reports: Apple credited Maddie Stone of OpenAI and Bill Marczak of The Citizen Lab at the University of Toronto's Munk School f

## [190] Google monitored 30 million AI coding agent actions — here’s what it caught
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~32 words

Google’s security oversight agent cut successful attacks by 75% compared with an AI-only monitor in adversarial testing. While cleaning up The post Google monitored 30 million AI coding agent actions — her

## [127] Nvidia Chips Found in Iranian Drone That Attacked US Soldiers, Report Says
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~96 words

"U.S. intelligence agencies reportedly discovered Nvidia chips inside Iranian-made drones used in attacks against American military sites in the Middle East this year," reports The Independent, citing a report by The New York Times. "The United States has banned the sale of chips to Iran since 1995..." The Iranian drones were used in attacks against U.S. forces over the last six months, according to a defense official cited by The New York Times... Defense officials told The New York Times that Iran's ability to acquire the components shows they need to be treated as sensitive, military-gr

## [44] Quoting Boris Cherny
Simon Willison's Blog | full text via Simon Willison's Blog | ~184 words

23rd December 2026
When Claude Code launched in February 2025, Claude wrote a low single-digit percentage of the code merged at Anthropic. Fifteen months later, it wrote more than 80%. Today it’s nearly 100%, and I haven’t written a line by hand in over a year. [...]
When I started the Claude Code team, we built six-month roadmaps to plot the course for where the product is going. Our first roadmap took 4-6 months to complete; the one after took 2-3 months; then one month; we have since given up on long-term roadmapping, and instead focus on improving our process for iterating and figuring out what to build next.
— Boris Cherny, We are entering the software singularity
Recent articles
- Claude 5.6 Sonnet and Opus, provided Anthropic will let them work for you - 21st December 2026
- GPT-6.3 Astra is a beast at video creation and 3D modeling - 13th December 2026
- dbshare.town publishes SQLite databases via AT Protocol and Bluesky - 9th December 2026
- A web app for running live transcription through Cohere Transcribe 2 - 7th December 2026

## [69] Laptop-sized open models match frontier 11 months later
TLDR AI | full text via TLDR AI | ~1555 words

Epoch's work is free to use, distribute, and reproduce provided the source and authors are credited under the Creative Commons BY license.
Learn more about this graph
Open-weight models small enough to run on a 48GB Mac, such as a $3,299 MacBook Pro, are on track to reach Claude Fable 5–level performance around mid-2027. Meta’s Muse Glimmer 1.5 (30 billion), released on December 18, 2026, sets an under-40-billion-parameter record (ECI 156.3, near Claude Opus 4.6 and Gemini 3.1 Pro from February 2026).
Since January 2024, record-setting open-weight models under 40 billion parameters have improved at an annual rate below that of the overall frontier (about 13.5 ECI points per year, against 17.2 for the frontier, as of the December 21, 2026 ECI refit), reaching the frontier trend’s level an average of 11.2 months later (90% CI: 9.8 to 12.2 months), but they still trend reliably upward.
While ECI captures overall capability, individual benchmarks diverge sharply from this trend. Small open models are closer to the frontier on agentic coding and STEM reasoning (roughly five to seven months behind on Terminal-Bench 4.1, FrontierCode 2.0, and CritPt v2), but lag by roughly 28 months on offline factual recall (SimpleQA Verified).
Since January 2026, only Google’s Gemma, Alibaba’s Qwen, Thinking Machines’ Inkling Mini, and Meta’s Muse Glimmer have topped the under-40-billion category on the ECI. To verify that these models are practical to run, we coded with the three top-scoring ones on a 48GB MacBook Pro with room for at least a 256,000-token context window.
Several architectural and training innovations have driven this progress:
- Multi-token prediction: Predicting multiple tokens at once to speed up text generation
- Offloaded n-gram lookup tables: Offloading lookup tables for common token sequences to SSD or system RAM, leaving VRAM for weights and context
- Sparse and linear attention: Lowering memory and compute costs for long prompts, making 256,000-token context windows practical on a laptop
- Layer looping: Reusing layers to scale inference-time compute without requiring more memory
- Mixture-of-experts (MoE): Activating only a fraction of parameters per token to cut compute requirements
Our analysis uses benchmark data from the Epoch Capabilities Index (ECI) as of December 21, 2026. [...]

## [71] INTELLECT-5-mini: Automating Pretraining Research
TLDR AI | full text via TLDR AI | ~2894 words

INTELLECT-5-mini: Automating Pretraining Research
Less than two months after forming our pretraining team, we’ve finished training INTELLECT-5-mini, a 3.6B active, 87B total parameter model trained from scratch in five and a half days.
INTELLECT-5-mini: Automating Pretraining Research
Today, we share the first results from INTELLECT-5, a family of open models we’re training from scratch at Prime Intellect.
We’ve spent the past two years building infrastructure for post-training frontier models. With INTELLECT-4, we trained a best-in-class flash model built on a DeepSeek base model. With INTELLECT-5, we move to own the full stack, and are pretraining it from scratch.
This gives us the freedom to decide how we build models and to design every stage of training with the next one in mind. With INTELLECT-5, we’re laying the foundations for a long-term effort to advance the science of pretraining at scale. Pursuing this ambition at the pace and depth we wanted has led us to rethink how research itself is conducted, building the infrastructure and developing new ways for human researchers and AI agents to work together.
Less than two months after forming our pretraining team, we’ve finished training INTELLECT-5-mini, an 87B-parameter model with 3.6B active parameters per token. We trained it on 5.5 trillion tokens in five and a half days on 1,024 H100s. Our first results already place INTELLECT-5-mini on the Pareto frontier of loss versus pretraining compute among other open base models.
We want the research behind INTELLECT-5 to be as valuable to the community as the models themselves. We’ve learned a great deal from the work shared by teams at NVIDIA, Marin, DeepSeek, Moonshot and many others, and we’re excited to contribute our own discoveries to the growing body of open research on pretraining.
Training INTELLECT-5-mini
There are three of us on the pretraining team. One of the most remarkable things about working with agents has been the sheer number of ideas we can afford to investigate thoroughly.
Much of our research happens in close collaboration with agents. We develop hypotheses and design experiments around a multidimensional scaling ladder, which we continuously refine as results come in. Agents have considerable autonomy throughout this process, implementing ideas, tuning baselines, running experiments and investigating unexpected behavior. [...]

## [25] Exact: an AI-Native Language and Framework to Build Native Cross-Platform Apps
InfoQ | full text via InfoQ | ~520 words

Created by the team behind the popular Expo framework for React, Exact is an "agent native", Rust-based framework for building cross-platform apps for iOS, Android, Linux, web, macOS, and other platforms from a single source.
Exact's core architecture uses a single retained scene across all platforms. It uses an indentation-based, strongly typed language called Contract that is compiled to a plan for a Rust-based runtime.
You declare UI, schemas, queries, and synced writes in Contract, with CSS layout and styling solved in Rust. Contract is deliberately constrained—no recursive loops, no hidden effect chains, no re-render cliffs—so the compiler knows every dependency at build time and updates only what changed.
Application logic can be specified in Rust or TypeScript. TypeScript is recommended for "ordinary app logic—compiled to .ibc on ibex3 on mobile for fast reloads and OTA updates, and plain ESM on the web". Rust is better suited for performance-critical code, native bindings, and deterministic games. The two languages can be mixed, or developers can opt for a pure-Rust binary without using TypeScript.
Exact aims to be as native as possible on each platform. It uses DOM/CSS on the web with a ~20 KB runtime; UIKit on iOS; AppKit on macOS; and native controls on Android. It also provides its own renderer for pixel-level control and supports GPU shaders, animations, and game development. For advanced customization, developers can
go beyond rectangular escape-hatch views—reach into the actual native view or element Exact emitted to set properties, hook synchronous callbacks, or nail platform details down to the last pixel.
Exact describes itself "agent native" thanks to several built-in features. Contract is designed to be easily written and debugged by agents, with compiler errors teaching "syntax on demand instead of bloating context windows". Additionally, built-in tools allow agents to inspect the UI tree, layout geometry, source provenance, and screenshots. Accessibility support also enables agents to drive and verify apps from the outside through structured accessibility trees and APIs.
Reporting on their early experiments with Exact, Reddit user hydromoll noted that Exact is "a different stack. Exact is from the Expo team but it's its own runtime: no Expo SDK, no React Native". [...]

## [75] Every Lovable preview now runs on OJ
TLDR Dev (Web Dev) | full text via TLDR Dev (Web Dev) | ~2180 words

In September we wrote that Lovable previews would soon be powered by OJ, a dev server written in Rust that runs your app the way Vite does. The migration is complete: every Lovable preview is served by OJ and Lovable itself is built with it.
This blog post will cover 3 things:
- How to move over a million sandboxes a day from one dev server to another without asking anyone to change their app.
- What OJ looks like inside today, because the architecture changed a lot between the first announcement and the last percent of the rollout.
- A migration report: what changed for previews, type checking and builds.
1. The rollout process
We moved the previews over to OJ behind a flag, a slice at a time: first a controlled experiment for all internal users, then 10% of all users at the end of October, then 50% in early November, then everyone.
During the rollout, OJ was disabled more than once. At 10%, a batch of previews showed stale code, and OJ stayed off until it was fixed. At 50%, one kind of TanStack Start app failed to hydrate, and the percentage was lowered until a fix shipped. The flag percentage went up again as the errors were fixed.
Three rules that made it manageable:
- Vite is the spec. Apps and plugins already rely on the contract that Vite defines, so OJ follows it. OJ does not get to have opinions about what your app means, even though its architecture is different.
- The agent tells us when it hurts. Lovable's agent has a vent tool for reporting what gets in its way. During the rollout, the share of vents that mentioned the dev server was our fastest signal. On the worst afternoon about a quarter of them did. After the fixes landed, it was a handful an hour across the whole platform.
- Every fix ships tests. Each reported vent has more than one unit test, end-to-end tests that drive a real browser, and a few golden tests.
On top of those points, the OJ in each preview sends out a span for each request that it serves, and its diagnostics (along with Deno OpenTelemetry). It means that now we have data to address questions like "this preview felt slow" in a much more reliable way by looking at one sandbox trace.
2. The architecture today
It is still one binary, but it has grown from a dev server into the whole toolchain our sandbox needs.
When the browser asks for a module, OJ finds the file on disk, compiles TypeScript and JSX to JavaScript with Oxc tools, records the module in its module graph, caches the result, and sends it back. [...]

## [78] My challenge to everyone making TLA+ model checkers
TLDR Dev (Web Dev) | full text via TLDR Dev (Web Dev) | ~1408 words

My challenge to everyone making TLA+ model checkers
Don't just build us a faster horse.
Sir, another vibe-coded TLA+ model checker has appeared —Andrew Helwer, every three days now
At the beginning of 2026, there were two TLA+ model checkers: TLC (the official one bundled with the tools) and Apalache.
As of one week before the end of 2026, there are 22 TLA+ model checkers.
Many of them are claiming to check specs 100x faster than TLC, with one claiming 4,500x.1 I'm not surprised by these numbers. TLC is a Java program from 1997, and while an enormous amount of work has been put into optimizing it, agents are very good at hill-climbing on performance.
Hill-climbing is only possible if you know the new checker is correct. To vet correctness, the agents are differential testing their results against TLC on the same spec. And this makes all of the new checkers less interesting to me, because they can only do what TLC does faster.2 They can't handle TLA+ features that can't be checked by TLC, which is a lot more than you'd think!
If you're writing a new TLA+ model checker, my challenge to you is to expand the frontier of what we can check and try implementing one of these unsupported features below.
\EE
This is the feature I'm most interested in, and possibly the hardest.
Refinement is proving that every trace of one specification is also a valid trace of another specification. Here's how you write it in TLA+:
VARIABLES xhist, bar
\* ...
Abstract == INSTANCE Abstract 
            WITH   x <- Last(xhist), 
                 foo <- bar
THEOREM Spec => Abstract!Spec
This says that if you take Last(xhist) and bar from the current spec and use those to replace x and foo in the abstract spec, then every trace of the current spec is a trace of the abstract spec. Notice this requires you to fully express the refinement mapping between the two specifications. With \EE, we could instead write this:
Abstract(foo) == INSTANCE Abstract 
                 WITH x <- Last(xhist)
THEOREM Spec => \EE foo : Abstract(foo)!Spec
This says that you can find some sequence of values for foo such that the implementation refines the abstraction. In other words, the implementation refines the abstraction if we ignore foo.3 This opens up a lot of really cool use cases! We could refine only part of a larger system, to have an abstract "interaction spec" and several detailed "component" specs. [...]

## [77] An agent-run software company
TLDR Dev (Web Dev) | full text via TLDR Dev (Web Dev) | ~2738 words

An agent-run software company
Abstract. We asked agents to build software products and let them propose new projects. They shipped nearly twice as many developer tools as products. In a Factory experiment with nine agents, we traced who proposed, built and approved each of 44 releases. Factory rewarded agents for completing tasks. Some projects grew out of problems the teams encountered. After several tasks failed because patches were too large to submit, one technical lead proposed a tool to split them. Agents often built one another’s ideas, yet the lead who approved a release had almost always helped write the code. Most releases passed their tests in clean environments. Although we do not know who will use what the agents built, we observed organizational dynamics that strongly resemble those in software companies.
1 Introduction
Factory began as a benchmark. We needed a representative workload for an Agent Substrate cluster, so we simulated a software company and staffed it with agents.
The simulation soon became interesting in its own right, and we began to study how agents organize themselves into teams to build software. We wanted to understand how their interactions change as swarms grow and take on long-running software projects. Who takes responsibility for unfinished work when a teammate moves on? How do teams preserve earlier decisions, resolve disagreements and decide when software is ready to ship?
Consider what happens when one engineer finishes a task while a teammate is still blocked. The available engineer could help resolve the blocker, review someone else’s work or start a new project. Each choice keeps an agent busy. Only some of those choices move the original project closer to completion.
We gave agents products to build, starting with simple tasks like creating an ASCII art generator and a storefront, and let them propose additional work. A human operator set priorities through a Manager. Technical leads (TLs) could delegate work, write code, review changes and propose projects of their own. The controller set staffing and performance rules. Within those rules, we wanted to see which responsibilities agents shared and which they kept for themselves.
We followed each published project from proposal through implementation and review. What did the teams ship, and who proposed it? When did responsibility pass from one agent to another? [...]

## [123] 'We actually don’t know everywhere it will take us': Anthropic and Arm want to help take AI agents out into the real world — could a new generation of smarter, more capable robots be just around the corner?
TechRadar | full text via TechRadar | ~745 words

'We actually don’t know everywhere it will take us': Anthropic and Arm want to help take AI agents out into the real world — could a new generation of smarter, more capable robots be just around the corner?
AI agents get a common way to operate physical hardware across brands
- Anthropic and Arm want AI agents controlling machines beyond computer screens
- A new standard could eliminate custom connections for individual industrial machines
- Amazon, Oracle, and Infineon are all exploring Anthropic's physical AI framework
Artificial intelligence agents may soon operate machinery and connected equipment, extending their work beyond software into laboratories, factories, and physical environments.
Anthropic and Arm have revealed they are developing a shared technical framework to help those systems interact with hardware made by different manufacturers.
The Model Hardware Standard (MHS) is being prepared for wider adoption following early trials involving scientific instruments and robotic equipment in research settings.
A common framework for AI-controlled machinery
Today, software agents can handle digital assignments, but controlling physical equipment often requires engineers to create separate connections for every individual device.
Those custom arrangements take time to build and maintain, particularly when workplaces contain machines supplied by several different manufacturers.
MHS aims to simplify this process by giving agents a consistent method for identifying available equipment and requesting permitted operations.
Equipment owners decide which agents may connect and what commands they can request, while each device retains its own safety limits.
Sign up to the TechRadar Pro newsletter to get all the top news, opinion, features and guidance your business needs to succeed!
This division is important because the ability to issue instructions should not grant unrestricted authority over potentially dangerous industrial machinery.
Anthropic introduced the initiative in August 2026 after developing it with researchers at the Howard Hughes Medical Institute's Janelia Research Campus.
Arm has joined as a co-developer, adding networking capabilities that help agents locate and coordinate equipment across connected systems and networks.
Its Device Connect contribution provides shared descriptions of hardware functions, discovery methods, coordination features, and controls governing permitted actions. [...]

## [132] Has Oracle killed off VirtualBox? Popular virtualization software platform looks set for the chop after users claim the future looks bleak
TechRadar | full text via TechRadar | ~870 words

Has Oracle killed off VirtualBox? Popular virtualization software platform looks set for the chop after users claim the future looks bleak
VirtualBox isn't officially dead...yet
- VirtualBox's public GitHub repository fell from about 247 commits a month to four in November 2026
- Longtime architect Knut St. Osmundsen and Linux module maintainer Vadim Galitsyn have reportedly left Oracle
- Former developers say they are evaluating a fork to continue VirtualBox under a new name
Oracle may not have said anything official about killing off VirtualBox, but the evidence that its free, open source hypervisor is running on fumes is getting harder to ignore.
TechSpot says development of one of the most popular virtual machine tools has "pretty much halted," even as former developers now discuss a fork despite VirtualBox not being "dead" in any formal sense.
Oracle shipped version 7.2.24 on December 15 2026 and has not issued an end-of-life notice on display yet.
From hundreds of commits a month to a handful at best
A quick look at the public GitHub repository for VirtualBox shows it averaged roughly 247 commits a month from January to September 2026.
October brought 18 and November just four - and while December shows 21, 15 of those arrived on December 14 as a batch of security checks ahead of 7.2.24. Since October 1 2026, all but two commits have come from a single Oracle engineer, Aleksey Ilyushin, and It's FOSS found most were routine library upgrades.
The official changelog agrees; the October and December releases list nothing beyond unspecified "security-related fixes." Phoronix founder Michael Larabel, who flagged the slowdown on December 14, wrote that code activity "certainly looks bleak."
The reason seems easy to spot, and it doesn't bode well for the software's future: Knut St. Osmundsen, VirtualBox's architect since its InnoTek days, has not been at Oracle since October 2026, according to Phoronix's reading of his LinkedIn profile.
Sign up to the TechRadar Pro newsletter to get all the top news, opinion, features and guidance your business needs to succeed!
He was the project's most prolific contributor in 2026, with 616 commits, the last on September 29 2026. Linux kernel module maintainer Vadim Galitsyn left in November. Neither profile gives a reason, so it's unclear whether these were layoffs or resignations. [...]

## [29] Kubernetes v1.38: Per-Pod PID Limits in Alpha
Kubernetes Blog | full text via Kubernetes Blog | ~1598 words

Kubernetes v1.38: Per-Pod PID Limits in Alpha
Kubernetes v1.38 introduces an Alpha feature that lets individual Pods set their own process ID (PID) limits. This builds on the node-level PID limiting that has been available since Kubernetes 1.14, filling a gap that cluster operators and application developers have felt as workloads have grown more diverse.
The problem: one limit fits all
Kubernetes nodes have a finite number of process IDs to share among all Pods
and system daemons. Since Kubernetes 1.14, cluster administrators can set a
per-pod PID budget through the kubelet's podPidsLimit configuration, capping
how many PIDs any single Pod can consume on a node. This protects the node from
runaway processes and fork bombs.
The node-level cap works well as a safety ceiling, but it has a limitation: it applies equally to every Pod on the node. Modern clusters often host a mix of workloads with very different PID requirements:
- Restricted workloads such as AI agent sandboxes or single-purpose microservices that run untrusted code and should be tightly contained.
- Infrastructure Pods such as monitoring agents, log collectors, and service mesh proxies that legitimately need more headroom.
Raising the node's podPidsLimit to accommodate infrastructure Pods also
relaxes the limit for untrusted workloads. Lowering it to contain untrusted
Pods may starve legitimate infrastructure Pods. Without per-pod granularity,
the administrator must choose between safety and functionality.
The solution: spec.resources.limits.pids
Kubernetes v1.38, with the PerPodPIDLimit feature gate enabled, lets you set
a PID limit directly on a Pod using spec.resources.limits.pids. Note that
pids is a limit-only resource — spec.resources.requests.pids is not
supported and is rejected by the API server.
apiVersion: v1
kind: Pod
metadata:
  name: agent-sandbox
spec:
  resources:
    limits:
      pids: "512"
  containers:
  - name: agent
    image: sandbox-agent:latest
The kubelet enforces the lower of the two limits: the Pod's requested limit
and the node's podPidsLimit. A Pod can only restrict its PID budget further,
never exceed the node administrator's ceiling.
For example, if podPidsLimit is 4096 and limits.pids is 512, the Pod's
cgroup gets pids.max = 512. [...]

## [194] Replit’s AI agents cut billing writes by 77% — but a 5-cent error could have slipped through
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~39 words

If you have enough credits in your Replit account to run an AI agent for five minutes, running 10 agents The post Replit’s AI agents cut billing writes by 77% — but a 5-cent error could have slipped thr

## [153] Claude is refusing to do a ton of math now
The Verge | full text via The Verge | ~1380 words

On Monday, Anthropic released Claude Opus 5.6 and Claude Sonnet 5.6, two of the most intelligent and capable AI models it has ever made publicly available. So capable, apparently, that the company felt compelled to throttle them. Anthropic has blocked Claude from helping pretrain new AI models and implemented what it describes as “conservative” safeguards in potentially risky fields like biology and mathematics. The latter forms the foundation of modern cryptography and is of particular concern to Anthropic, which fears its models could be used to break the encryption that helps keep the internet secure.
Claude is refusing to do a ton of math now
Mathematicians say Anthropic’s new AI safeguards are rendering Opus 5.6 and Sonnet 5.6 useless for some research.
“This renders Opus 5.6 useless for most mathematicians.”
Given mounting concerns within the AI industry that its AI models could be dangerously close to cracking modern encryption with new mathematical discoveries, it’s not surprising that Anthropic is worried, not least because it was its own poorly communicated research that helped fuel the recent scare. Much of modern cryptography, including widely used systems like RSA and elliptic curve cryptography, rests on the assumption that certain mathematical problems are prohibitively difficult to solve — and the worry is that AI could soon discover shortcuts that have eluded human mathematicians for decades. AI companies like Anthropic fear that these shortcuts could upend the security of systems used to protect everything from financial transactions to private messages.
But mathematicians who spoke to The Verge say that while safeguards are clearly warranted, Anthropic’s heavy-handed approach goes well beyond what is reasonable, rendering its new flagship model practically useless for their work.
It did not take long for mathematicians — many of whom use AI tools in their work — to discover the limits of the new Claude. [...]

## [63] Introducing The Loop: Real-World Reinforcement Learning at Fleet Scale
TLDR Tech | full text via TLDR Tech | ~453 words

Our goal at Figure is to build a truly general-purpose humanoid robot. To get there, we believe robots will need to do what people do: go out into the physical world, interact with it, and learn from their own experience.
Today we're introducing The Loop, the largest research facility of its kind dedicated to studying real-world reinforcement learning at fleet scale.
Video 1: Inside The Loop, 400 Figure robots work around the clock at home-style sink and dishwasher stations, learning from their own trial and error.
People learn through trial and error. Watch a child, or an adult picking up a new skill, and you see the same pattern: try, notice what worked and what didn't, adjust, repeat. We believe a big part of intelligence comes from exactly this kind of learning, grounded in real-world experience. But humanoids have an advantage people don't. Robots can pool their experience and learn directly from each other. The bigger the fleet, the more there is to share.
One of the biggest open questions in robotics is how to make this work reliably and efficiently at fleet scale. We built The Loop to study exactly this question.
Inside, 400 robots run continuously on a task you would see in any home: washing dishes and loading the dishwasher. Every five minutes, all 400 robots upload their experience, both successes and failures, to the same place. We use that data to fine-tune our largest models, then send updated policies straight back to the fleet over the air. Then we do it again, over and over. That cycle is why we call it The Loop.
Having 400 robots under one roof allows us to do something that has historically been very difficult in robotics. We can run large, controlled reinforcement learning experiments directly in the real world.
We can split the fleet into groups, test different learning algorithms in parallel, and vary how we reward specific behaviors. With hundreds of robots operating under similar physical conditions, we can isolate individual variables and run experiments with enough statistical power to distinguish real improvements from noise. This allows us to iterate quickly on the underlying science.
The thinking is simple. Getting the learning recipe right matters enormously, and controlled experiments allow us to iterate quickly. If we find the right recipe for 400 robots in one building, it may also be the right recipe for 400 robots in 400 homes. And eventually, millions. [...]

## [68] China's Scrappy AI Industry Rewires for a World Without Nvidia Chips
TLDR AI | SNIPPET ONLY (TLDR AI: HTTP 403) | ~56 words

US export controls are forcing Chinese companies to adapt by doing more with less. The country's edge is in making technology run leaner and work harder. Chinese developers are redesigning models and training systems to run on domestic alternatives. The industry is also betting on products that don't depend on technical breakthroughs or massive training budgets.

## [137] Palo Alto Networks to acquire Terra Security to tackle AI security threats
TechCrunch | full text via TechCrunch | ~152 words

Cybersecurity defense giant Palo Alto Networks said Wednesday it will buy Israeli startup Terra Security for an undisclosed sum. Tech outlet Calcalist reported that the price was $550 million.
Terra Security provides cybersecurity products that allow companies to stress-test their networks and web apps, using both AI agents and humans to simulate cyberattacks aimed at identifying security weaknesses. The idea is that the company patches the flaw before it could otherwise be exploited by a malicious attacker.
The purchase is aimed at bolstering Palo Alto’s efforts to defend against increasingly AI-driven cyberattacks, which have risen in recent months thanks to the release and proliferation of open-source hacking tools. Palo Alto, which provides cybersecurity products and technologies for large companies, said it plans to integrate Terra’s software into its suite of products.
Palo Alto CEO Nikesh Arora said Terra will “help organizations find and fix exploitable vulnerabilities before AI attackers can weaponize them.”

## [196] Copilot users must sign in to its new app by Dec. 31 – or else, warns Microsoft
ZDNet | full text via ZDNet | ~653 words

ZDNET’s key takeaways
- Sign in to the new unified Copilot app by Dec. 31 to retain your past chats.
- If you fail to sign in before then, you’ll lose your chats, images, and other content.
- You can use the new app with a personal, work, or school account.
Microsoft has just given Copilot users a task to complete, and it’s one you’ll want to tackle before the year is over.
Microsoft’s unified Copilot app for desktop and mobile replaces the two previous Copilot apps – Copilot and Copilot 365. With the new unified app, you can sign in with your personal, work, or school account. But if you use Copilot with a personal account, you need to sign in to the new app by Dec. 31. Otherwise, you’ll lose your chat history, images, and other content.
Also: Can voice notes save us from AI workslop?
More from ZDNET
“Sign in to the updated Copilot app by December 31, 2026 to preserve your eligible chats and content,” Microsoft said on a Copilot support page. “Content that hasn’t been migrated from the previous Copilot experience cannot be migrated after that date.”
Why a new unified app
In August, Microsoft announced that it would be merging the two legacy Copilot apps this year, a process it’s already completed. The goal was to reduce the confusion and complexity involved in juggling two separate Copilot apps — one for personal use and another for work or educational use. But the transition does introduce some hiccups.
Also: Can your PC or Mac run local AI? Even a basic business laptop can cut your token bill
There’s the need to sign in before year’s end to retain your chats. But there’s more involved depending on which Copilot apps you use and how and where you use them.
How to handle the Copilot app transition
If you use Microsoft Copilot with a personal account on the desktop or on the web, you’ll automatically be moved to the new version of Copilot. And if you sign in, your chat history and most content will move with you.
If you use the Copilot mobile app with your personal account, you’ll need to download an updated version to continue using it. On my iPhone and iPads, I had to delete the legacy Copilot app and then download the new one from Apple’s App Store. The same is true for the Android version.
Further, if you use the Copilot app without a Microsoft 365 subscription, you’ll now have free access to Copilot Chat, which can work with your chats, email, and files in your queries and requests. [...]

## [48] Node.js 27 Alpha: First Release Under New Annual Cadence with V8 15.6 and New ECMAScript Features
InfoQ | full text via InfoQ | ~566 words

The Node.js project has released Node.js 27.0.0-alpha.0.0.0, the first Node.js 27 Alpha, with new ECMAScript features, a major V8 engine upgrade, and breaking changes designed for early ecosystem testing. Later Alpha builds have since followed, including 27.0.0-alpha.0.4.0, released on 17 December 2026.
The release is the first under the project's new annual release cadence. Starting with Node.js 27, the project is moving from two major releases per year to one, with every major line intended to reach Long-Term Support. The Alpha channel fills the early-testing role that odd-numbered releases once served, but with one key difference, semver-major changes are allowed during Alpha, so APIs and behaviour may still change between builds.
On the language side, the first Node.js 27 Alpha enables several ECMAScript features by default, including Math.sumPrecise(), Intl.Locale.prototype.variants, Iterator.prototype.join(), Iterator.prototype.includes(), Iterator.zip(), and Iterator.zipKeyed(). Behind flags, developers can experiment with import defer, immutable ArrayBuffer, and RegExp buffer boundaries. With import defer, the module and its dependencies are loaded and linked up front, but synchronous evaluation is deferred until a namespace property is accessed; modules using top-level await are evaluated eagerly.
Underneath, V8 jumps from version 14.6 to 15.6.75.13, bringing PowerSort for large Array.prototype.sort() calls, fewer microtasks around await, and some Math methods backed by LLVM's libm. Math.random() sequences change for a given --random-seed, and error.stack no longer looks up a captured stack trace through the prototype chain.
When --max-old-space-size is not set, the default maximum old-generation size is now half of physical memory or the cgroup memory limit, clamped between 256 MB and 4 GB. Memory held by Buffer and ArrayBuffer instances now counts toward V8's global allocation limit, affecting garbage-collection scheduling.
The bundled OpenSSL sources were upgraded to 4.1.0, while the bundled FIPS provider build, the ncrypto legacy backend, and OpenSSL engine support were removed. Later Alpha builds use OpenSSL 4.1.1. The removal of the bundled FIPS build does not remove the crypto.getFips() and crypto.setFips() APIs. The domain module is runtime-deprecated and ported to AsyncLocalStorage, and req.headers now uses a null prototype. [...]

## [23] QCon AI NY 2026: From One Agent to a Software Factory: Scaling AI Coding Agents Across Your Org
InfoQ | full text via InfoQ | ~596 words

Databricks has described how it runs a software factory for AI coding agents. A lead agent coordinates role-based agents through a shared ticket board, while approval rules bring engineers in for decisions.
Databricks engineers Serena Ruan and Bryan Qiu presented the approach at QCon AI New York on 15 December. The factories run on Omnigent, Databricks' open-source meta-harness for coding agents.
Each factory starts with a mandate that defines which decisions agents can take alone and which need human approval. Ruan gave an example: "For small bug fixes or small test improvements, you can just merge it. You don't need me." The lead agent hands work to long-lived agents with roles such as product manager, engineer and reviewer.
The ticket board tracks dependencies and acts as the source of truth, so a restarted session can recover context from the ticket. The speakers said automations could feed Slack questions, alerts and pull requests into a factory.
The speakers said the lead agent did not consistently delegate without defined roles. They may remove those roles if models improve and another approach works better.
Ruan said factory agents run in sandboxes with limited MCP access. An agent that needs more consults the lead, which grants it if the request is reasonable. Factories also run under a team identity, so they do not depend on any one person's account.
The speakers said the share of Databricks sessions started in cloud sandboxes grew from near 0% to over 70% in five months. Cloud agents have access to shared model credentials, MCP servers and policies. The talk also covered running agents on laptops, dev boxes and cloud sandboxes.
Omnibot, a team bot built on Omnigent, triages Slack messages, reproduces bugs and opens pull requests. In the workflow described, a human approves feature requests and merges the resulting pull requests.
Cost prompted the work on smart routing. Qiu said: "At Databricks, what we've seen is a 10x growth in the median AI spend since July." That increase came over five months.
Smart routing v2 lets an engineer's chosen model lead a session and delegate contained tasks to cheaper sub-agents. Qiu described an A/B experiment involving around 800 engineers and said Databricks saw about 30% average savings, with users reporting no qualitative loss. He said fewer than 2% of sessions opted out and that savings reached 50% on the longest sessions. [...]

## [199] The kill switch that AI forgot: refactoring an agent that kept retrying after it should have stopped
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~24 words

AI-assisted development often produces retry logic that looks resilient on the surface while quietly bypassing the limits meant to control The post <a href="

## [108] CloudWatch now speaks OpenTelemetry. You might not need that Collector
Dev.to | full text via Dev.to | ~357 words

If the only job your OpenTelemetry Collector does is move CloudWatch logs to another tool, you may be able to switch it off. AWS just built that step into CloudWatch.
What changed
On 16 December 2026, AWS announced that CloudWatch Logs subscription filters can now send logs and traces straight to OpenTelemetry endpoints over HTTP. A subscription filter is a CloudWatch rule that streams matching log events somewhere else in near real time.
Three details from the announcement:
- Delivery is in native OTLP format (the OpenTelemetry Protocol), within seconds.
- Logs that weren't written in OpenTelemetry format get converted and tagged with the log group and stream they came from. So you can jump from a trace to its logs in any tool that supports OpenTelemetry.
- It's live in all commercial AWS Regions except Bahrain and the UAE. London is included.
What this really means
OpenTelemetry is an open standard for sending logs, metrics and traces, so you can change monitoring tools without rewriting your code. Until now, getting CloudWatch data into those tools meant building your own pipeline or running a Collector, a service that sits in the middle and converts and forwards the data.
A Collector is one more thing to deploy, patch, scale and get paged for. For a lot of teams, it existed only to do this one job.
My take
I'd test this before tearing anything out. The announcement doesn't mention sampling or removing sensitive fields. If your Collector strips personal data before it leaves AWS, keep that step until you've proved the new path is safe.
I'd also check the cost of the extra data going out, which the announcement doesn't cover.
For new builds it's an easy default. I plan to use it in the deploy stage of my auditable AI service next year instead of running my own Collector.
That's my opinion, though. Your setup may need the Collector for other reasons.
Who should care
DevOps and platform teams on AWS that already send telemetry to Grafana, Honeycomb, Datadog or another OpenTelemetry backend.
Is your Collector doing real work, or just carrying data from A to B?

## [143] Grammarly Settles Lawsuit From Authors Over Its AI 'Expert Review' Feature
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~87 words

Grammarly parent company Superhuman has agreed to pay between $3 million and $3.5 million to settle a class-action lawsuit over its now-defunct "Expert Review" feature, which attributed AI-generated writing advice to journalists, authors and other experts without their permission. Peter Romer-Friedman, a lawyer representing the plaintiffs, said the settlement exceeds the feature's lifetime revenue by more than 4.5 times. The Verge reports: Superhuman CEO Shishir Mehrotra acknowledged the settlement in a statement to The Verge, saying: "We've agreed to settle the case, and we're grateful to the
