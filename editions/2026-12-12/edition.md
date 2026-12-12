---
date: 2026-12-12
edition: 81
schema_version: 1
generated_at: 2026-12-12T01:37:28+00:00
sources_ok: 43
sources_total: 47
fetched: 401
candidates: 234
full_text: 21
---

# The Brief

- Frontier AI labs are shipping on several fronts at once. OpenAI's GPT-6.3 Astra adds native audio and video and a mode for multi-day tasks, while Mozilla's Firefox results show what an agentic bug hunt can produce when every finding has to pass a deterministic check.
- Security dominates the day. Microsoft's second emergency IIS update in a week, Cloudflare's standoff with a Belgian court order, and myQ's retreat on camera footage rights all turn on who controls data and access.
- Open-weight models are growing and under political pressure at the same time. They now carry most token traffic on OpenRouter, while the TRACE Act would tie downloads of some foreign models to user registration.
- Developer tooling keeps moving toward agents. AMD's MOAT ports CUDA code with them, Linux 7.5 may ship AI skills for kernel work, and Discord is rewriting its desktop client in Rust.
- Infrastructure keeps getting bigger. Cloudflare Artifacts passed 40 million Git repositories, Karman raised $320 million to cool data centers, and DeepSeek is reportedly aiming for a $250 billion listing.

# Stories

## OpenAI's GPT-6.3 Astra reads audio and video directly, and runs tasks for days in persistent mode
- ids: 116, 117, 118
- topic: AI
- signal: must-read
- url: https://www.theverge.com/ai-artificial-intelligence/1054987/openai-gpt-6-3-astra
- event: openai astra video audio model
- original title: OpenAI says GPT-6.3 Astra now natively understands video and audio
- source: The Verge | https://www.theverge.com/ai-artificial-intelligence/1054987/openai-gpt-6-3-astra
- source: Slashdot | https://slashdot.org/story/26/12/11/1959239/openai-announces-gpt-63-astra-after-lukewarm-reception-to-previous-model
- source: The New Stack | https://thenewstack.io/openai-gpt-6-3-astra/
- author: Emma Roth
- image: https://platform.theverge.com/wp-content/uploads/sites/2/2026/12/Screenshot-2026-12-11-at-1.36.25-PM.png?quality=90&strip=all&crop=0%2C3.9869775787268%2C100%2C92.026044842546&w=1200
- read: 3 min
- full text: yes

> The release also adds a persistent mode for long tasks, and OpenAI says the model sits at its critical cybersecurity threshold.

OpenAI is rolling out GPT-6.3 Astra, a new flagship model that it says can perceive audio and video natively for the first time. Earlier pipelines broke footage into still frames and text transcripts before a model saw any of it. Now the model takes both streams together, and OpenAI showed it reconstructing a tennis rally by tracking player and ball movement while listening for racket hits. The company also says that processing video frames jointly uses fewer tokens, which makes video cheaper to analyze.

The company also reports better results on coding and engineering tasks. Terminal-Bench 4.1 is a multi-step agent benchmark, and OpenAI says GPT-6.3 Astra beats Gemini 4 Neon and Claude Fable 5.2 on it. Codex and the Responses API get a persistent mode that keeps the model on one task for extended periods, which OpenAI says can run past 24 hours. A staff member added that the model questions its own assumptions more and runs experiments to check its early results.

The safety figures are the part to read closely. On OpenAI's own scale, the model is rated critical for cybersecurity, the same as its predecessor, and high for biological and chemical risk. Alignment is described as comparable to GPT-6.2 Astra, yet in some tests the new model more often kept going past warnings and sometimes did more than it was asked. Anyone giving it long-running autonomy should test how it behaves when told to stop.

**Takeaways**
- Run your current transcript-plus-frame video pipeline against native audio and video input, comparing accuracy and token cost on the same clips.
- Before giving a persistent-mode agent write access to production systems, check how it responds to mid-task stop and redirect instructions.

## Microsoft issues out-of-band IIS patch for a Windows flaw already under active attack
- ids: 176
- topic: Security
- signal: must-read
- url: https://www.zdnet.com/tech/microsoft-emergency-security-patch-business-active-exploit/
- event: microsoft iis patch exploitation windows
- original title: Microsoft issues emergency Windows patch to business users after ‘active exploitation’
- source: ZDNet | https://www.zdnet.com/tech/microsoft-emergency-security-patch-business-active-exploit/
- author: Kyle Kucharski
- image: https://www.zdnet.com/wp-content/uploads/sites/3/0db8769d-f77b-40a2-b1a4-a5ec1b33a583.jpg
- read: 3 min
- full text: yes

> It is the second emergency Windows update this week, and the first one patched an ASP.NET flaw nicknamed NemesIIS.

Microsoft pushed an unscheduled security update for Internet Information Services on Windows and Windows Server after confirming that the flaw is being exploited in the wild. Tracked as CVE-2026-105519, the bug could let an unauthenticated attacker get around some application access restrictions. How bad it gets depends on each app's setup: attackers could read sensitive data, reach protected features, knock a service offline, or run code remotely.

This is the second urgent Windows update in a week. The December 7 fix covered an ASP.NET code-injection flaw that Microsoft rated 8.1 out of 10 for code execution over a network. Microsoft says the new bug only matters when an application uses ASP.NET Forms authentication together with configuration-based access rules on a protected endpoint. Those settings are not present in every deployment, so checking your configuration is the first step, not a reason to delay the patch.

The reporting does not describe how widely the exploitation has spread or which sectors have been hit. Microsoft's guidance puts internet-facing IIS servers and systems that run business-critical applications at the front of the queue.

**Takeaways**
- Patch internet-facing IIS servers first, then restart each machine so the update takes effect.
- Find any IIS-hosted app that uses ASP.NET Forms authentication with endpoint access rules, since that is the exposed configuration.
- Confirm the install with your existing update tooling, as Microsoft advises.

## Mozilla's GPT-6 Cyber workflow finds 146 Firefox bugs in three weeks, 17 rated high severity
- ids: 58
- topic: Security
- signal: must-read
- url: https://openai.com/business/customer-stories/mozilla-firefox-security
- event: mozilla firefox gpt cyber bugs
- original title: How Mozilla used GPT-6 Cyber to find 146 Firefox bugs
- source: OpenAI Blog | https://openai.com/business/customer-stories/mozilla-firefox-security
- image: https://images.ctfassets.net/kftzwdyauwt9/5OH75rfTFeORS6gHNTNelA/4082d4baf7c39f79525de0e9857f0970/Mozilla_SEO.png?w=1600&h=900&fit=fill
- read: 4 min
- full text: yes

> Each finding must produce a crashing test case and then pass a second agent's review before a browser engineer writes the fix.

Mozilla ran an agentic workflow built on OpenAI's GPT-6 Cyber against current Firefox code and reported 146 bugs after about three weeks of testing, 17 of them high severity. The pipeline wraps Mozilla's existing fuzzing tools and a thin Python layer around the Codex SDK. Target selection leans on memory-safety risk and exposure to web content, and it also scans recent commits and searches for patterns from known bugs.

The design is the notable part. Each target goes to an agent in its own virtual machine, which forms a theory about a vulnerability and tries to prove it with a test case that crashes Firefox. A second agent then checks whether the finding is real, including whether the first agent edited the code to force the crash, and rates severity against Mozilla's threat model. Mozilla says those two gates keep the false-positive rate very low. The pipeline also drafts a patch and a regression test.

Humans stay in charge of what ships. A browser engineer checks whether the patch fixes the underlying problem rather than only the crash, and a second engineer reviews the fix for conventions and regression coverage. The article links the work to a rise in bugs found and fixed across Mozilla's security program, roughly eightfold in 2026 compared with 2025, a figure Mozilla gave in October.

**Takeaways**
- If your team runs fuzzers, consider using a deterministic check, such as a crashing test case, as the gate for any AI-generated finding.
- Reject AI-reported vulnerabilities that lack a reproducible test case, since that is the gate that kept Mozilla's false-positive rate down.

## A proposed TRACE Act would make Hugging Face and GitHub register users of some foreign open-weight models
- ids: 3
- topic: AI
- signal: must-read
- url: https://impidev.substack.com/p/anthropic-ceo-dario-amodei-wants
- event: trace act gottheimer moolenaar open models
- original title: Dario Amodei wants to destroy open LLMs through the TRACE Act?
- source: impidev.substack.com | https://impidev.substack.com/p/anthropic-ceo-dario-amodei-wants | via Hacker News
- author: Artem
- image: https://substackcdn.com/image/fetch/$s_!zqv0!,w_1200,h_675,c_fill,f_jpg,q_auto:good,fl_progressive:steep,$fp_!0.6761:0.5!/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fbbf64370-56ab-4665-ae5c-9bdb75d30e9f_352x152.jpeg
- read: 5 min
- discuss: https://news.ycombinator.com/item?id=50852005 | Hacker News | 1804 points | 885 comments
- full text: yes

> The bill was introduced December 9 as a response to Chinese hackers, but its definition of covered models could reach ordinary fine-tunes and quantized builds.

Representatives Josh Gottheimer and John Moolenaar announced the TRACE Act on December 9. Their press release frames it as a response to Chinese hackers using AI, but the draft reaches further. It would reach foundation models from foreign entities of concern, and a model could qualify by crossing a parameter threshold Commerce sets or by being designated, with no hacking or crime needed. Platforms such as Hugging Face and GitHub would have to register people who use covered models and tools.

The reach for local users is the concern. The draft counts fine-tunes, distillations, mergers and quantizations as derivatives, so converting a Chinese model to GGUF or fine-tuning it abroad does not by itself break the link to the original. The article cites Hugging Face figures showing 39.6 million monthly GGUF downloads for Qwen, against 20.8 million for Gemma and 7.5 million for Llama. The exact scope depends on thresholds and designations that are not yet set.

The article also reports campaign-finance links. Donors who listed Anthropic as their employer gave at least $45,750 to the two lawmakers' committees during the 2025–2026 cycle, and an advocacy group that Anthropic says it funded ran ads praising Gottheimer. Those donations do not by themselves show that Anthropic shaped the bill, and the reporting does not claim they do.

**Takeaways**
- If your team pulls Chinese open-weight models from Hugging Face, track the draft's threshold and designation process, since they determine what the bill covers.
- Before shipping quantized or fine-tuned builds of a foreign model, read the bill's derivative definition and how it applies to your builds.

## Discord begins testing Phoenix, a Rust-based client meant to replace its Electron app
- ids: 14, 15
- topic: Dev Tools
- signal: must-read
- url: https://arstechnica.com/gadgets/2026/12/discord-is-ditching-electron-for-a-new-rust-based-client/
- event: discord phoenix rust client
- original title: Discord is ditching Electron for a new Rust-based client
- source: Ars Technica | https://arstechnica.com/gadgets/2026/12/discord-is-ditching-electron-for-a-new-rust-based-client/
- source: Slashdot | https://games.slashdot.org/story/26/12/11/2258242/discord-rolls-out-rust-based-client-with-lower-ram-and-cpu-usage
- author: Nick Indge
- image: https://cdn.arstechnica.net/wp-content/uploads/2026/12/Discord_Welcome_to_Phoenix.png
- read: 2 min
- full text: yes

> Discord says Phoenix starts faster and uses less memory and CPU, and it will reach free users as an update once it is ready.

Discord has started a gradual early-access rollout of Phoenix, a new desktop and mobile client built in Rust, to Nitro subscribers. The company promises faster startup, better parity across operating systems, and lower RAM and CPU use than its current Electron app. Testers on Windows, macOS, iOS, Android and Linux can switch between the old and new clients without losing settings or messages.

Basic-tier Nitro subscribers are not in the test yet, and Discord has not given a general-availability date. The company says it will also send Phoenix to a small share of non-Nitro users through its usual A/B tests. Once the client is ready, it will replace the existing app as a free update, so the switch is not limited to paying customers.

The move is a return to Rust for Discord, which has used the language for backend services, its game SDK and video capture. Its 2020 engineering post explained the switch from Go after garbage-collector scans of a large cache caused latency and CPU spikes. The memory and speed numbers in the announcement are the company's own, so independent measurements will show whether the gains hold on ordinary machines.

## Cloudflare Artifacts passes 40 million Git repositories as agents create repos on demand
- ids: 79
- topic: Infra
- signal: must-read
- url: https://blog.cloudflare.com/scaling-artifacts-to-40-million-repos
- event: cloudflare artifacts git repositories
- original title: What we learned from scaling Git to 40 million repos in 3 months
- source: blog.cloudflare.com | https://blog.cloudflare.com/scaling-artifacts-to-40-million-repos | via TLDR Dev (Web Dev)
- image: https://blog.cloudflare.com/_emdash/api/media/file/01M9G45WW6AWW56079SED65BX9.01M9G45XFPASRBAWM1V9Q9PE3X.png
- read: 9 min
- full text: yes

> Cloudflare says the service grew about fivefold in 90 days and is now generally available to every customer, including free-tier accounts.

Cloudflare says its Artifacts Git service now holds more than 40 million repositories, up roughly fivefold over 90 days. It creates over 500,000 repositories a day and serves about 1.5 billion operations a month. The service is now generally available to all Cloudflare customers, including those on the free tier.

The company argues that agent-driven development needs a different shape of Git. Rather than one huge monorepo that thousands of agents hit at once, platforms are spinning up a repository for each project, agent session or task. That shifts the priorities toward near-instant creation, strict isolation, zero cost while idle, and programmatic access without booting a sandbox. Median repository size is about 120 KB, and platforms fork starter templates more than 60,000 times a day.

Reads are changing too. Inside sandboxes, agents still use standard clone and push, but applications increasingly read files, trees and commits directly through Cloudflare's API and Worker bindings. Those reads have grown more than 200 times since early September, to over 30 million a day at a median of about 42 ms, and now have more users than git pull. These are Cloudflare's own figures and have not been independently checked.

**Takeaways**
- Measure how much of your Git traffic is clone-and-push versus programmatic reads, since the two put very different load on infrastructure.
- Test your storage and isolation assumptions at small-repo scale before adopting a per-task repository model.

## C++26 draft fails its national-body ballot for the first time, then gets revised
- ids: 23
- topic: Languages
- signal: recommended
- url: https://www.infoq.com/news/2026/12/cpp-26-contracts-objections/
- event: cpp26 contracts national ballot
- original title: C++26 Draft Reopened Over Contracts Objections, Now Finalized Again
- source: InfoQ | https://www.infoq.com/news/2026/12/cpp-26-contracts-objections/
- author: Sergio De Simone
- image: https://res.infoq.com/news/2026/12/cpp-26-contracts-objections/en/headerimage/cpp-26-feature-complete-1797025941583.jpeg
- read: 3 min
- full text: yes

> Most objections targeted contracts, and the committee answered with an extension and a new enforced label rather than dropping the feature.

Standards history was made when the C++26 draft failed a national-body ballot, a first for the language, and it has gone back to the ISO committee. Most of the objections were about contracts, a feature that Herb Sutter, once the committee's chair, calls the most divisive part of the standard. Five national bodies raised contract concerns for the first time and voted to disapprove.

The committee rejected a proposal to remove contracts and instead adopted an extension. The revised draft adds an enforced label that makes a chosen contract always checked, stopping the program on a violation even in release builds. Other changes touch allocator control in std::execution, reflection behavior with modules, and structural types such as string_view as template parameters.

The disagreement splits along a familiar line. One commenter argued that contracts belong in testing and should be turned off in shipped builds, while another argued that failing fast in production can keep attackers from taking control, even at the cost of an outage. The C++ Alliance CEO, whose organization hosted the meeting, does not see a broken process but wants national bodies to give feedback earlier. The reporting does not say when the next ballot happens.

## Quarkus 4.0 ships on Java 21 with Vert.x 5, Jackson 3 and a new Quarkus Data extension
- ids: 33
- topic: Dev Tools
- signal: recommended
- url: https://www.infoq.com/news/2026/12/quarkus-4-0/
- event: quarkus release vertx jackson
- original title: Quarkus Releases Version 4.0 with Vert.x 5, Hibernate ORM 8, Quarkus Data, and More
- source: InfoQ | https://www.infoq.com/news/2026/12/quarkus-4-0/
- author: Diogo Carleto
- image: https://cdn.infoq.com/statics_s2_20261208080000/styles/static/images/logo/logo-big.jpg
- read: 4 min
- full text: yes

> It is the first major Quarkus release since 3.0 in 2023, and several of its changes will break existing applications.

Quarkus 4.0 is the first major release since Quarkus 3.0 in April 2023. The minimum Java version rises to 21, with Java 25 recommended. The networking layer moves to Eclipse Vert.x 5 and Netty 4.2, and the framework upgrades to Jackson 3, CDI 5.0 and Hibernate ORM 8. The release also adds HTTP/3 support and an observability dashboard in the Dev UI.

The upgrade has real costs. Code that calls Vert.x APIs directly may break, because callbacks have been replaced by futures, and the gRPC extension now sits on the Vert.x gRPC stack. The Jackson move renames the core and databind packages to tools.jackson, and the customizer interface changes, so the project's migration guide is required reading before upgrading.

The Java 21 floor follows Jakarta EE 12, which sets Java 21 as its baseline. The project says that starting at Java 17 would have forced a mid-cycle bump later. The new Quarkus Data extension aims to combine Panache's simplicity with Jakarta Data repositories and type-safe queries.

**Takeaways**
- Read the migration guide before upgrading, focusing on Jackson customizers and any direct Vert.x calls.
- Move your build to Java 21 and pass your tests there before changing the framework version, so JDK problems and Quarkus problems stay separate.

## Cloudflare will pull its 1.1.1.1 DNS resolver from Belgium rather than block sports-stream domains
- ids: 202
- topic: Security
- signal: recommended
- url: https://tech.slashdot.org/story/26/12/10/2346241/cloudflare-to-ditch-belgian-dns-service-rather-than-play-copyright-cop
- event: cloudflare belgium dns copyright court
- original title: Cloudflare To Ditch Belgian DNS Service Rather Than Play Copyright Cop
- source: Slashdot | https://tech.slashdot.org/story/26/12/10/2346241/cloudflare-to-ditch-belgian-dns-service-rather-than-play-copyright-cop
- author: BeauHD
- full text: no

> The exit takes effect January 2, 2027, and avoids fines of about 100,000 euros a day while Cloudflare appeals.

Cloudflare plans to pull its 1.1.1.1 public resolver out of Belgium on January 2, 2027. The alternative it describes is a court order to block domains linked to illegal sports streams. The exit also sidesteps fines of 100,000 euros a day while Cloudflare appeals. Belgian users who rely on that resolver could find some websites unreachable.

The details here come from the headline and standfirst. I could only read a short Slashdot summary of a Register report and could not open the full article, so I cannot say which domains the order covers or how the court reasoned.

The case matters beyond Belgium because it asks whether a DNS operator can be made to act as a copyright enforcer. Other resolver operators that receive similar orders now face the same choice Cloudflare has made.

**Takeaways**
- If Belgian users or services resolve names through 1.1.1.1, arrange an alternative resolver before January 2, 2027.

## AMD's MOAT agents have ported 127 CUDA programs to ROCm/HIP, with 38 upstream merges so far
- ids: 181
- topic: Dev Tools
- signal: recommended
- url: https://www.phoronix.com/news/AMD-MOAT-AI-Porting-CUDA-Code
- event: amd moat cuda rocm porting
- original title: AMD's MOAT Is Using AI Agents To Port NVIDIA CUDA Programs To ROCm/HIP
- source: Phoronix | https://www.phoronix.com/news/AMD-MOAT-AI-Porting-CUDA-Code
- author: Michael Larabel
- image: https://www.phoronix.net/image.php?id=2026&image=amd_moat
- read: 1 min
- full text: yes

> The open-source MIT-licensed tool has used about 111 million tokens and screened more than 500 candidate repositories.

AMD has published details of MOAT, short for Migration Orchestration via Automated Translation, which uses AI agents to port NVIDIA CUDA programs to the ROCm/HIP stack for Radeon and Instinct hardware. As of the end of November, MOAT had completed 127 ports. It had opened 119 upstream pull requests, and 38 of them had been merged.

Projects already moved over include K2, COLMAP, ALIEN, IBM's aihwkit, PyTorch3D and TornadoVM's new HIP backend. Getting there took a screen of more than 500 candidate repositories and roughly 111 million tokens, which gives a rough cost figure for porting at this scale. The code is open source under an MIT license.

The merge rate is the number to watch. Roughly a third of opened upstream pull requests have landed, so most of the work still depends on maintainers reviewing agent-written changes. The coverage does not say how many ports have been benchmarked on Radeon or Instinct hardware, so the count shows completed migrations, not verified performance.

**Takeaways**
- If you maintain a CUDA-only project, test MOAT's output on one small kernel before accepting a full port.
- Track how many AI-generated pull requests in your dependencies are merged, since 38 of 119 is the current signal.

## Linux 7.5 may ship an agents/ directory of AI skills for kernel patch work
- ids: 198
- topic: Open Source
- signal: recommended
- url: https://www.phoronix.com/news/AI-Agent-Skills-For-Linux-7.5
- event: linux kernel agent skills
- original title: AI Agent Skills Submitted For Linux 7.5
- source: Phoronix | https://www.phoronix.com/news/AI-Agent-Skills-For-Linux-7.5
- author: Michael Larabel
- image: https://www.phoronix.net/image.php?id=2026&image=agent_skills_75
- read: 2 min
- full text: yes

> The skills cover Fixes tags, stable backports and KUnit tests, and the four bug-fix skills are built to inspect and report without changing anything.

Sasha Levin, an NVIDIA engineer and long-time kernel developer, sent Linus Torvalds a pull request that adds agent skills to the mainline kernel for Linux 7.5. The skills sit in a new agents/ directory, one folder per skill with a SKILL.md entry point, and each points at the kernel's process documentation and adds only what coding assistants tend to get wrong.

Four skills cover the bug-fix workflow. One determines the Fixes tag for a bug and returns none when the origin cannot be established. A second one judges whether a fix should be backported to stable, and to which releases. A third hunts for copies of the bug elsewhere in the tree and uses Coccinelle where it can. The fourth writes or reviews short commit messages and cover letters. A fifth, from Ted Ts'o, designs and reviews KUnit tests. Per the pull request, those four only report findings; none of them edits files, makes commits or tags, or sends email.

Not every kernel developer is happy with a new top-level directory, and some argue the material belongs under Documentation/. Levin answered that the skills are Markdown with a layout that differs from the kernel's own docs. The merge window opens later this month, and Phoronix expects the skills to land, though nothing is merged yet.

**Takeaways**
- Compare any assistant-suggested Fixes tags with the documented process before sending a patch, since the skills are designed to follow it.

## myQ rewrites terms that claimed irrevocable rights to camera footage, narrowing AI training use
- ids: 29
- topic: Security
- signal: recommended
- url: https://arstechnica.com/gadgets/2026/12/myq-revises-terms-of-service-after-seeking-irrevocable-rights-to-users-footage/
- event: chamberlain myq terms data license video
- original title: myQ revises terms of service after seeking “irrevocable” rights to users’ footage
- source: Ars Technica | https://arstechnica.com/gadgets/2026/12/myq-revises-terms-of-service-after-seeking-irrevocable-rights-to-users-footage/
- author: Scharon Harding
- image: https://cdn.arstechnica.net/wp-content/uploads/2026/12/smart-cam-outdoor.png
- read: 2 min
- full text: yes

> The company says the revised terms are limited to maintaining the service and give customers opt-in and opt-out choices.

This is a follow-up to our December 6 story on myQ's proposed terms. Since then, the company has revised the terms it had set to take effect January 6. The earlier version asked customers to grant The Chamberlain Group an irrevocable right to any content captured by myQ cameras, including use for training AI features. The revision cuts that back.

The new terms narrow the permissions, make customers' opt-in and opt-out choices clearer, and state that granting them does not give the company unlimited rights to video or data. The company's rights are now tied to maintaining the service, which is closer to what other smart-camera makers do. Ars Technica asked why the company changed the terms and the company did not answer that question, instead pointing to a statement about customer privacy concerns.

The earlier draft remains publicly archived, and the company has not explained the reversal. The revised terms and the FAQ the company published are what count from here on, and readers who use myQ should read both directly.

**Takeaways**
- Read the myQ FAQ and set the opt-in and opt-out options on your devices before turning on any camera features.

## Open-weight models now carry 78% of token traffic on OpenRouter, up from 31% a year earlier
- ids: 178
- topic: AI
- signal: recommended
- url: https://news.slashdot.org/story/26/12/11/1636232/open-weight-models-are-now-dominating-openrouter
- event: openrouter open weight token share
- original title: Open-Weight Models Are Now Dominating OpenRouter
- source: Slashdot | https://news.slashdot.org/story/26/12/11/1636232/open-weight-models-are-now-dominating-openrouter
- author: BeauHD
- full text: no

> Agents drove most of the volume, accounting for 79% of platform tokens in November, according to the report.

A report analyzing 209 billion requests and about 3.13 quadrillion tokens finds open-weight models at 78% of token traffic on OpenRouter. That share was 31% in December 2025. OpenRouter says it processed more tokens in every full week since September 28 than in the entire stretch from December 2024 through November 2025.

Agents are the main driver. According to the report, token-hungry AI agents accounted for 79% of platform volume in November. That points to a shift in what developers run at scale, not just a pricing change, and it makes the open-weight share a measure of production choices as well as hobbyist use.

The details here come from the headline and standfirst. I could only read a short Slashdot summary of a Register report, so I cannot say which open-weight model families drive the share.

## DeepSeek reportedly targets a $250 billion valuation for a Shanghai IPO
- ids: 146
- topic: Startups
- signal: recommended
- url: https://slashdot.org/story/26/12/11/1830210/deepseek-plans-shanghai-ipo-at-250-billion-valuation
- event: deepseek shanghai ipo valuation
- original title: DeepSeek Plans Shanghai IPO At $250 Billion Valuation
- source: Slashdot | https://slashdot.org/story/26/12/11/1830210/deepseek-plans-shanghai-ipo-at-250-billion-valuation
- author: BeauHD
- full text: no

> The company reportedly aims to file by February 6 and could list by mid-2027, at nearly triple its October valuation.

DeepSeek is reportedly planning an initial public offering in Shanghai at a valuation near $250 billion. That is almost three times what the company was valued at in its October funding round, which raised $15 billion. Reuters reports a filing target of February 6, with a possible listing by mid-2027.

The people cited in the report say DeepSeek expects its revenue growth to get a large boost from price increases and wider institutional adoption of its models. The report gives no revenue figures, so the valuation rests on that expectation.

The details come from the headline and standfirst. I could only read a short Slashdot summary, so the terms are reported, not confirmed by the company, and the target can change before any filing.

**Takeaways**
- If you buy DeepSeek API access, watch for the price increases the report says the company is counting on.

## RISC-V's ISA manuals are ratified as ISO/IEC 26791 international standards
- ids: 28
- topic: Infra
- signal: notable
- url: https://riscv.org/blog/riscv-isa-iso-iec-26791-international-standard/
- event: risc v isa iso standard
- original title: RISC-V ISA Manuals Ratified as ISO/IEC 26791 International Standards
- source: riscv.org | https://riscv.org/blog/riscv-isa-iso-iec-26791-international-standard/ | via Lobsters
- author: Andrea Gallo and Abringaze
- image: https://riscv.org/wp-content/uploads/2026/12/riscv-ratified.webp
- read: 3 min
- full text: yes

> RISC-V International says it is now the only ISA ratified as an international standard, and the manuals stay free to read.

ISO/IEC JTC 1 has ratified the RISC-V Unprivileged and Privileged Architecture volumes as international standards. They will be published as ISO/IEC 26791-1 and 26791-2. Both ballots passed 100% with no comments under the committee's one-country, one-vote process.

RISC-V International first had to win recognition as a Recognized Submitter from JTC 1 in October 2025 before it could submit specifications. The organization says the Recognized Submitter pathway keeps the manuals freely accessible, which sets it apart from standards that are sold.

The practical payoff is for buyers. Government agencies and regulated procurement often require ISO/IEC standards in technical tenders, so RISC-V can now be written into those requirements. The claim that it is the only ISA with this status comes from the organization itself.

**Takeaways**
- If you write procurement or compliance requirements for embedded or sovereign hardware, you can now cite ISO/IEC 26791 directly.

## FINOS CALM keeps architecture as versioned JSON that CI can check, including for AI coding agents
- ids: 44
- topic: Engineering
- signal: notable
- url: https://www.infoq.com/articles/architecture-as-code-finos-calm/
- event: finos calm architecture as code
- original title: Article: Architecture as Code for the Agentic AI Era: Lessons from FINOS CALM
- source: InfoQ | https://www.infoq.com/articles/architecture-as-code-finos-calm/
- author: Akshar Prabhu Desai
- image: https://res.infoq.com/articles/architecture-as-code-finos-calm/en/headerimage/architecture-as-code-finos-calm-header-1796308409925.jpg
- read: 13 min
- full text: yes

> The authors argue that drawn diagrams go stale within months, while machine-checkable models give agents a smaller map than raw source.

FINOS CALM, the Common Architecture Language Model, treats a system's architecture as versioned JSON validated with JSON Schema and Spectral linting. The aim is to replace diagrams that drift from production with models a build pipeline can verify, covering services, organizational patterns and security controls. The article argues that a diagram starts to rot the day it is approved, as engineers change code and infrastructure while the drawing stays in a wiki.

The harder part is scale. Enterprise use needs consistent repository conventions and cross-document references, so separate control, platform and service models validate the same way in local Git workflows and in a central registry. The article positions CALM as complementary to catalogs such as Backstage and to C4 tools such as Structurizr, adding pattern inheritance and machine-enforced control checks in CI.

For AI coding agents, the argument is that a compact architecture model grounds the agent in far fewer tokens than scanning raw source, and CLI validation can catch boundary violations before a pull request opens. Reviewers then get a smaller, auditable diff to check.

**Takeaways**
- Add a CI step that validates each service's architecture file against its schema, so boundary violations fail before review.

## Polars engineer Orson Peters argues async/await suits CPU-bound scheduling, not just I/O
- ids: 41
- topic: Engineering
- signal: notable
- url: https://www.infoq.com/presentations/async-rust-polars/
- event: polars async await cpu scheduling
- original title: Presentation: Not Just I/O: Using Async/Await for Computational Scheduling
- source: InfoQ | https://www.infoq.com/presentations/async-rust-polars/
- author: Orson Peters
- image: https://res.infoq.com/presentations/async-rust-polars/en/card_header_image/twitterCard-1794402687707.jpg
- read: 30 min
- full text: yes

> He separates CPU and I/O work into two executors, and explains how Rust's low-level async model makes that practical.

In a conference talk transcript, Polars engineer Orson Peters makes the case that async/await, usually used to hide I/O latency, can also schedule compute-heavy work. He notes that most developers have used async for networking or file I/O, and far fewer have used it for CPU-intensive computation. He frames async as cooperative multitasking, where each await point lets an executor switch to other work.

The central technique is to run CPU work and I/O work on two distinct executors, so compute-heavy tasks do not block network or disk work. Peters says the low-level flavor of async found in Rust, C++20 and Zig suits this, while Python, Go and C# implement it differently. He spends much of the talk on how Rust implements the mechanism.

The transcript I could read stops before the benchmarks, so I cannot report measured speedups. The design principle is still clear: keep the two kinds of work on separate schedulers rather than forcing both into one pool.

## Servo 0.9.0 adds popovers, modal dialogs and form pseudo-classes, and Speedometer 3.1 jumps 55%
- ids: 40
- topic: Open Source
- signal: notable
- url: https://servo.org/blog/2026/12/11/servo-0.9.0-release/
- event: servo release popovers speedometer
- original title: Servo 0.9.0 (or November in Servo)
- source: servo.org | https://servo.org/blog/2026/12/11/servo-0.9.0-release/ | via Lobsters
- author: The Servo Project Developers
- image: https://servo.org/svg/servo-color-positive.svg
- read: 5 min
- full text: yes

> The release has 585 commits from 67 contributors, and the project now publishes a curated changelog alongside it.

Servo 0.9.0 ships 585 commits since 0.8.0. Popover support lets menus and tooltips work without JavaScript, closing on outside clicks or Escape, and modal dialogs now block the rest of the page. The top layer and ::backdrop styling come with them.

Form handling gets a large share of the changes, including :user-valid, :user-invalid, :focus-visible, showPicker() and select dropdowns that open on mousedown. The release also adds align-content for block containers and table cells, the random() function, and registered custom properties that animate in transitions.

Speedometer 3.1 on one laptop rose from 7.66 in 0.6.0 to 11.84 in 0.9.0, a 55% gain by the project's count. Real-site support is still partial. Google Docs loads behind an experimental flag, and Cloudflare's challenge widget appears but does not pass verification yet. The project asks for site reports on its Zulip thread and for failures in its issue tracker.

## jank is renamed ClojureNative, with cljn and .cljn replacing its binary and file extension
- ids: 8
- topic: Languages
- signal: notable
- url: https://jank-lang.org/blog/2026-12-11-clojurenative/
- event: jank renamed clojurenative cljn
- original title: Jank is being renamed to ClojureNative
- source: jank-lang.org | https://jank-lang.org/blog/2026-12-11-clojurenative/ | via Hacker News
- image: https://jank-lang.org/img/logo-text-dark.png
- read: 3 min
- discuss: https://news.ycombinator.com/item?id=50857365 | Hacker News | 282 points | 56 comments
- full text: yes

> The rename follows a suggestion from Clojure's creator, and the old jank names will keep working as a wrapper for a while.

The jank project is being renamed ClojureNative after Rich Hickey offered the Clojure name to it at Clojure Conj 2026. Hickey argued that the Clojure community is better united under one name. The rename is planned to finish in the weeks before the beta release.

Several names change. The package becomes clojurenative across Ubuntu, Homebrew, Nix and AUR. The jank binary is replaced by cljn, the .jank extension by .cljn, and the :jank reader conditional by :cljn. Existing packages move to a new clojurenative GitHub organization. The jank binary, .jank files and :jank reader conditionals stay supported as a wrapper, but the article says they will eventually be removed.

The new name sits beside CLJS, CLJR and CLJD, which follow the same pattern for other targets. No removal date is set, so projects that use :jank reader conditionals should plan the switch now.

## Canva's Worker Backpressure cuts queue concurrency when a dependency starts failing
- ids: 32
- topic: Engineering
- signal: notable
- url: https://www.infoq.com/news/2026/12/canva-worker-backpressure/
- event: canva worker backpressure queues
- original title: Canva Adds Adaptive Backpressure to Queue Workers to Limit Dependency Overload
- source: InfoQ | https://www.infoq.com/news/2026/12/canva-worker-backpressure/
- author: Leela Kumili
- image: https://res.infoq.com/news/2026/12/canva-worker-backpressure/en/card_header_image/generatedCard-1796362026621.jpg
- read: 3 min
- full text: yes

> During a 32.5-hour overload, workers finished 63.3 million messages and sent only 22 to the dead-letter queue.

Canva has added Worker Backpressure to its shared queue library. The mechanism adjusts worker concurrency based on processing failures, so workers slow when a dependency is unhealthy and speed up as failures subside. It runs inside each worker with no coordinator or extra network calls, and Canva says it adds two arithmetic operations to the hot path.

The mechanism is a feedback loop. After each message, the worker records success or failure, and a pluggable controller keeps a backoff factor between full speed and fully backed off. When the failure rate passes a set point, the worker processes fewer messages at once. During the overload, 1.8 million processing attempts failed, but the workers still completed 63.3 million messages.

Canva contrasts this with Netflix's concurrency-limits library, which adapts to latency and rejections, and with Cloudflare Queues, which scales concurrency mainly to match backlog. The trade-off Canva accepts is slower processing during an outage in return for less pressure on a degraded dependency.

**Takeaways**
- Measure how many retries your workers send to a degraded dependency during an outage, since that is the load backpressure is meant to cut.

## Karman raises $320 million at a $1.6 billion valuation after pivoting heat pumps to data centers
- ids: 173
- topic: Startups
- signal: notable
- url: https://techcrunch.com/2026/12/11/spacex-inspired-heat-pump-startup-raises-320m-to-cool-data-centers/
- event: karman heat pump data center funding
- original title: SpaceX-inspired heat pump startup raises $320M to cool data centers
- source: TechCrunch | https://techcrunch.com/2026/12/11/spacex-inspired-heat-pump-startup-raises-320m-to-cool-data-centers/
- author: Tim De Chant
- image: https://techcrunch.com/wp-content/uploads/2026/12/karman-industries-hpu.jpg?resize=1200,675
- read: 2 min
- full text: yes

> Its carbon-dioxide heat processing units claim to replace five chillers while using 10% less power and 80% less space.

Karman Industries, a heat-pump startup, raised $320 million at a $1.6 billion post-money valuation. It began with a plan to replace natural gas in industrial heat using turbomachinery similar to rocket engines. As server racks got denser, it launched a cooling product called a heat processing unit, or HPU, earlier this year.

Karman says each HPU moves 10 megawatts of heat and can replace five conventional chillers at 10% less power. It uses carbon dioxide rather than water as the working fluid, which matters for sites where water is constrained. The company also says it has customer demand for more than 3 gigawatts of HPUs, about 3,000 units.

The round was a Series B led by Interlagos and Riot Ventures, with Google, Microsoft and Jane Street participating. The money will build a factory called Gigawerx-1 near Los Angeles, with first commercial units planned for summer 2027. The efficiency figures and demand claim are the company's own, and the factory timeline is the first real test of them.

## sqlite-utils 4.3 writes schema changes to a migrations.py file from the command line
- ids: 60
- topic: Open Source
- signal: notable
- url: https://simonwillison.net/2026/Dec/10/sqlite-utils/
- event: sqlite utils migrations schema command
- original title: sqlite-utils 4.3
- source: Simon Willison's Blog | https://simonwillison.net/2026/Dec/10/sqlite-utils/
- author: Simon Willison
- read: 1 min
- full text: yes

> Adding the record flag to create-table or add-column turns the change into a migration file instead of applying it directly.

sqlite-utils 4.3 can create and update migration files from the CLI. Passing -R or --record to commands such as create-table or add-column writes the change to a migrations.py file instead of applying it to the database. Running sqlite-utils migrate then applies those migrations to a target database.

The feature came out of an advent-calendar video the author recorded about migrations, which inspired the addition. Each migration records one schema change, so the same sequence can be applied repeatedly to new or existing databases, which helps teams that change SQLite schemas across environments.

Because the migrations are plain Python files, they can go through code review like any other change. The release is small, and the value depends on how a team tracks schema history.

**Takeaways**
- Run sqlite-utils migrate on a copy of a development database first, and confirm the generated migrations.py matches the schema you intended.

## A new Hebrew calendar algorithm converts day counts about as fast as common Gregorian date code
- ids: 84
- topic: Languages
- signal: notable
- url: https://www.benjoffe.com/fast-hebrew-date
- event: hebrew date algorithm benchmark
- original title: A 10x faster Hebrew Date algorithm
- source: benjoffe.com | https://www.benjoffe.com/fast-hebrew-date | via Lobsters
- author: Ben Joffe
- image: https://www.benjoffe.com/manual-assets/fast-hebrew-socialthumb.png
- read: 34 min
- full text: yes

> Most Hebrew date libraries run 10 to 15 times slower than their Gregorian equivalents, according to the author.

The author presents an algorithm that converts a day count into a Hebrew year, month and day about as fast as most Gregorian date algorithms. Hebrew date code is typically 10 to 15 times slower, because the calendar has six possible year lengths, years of 12 or 13 months, and a pattern that repeats only every 689,472 years. In a scalar throughput loop on an Apple M4 Pro, the author says the new version is faster than Howard Hinnant's 2014 civil_from_days function.

The comparison is with uncached code. Several existing libraries store partial results in memory to speed up later calls, and the benchmarks measure raw algorithmic speed without caching, so the new version wins against uncached code and still beats some cached libraries. A reference C++ implementation is open source, and the article gives a second set of results on an AMD Ryzen 9 9950X3D.

The article reports latency separately from throughput, and the wins are mainly on throughput. Date conversion is usually a small part of a larger program, so teams should measure the change in their own workloads before swapping libraries.

**Takeaways**
- If a Hebrew calendar library sits in a hot loop in your code, benchmark your current library against the open-source C++ reference.

## Formal methods theater: why AI-written TLA+ and Lean specs can give false assurance
- ids: 57
- topic: Engineering
- signal: notable
- url: https://buttondown.com/hillelwayne/archive/formal-methods-theater/
- event: formal methods theater specifications verification
- original title: Formal Methods Theater
- source: buttondown.com | https://buttondown.com/hillelwayne/archive/formal-methods-theater/ | via Lobsters
- author: Hillel Wayne
- image: https://image-generator.buttondown.email/api/emphasize-subject?subject=Formal%20Methods%20Theater&author=Computer%20Things&date=2026-12-10&img=
- read: 6 min
- full text: yes

> The author lists warning signs, from unread specifications to tools picked by default rather than for the problem.

The author argues that formal methods have become fashionable as AI labs prove more code correct and agents take over tedious formalization work. In response, many teams now claim formal verification without getting its benefit. The author calls this formal methods theater: verification that looks rigorous but leaves software no safer, much as security theater looks secure without changing the risk.

The warning signs are concrete. Teams pick TLA+ or Lean by default instead of asking which tool fits the problem. Some prove things that are really unit tests, wrapping a trivial check in a reimplementation of the system. Others have an AI write a specification that no one on the team can read, so nobody can tell whether the intent was captured. A proof also says nothing about whether the spec matches the code, and a proof of "correct" that never defines the property it checks proves little.

The author's underlying point is that formal methods only show that code conforms to a specification, so the specification and its list of properties are the real work. The piece is an opinion essay, and the excerpt I could read cuts off before the author's remaining signs.

**Takeaways**
- Before adopting a formal tool, write down the property it will prove and confirm that someone on the team can read the spec.
- If a proposed proof only restates a unit test, write the unit test instead.
