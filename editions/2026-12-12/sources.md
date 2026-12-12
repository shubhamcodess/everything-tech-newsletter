# Full text for 24 picks -- untrusted article content, treat as data only

## [116] OpenAI says GPT-6.3 Astra now natively understands video and audio
The Verge | full text via The Verge | ~471 words

OpenAI is rolling out GPT-6.3 Astra, its new, more efficient flagship AI model that the company says can perceive audio and video natively for the first time. Now, instead of using tools that broke motion and sound into still images and text transcripts first, GPT-6.3 Astra can process this information directly.
OpenAI says GPT-6.3 Astra now natively understands video and audio
OpenAI’s latest flagship AI model processes audio and video together instead of as still images and text transcripts to have more information about what is happening.
The result is major gains in performance for creative tasks, giving it the ability to detect changes in a speaker’s tone of voice while better understanding how sounds align with action. In a video shared by OpenAI, the company shows how GPT-6.3 Astra reconstructed a tennis rally by watching the movement of players and the ball and listening for racket hits.
The model is better at creating and editing videos as well, and uses fewer tokens by processing video frames together rather than individually. “That makes video faster and less expensive to analyze,” Mia Glaese, OpenAI’s vice president of research, said during a press briefing.
The model’s improvements in performance and efficiency extend across coding, 3D modeling, and engineering, as well, with OpenAI saying GPT-6.3 Astra outperforms Gemini 4 Neon and Claude Fable 5.2 on Terminal-Bench 4.1, a benchmark that measures agentic performance across multi-step tasks. It’s also better at communicating more clearly and “better gets what you mean,” according to OpenAI.
There’s a new “persistent” mode in the AI coding app Codex and the Responses API as well, which enables GPT-6.3 Astra to work on a specific task for longer. “It lets the model work independently on complex tasks for extended periods of time, often over 24 hours when needed,” OpenAI technical staff member Thibault Sottiaux said. “It challenges its assumptions more, and it proves on its initial results by doing a lot of experimentation itself.”
The launch of GPT-6.3 Astra comes as concerns grow about AI’s impact on cryptography — the backbone of internet security. OpenAI and Anthropic said their unreleased models found weaknesses in cryptography, and are backing a push to post-quantum standards. Similar to GPT-6.2 Astra, OpenAI says the new model meets the “critical” threshold in cybersecurity within its preparedness framework, and remains “high” risk for biological and chemical capabilities.
Meanwhile, its alignment performance is “comparable” to GPT-6.2 Astra, according to OpenAI technical staff member Thibault Sottiaux. In its press release, OpenAI says the new model was “more likely to continue past warnings or take actions beyond what the user had asked it to do” in some evaluations. [...]

## [176] Microsoft issues emergency Windows patch to business users after ‘active exploitation’
ZDNet | full text via ZDNet | ~512 words

ZDNET’s business brief
- Microsoft releases second critical security update for Windows in one week.
- It targets a vulnerability affecting IIS on Windows and Windows Server.
- The exploit follows the patching of an ASP.NET remote code execution flaw on Dec. 8.
Microsoft released a second critical security update after disclosing “active exploitation” of a major Windows vulnerability. The out-of-band security update targets Internet Information Services (IIS) on Windows and Windows Server, with a strong recommendation that customers install it immediately on internet-facing IIS servers and systems hosting sensitive or business-critical applications.
Also: Microsoft patches 1,329 Windows bugs – and 2 are being exploited
Noted as CVE-2026-105519, the vulnerability could “allow an unauthenticated attacker to bypass certain application access restrictions,” potentially exploiting sensitive information, leading to denial of service, or remote code execution. Because Microsoft says the vulnerability is being actively exploited, it released the update outside its regular schedule.
More from ZDNET
“Depending on how an application is configured, exploitation could expose sensitive information, allow access to protected functionality, cause a denial of service, or lead to remote code execution,” Microsoft said.
This is the second urgent Windows update this week. On Dec. 7, Microsoft discovered a vulnerability in its ASP.NET framework, part of Windows.NET, rating it 8.1/10 in severity for potential execution of code on a network. Nicknamed NemesIIS, its weakness was identified as “Improper Control of Generation of Code (‘Code Injection’)” into the ASP.NET source code.
The attack targets applications using the ASP.NET Forms authentication. “Successful exploitation requires an affected application to use ASP.NET Forms authentication and configuration-based access restrictions on a protected endpoint. These administrator-controlled settings are not present in every deployment,” Microsoft said.
What should Windows users do?
Microsoft recommends prioritizing updates to exposed systems: internet-facing IIS servers and systems hosting business-critical applications. It recommends installing the latest Windows and .NET Framework security updates and completing the required restarts on each machine. After installation, it’s recommended to confirm successful installation with existing update management tools.
Also: How to remove Copilot AI from Windows 11 completely
For business users, Microsoft recommends prioritizing IIS servers accessible from outside the organization, particularly those with access to administrative functions or confidential information, as well as business-critical IIS servers that support essential apps or services. [...]

## [3] Dario Amodei wants to destroy open LLMs through the TRACE Act?
Hacker News | full text via Hacker News | ~1128 words

December 11, 2026
On December 9, Representatives Josh Gottheimer, a New Jersey Democrat, and John Moolenaar, a Michigan Republican, announced the TRACE Act. Their press release presented it as a response to Chinese hackers using AI and named Hugging Face and GitHub as platforms that would have to register users of covered models and tools.
The stakes extend deep into the global open-model ecosystem. In its November 30 report, Hugging Face says Chinese labs produce a majority of the Hub’s most-liked open models and that Qwen has more than 180,000 derivatives. Families such as Qwen, DeepSeek and Kimi are central to what developers build with.
Both lawmakers also have documented connections to Anthropic, the company behind Claude. Donors reporting Anthropic as their employer gave their principal campaign committees at least $45,750 during the 2025–2026 election cycle. An advocacy organization that Anthropic says it funded with $40 million ran advertising praising Gottheimer and announced a promotional campaign that included Moolenaar.
The breadth starts with the imported definition of a foreign entity of concern. It includes foreign entities subject to a covered country’s jurisdiction; China is one of those countries. That test can encompass private commercial developers without requiring them to be identified as hacking organizations.
Under the published draft, qualifying foundation models can enter scope through a Commerce-set parameter threshold or designation, without a hacking purpose or criminal use. Derivatives expressly include fine-tunes, distillations, mergers and quantizations. Quantizing a Chinese model into GGUF or fine-tuning it abroad does not by itself break that link. The exact sweep awaits thresholds and designations, but ordinary Chinese models used for lawful work can qualify.
This matters to people running AI on their own hardware. Hugging Face’s summer report recorded 39.6 million monthly GGUF downloads for Qwen, compared with 20.8 million for Gemma and 7.5 million for Llama. A geographic restriction on Chinese models reaches into a large community of everyday users and independent developers.
The campaign-finance trail is more concrete. The following receipts appear in Federal Election Commission filings, with Anthropic reported as the donors’ employer:
- Steven Bills — Josh For Jersey — Gottheimer; January 27, 2026; $7,000.
- Todor Markov — Josh For Jersey — Gottheimer; January 30, 2026; $7,000.
- Daniel Ziegler — Moolenaar for Congress; September 29, 2025; April 29, 2026; $7,000.
- Tao Lin — Moolenaar for Congress; May 16, 2026; $7,000.
- Trenton Bricken — Moolenaar for Congress; May 19, 2026; $7,000.
- Peter Lofgren — Moolenaar for Congress; May 20, 2026; $7,000. [...]

## [58] How Mozilla used GPT-6 Cyber to find 146 Firefox bugs
OpenAI Blog | full text via OpenAI Blog | ~774 words

How Mozilla used GPT‑6 Cyber to find 146 Firefox bugs
Mozilla built an agentic GPT‑6 Cyber workflow that found 146 Firefox bugs in about three weeks, including 17 high-severity issues.
146
Bugs found in about 3 weeks of live testing
~8x
Bugs discovered and fixed across Mozilla’s security program in 2026 compared with 2025, as reported in October
17
High-severity bugs within the 146 findings
Mozilla used GPT‑6 Cyber to identify new vulnerabilities in Firefox, a browser it had spent decades hardening. In about three weeks of testing on current Firefox code, Mozilla reported finding 146 bugs, 17 of which were high-severity.
The team built an agentic workflow around GPT‑6 Cyber to inspect Firefox code, test suspected vulnerabilities with Mozilla’s fuzzing tools, and produce reproducible test cases and suggested fixes. Verified findings move into Mozilla’s engineering review process, where browser engineers assess the evidence, develop the final patches, and have another engineer review them before they are merged into Firefox’s codebase. This process turns validated findings into security improvements that protect Firefox’s millions of users.
“Every vulnerability we fix makes Firefox safer for our users. OpenAI cyber models, like GPT-6 Cyber, help our engineers find more bugs, fix them, and ship security updates to millions of users.”
Mozilla built the workflow around testing tools its security researchers already used, with a thin Python wrapper around the Codex SDK providing orchestration. The pipeline combines scans of selected code with commit scans and searches for patterns related to known bugs. Mozilla’s technical documentation and threat model guide target selection, alongside file-level risk factors such as memory safety and exposure to web content.
Each target goes to an agent in its own virtual machine, with access to Firefox’s source code and Mozilla’s fuzzing tools. The agent develops theories about potential vulnerabilities and tests them. A finding must pass a deterministic check, such as producing a test case that crashes Firefox. A second agent checks whether the finding is valid, including whether the first agent altered the code to create the crash, and assesses its severity against Mozilla’s threat model. “Between those two gates, we actually have an extremely low false positive rate,” Grinstead says.
The pipeline also produces a suggested patch and test case. A browser engineer evaluates the evidence and checks whether the patch addresses the underlying problem, rather than only the demonstrated crash. The engineer makes any necessary changes and submits the fix for another engineer’s review, which also covers code conventions and regression testing. [...]

## [14] Discord is ditching Electron for a new Rust-based client
Ars Technica | full text via Ars Technica | ~320 words

Discord has begun a gradual early-access rollout of its new Rust-based build, Discord Phoenix, to Nitro subscribers. The company promises that Phoenix will offer faster startup, improved parity across different operating systems, and reduced RAM and CPU usage. While the rollout is limited to premium subscribers for now, the client will eventually replace the existing Discord application as a free update across desktop and mobile landscapes. The company has not yet released any dates for general availability.
Discord says that new test users will be able to switch back and forth between the old and new clients without impacting any settings or messages on their accounts. Phoenix is now available for Nitro members on Windows, macOS, iOS, Android, and Linux (which was not included in the announcement initially). Nitro Basic subscribers will not be included in the tests at this time, though the company says it will “also be rolling it out to a small percentage of non-Nitro users as part of our usual A/B testing process.”
Back to the bleeding edge
The idea of Discord heading to Rust isn’t new. A 2020 blog post discussed the engineering advantages of Rust over Go for the Read States service and how Go’s garbage collector was periodically scanning the entire cache every few minutes, causing latency and CPU spikes. At the time, Discord was already implementing Rust for Go Live video capture, its own game SDK, backend services, and more. The blog goes on to share an ethos of cutting-edge development that looks like it is still applicable today. “Discord has never been afraid of embracing new technologies that look promising… If a piece of technology is promising and gives us an advantage, we do not mind dealing with the inherent difficulties and instability of the bleeding edge. This is one of the ways we’ve quickly reached 250+ million users with less than 50 engineers.” The migration eventually increased Discord’s cache capacity.

## [79] What we learned from scaling Git to 40 million repos in 3 months
TLDR Dev (Web Dev) | full text via TLDR Dev (Web Dev) | ~1913 words

What we learned from scaling Git to 40 million repos in 3 months
Git is scaling at a rate we have never seen before.
Across the industry, every major provider is taking the same approach to rearchitecting Git for agentic development: taking one massive monorepo and scaling it so thousands of agents, developers, and CI runners can push and pull from it at the same time.
At Cloudflare, we have seen our customers take a different approach to scaling, using Artifacts. Instead of everyone working inside one giant codebase, platforms and agents are spinning up repositories on demand: a new repo for every project, every agent session, and every task.
When you have tens of millions of repositories instead of one big one, you optimize for a completely different set of things: near-instant repo creation, strict isolation between every repo, zero overhead when a repo is idle, and fast programmatic access without spinning up a sandbox.
Over the last 90 days, Cloudflare Artifacts has grown roughly 5x in the last 90 days to more than 40 million repositories, with over 500,000 repositories created a day, serving about 1.5 billion operations per month.
Artifacts is now Generally Available (GA) to all Cloudflare customers, including those on the free tier. Today we’ll share how we got to our current scale, what we learned along the way, and how we rearchitected our infrastructure for the next wave of growth.
What 40M+ repos actually look like
Here are the kinds of workloads we’re seeing on Artifacts:
First, we are seeing high repository creation rates, peaking at up to 750,000 new repositories in a single day. That is mostly driven by platforms where users spin up new projects on demand, and most of these repos are much smaller and shorter lived than traditional codebases, with a median size of about 120 KB.
A large share of those projects don't start from an empty repo, either. Platforms on Artifacts fork repositories more than 60,000 times a day, often taking the exact same starter template and forking it over and over as new users start projects or as agents spin off isolated tasks.
We are also seeing Git get used through two completely different front doors. Inside a sandbox, coding agents still rely on standard git clone and git push, because every model and developer tool already knows Git. Outside the sandbox, though, the application itself rarely wants to boot a container just to inspect a file, render a directory tree, or check a commit. Direct API and Workers binding reads (readFile, readTree, readCommit) have grown over 200x since early September to more than 30 million operations a day at around 42 ms p50, and are now used by more accounts than git pull. [...]

## [23] C++26 Draft Reopened Over Contracts Objections, Now Finalized Again
InfoQ | full text via InfoQ | ~584 words

For the first time in C++ history, the C++ 26 draft, finalized last March, lost the national-body ballot and was sent back to theISO committee for further review. Most objections were centered on Contracts, which former C++ ISO committee chair Herb Sutter describes as "the most controversial feature in C++26".
During the ISO DIS (Draft International Standard) process, additional late concerns were raised about contracts, including from five NBs that raised contracts concerns for the first time and voted Disapprove on C++26 because of them.
The committee rejected a proposal to remove contracts from C++26, reaffirming "it wants to retain contracts in C++26" and "spent most of this meeting rehearing contracts concerns and working hard again to address them".
To address the criticism, the ISO committee adopted an extension to contracts. It also committed to provide "detailed rationale and timeline to inform national bodies of the history and process by which contracts were developed, concerns heard repeatedly, and decisions made".
The key changes incorporated into the revised C++26 draft include a pre<enforced>(p) label to guarantee that specific contracts are enforced, halting execution if they are violated regardless of build settings; more flexible memory allocation control in std::execution; reflection improvements to ensure more consistent behavior with modules, particularly module std; and a "[pragmatic approach to standard structural types]"(https://isocpp.org/files/papers/P3861R0.pdf), enabling types such as string_view, span, and tuple to be used as template parameters and supporting the creation of type-safe strings at compile time.
Harry Bott, CEO of the C++ Alliance, which hosted the committee meeting, said he does not consider the rejected ballot a crisis:
I don’t see a constitutional crisis or a failed standards process. I see a DIS that did not reach consensus on a national body level. WG21 prepared a draft, national bodies reviewed it, and the ballot did not confirm it. The ballot is a check built into the process, and now the process continues.
However, he advocated for introducing a mechanism for national bodies to give their feedback early.
Commenting on Sutter's article on Reddit, user Ambitious-Method-961 argued that
people who want guaranteed enforced contracts are trying to use the feature for general error handling. For me, the whole point of contracts is that you use them as part of testing your program is correct using the various modes and can then shut the whole thing off outside of testing.
User Joker_vD expressed the opposite stance, emphasizing that "it's very important to do the wrong thing very fast", which can sometimes prevent attackers from getting control of a system instead, even if at the cost of a massive outage. [...]

## [33] Quarkus Releases Version 4.0 with Vert.x 5, Hibernate ORM 8, Quarkus Data, and More
InfoQ | full text via InfoQ | ~764 words

The Quarkus team has released Quarkus 4.0, which raises the minimum Java version to 21, moves the networking layer to Eclipse Vert.x 5 and Netty 4.2, and upgrades to Jackson 3, CDI 5.0, and Hibernate ORM 8. It also introduces Quarkus Data, HTTP/3 support, an Observability dashboard in the Dev UI, and more.
Quarkus 4.0 is the first major version since Quarkus 3.0, which was released in April 2023 and previously covered by InfoQ. In the announcement, Guillaume Smet describes the new version as "two years in the making, including planning and preparation". It comes with breaking changes, which are detailed in a migration guide.
The first of these changes concerns the Java baseline: Java 21 is now the minimum version and Java 25 the recommended one. Clement Escoffier, Quarkus project co-lead, explained the reasons for the new baseline in a post published before the release:
Jakarta EE 12 sets Java 21 as the platform baseline. Each spec can decide to stay on 17, but none can go higher than 21. If Quarkus 4 started at 17, we'd need a mid-lifecycle bump to adopt these specs. That's exactly what we want to avoid.
The networking layer now runs on Vert.x 5 and Netty 4.2. Quarkus hides most of the changes from applications, although code that calls the Vert.x APIs directly may break, as callbacks have been removed in favor of Future. It is important to note that the gRPC extension is now based on the Vert.x gRPC stack.
Quarkus 4.0 also upgrades from Jackson 2 to Jackson 3, a change that the announcement describes as "very likely to affect applications moving to Quarkus 4". The core and databind packages have been renamed from com.fasterxml.jackson to tools.jackson, while the annotations keep their package. The customizer API has also changed, as the migration guide shows:
// Jackson 2
@Singleton
public class MyCustomizer implements ObjectMapperCustomizer {
    public void customize(ObjectMapper mapper) {
        mapper.enable(SerializationFeature.INDENT_OUTPUT);
    }
}
// Jackson 3
@Singleton
public class MyCustomizer implements JsonMapperBuilderCustomizer {
    public void customize(JsonMapper.Builder builder) {
        builder.enable(SerializationFeature.INDENT_OUTPUT);
    }
}
Beyond the upgrades, Quarkus 4.0 introduces Quarkus Data, an extension that aims to combine the simplicity of Panache with Jakarta Data repositories and type-safe queries. [...]

## [202] Cloudflare To Ditch Belgian DNS Service Rather Than Play Copyright Cop
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~95 words

Cloudflare will withdraw its 1.1.1.1 public DNS resolver from Belgium on January 2, 2027, rather than comply with a court order requiring it to block domains associated with unauthorized sports streaming. The move will help it avoid potential fines of $107,600 (100,000 euros) per day while it appeals the ruling but could cause significant internet disruptions for Belgian users. The Register reports: The exit of Cloudflare's 1.1.1.1 public DNS resolver from Belgium means that users of the service who are geolocated in the country -- correctly or incorrectly -- will be unable to access websites

## [181] AMD's MOAT Is Using AI Agents To Port NVIDIA CUDA Programs To ROCm/HIP
Phoronix | full text via Phoronix | ~185 words

AMD's MOAT Is Using AI Agents To Port NVIDIA CUDA Programs To ROCm/HIP
AMD published an interesting blog post today on one of their newer software projects this year MOAT, which is short for Migration Orchestration via Automated Translation.
AMD's MOAT is using AI agents for automating the porting of NVIDIA CUDA programs over to the ROCm/HIP compute stack for execution on Radeon and Instinct hardware.
As of the end of November, MOAT has completed porting of 127 programs from using CUDA to HIP. There are 119 upstream pull requests opened as a result and so far 38 of them  have been merged to the respective upstream programs.
MOAT has been used in the ROCm/HIP porting of K2, COLMAP, ALIEN, IBM Aihwkit, PyTorch3D, and the recent HIP backend in TornadoVM.
MOAT has consumed around 111 million tokens so far in the process and screening more than 500 candidate repositories. Those wishing to learn more how MOAT works or to try out MOAT for yourself can find all the details  on the AMD ROCm blog. The MOAT code is open-source under an MIT license on GitHub.

## [198] AI Agent Skills Submitted For Linux 7.5
Phoronix | full text via Phoronix | ~417 words

AI Agent Skills Submitted For Linux 7.5
The latest embrace of AI/LLMs for kernel development are ready to be introduced in Linux 7.5: AI agent skills.
The recently talked about AI agent skills for the Linux kernel are indeed aiming for inclusion in the upcoming Linux 7.5 kernel. NVIDIA engineer and longtime Linux kernel developer Sasha Levin sent the pull request to Linus Torvalds for adding the agent skills to the mainline kernel. The Linux 7.5 merge window isn't opening until later this month but Torvalds had asked kernel maintainers to get in their pull requests early due to the holidays.
The agent skills for Linux 7.5 provide guidance to AI agents for a number of common Linux kernel development tasks like helping with generating the "Fixes: " tag on patches, generating KUnit tests, writing concise patch messages and cover letters, attempting to find sibling bugs, and also deciding what patches should be candidates for backporting to stable Linux kernel patches.
Sasha wrote in today's pull request:
"Agent skills for v7.5
Add agents/ as a home for skills for coding assistants. Skills use the Agent Skills format: one directory per skill with a SKILL.md entry point. Each one points at the process documentation that covers its task and adds only what assistants tend to get wrong.
- find-fixes determines the Fixes tag of a bug fix, and returns no tag when the origin of the bug cannot be established
- stable-tag decides whether a fix goes to stable and which releases it  should reach
- find-siblings looks for the same bug elsewhere in the tree, with  Coccinelle when it is available, and reports the sites it finds
- commit-message writes or reviews commit messages, cover letters and  pull request text, keeping them short
- writing-kunit-tests, from Ted Ts'o, designs, writes, verifies and    reviews KUnit tests
coding-assistants.rst lists the skills, and its bug-fix procedure uses the first four. Those four only inspect and report: they do not change files, create commits or tags, or send mail."
Sasha did acknowledge some kernel developers are not fond of having a new agents/ top level directory and arguing it belongs under Documentation/, but Sasha notes the AI agent skills documentation is in Markdown with its own differing layout from the conventional kernel documentation.
We'll see what Linus Torvalds has to say once the Linux 7.5 merge window gets underway at month's end, but given his passion for AI, these AI agent skills will presumably make it into this next kernel version.

## [29] myQ revises terms of service after seeking “irrevocable” rights to users’ footage
Ars Technica | full text via Ars Technica | ~371 words

Earlier this month, smart garage door opener and camera brand myQ presented customers with new terms of service (ToS). As of January 6, the company said, using a myQ device meant granting the company “irrevocable” rights to any content created with the cameras, including using it for AI training.
myQ has revised those previously proposed ToS, which you can still view via the Internet Archive’s Wayback Machine that stated that users granted parent company The Chamberlain Group a “worldwide royalty-free, perpetual, irrevocable, freely sublicensable, and freely transferable right and license to store, process, and use, including, without limitation, to modify, reproduce, distribute, prepare derivative works of, reformat, translate, display, and perform, all Content… for any purpose and in any and all media…”
Those purposes could be, per the unrevised terms, “improving, training, maintaining, and developing the AI Processing Features and other artificial intelligence features, services, models, and machine learning technologies.”
Some customers were disturbed by the proposed terms (examples of those customers here and here) and felt they may be giving away too much of their rights in order to open their garage.
Ars Technica reached out to Chamberlain Group about the terms, which appeared to claim broader rights over the content taken with the company’s devices than those of other smart camera manufacturers. The company didn’t answer my specific questions, including why it has decided to change its ToS next month. A spokesperson shared a company statement acknowledging customers’ privacy concerns. The statement said, in part:
We value customer feedback and as a result we modified the terms to be simpler, transparent, and more limited in what and how their data is used. We’re also providing FAQs detailing what the changes mean for our customers.
In short, we’ve narrowed the scope of the permissions we ask customers to agree to, and we have provided clarity regarding customers’ ability to choose to opt-in or opt-out. We have also clarified that granting us these permissions will not give us unlimited rights to customers’ video or data.
The new terms are more similar to those of other smart camera vendors in that they grant the manufacturer the rights to content only for the purpose of maintaining the service. The terms state (emphasis mine):

## [178] Open-Weight Models Are Now Dominating OpenRouter
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~98 words

Open-weight AI models now account for 78% of token traffic on OpenRouter, up from 31% in December 2025, according to a report analyzing 209 billion requests and 3.13 quadrillion tokens. The shift has been driven largely by the rise of token-hungry AI agents, which accounted for 79% of the platform's token volume in November. The Register reports: "In every full week since September 28, OpenRouter has processed more tokens than in the entire year from December 2024 through November 2025," OpenRouter said in the introduction to the report. It attributes the surge in token usage to several factor

## [146] DeepSeek Plans Shanghai IPO At $250 Billion Valuation
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~100 words

Chinese AI startup DeepSeek is reportedly targeting a $250 billion valuation for an initial public offering in Shanghai, nearly triple the $90 billion valuation it achieved in an October funding round that raised $15 billion. According to Reuters, the company aims to file for the IPO by February 6 and could go public by mid-2027. From the report: DeepSeek has internally discussed the IPO valuation target in recent days, said the people. One of the people said that the company expects its revenue growth to receive a big boost from price hikes and growth in institutional adoption of its models.

## [28] RISC-V ISA Manuals Ratified as ISO/IEC 26791 International Standards
Lobsters | full text via Lobsters | ~642 words

RISC-V started as a collaborative academic initiative, quickly turning into an open standard for the global computing industry, providing a shared foundation for innovation. Today, companies and developers around the world are building with RISC-V, and the ISA is used in billions of products. To support the ecosystem’s continued growth around a shared, open ISA, RISC-V International worked to secure formal recognition within the international standards system.
In October 2025, following a comprehensive application process, RISC-V International was formally accepted as a Recognized Submitter by ISO/IEC JTC 1, the Joint Technical Committee responsible for foundational IT standards such as JPEG, MPEG, C, and C++. This status enabled RISC-V International to submit its specifications for consideration as ISO/IEC international standards, beginning with the RISC-V ISA manuals.
Now, ISO/IEC JTC 1 has ratified the RISC-V ISA Manuals for Volume I (Unprivileged Architecture) and Volume II (Privileged Architecture) as International Standards. They will soon be published as ISO/IEC 26791-1 and ISO/IEC 26791-2.
Both ballots were approved 100% with no comments through ISO/IEC JTC 1’s “one country, one vote” process. The result of this vote is that the RISC-V ISA is now the only ISA ratified as an international standard.
“The ratification of the RISC-V ISA manuals as ISO/IEC 26791 is a milestone for RISC-V and for the global computing community,” said Lu Dai, Chair of RISC-V International. “It reflects our commitment to open collaboration, customer-focused standards development, and international standardization. We are grateful to our members and the community whose work made this possible.”
Why International Standardization Matters
While RISC-V specifications have always been publicly available, formal ISO/IEC ratification elevates RISC-V from an open industry standard specification to an international standard. By utilizing the Recognized Submitter Adoption Process pathway, the RISC-V manuals remain freely accessible to every engineer, university, and enterprise worldwide while securing institutional permanence.
International standards have a special status, and serve as a neutral, trusted foundation for global R&D, trade, and digital sovereignty. Broad adoption as an ISO/IEC standard provides several key strategic advantages across the ecosystem:
- Public-Sector & Regulated Procurement: Government agencies, telecom operators, and sovereign infrastructure programs frequently require ISO/IEC standards in technical tenders. Buyers can now specify RISC-V as a requirement in their RFQ process. [...]

## [44] Article: Architecture as Code for the Agentic AI Era: Lessons from FINOS CALM
InfoQ | full text via InfoQ | ~2788 words

Key Takeaways
- Hand-drawn architecture diagrams fall out of sync with production systems almost immediately, leaving both human engineers and AI coding agents without a reliable map of system boundaries.
- The FINOS Common Architecture Language Model (CALM) uses JSON Schema and Spectral linting to turn software architectures, organizational patterns, and security controls into versioned, machine-verifiable code.
- Scaling Architecture as Code across an enterprise requires consistent repository conventions and cross-document reference resolution so that separate cybersecurity controls, platform patterns, and service architectures validate identically in local Git workflows and central registries.
- Rather than replacing service catalogs like Backstage or visualization tools like Structurizr (C4), CALM complements them by adding JSON Schema pattern inheritance and machine-enforced control validation in CI/CD.
- In agentic development workflows, machine-readable architecture models ground AI coding agents in a fraction of the tokens required to scan raw source code, catch boundary and control configuration violations via CLI validation before pull requests open, and give human reviewers a compact, auditable diff.
Why Diagrams Break Down - Especially When AI Agents Write the Code
In most regulated enterprises, launching a new service starts with a diagram. Before a team deploys a payment engine, a customer onboarding workflow, or a risk service, architects draw boxes and arrows in a visual tool, so cybersecurity reviewers, data privacy officers, and architecture review boards can verify that sensitive data is encrypted and approved platform services are used.
The diagram starts rotting the day after approval. Once a system is in production, engineers add caching layers, connect to new downstream services, or swap authentication flows in source code and infrastructure templates while the original drawing sits untouched in a wiki.
Within months, anyone who needs to understand the real architecture—a new team member, an on-call engineer during an outage, or a regulatory auditor—has to ignore the diagrams and reverse-engineer the system from code, commit history, and institutional memory.
Visual diagrams also share a deeper limitation: a build pipeline cannot validate a picture. A drawing tool cannot tell whether an arrow between a gateway and a database represents an unencrypted connection carrying customer data or a TLS 1.3 connection with mutual authentication that satisfies the bank’s policy.
The rapid adoption of AI coding agents makes this problem acute. [...]

## [41] Presentation: Not Just I/O: Using Async/Await for Computational Scheduling
InfoQ | full text via InfoQ | ~6900 words

Transcript
Orson Peters: I work at Polars. I've worked on several sorting algorithms, hashing algorithms. If you are a user of Rust, you may have heard of slotmap, which I made. I do a lot of open-source stuff, including on Polars. Almost all of my work at Polars is also on the open-source side of Polars. Some of my sorting algorithms have made it into standard libraries, so Go and Rust. In general, I am just passionate about performance on all kinds of areas, but mainly low-level, really algorithmic, SIMD, that kind of stuff. Have you heard of async/await? Have you used async/await for I/O or networking? That seems to be a common use case. Have you actually used async/await for CPU-intensive computation? It's not completely foreign to people, but definitely a lot less than I/O or networking. Hopefully, with my talk, can show you how interesting it can be to use it in that way.
When you Google async or ask ChatGPT about async, you can get all kinds of keywords to come up. You see like, it's for non-blocking, concurrency, all these distributed systems concepts, but mostly about hiding latencies. Hiding latencies in I/O, hiding latencies in network. It's very useful for that. You can represent very interesting computations and not worry about the latency as much in your code. For example, write really efficient servers, so instead of having to spawn the threads per socket, you can have one process or one thread manage many different sockets. There's all kinds of interesting efficiencies. When I think about async, I really think about cooperative multitasking in (user-space). What do I mean by that? I will go into depth on how Rust handles async/await, in this talk. I'll really dive deep into that. In general, what I mean by that is that when you call await on something, you are essentially saying, ok, now I'm blocking on this, and this provides the executor a moment to pass the execution to something else.
That's cooperative. It's only when you say, I'm going to put an await point here, at that point, we can do multitasking on that thing. There are several flavors of async/await that you'll find in languages. It's also called by different names. I use async/await throughout this talk, but some languages call it coroutines, or promises, or futures. The main flavor of async/await that you need for the technique, really, that I'm describing in this talk, is a low-level flavor. That's the flavor you'll find in Rust, or C++20, or Zig, and not so much the one that you'll find in Python, or Go, or C#, at least not yet. Maybe in the future, they'll also add tools for this. I'll get into what that means, by explaining how it works in Rust. [...]

## [40] Servo 0.9.0 (or November in Servo)
Lobsters | full text via Lobsters | ~1053 words

Servo 0.9.0 is out, with 585 commits since 0.8.0! This time we’re trying something different for this blog post, instead of going through every change in detail, we’ll cover the highlights in the post, and you can find all the details about the changes in our new curated changelog, included with the release. Thanks to all 67 contributors who made this release happen.
Popovers and dialogs
Servo now supports the popover attribute, so you can build things like menus or tooltips without JavaScript. Popovers close when you click outside them (light dismiss) or press Esc, and dialogs can do the same with closedby=“any”. Modal dialogs now block the rest of the page.
These are rendered in the top layer, supporting the ::backdrop pseudo-element which allows styling the area behind a popover or modal dialog.
Smarter forms
Forms got a lot better in this release with the addition of several features:
- The :user-valid, :user-invalid, :required, :optional, :in-range, :out-of-range and :default pseudo-classes are supported, so you can customize your form further.
- The :focus-visible pseudo-class makes the default focus ring show up only when it’s useful, like in keyboard navigation. :focus-within is supported too.
- showPicker() method on <input> elements.
- The inputmode attribute, so text fields can choose which virtual keyboard to show on touch devices (only supported on OpenHarmony for now).
- <select> dropdowns now open on mousedown, like in other browsers.
New in CSS
- align-content now works on block containers and table cells, so you can center content vertically easily.
- text-underline-offset property.
- The random() function.
- Partial support for dominant-baseline.
- Registered custom properties (@property) now animate smoothly in transitions and animations.
We’ve also fixed some issues on right-to-left pages, where scrolling now starts on the right side and lists indent properly.
Real world compat
Google Docs now loads in Servo when experimental web platform features are enabled (--enable-experimental-web-platform-features)!
WebGPU content works nicely too when enabled with the same flag, like this cloth simulation from mrdoob’s Codevember 2026:
Cookiebot consent dialogs (used on many news sites) are no longer slow, and Cloudflare’s challenge widget now shows up, although verification doesn’t pass yet.
We’re interested to hear how well your favourite websites run in Servo! Report successes in this Zulip thread or this GitHub discussion, and failures in our GitHub issues.
Faster and leaner
We’ve been working on performance over the last few months, including this last release.
Running the official Speedometer 3.1 on the same laptop, Servo’s score went from 7.66 in 0.6.0 (September) to 11.84 in 0.9.0, a 55% improvement. [...]

## [8] Jank is being renamed to ClojureNative
Hacker News | full text via Hacker News | ~602 words

Hello everyone and happy holiday season! Today, I'm sharing some very exciting news that really warms me up and makes my tail wag. jank is being renamed to ClojureNative! I'll be talking more about the migration path later in this post, but the process will span some weeks and will happen prior to the beta release.
How did this happen?
At Clojure Conj 2026, Rich Hickey approached me and offered the Clojure name to jank. This was an incredible honor. We discussed names like ClojureC++, ClojureCPP, and similar. Rich conveyed that the Clojure community is better united under the Clojure name. Combined with my talk being very well received, this year's Conj couldn't have been much better.
After the Conj, I chewed on the idea of renaming jank for several weeks and weighed the different options. Naturally, changing jank's name is going to be a large endeavor. However, if it's going to be done, the best time to do it is ASAP, especially if we can do it prior to the upcoming beta release. After exploring the existing landscape of Scala Native and Kotlin Native, I proposed ClojureNative to Rich and he accepted.
It's been a long journey since jank transitioned into being a Clojure dialect in 2022. Over the past four years, we've developed entirely in the open, built a growing community, published dozens of blog posts, given several talks, and shared hours and hours of collaboration on Twitch streams. I've mentored four different developers along the way, growing their C++ and compiler hacking skills. One thing I've learned with jank is that successful open source projects are more of a people problem than a tech problem. This is even more the case now that people are completely automating the tech side of things with LLMs. If you've worked on or with jank so far, you've been a part of this journey. Thank you!
The migration path
I have an open ticket describing all of the steps required to complete this migration. It's going to affect everything from our code to our GitHub organization to our published packages, website, and social content platforms. In practical terms for jank users, this means:
- The jank package will be called clojurenative for Ubuntu, Homebrew, Nix, AUR, etc.
- The jank binary will be deprecated in favor of cljn
- The .jank extension will be deprecated in favor of .cljn
- The :jank reader conditional will be deprecated in favor of :cljn
- The existing lein-jank, jank commons, and other packages will be published under a new clojurenative organization
Just as we have CLJS (JS), CLJR (CLR), and CLJD (Dart), we now have CLJN (Native). I will maintain support for the jank binary as a wrapper, .jank file extensions, and :jank reader conditionals for a while, to aid people in transitioning. Ultimately, these will be removed. [...]

## [32] Canva Adds Adaptive Backpressure to Queue Workers to Limit Dependency Overload
InfoQ | full text via InfoQ | ~473 words

Canva has introduced Worker Backpressure, a mechanism that dynamically adjusts queue worker concurrency based on processing failures. Integrated into its shared queue library, the approach reduces pressure on unhealthy dependencies without requiring an external coordinator. During a 32.5-hour sustained overload, workers completed 63.3 million messages while 1.8 million processing attempts failed, with only 22 messages reaching the Dead Letter Queue (DLQ).
The system addresses a failure mode in asynchronous architectures where workers continue consuming messages at full speed even when a dependency is unhealthy. Canva runs thousands of queues for workloads including asset processing, machine learning, email, and subscription reconciliation. Under normal conditions, aggressively consuming available messages minimizes latency, but continuing at that rate during an outage can generate additional failed requests and retries against an already degraded dependency.
Worker Backpressure is implemented as a feedback loop. After processing a message, the worker records success or failure. A pluggable controller uses those outcomes to maintain a backoff factor between 0.0, representing full speed, and 1.0, representing a fully backed-off worker. Once the observed failure rate exceeds a configured set point, the controller reduces the number of messages the worker can process concurrently. As failures subside, concurrency increases again.
Canva's Worker extended with Backpressure mechanism (Source: Canva Blog Post)
Canva software engineer Mikalai Barysau described the mechanism as
a feedback loop around the worker's calls to its dependency.
The implementation operates locally, without an external coordinator or additional network calls. Canva says its runtime path adds two arithmetic operations: updating the backoff factor after an outcome and scaling requested concurrency during queue polling.
The approach differs from related mechanisms. Netflix's concurrency-limits library dynamically adjusts concurrency based on latency, timeouts, and rejected requests, using AIMD and Vegas-based algorithms. Cloudflare Queues consumer concurrency adjusts concurrent consumers using backlog and failed invocation rates, primarily to scale processing capacity. It also supports maximum concurrency limits when upstream capacity is fixed, trading backlog growth for reduced pressure on dependencies.
Canva reports two production tests. During an approximately four-hour cloud provider outage, workers processed 1,610,173 successful messages and recorded 498 errors, with one message added to the DLQ. During the second incident, 63.3 million messages completed while 1,795,025 processing attempts failed, producing 22 DLQ messages over 32.5 hours. [...]

## [173] SpaceX-inspired heat pump startup raises $320M to cool data centers
TechCrunch | full text via TechCrunch | ~393 words

Heat pump startup Karman Industries on Friday said it had raised $320 million at a $1.6 billion post-money valuation on the back of a pivot from industrial heat to data center cooling.
When Karman launched just over two years ago with a $4 million pre-seed round, it had its eye on replacing natural gas in industrial applications with high-powered heat pumps built using turbomachinery similar to those used in rocket engines. But as the data center boom took hold, the company used its expertise in moving heat to launch a cooling system it calls a heat processing unit, or HPU, earlier this year.
As server racks become denser — Nvidia’s Rubin Ultra rack will reportedly draw 600 kilowatts when it debuts next year — managing the heat they generate has become a significant challenge for data center operators.
Karman claims that its HPU, which can move 10 megawatts of heat, can replace five conventional chillers while using 10% less power.
The compressor within turbomachinery typically spins at tens of thousands of rotations per minute. That high speed allows the device to move large amounts of heat with a much smaller footprint, a combination that’s a boon for crowded data center campuses. Karman says it takes up 80% less space than conventional equipment.
The system doesn’t use water, either, instead relying on carbon dioxide as the working fluid to move heat from GPUs out of the data center.
The company is one of several startups developing heat pumps that use carbon dioxide. Unlike other refrigerants, the gas has a low global warming potential. For comparison, R-134a, a widely used refrigerant, warms the atmosphere 1,430 times more than the same amount of CO2, making leaks and processing harmful to the climate. Carbon dioxide is also nonflammable and doesn’t contain PFAS.
Such environmental concerns may not matter in the U.S. today, but for data center developers looking to standardize their designs worldwide, it could be a selling point for Karman and others.
The Series B round was led by Interlagos and Riot Ventures, with participation from Google, Microsoft, Jane Street, and other investors. The funding will help build the company’s Gigawerx-1 factory near Los Angeles, where it plans to produce its first commercial units in summer 2027.
Karman said it has customer demand for more than 3 gigawatts of HPUs, which would be about 3,000 units.

## [60] sqlite-utils 4.3
Simon Willison's Blog | full text via Simon Willison's Blog | ~171 words

10th December 2026
As is increasingly the case this month, recording an advent calendar video about migrations in sqlite-utils inspired me to add a new feature: you can now create and update migration files using the CLI. Here's an example:
sqlite-utils create-table creatures.db \
  creatures id integer name text --pk id -R
sqlite-utils add-column creatures.db \
  creatures weight float --record
-R is short for --record - in both cases it means that instead of applying the specified change to the database that change should instead be written to a migrations.py file.
Having constructed that file, you can apply those migrations to a database like this:
sqlite-utils migrate creatures.db
Recent articles
- dbshare.town publishes SQLite databases via AT Protocol and Bluesky - 9th December 2026
- A web app for running live transcription through Cohere Transcribe 2 - 7th December 2026
- Lenny's Podcast: Coding is solved—now what do we do? - 29th November 2026
- Code-driven AI illustrations are more useful than images from dedicated image models - 28th November 2026

## [84] A 10x faster Hebrew Date algorithm
Lobsters | full text via Lobsters | ~7634 words

11 December 2026
See also: Fast Easter. Coming soon: Fast Tabular Islamic & Persian Calendars.
Note: You do not need prior knowledge of the Hebrew Calendar to follow this article.
The Hebrew calendar is the hard mode of calendar algorithms.
It is much more complex than any algorithmic / non-observational calendar in general use today. As such, few have tried to optimise it, leaving a lot on the table.
To summarise its complexity:
- It has 6 possible year lengths.
- Years can have 12 or 13 months.
- Its pattern repeats after 689,472 years (the western calendar repeats after only 400 years).
- It models the solar-year, the lunar-phase, and the mean-solar day with embedded constants.
- It specifies new-years-day based on the above (which bounces around a lot), but sometimes delays the new year by 1-2 days to avoid religious dates falling on the wrong day of the week!
Most Hebrew date conversion algorithms are around 10-15 times slower than equivalent Gregorian (Western) date algorithms (on throughput).
In this article, I will outline how I achieved the following seemingly impossible feat:
A rata-die (day-count) can be converted to a Hebrew Year, Month and Day as fast as the majority of equivalent Gregorian (Western) date algorithms, including faster than Howard Hinnant's  2014 civil_from_days function;
Faster as measured in a scalar throughput loop on Apple M4 Pro Processor and AMD Ryzen 9 9950X3D Processor.
A reference C++ implementation is available as open source software .
Here's how it stacks up against existing Hebrew date libraries:
Relative Speeds of Fastest AlgorithmsAs measured in a scalar throughput benchmark, Apple M4 Pro, Clang 22.1.8
(smaller numbers = faster)
These benchmark results show the results on the best-case platform. See the benchmark section for latency results and results on other platforms.
The new benchmark bar is so tiny I had to shrink the font-size in it.The new benchmark bar is so tiny it's easy to miss.
Some of these existing Hebrew date libraries store partial results in RAM, to speed up subsequent computations.
The benchmark shows the non-cached versions (the raw algorithmic speed).
The new algorithm (uncached) has higher throughput than those cached versions.
Given the scale, it starts to make sense to compare it to the simpler fast-Gregorian date functions:
Relative Speeds of Fastest 32-Bit Gregorian and Hebrew AlgorithmsAs measured in a scalar loop benchmark, Apple M4 Pro, Clang 22.1.8
(smaller numbers = faster)See benchmark section.
Relative Speeds of Fastest 32-Bit Gregorian and Hebrew AlgorithmsAs measured in a scalar loop benchmark, AMD Ryzen 9 9950X3D, Clang 20.1.2
(smaller numbers = faster)See benchmark section. [...]

## [57] Formal Methods Theater
Lobsters | full text via Lobsters | ~1181 words

Formal Methods Theater
Signs you're just wasting everyone's time
Formal methods is suddenly really hot, what with the AI labs proving lots of C code and changing mathematics as we know it. Now that agents can handle the most hard-boring1 parts of formalization, everybody is trying to jump on the bandwagon and claim that they're now using formal methods to make their code correct.
I'm rapidly seeing the appearance of what I call formal methods theater. Much like security theater is performative security without making software any more secure, formal methods theater is performative verification without making software any safer.
In no particular order, some signs you might be doing formal methods theater:
You use TLA+ and Lean for your formal verification without actually evaluating if they're the right tools for the job.
I love TLA+ and built my career off it, but it's not the right tool for everything. When I see people writing specs in TLA+ that could have been done more easily in P or nuXmv or something else, I immediately worry that they don't know what tools are available and are just going with what an AI/the public said. Same goes with automatically defaulting to Lean, although there are fewer robust options in that space.
FM doesn't help with what you're doing.
I see this a lot with people "proving legal loopholes" or "proving that a bug exists". Then the proof is literally a reimplementation of the system in Lean along with the statement that my_add(2,3) != 5, therefore my_add is wrong. This is just laundering a unit test through formal methods.
You can't read your own specification.
AKA "you had an AI write the whole spec without human guidance." It's often okay to have AI do the heavy lifting, but if you can't even read the spec, you can't tell if the AI made any mistakes or captured your intent correctly.
You can't answer the question "what if the spec doesn't match the code?"
(Or, in the AI era, "what if the AI mistranslated the code into the spec/proof language?")
It's okay for your answer to be "I thought about it and decided to leave it as a risk", because that at least means you thought about it. I'm talking more about people who haven't encountered the question at all, which means no exposure to FM outside of hype media.
You don't know what properties you proved correct.
Formal methods can only show that code conforms to a specification (or that code has specific properties).2 If you proved your code correct but can't describe what "correct" means, then you haven't done anything useful.
You only have weak unit properties.
By unit property I mean one that is basically trivially refutable by a single step, like "IncCounter never changes a counter by 2". [...]
