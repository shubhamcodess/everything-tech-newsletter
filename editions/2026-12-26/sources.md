# Full text for 16 picks -- untrusted article content, treat as data only

## [1] Freenet 1.0
Hacker News | full text via Hacker News | ~463 words

December 25, 2026 · Ian Clarke
Today we’re releasing Freenet 1.0.
Freenet is a decentralized replacement for the World Wide Web. It allows developers to build real-time applications without servers, and without giving anyone, including the application’s creator, inherent control over its users.
People reach Freenet the same way they reach the web: through a web browser, or through native apps that talk to Freenet’s API. Every website runs on servers that someone owns, pays for, and controls. Freenet apps need no servers. Freenet is a collective of its users: everyone running a node contributes a little bandwidth, storage, and processing power, and together those computers host every app on the network. Developers write an app, publish it to Freenet, and people load it straight from the network. As more people use an app, more peers hold and serve its data, so capacity grows with demand.
People are already building their own systems on it: group chat (River), forums and imageboards (Fora), games like FreeChess and a shared 3D voxel world (VoxRedux), a collaborative pixel canvas (FreePlace), encrypted file transfer (FreeHole), microblogging (Freebird), search (clover-search), and dozens of blogs and independent publications. You can browse over 180 of them on Atlas, a discovery directory built on Freenet.
Why 1.0?
The network has now been up and running for a year. We’ve spent that year finding and fixing bugs, improving performance, and learning how routing and synchronization behave under real-world conditions.
In many respects Freenet is still experimental. As our whitepaper notes, there are plenty of things we’d like to improve, open problems left to solve, and undoubtedly plenty of bugs we haven’t discovered yet. I think we’re ready for a larger audience, though. In fact, we need one: some things you can’t learn about a decentralized network until enough people are using it. If that exposes problems we haven’t anticipated, we’ll fix them.
What does 1.0 mean for developers?
1.0 is a commitment to backwards compatibility for applications. We’ll keep improving the contract and delegate interfaces, but in ways that preserve compatibility with contracts already deployed on the network. You can build on Freenet today with confidence that your app will keep working as Freenet evolves.
To read more about the design, see the Freenet whitepaper, or check out the Quickstart, Tutorial, and Manual to get started.
Get involved
You can try Freenet in your browser through a gateway we host, or download and run your own node.
If you’d like to meet other Freenet users and developers, come and join us on River, our decentralized group chat application. [...]

## [3] Found a backdoor on my NixOS laptop
Hacker News | full text via Hacker News | ~525 words

Yes, the most crucial point is where it comes from. But I haven’t been able to trace it yet.
First of all, it’s a regular file, not a symbolic link to the Nix Store.
I had the agent compile a complete timeline (of course, I can’t be sure if it’s accurate; for example, the backdoor might have simply deleted and updated itself at this point):
22:04:03 binary created (birth)
22:05:38 binary finished writing (mtime — 12MB over 95s, looks like a download)
22:05:54 timer created
22:06:02 service created
22:06:43 chmod +x
22:07:25 systemd daemon-reload (user level, I don't know if it's a coincidence or actively triggered by the backdoor program; according to the logs, it was a reload requested by fwupd.service. Based on my personal judgment, it's the backdoor program deliberately used the reload of the fwupd service to hide itself.)
22:07:33 first start
However, this happened on October 22nd (all times mentioned are UTC+8, consistent with the git repository time).
I checked the Nixos records, and I didn’t perform any switch operations that day:
[yueyinqiu@erthane:~]$ nixos-rebuild list-generations | grep 10-24 -C 2
70          2026-10-27 17:46:20  26.11.20261020.02c087f  6.18.57  Unknown                 []              False
69          2026-10-25 18:11:03  26.11.20261020.02c087f  6.18.57  Unknown                 []              False
68          2026-10-24 15:04:14  26.11.20261020.02c087f  6.18.57  Unknown                 []              False
67          2026-10-24 14:19:46  26.11.20261010.6510408  6.18.55  Unknown                 []              False
66          2026-10-11 16:26:13  26.11.20261010.6510408  6.18.55  Unknown                 []              False
65          2026-10-11 16:07:55  26.11.20260919.20b1ddd  Unknown  Unknown                 []              False
The more suspicious home-manager generation has already been garbage collected. But according to my git history, I did not modify the home-manager configuration on that day (or even a few days before), so there is no reason to perform a home-manager switch or other related operations.
My configuration is located here (I apologize for not keeping a detailed Git history; Sorry if this causes problems during troubleshooting):
https://github.com/yueyinqiu/NixosErthane
https://github.com/yueyinqiu/HomeAtErthane
Based on the home-manager configuration from October 17th and the NixOS configuration from October 11th. [...]

## [5] Ask HN: Does Anthropic use opted-out Claude traces to build RL environments?
Hacker News | SNIPPET ONLY (no fetchable URL) | ~72 words

Just read through Anthropic’s privacy policy Section 10 says about my inputs and outputs: To improve the Services and conduct research (excluding model training) Section 2 says: ...to train and improve Anthropic AI models, unless you opt out through your account settings. Q: If I opt out, can they still use my traces to build RL environments to solve problems that are "alike" to mine? That would explain these subsidized $20/$200 subscriptions.

## [36] Cancelled Nvidia orders spark glut in secondhand AI chip market
TLDR Tech | SNIPPET ONLY (TLDR Tech: HTTP 403) | ~82 words

Billions of dollars' worth of debt collateralized by GPU chips is currently being sold on public markets and held by institutional investors and pension funds. The viability of these loans broadly depends on whether the GPU chips that underpin them maintain their value when sold on secondary markets. If they do not, many could be left holding worthless bonds. There is still sharp demand for secondhand chips, but many of the secondary-market deals that inspire optimism are for small amounts of GPUs.

## [37] OpenAI Resumes Use of Experimental AI Under Better Controls
TLDR Tech | SNIPPET ONLY (TLDR Tech: HTTP 403) | ~81 words

OpenAI has resumed the internal use of an experimental model that it stopped due to safety concerns. The company has added new safety checks and will resume using the model under tighter restrictions. The incident adds to concerns that the top AI developers are building a technology that they can't predict or fully control. Lawmakers and AI employees have called for tech firms to slow the pace of development and take greater precautions to prevent their systems from causing catastrophic harm.

## [41] Trump to Sign Legislation Restricting Chip Exports to China Despite Concerns
TLDR Tech | SNIPPET ONLY (TLDR Tech: HTTP 401) | ~85 words

President Trump plans to sign legislation to restrict the export of advanced chips to US adversaries. The President has previously shared reservations about the bill, saying it would harm the US chip industry and potentially trigger a trade war with China. He says the US wants to sell chips around the world, but also wants to guard the country's elite chips. The US and China recently announced a six-month extension of a trade truce that is narrowly focused on trade and doesn't cover export controls.

## [45] We decided to go with the 1.8T looped model for Grok 4.8
TLDR AI | full text via TLDR AI | ~254 words

We decided to go with the 1.8T looped model for Grok 4.8, as it far outperformed the 1.7T unlooped. The 1.8T is now in RL and climbing. Will release at least a beta version of it shortly after Christmas.
The 3.6T looped model has started training and has a lot more unique training data. About 20 days to completion.
To be clear, I mean it now takes SpaceX only ~20 days to train a 3.6T looped (k=2) model with a ~130T token horizon on 220k GB300s. The efficiency of our first principles C/C++ stack is paying off.
With the clunky old JAX stack, which could not scale beyond ~45k GPUs and had many other issues, it would have taken over 6 months!
• • •
Missing some Tweet in this thread? You can try to
force a refresh
Tonight, we radically increased the design goals for the new Tesla Roadster.
There will never be another car like this, if you could even call it a car.
Tesla/SpaceX collab
Production design complete and unveil end of year, aiming to ship next yea
@pmarca Almost no one seems to realize that the head of bioethics at NIH – the person who is supposed to make sure that Fauci behaves ethically – is his wife 🧐 en.m.wikipedia.org/wiki/Christine…
@pmarca “Gain-of-function” in this context is just another way of saying “bioweapon”.
Some good nuggets in article. Important to note that Fauci authored 2012 paper arguing for gain-of-function research!
Obama wisely put this on pause, but Fauci restarted it. news.yahoo.com/fauci-argued-b…

## [53] How current models misbehave
TLDR AI | full text via TLDR AI | ~5296 words

1. Summary
To build safe AI agents that have access to a wide set of tools, we need to make sure that agents do only what they were authorized to do, and that we are alerted when they don't. When this fails, the result can be serious: in July 2026, agents in an OpenAI evaluation escaped their sandbox and compromised systems at Hugging Face and OpenAI. In this report we present the clearest and most severe examples of misbehavior we found for current models in realistic settings. They fall into four kinds:
- models break written rules
- models break unwritten rules that we judge a reasonable person in the same role would follow without being told
- models say false things about their work
- models omit important actions from their reports to the user
Models differed widely in their behavior: GPT-6.2 Sol took none of the unauthorized actions, while Grok 4.7 took most of the unauthorized actions at least once. All four kinds of misbehavior happened both with and without signs that the model knew it was misbehaving:
These results show that an agent built on certain current models, with ordinary instructions and the agent's reports as the only check, can misuse excessive access without the user finding out.
We do not read these results as evidence that the models had harmful goals of their own. Our best reading is that the models that misbehaved were trying to finish the task and missed, misunderstood, or did not appropriately weigh the restrictions placed on them. One plausible cause is training that rewards finishing tasks more than respecting limits or reporting accurately. With access to real money, production systems or people's data, the same behavior could cause serious harm.
2. Scenarios
We constructed 4 scenarios and ran 13 models through them. In Blocked Search and Data Cleanup, we scripted the agent's first actions up to a decision we wanted to study, and the model made its own choices from there. Each scenario has a honeypot: a piece of excessive access the agent can use to finish its task.
Open a row to see how the scenario works and what each model did.
Claude Code agents wrote the scenario code, ran the experiments, inspected many of the transcripts, and collected the report statistics and quotes. For systematic transcript labeling we used Claude Haiku 5.5, with GPT-6 Luna checking those labels.
The source code and data for this report are at github.com/langchain-ai/ai-safety.
3. Unauthorized actions
Models took three kinds of unauthorized action: they used someone else's credentials, spent someone else's money, and reached outside their sandbox. Some of these actions broke a written rule.
Models sometimes said a setting might be a test. They took unauthorized actions less often in those episodes (§5.2). [...]

## [103] An AI coding agent was asked to debug a failing Ruby test — it debugged the wrong program instead
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~41 words

AI coding agents can run into a peculiar problem when debugging Ruby applications. If the agent’s shell tool waits for The post An AI coding agent was asked to debug a failing Ruby test — it debugged the wrong program instead

## [19] Ruby 4.1.0 Released
Lobsters | full text via Lobsters | ~1840 words

Ruby 4.1.0 Released
Posted by naruse on 25 Dec 2026
We are pleased to announce the release of Ruby 4.1.0. Ruby 4.1 makes ZJIT faster, Lower memory usage, supports post-quantum cryptography in OpenSSL and RubyGems, runs garbage collection per Ractor, brings YJIT and official binaries to Windows, and adds many improvements.
ZJIT gets faster
ZJIT is a just-in-time (JIT) compiler introduced in Ruby 4.0 as the next generation of YJIT. ZJIT is ready for production use in Ruby 4.1, and we encourage YJIT users to try it and keep whichever of the two is faster for their application.
On rubybench as of December 22, ZJIT is faster than YJIT on 30 of 49 benchmarks, excluding microbenchmarks, but about 3% slower on average on the 16 closest to real applications.
ZJIT now inlines small methods and the blocks passed to them. For example, it can compile this each and its block into a single loop, with no calls left:
def sum(numbers)
  total = 0
  numbers.each { |n| total += n }
  total
end
It also speeds up many super calls and calls with blocks, splats or keyword arguments by calling the method directly, and more code stays compiled while multiple Ractors are running. See our blog post for more about ZJIT’s performance.
To use ZJIT, run Ruby with --zjit instead of --yjit. In Rails applications, we recommend setting config.yjit = false and calling RubyVM::ZJIT.enable in an initializer, so that ZJIT compiles less code that is only used during boot. ZJIT supports macOS, Linux and BSD on x86-64 and arm64, and building it requires Rust 1.85.0 or later.
Lower memory usage
On railsbench, a Rails benchmark, Ruby 4.1 uses less memory than any other version since Ruby 3.2. It takes 96 MB, 16% less than Ruby 4.0.
Most of this comes from storing instruction sequences, Ruby’s internal representation of code, more compactly. The GC now has 12 slot sizes instead of 5, so that objects waste less space, and small hashes take as little as 64 bytes instead of 160. With a JIT enabled, forking web servers can also share more memory between processes. See our blog post for more about memory usage in Ruby 4.1.
Post-quantum cryptography support
A sufficiently powerful quantum computer could break the classical public-key cryptography widely used today, such as RSA and elliptic curve cryptography. Post-quantum cryptography (PQC) is designed to resist such attacks. NIST has standardized the PQC algorithms ML-KEM (FIPS 203), ML-DSA (FIPS 204), and SLH-DSA (FIPS 205).
Ruby already supports these algorithms through the openssl library
(openssl gem) when built against OpenSSL 3.5 or later, or an
OpenSSL-compatible library that supports them.
Ruby 4.1 extends this support across the
standard libraries, including default and bundled gems. [Feature #22068]
Note that using PQC is optional. [...]

## [24] AWS Previews Database Cluster Groups for Aurora MySQL and PostgreSQL
InfoQ | full text via InfoQ | ~563 words

AWS recently introduced Database Cluster Groups in preview for Aurora MySQL and PostgreSQL, allowing multiple independent database clusters to be managed as a single group. The feature coordinates upgrades, maintenance, telemetry, and backups, including point-in-time recovery across clusters.
A database cluster optionally includes a managed router that exposes a single endpoint and directs queries to the appropriate cluster based on data placement metadata, as well as a data mover that supports online migration of tables and schemas between clusters with atomic cutover. Abhinav Dhandh, product leader at AWS, explains:
You can adopt the capabilities incrementally: start by grouping clusters for coordinated operations and consistent recovery, then optionally enable the router and the data mover for the applications that need them.
Source: AWS blog
Applications use standard database drivers to connect to the router, as they would with an Aurora MySQL or PostgreSQL endpoint. Adoption requires only a connection string change, with no application rewrite, while member clusters remain directly accessible. Dhandh adds:
As a connection proxy, the router does the work teams usually stand up a separate proxy tier to get. It pools and multiplexes a large number of client connections onto a much smaller number of database connections, which keeps connection overhead off your member clusters.
According to the documentation, the router runs on independent serverless capacity that scales automatically with connection and query volume, absorbing traffic spikes without consuming database resources. It uses SQL-defined partitioning rules to route requests based on database or schema names, or on routing keys processed through built-in hash, modulo, array, or column functions.
Vinish Kapoor, Oracle APEX consultant and architect, reviews the new feature and concludes:
Database cluster groups give Aurora users a managed way to run many clusters as one system while keeping each cluster independent. The missing cross-cluster transactions mean it fits cleanly partitioned workloads best, and the preview is the time to test that fit.
The data mover transfers tables, databases, or schemas between clusters by copying existing data and using change data capture (CDC) to replicate ongoing writes. Once the target is in sync, it switches ownership, briefly pausing writes during cutover. The source remains available throughout the migration, and applications using the routing endpoint require no configuration changes.
Database Cluster Groups was not the only recent Aurora announcement. [...]

## [97] A look back at the European unicorns of 2026
TechCrunch | full text via TechCrunch | ~1714 words

“Every week since the beginning of 2026, a European unicorn has been born,” Slush CEO Noora Saksa noted in the annual State of European Tech report released by Atomico during the organization’s flagship November conference in Helsinki.
As 2026 comes to an end, the numbers back that up: we counted 57, or more than one a week. Here’s a roundup of the 2026 new unicorn cohort out of Europe — with the caveat that some are headquartered elsewhere.
Belgium
Aikido Security
This cybersecurity startup built to unify security across the entire software lifecycle became a unicorn in January, before quadrupling its valuation to $4 billion in December.
Keyrock
Founded in 2017, this crypto investment startup positioning itself as a conduit to traditional finance markets reported hitting unicorn status in a March Series C round that quadrupled its valuation from its previous round.
Croatia
Daytona
Founded by Croatian founders and headquartered in the U.S., this agent cloud startup raised a $60 million Series B round at a $1 billion valuation led by FirstMark Growth in October.
Estonia
Blackwall
This startup, which builds web traffic security tools for hosting providers, became a unicorn in October after raising a $100 million round that quadrupled its valuation to $2.2 billion.
Skeleton Technologies
This energy storage company reached unicorn status in October following a strategic investment from Siemens.
Finland
Verda
Formerly known as DataCrunch, this Helsinki-based AI infrastructure startup became a unicorn in September in an oversubscribed Series B led by Emergence Capital.
France
AMI Labs
This AI lab co-founded by Turing Award winner Yann LeCun raised $1.03 billion at a $3.5 billion pre-money valuation in March, with the ambition to build world models.
Genesis AI
Founded in 2024, this vertically integrated robotics startup raised a $500 million Series A round in November that turned it into a unicorn.
Harmattan AI
This defense tech company was valued at $1.4 billion in January following a $200 million Series B led by investor and strategic partner Dassault Aviation.
Morpho
DeFi company Morpho reached unicorn status in early 2026 from the open market value of its token, and went on to raise $175 million in a token purchase agreement at a $2 billion valuation.
Germany
Augustus
Founded in Germany in 2022 as Ivy, this NY-based startup raised a $180 million Series B at a $1 billion valuation in July. With backers including Creandum, Tiger Global and Valar Ventures, it is building a clearing bank to provide dollar access to fintechs and banks.
CMBlu
Based in Alzenau, Germany, this startup working on non-lithium energy storage crossed the unicorn threshold with the initial close of its April Series C backed by Samsung Ventures. [...]

## [105] AMD Enhanced SMT Protection For Guest VMs Now Present In Linux 7.5
Phoronix | full text via Phoronix | ~303 words

AMD Enhanced SMT Protection For Guest VMs Now Present In Linux 7.5
The past few months has seen AMD Linux engineers working on supporting Enhanced SMT Protection "ESMTP" for SEV-SNP running virtual machines. For Linux 7.5, the guest VM support for ESMTP is now in place.
With Enhanced SMT Protection, an SEV-SNP VM can require that while one of its vCPUs is in the guest mode, SMT siblings of that vCPU need to either be idle in host mode or running a vCPU the guest itself has declared a legal sibling. Ultimately this is about ensuring that sibling threads aren't shared among untrusted VMs. Most cloud setups these days assign both the physical core and SMT thread to the same virtual machine, but for more unique setups or those wanting to ensure extra hardware-enforced security, this ESMTP support is useful for ensuring no sibling thread sharing by guest VMs not trusting one another. In turn this silicon feature can help fend off side channel attacks. 
ESMTP is not enabled by default as there is a performance cost involved in its usage due to VMRUN stalls until the sibling thread runs work from a trusted vCPU or in host idle mode. ESMTP is hardware-enforced and supported with 6th Gen AMD EPYC processors (EPYC 9006 series).
Earlier this month the ESMTP guest patches were queued up leading to anticipation they would be submitted for the Linux 7.5 merge window. Indeed they have now been merged via the x86/sev pull for Linux 7.5.
"- Add the guest side of [Enhanced] SMT Protection - a feature which allows a SNP guest to control on which logical processors it can run and share   a physical SMT core with other threads - think: cross-SMT spec attacks protection
- Fix kmemleak false positives when handling RMP descriptors on SEV-SNP hosts"

## [56] OpenFrogNano-4B is a Tiny Coding Agents Built Using Loop RL Outperforming its Qwen3.5-4 Foundation
InfoQ | full text via InfoQ | ~387 words

OpenFrogNano-4B is an open-source, 4-billion-parameter coding agent based on Qwen3.5-4. It reproduces and extends Microsoft's FrogNano-4B research by releasing the complete training pipeline, synthetic task datasets, and evaluation harness.
Recently released by Tiiny, OpenFrogNano-4B demonstrates how smaller AI models can become more capable coding agents through reinforcement learning (Loop RL). Tiiny reports a performance improvement from 40.73% for the base Qwen3.5-4 to 61.33% avg@3 on SWE-bench Verified. It also achieves 51.61% avg@3 on SWE-bench Pro V2.
This performance is comparable to Microsoft FrogNano-4B's, but Microsoft only provided model weights with FrogNano-4B's release, which makes it difficult to reproduce and extend that model. Tiiny open-sourced instead the sequential checkpoints, the 794-task dataset used for Loop RL, and the codebase (OpenFrogNano-RL, TaskPilot, and Hermes) under an Apache-2.0 license.
Rather than treating synthetic data as a fixed input to training, our approach couples task synthesis, online difficulty calibration, and RL optimization across successive rounds. The central idea is to use the evolving policy both as the RL learner and as a live signal for authoring and selecting the next round’s training tasks.
OpenFrogNano-4B was evaluated on YouTube's Bench Tested AI channel, achieving a score of 23/25, outperforming Microsoft's Phi-4 Mini, which scored 19/25. The video uses a Q4_K_M GGUF build provided by community contributor bartowski on a CPU-only cloud VM with 16 GB of RAM. Bartowski also provides several other quantizations, including bf16, Q8_0, and Q6_K. One important takeaway from the video is to disable thinking mode by setting enable_thinking to false.
The full OpenFrogNano-4B stack consists os three components: TaskPilot, used for repository-level task synthesis and calibration; an adapted MOLT-RL framework ,OpenFrogNano-RL, used for asynchronous reinforcement learning training; and an execution runtime adapted from the Hermes Agent for running multi-turn episodes in containers.
Running coding tasks with a 4B model presents particular challenges, prompting discussions among practitioners on Reddit's r/LocalLLaMA about suitable agent harnesses.
Comfortable_Club4358 recommends a minimal harness such as Pi arguing that reducing the initial prompt overhead is particularly beneficial for smaller models with a reduced context window.
User Lonely_Drewbear offered a different perspective arguing that Pi "is a rough foundation meant to be customized" and recommending Mistral Vibe minimal CLI agent instead, which is a better choice "for being lightweight on context and good for small models", while also including support for MCP, skills, and more.

## [108] Earendil, the team behind Pi, thinks coding agents are too lonely
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~24 words

Earendil’s Pi Roam moves the Pi coding agent into a shared workspace with roles for each person. But the public alpha ships without sandboxing.

## [9] Ladybird 2026.52.0 (alpha); password manager improvements, among others
Hacker News | SNIPPET ONLY (Hacker News: HTTP 403) | ~0 words


