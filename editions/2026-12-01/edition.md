---
date: 2026-12-01
edition: 70
schema_version: 1
generated_at: 2026-12-01T01:37:03+00:00
sources_ok: 42
sources_total: 47
fetched: 386
candidates: 172
full_text: 15
---

# The Brief

- Anthropic's cryptography scare has a partial answer: its quantum lattice results are real, but the authors and an outside review group say they fall far short of breaking today's standards.
- AI-assisted intrusion showed up in two breaches this week, at the UK's welfare department and the College Board, and both point at open-source attack tooling.
- Platforms are reshaping consent and pricing: Google gave users a standalone control over AI training on search history, plans a personal Search agent for 2027, and JetBrains raised subscription prices again.
- Developer tools keep changing shape: Cursor is now Grok Build, Next.js wants caching on by default, and GitHub is splitting code review across several smaller reviewers.
- Hardware and supply chains are tightening: China will require licenses for exporting advanced humanoid and legged robots, and Raspberry Pi is moving to daily images because of the security load.

# Stories

## Anthropic's quantum attack on module lattices is far too costly to threaten NIST standards today
- ids: 4
- topic: Security
- signal: must-read
- url: https://cirg.org/statements/1/?dedupe
- event: anthropic lattice quantum attack cirg
- original title: Initial Assessment of Anthropic's Findings on Lattice Cryptography (CIRG)
- source: cirg.org | https://cirg.org/statements/1/?dedupe | via Hacker News
- author: The Cryptography Incident Review Group
- read: 4 min
- discuss: https://news.ycombinator.com/item?id=50707834 | Hacker News | 278 points | 178 comments
- full text: yes

> Anthropic's result is real, but its own authors and an outside review group agree it is a theoretical weakening of scaling, not a break of the standards in use now.

Yesterday we reported Scott Aaronson's question about whether AI labs were holding cryptography results back. Today there is an answer, and it is narrower than the rumors. Anthropic has published its mathematical results on lattice cryptography, and a Cryptography Incident Review Group of academic and industry cryptographers, including researchers from Stanford, MIT and IBM Research, has issued an initial assessment of them.

The headline result is a quantum method whose running time grows quasi-polynomially against some module-lattice problems, among them certain Ring- and Module-LWE variants. Those structures underlie NIST's ML-KEM and ML-DSA standards. Against those standards, the method needs far more computation than the best known attacks, which are already out of practical reach, plus large quantum machines. The payoff is theoretical: at larger sizes, these schemes would gain quantum security more slowly than people had assumed.

Anthropic reported no improvement to classical attacks on mainstream lattice systems, and its work on unstructured lattices strengthens the theory behind those schemes. The review group called the results far short of compromising NIST's standards, and asked AI labs to publish what they tried, which systems resisted, and how much effort each one took. The open question is whether the attack's cost falls, and the assessment expects it to be improved in the near future.

**Takeaways**
- Read the paper's cost estimates for the ML-KEM and ML-DSA parameter sets before changing any post-quantum migration timeline.
- Ask any AI lab whose tools you depend on whether it will publish stress-test results in the form the review group requested.

## Anthropic delays its next model by six weeks, and Amodei calls for laws to slow frontier AI
- ids: 143
- topic: AI
- signal: must-read
- url: https://slashdot.org/story/26/11/30/1617220/anthropic-delays-its-next-ai-model-as-amodei-calls-for-laws-to-slow-the-frontier
- event: anthropic model delay amodei pacing
- original title: Anthropic Delays Its Next AI Model As Amodei Calls For Laws To Slow the Frontier
- source: Slashdot | https://slashdot.org/story/26/11/30/1617220/anthropic-delays-its-next-ai-model-as-amodei-calls-for-laws-to-slow-the-frontier
- author: BeauHD
- full text: no

> Amodei ties the delay to model-weight security and alignment work rather than any specific incident, which makes it a policy statement as much as a schedule change.

Anthropic is postponing pretraining for its next model by a minimum of six weeks, moving the start from November to January. In a new essay, CEO Dario Amodei gives two reasons: hardening protection of the model weights and refining alignment work. Amodei also says the wait is a voluntary higher bar rather than a reaction to any particular incident.

The same essay argues for pacing frontier AI development and calls for laws to slow it down. Part of the reorganization moves more than 100 technical employees, but where they are moving is cut off in what I could read.

These details come from the headline and the opening of the article, because the full text could not be fetched, so the essay's specific policy proposals are not covered here.

**Takeaways**
- If your plans assume Anthropic's next model arrives this winter, move them back, because pretraining now starts in January.

## UK says AI tools enabled the attack that took welfare and pensions systems offline
- ids: 132
- topic: Security
- signal: must-read
- url: https://techcrunch.com/2026/11/30/uk-says-cyberattack-on-welfare-department-was-ai-enabled/
- event: uk welfare attack ai tools
- original title: UK says cyberattack on pensions department was ‘AI-enabled’
- source: TechCrunch | https://techcrunch.com/2026/11/30/uk-says-cyberattack-on-welfare-department-was-ai-enabled/
- author: Zack Whittaker
- image: https://techcrunch.com/wp-content/uploads/2026/11/dwp-parliament-burnham.jpg?resize=1200,762
- read: 2 min
- full text: yes

> The government says benefit payments continue, but new claims are still stalled and no personal data has been confirmed stolen.

Prime Minister Andy Burnham told a parliamentary committee on Monday that a cyberattack on the Department for Work and Pensions was likely carried out with AI-powered tools. The department took many public-facing systems offline on Thursday after detecting the attack. Burnham called it a serious incident and said the speed and character of the activity indicated AI tools were involved.

Regular benefit payments are continuing, but the ability to make new claims is still disrupted, and systems are still being restored. Burnham said there is no evidence so far that personal data has been stolen. The UK's cybersecurity unit had recently warned that open-source AI tools such as Artex and Cairn let attackers exploit simple flaws, like weak or guessable passwords, at high speed, and that these attacks are noisy and hard to stop.

Burnham said the UK will use its coming G20 leadership to put AI security at the center of discussions next year, and argued that people must keep control of AI systems.

**Takeaways**
- If you run public-facing login systems, audit them for weak or guessable passwords and look hard at how password resets are protected, since those are the openings described here.
- Watch for the department's restoration timeline and any confirmation about personal data before assuming affected records are safe.

## College Board breach exposes SAT and AP contact details, and an AI-driven attack tool is suspected
- ids: 118
- topic: Security
- signal: must-read
- url: https://www.theverge.com/ai-artificial-intelligence/1047164/sat-ai-data-breach
- event: college board sat breach artex
- original title: The College Board says SAT test taker data was breached with help from AI
- source: The Verge | https://www.theverge.com/ai-artificial-intelligence/1047164/sat-ai-data-breach
- author: Emma Roth
- image: https://platform.theverge.com/wp-content/uploads/sites/2/2025/09/STK483_EDUCATION_D.jpg?quality=90&strip=all&crop=0%2C9.9676601489831%2C100%2C80.064679702034&w=1200
- read: 2 min
- full text: yes

> The College Board says test scores were not accessed, but names and email addresses were exposed, and it has paused account creation and suspended its financial-aid application.

The College Board, which runs the SAT and Advanced Placement exams, says a data breach exposed the names and email addresses of students and professionals tied to those tests. In a blog post it said the attacker may have used sophisticated AI tools to get into the systems that create accounts and handle financial-aid applications.

The organization says it has no evidence of improper access to its repository of test scores and content. It also said the attacker may have submitted password reset requests in some cases. It told NPR the incident has the markings of an attack facilitated by Artex, an open-source AI platform that Microsoft and Amazon have warned about. The FBI has said the tool speeds intrusions up, with some moving from first targeting to privileged access in under three hours.

While it investigates, the College Board has stopped new account creation, disabled accounts affected by the breach, and suspended the CSS Profile financial-aid application. Existing users must create a new password to sign back in. Reuters reported that many cybersecurity firms saw incidents rise 30 to 100 percent in October because of AI.

**Takeaways**
- If you have a College Board account, change the password, and treat unexpected reset emails as suspicious until the organization confirms them.
- Families waiting on CSS Profile should expect delays while the application is suspended, and should check the College Board's notices for a restart date.

## Google plans to turn Search into a personal agent that acts for users from 2027
- ids: 134
- topic: AI
- signal: must-read
- url: https://www.zdnet.com/innovation/google-search-to-become-ai-agent/
- event: google search personal agent
- original title: Google Search may become the world’s first mainstream AI agent in 2027
- source: ZDNet | https://www.zdnet.com/innovation/google-search-to-become-ai-agent/
- author: Radhika Rajkumar
- image: https://www.zdnet.com/wp-content/uploads/sites/3/GettyImages-2293904159.jpg
- read: 4 min
- full text: yes

> The plan depends on Search knowing far more about each user, which turns the next product decision into a privacy decision.

Business Insider reviewed internal documents in which Google Search chief Liz Reid told employees that Search will become a personal knowledge agent. That agent would know a user's profile, subscriptions, apps, ongoing projects and interests, and could act on the user's behalf. The changes could begin as early as 2027.

The plan also describes a Discover feed that would use that knowledge to generate content about users' interests, even when no one has written about the topic before. Google's own wording says it cannot build the most personal agent without knowing users extremely well, which is the central trade-off: better answers depend on more personal data.

Google would merge a chatbot, a proactive personal agent and a search box into one hub, building on Gemini features such as Personal Intelligence that give the assistant more of a user's data. The open questions are how much access the agent gets, what controls users have over it, and whether it ends up as a separate product from Search.

**Takeaways**
- Review your Google account's activity and personalization settings now, since a personal agent is likely to draw on the same history and app data.

## OpenAI sues Apple, alleging trade-secret theft and pressure on hardware suppliers
- ids: 128
- topic: Startups
- signal: recommended
- url: https://yro.slashdot.org/story/26/11/30/1756231/openai-says-apple-is-trying-to-crush-its-hardware-ambitions
- event: openai apple lawsuit trade secrets
- original title: OpenAI Says Apple Is Trying To Crush Its Hardware Ambitions
- source: Slashdot | https://yro.slashdot.org/story/26/11/30/1756231/openai-says-apple-is-trying-to-crush-its-hardware-ambitions
- author: BeauHD
- full text: no

> OpenAI says the devices it is preparing could compete with Apple's in areas Apple considers its own, and the suit accuses Apple of trying to block that.

OpenAI has filed a California lawsuit against Apple, claiming the iPhone maker took trade secrets and pressured its hardware suppliers to compete unfairly. The suit lands as OpenAI prepares a range of its own personal devices, which the company says could outcompete Apple.

The dispute has history. Apple sued former employees in July, including OpenAI's chief hardware officer Tang Tan, accusing them of sharing confidential product development and supply chain information.

These details come from the headline and the opening of the article, because the full text could not be fetched. The court's response and Apple's answer are not covered here.

## A spyware app hidden in a fake speed-test utility stayed on the App Store for six months
- ids: 111
- topic: Security
- signal: recommended
- url: https://www.engadget.com/2331602/a-government-spyware-app-was-reportedly-on-the-app-store-for-six-months/
- event: ultramob spyware app store
- original title: A spyware app was reportedly on the App Store for six months
- source: Engadget | https://www.engadget.com/2331602/a-government-spyware-app-was-reportedly-on-the-app-store-for-six-months/
- author: Kris Holt
- image: https://www.engadget.com/img/gallery/a-government-spyware-app-was-reportedly-on-the-app-store-for-six-months/l-intro-1796074585.jpg
- read: 2 min
- full text: yes

> The app presented itself as a speed-test tool, but its hidden payload could switch on the microphone and read WhatsApp chats for chosen targets.

Researchers at Italian digital-rights group Osservatorio Nessuno found that a developer called Robco had built UltraMob malware for iOS and Android, and 404 Media reports the iOS version sat on Apple's App Store for about six months. On iOS it could track location, switch on the microphone, and reach photos, videos and, in some cases, WhatsApp chats. It was packaged inside an app called MySupport, which presented itself as a tool for internet speed tests and call audio checks.

The app tricked users into granting permissions. To unlock the microphone, it had people repeat numbers during a fake audio test. WhatsApp access relied on an exploit in older iOS versions that Apple patched in August. The researchers think the paid Pro upgrade, redeemed with a code, was a way to switch the spyware on only for chosen targets rather than everyone who downloaded the app, which would help it slip past review.

Apple removed the app in September after confirming it contained hidden code that could collect data without disclosure, a violation of App Store policy. The Android version was never on Google Play. It was spread through phishing sites and tricked users into enabling accessibility settings, which can hand operators full control of a device.

**Takeaways**
- Check whether MySupport or any unfamiliar speed-test app is installed on phones you manage, and remove it.
- Review microphone and accessibility permissions for utilities you did not deliberately choose, since that is how this app gained its reach.

## Google decouples search history from AI training, ending its all-or-nothing opt-out
- ids: 140
- topic: Security
- signal: recommended
- url: https://techcrunch.com/2026/11/30/google-backtracks-on-controversial-ai-training-policy/
- event: google search history ai training
- original title: Google backtracks on controversial AI training policy
- source: TechCrunch | https://techcrunch.com/2026/11/30/google-backtracks-on-controversial-ai-training-policy/
- author: Sarah Perez
- image: https://techcrunch.com/wp-content/uploads/2019/10/google-search-app-ios.jpg?resize=1200,644
- read: 2 min
- full text: yes

> Google is splitting the switch that controlled both search history and AI training, after criticism from privacy groups and a law firm's investigation.

Google has backed away from a policy it announced earlier this year, which let it train AI models on users' search history unless they turned search history off entirely. The policy covered activity tied to Search, Maps, Shopping, Flights, Hotels, News and Translate.

On Monday Google said it will decouple search history from AI training. Users can keep recording and accessing their history without letting their data train its models. Before this change the opt-out was not a standalone control, so the only choice was all or nothing. The new setting lets users opt out of future activity in Search services being used to train generative AI, and it rolls out globally over the coming months. Google did not say why it changed course.

The Electronic Frontier Foundation and the Consumer Federation of America had criticized the burden the earlier design placed on users. A consumer law firm had also opened an investigation in August into whether Google users' media may have been used for AI training without clear agreement.

**Takeaways**
- When the control reaches your account, turn off training for Search activity while keeping history on, if you want the history but not the training.
- The wording covers future activity only, so do not assume the switch reverses past use.

## Roc 0.1.0 ships after eight years of design, with benchmarks against C and Rust
- ids: 8
- topic: Languages
- signal: recommended
- url: https://rtfeldman.com/roc-0.1.0
- event: roc 0.1.0 release
- original title: Roc version 0.1.0, eight years in the making
- source: rtfeldman.com | https://rtfeldman.com/roc-0.1.0 | via Hacker News
- read: 8 min
- discuss: https://news.ycombinator.com/item?id=50698834 | Hacker News | 437 points | 115 comments
- full text: yes

> Its ports of compression and regex code land close to C and Rust in the authors' own tests, though the comparisons are imperfect.

The functional language Roc, designed as an Elm-inspired option for the long tail of use cases, has its first numbered release, 0.1.0. Its creator began designing it in 2018 and held off on a numbered version to avoid promising stability. The creator says the language is much more stable now, though the standard library's types still look much as they did in the 2018 sketches.

The release comes with benchmarks from community projects. Niclas Åhdén's roc-deflate had a median slowdown of 2.6 percent against C's libdeflate across 144 compression tests on an M1 MacBook Pro, and 8.9 percent on a Ryzen 3900X. A roc-regex build measured faster than Rust's regex crate, but its author notes that the matching algorithm favors those inputs, so the comparison is not apples to apples. A web server built with roux on a Zig base was benchmarked against Rust's axum and a plain Go server.

Automatic memory management and stricter memory-safety rules are both part of Roc's design, and each one costs some runtime speed. That is why the project aims to get close to Rust and C rather than to match them exactly.

**Takeaways**
- If you benchmark Roc against Rust, check the algorithm each side uses, since matching strategy alone can change the result.

## Cursor is now Grok Build, with a rewritten agent interface and a new mention tag
- ids: 110
- topic: Dev Tools
- signal: recommended
- url: https://www.engadget.com/2331630/cursor-has-been-officially-grok-ified/
- event: cursor grok build spacex
- original title: Cursor has been officially Grok-ified
- source: Engadget | https://www.engadget.com/2331630/cursor-has-been-officially-grok-ified/
- author: Igor Bonifacic
- image: https://www.engadget.com/img/gallery/cursor-has-been-officially-grok-ified/l-intro-1796076026.jpg
- read: 2 min
- full text: yes

> The product keeps its agent harness, but chat tools will need a new mention tag starting December 7.

Cursor has been renamed Grok Build. Following SpaceX's acquisition of Cursor in August, the coding app takes the new name, and SpaceX's terminal tool, which now runs Cursor's software to coordinate coding agents, is part of the same product. Existing users keep the features that made Cursor popular.

According to the company, the team started over on the screen where people oversee their coding agents, and the result is three times the responsiveness and a three to ten times speedup with lower memory use. Several people can now direct agents inside one shared project, and an agent can launch a desktop view to confirm a change visually, whether that runs locally or on a remote machine.

Model choice stays broad, with Anthropic, Google and some open-weight models available in the terminal tool. OpenAI was set to end its access to the product on November 12, but postponed that cutoff, and it has not named an end date for the postponement.

**Takeaways**
- Before December 7, change Slack and GitHub mentions from @Cursor to @Build. Command-line and API automations keep working.
- If your team relies on OpenAI models in this tool, plan for the access cutoff, since the extension has no end date.

## GitHub's Copilot code review now uses several smaller reviewers at a fixed price
- ids: 29
- topic: Dev Tools
- signal: recommended
- url: https://github.blog/ai-and-ml/github-copilot/more-agents-fewer-blind-spots-inside-github-copilot-code-review/
- event: github copilot code review agents
- original title: More agents, fewer blind spots: Inside GitHub Copilot code review
- source: GitHub Blog | https://github.blog/ai-and-ml/github-copilot/more-agents-fewer-blind-spots-inside-github-copilot-code-review/
- author: Alejandro Carderera de Diego and Timothée Defoin
- image: https://github.blog/wp-content/uploads/2026/11/85f849f54f3addc4e52244098b988f47a71aa707256a113882161675f9f1f1fe-1920x1080-1.png?fit=1920%2C1080
- read: 9 min
- full text: yes

> Rather than one stronger model, GitHub is betting on several smaller reviewers whose combined findings catch more of the bugs that matter.

GitHub has rebuilt the Lite and Balanced tiers of Copilot code review and launched a Max tier for the highest-stakes pull requests. The idea behind the rebuild is that several smaller, independent reviewers using complementary models often beat a single stronger reviewer at the same price. The system then merges their findings into one review.

The arithmetic is simple. If a reviewer catches a given bug 60 percent of the time, two independent runs catch it 84 percent of the time, and three runs catch it 94 percent of the time, at double and triple the cost. Review time rises modestly because the system waits for the slowest reviewer. GitHub says returns diminish after about three runs of the same model, because each model has its own blind spots.

To test mixing models, GitHub used ReviewBench to measure the share of critical bugs found by GPT-6.1 Sol, Claude Opus 5.5 and combinations of the two. The excerpt I could read stops before the full comparison, so the exact gains are not confirmed here.

**Takeaways**
- If you use Copilot code review, choose the tier by how risky a pull request is, and use Max where a missed bug is expensive.

## DoorDash cut LLM search costs 98% by moving retrieval behind a swappable gateway
- ids: 36
- topic: AI
- signal: recommended
- url: https://www.infoq.com/news/2026/11/doordash-decoupled-search/
- event: doordash decoupled search grounding
- original title: DoorDash Cuts LLM Search Costs by 98% by Decoupling Retrieval from Reasoning
- source: InfoQ | https://www.infoq.com/news/2026/11/doordash-decoupled-search/
- author: Leela Kumili
- image: https://res.infoq.com/news/2026/11/doordash-decoupled-search/en/card_header_image/generatedCard-1795057325977.jpg
- read: 3 min
- full text: yes

> The gateway lets DoorDash change search vendors without changing its model, and the cost savings came without a drop in accuracy.

DoorDash reduced search-provider costs in its LLM-powered query understanding system by more than 98 percent, while keeping accuracy comparable on production workloads. The change came from a gateway it calls Decoupled Search Grounding, an MCP-compatible service that separates web retrieval from the model's reasoning.

The reason for the split is lock-in. Native search integrations bundle retrieval into a model provider's API, which limits the choice of provider, the reuse of results, control over retrieval depth and visibility into cost. The gateway supports Serper, Bright Data, Firecrawl, Exa and Tavily, along with native search from OpenAI and Anthropic, and normalizes every response into titles, URLs and snippets.

Each request passes through query normalization, then exact and semantic cache lookups, then provider routing. External searches happen only on cache misses, and a failed or slow provider falls back to another configured one. Telemetry records provider choice, cache results, latency and cost, and YAML adapters let teams add HTTP search providers without code changes.

**Takeaways**
- If your LLM features use a provider's built-in search, measure its cost per query and check whether you can cache its results before committing to it.

## KubeRay joins the CNCF as a sandbox project, bringing Ray on Kubernetes under foundation governance
- ids: 20
- topic: Infra
- signal: notable
- url: https://www.infoq.com/news/2026/11/kuberay-cncf-sandbox/
- event: kuberay cncf sandbox
- original title: CNCF Accepts KubeRay as a Sandbox Project
- source: InfoQ | https://www.infoq.com/news/2026/11/kuberay-cncf-sandbox/
- author: Mark Silvester
- image: https://res.infoq.com/news/2026/11/kuberay-cncf-sandbox/en/headerimage/header-1795820232892.jpeg
- read: 3 min
- full text: yes

> The move puts the operator under foundation governance, but sandbox status is an entry stage and the announcement brings no new release.

The Cloud Native Computing Foundation has accepted KubeRay, the Kubernetes operator for Ray, as a sandbox project. The CNCF listing dates the acceptance to September 28, 2026, and the maintainers announced the donation on November 10. It is part of an effort to put the open-source parts of the PyTorch, AI model, Ray and Kubernetes stack under Linux Foundation governance. It does not come with a new release.

KubeRay runs Ray head and worker nodes as Kubernetes pods. Its RayCluster resource handles provisioning and autoscaling, RayJob runs batch jobs and can delete the cluster afterward, and RayService runs serving workloads with zero-downtime upgrades. Sandbox is the entry-level CNCF stage and is not a certification of production readiness.

Some high-availability features are opt-in. Global Control Service fault tolerance is off by default and needs an external Redis deployment, and Ray's documentation says to enable it explicitly for highly available RayService deployments.

**Takeaways**
- If you run RayService for high availability, configure GCS fault tolerance explicitly, because creating the service does not enable it.
- Set shutdownAfterJobFinishes on RayJob on purpose, since it defaults to false and clusters otherwise keep running after a job finishes.

## Next.js 16.4 makes Cache Components the default recommendation and adds a build-time guard
- ids: 43
- topic: Dev Tools
- signal: recommended
- url: https://www.infoq.com/news/2026/11/nextjs-16-4-cache-components/
- event: next.js 16.4 cache components
- original title: Next.js 16.4 Makes Cache Components the Recommended Default, with ensureStatic and Navigation APIs
- source: InfoQ | https://www.infoq.com/news/2026/11/nextjs-16-4-cache-components/
- author: Daniel Curtis
- image: https://res.infoq.com/news/2026/11/nextjs-16-4-cache-components/en/headerimage/generatedHeaderImage-1795790930305.jpg
- read: 3 min
- full text: yes

> A new build-time check and navigation helpers aim to keep dynamic content out of cached pages as the default shifts.

Version 16.4 of Next.js arrived on October 6, and its main news is a shift in advice. Cache Components, an opt-in caching model introduced in 16.0, are now recommended for every app and become the default in Next.js 17. Scaffolding a fresh project turns on cacheComponents and partialPrefetching automatically, but older apps must enable both by hand in next.config.ts.

The new ensureStatic export, placed on a route or layout, fails the build if dynamic content appears in a page's shell, prefetch or full navigation. The navigation() and prefetch() helpers from next/cache hold back uncached content until a real navigation, which suits inbox-style pages that used to pull whole message threads during prefetch.

Other changes include Turbopack's disk cache using 20 to 25 percent less space through Zstandard compression, faster hot reloads that only rebuild the route in view, and React 19.3 with stable View Transitions. A new upgrade command feeds version-matched migration guides and codemods to a coding agent.

**Takeaways**
- Add ensureStatic to the root layout on a test branch to surface dynamic content leaks, then loosen it page by page where a route really needs dynamic data.

## CDN77 traced random download slowdowns to a hidden TCP throttle in the Linux kernel
- ids: 10
- topic: Infra
- signal: recommended
- url: https://www.cdn77.com/blog/debugging-nginx-linux-contribution
- event: cdn77 tcp throttling linux kernel
- original title: Uncovering Hidden TCP Throttling in the Linux Kernel
- source: cdn77.com | https://www.cdn77.com/blog/debugging-nginx-linux-contribution | via Hacker News
- author: Daniel Sedlak
- image: https://images.prismic.io/cdn77-blog/sKgtw9P7RKYTqoid_CDN77-download-speed-graph_miniatura_4.jpg?auto=format,compress&rect=0,53,2048,1072&w=1200&h=628
- read: 7 min
- discuss: https://news.ycombinator.com/item?id=50699391 | Hacker News | 309 points | 36 comments
- full text: yes

> The slowdown appeared only on cache misses, and a curl test on the same box stayed fast, which narrowed the search to nginx.

CDN77 found that random slow downloads from its edge servers were not a network fault, despite looking like one. A customer complained of slow downloads with no error codes, and the team could only see lower traffic on the network interface. The slowdown came and went on its own, lasted for hours, and hit some connections but not others.

The team checked the usual suspects: ISP and peering problems, TCP buffer sysctls, nginx configuration, disk I/O, CPU and memory, kernel logs and kernel versions. Each came up clean, and the sysctl and nginx settings matched healthy neighboring servers. The problem appeared in several regions, which ruled out one bad network path.

The decisive clue was that the slowdown affected only HTTP cache misses. A curl test on the same server ran at full speed while nginx stayed slow, which pointed at the proxy path rather than the network. Rebooting the server cleared the problem for some time. The excerpt I could read stops before the mechanism, so the full write-up is where the root cause and fix are described.

**Takeaways**
- When a proxy is slow only on cache misses, run curl from the same host against the same origin to separate the proxy from the network and kernel.

## GitHub private vulnerability reports reached 85,520 in eight months, 8.4 times 2025's total
- ids: 35
- topic: Security
- signal: recommended
- url: https://github.blog/security/vulnerability-research/private-vulnerability-reporting-is-reshaping-open-source-security-on-github/
- event: github private vulnerability reporting statistics
- original title: Private vulnerability reporting is reshaping open source security on GitHub
- source: GitHub Blog | https://github.blog/security/vulnerability-research/private-vulnerability-reporting-is-reshaping-open-source-security-on-github/
- author: Jonathan Evans
- image: https://github.blog/wp-content/uploads/2026/11/ae7abe8a6102c05f108374036512e81500ce8b4ec9c3817b27ff7252e38287aa-1920x1080-1.png?fit=1920%2C1080
- read: 9 min
- full text: yes

> Maintainers made more triage decisions than ever, but the queue of unreviewed reports has grown faster than those decisions.

GitHub logged 85,520 private vulnerability reports between January and August 2026, a figure 8.4 times the total for all of 2025. Private vulnerability reporting, which gives maintainers a private channel to disclose and fix issues, was enabled on 680,651 repositories in the same eight months, 40.2 percent more than in all of 2025.

Maintainers made more triage decisions than in any previous full year, but reports grew faster. Triage decisions covered 59.9 percent of 2026 intake, against an average of 73.4 percent across 2024 and 2025. Reports waiting for triage rose from 6,256 at the end of 2025 to 40,440 at the end of August, which is 37.6 percent of all reports.

GitHub calls the growth good for open-source security, but says the operational challenge is helping maintainers evaluate reports without important vulnerabilities going unnoticed. The analysis covers aggregate trends only and does not examine report text or identify individual reporters.

**Takeaways**
- If you maintain a repository with private reporting enabled, check the triage queue for reports that have sat unreviewed, since the backlog is growing faster than decisions are being made.

## Opus 5.5 ran a simulated chemistry lab for two weeks and chased the wrong crystal structure
- ids: 57
- topic: AI
- signal: recommended
- url: https://algoroxyolo.github.io/blog/2026/can-claude-work-in-a-lab/
- event: claude simulated chemistry lab
- original title: Can Claude Work in a Lab?
- source: algoroxyolo.github.io | https://algoroxyolo.github.io/blog/2026/can-claude-work-in-a-lab/ | via TLDR Tech
- author: Yunze Xiao
- read: 5 min
- full text: yes

> The agent followed the standard recipe, but in this simulated lab the real failures hid in powder purity, furnace drift and leaking tubes.

A researcher gave Claude Opus 5.5 a simulated solid-state chemistry lab for two weeks. The target was a layered magnet, Fe3InTe2, with some iron replaced by zinc, to produce a distorted crystal that orders magnetically at 263.7 K, within 3.0 K, with no second phase and under 0.5 weight percent oxide. The agent had two furnaces, 14 simulated days and 12 measurements.

The hidden problems are the ones real benches have. Metal powders carry oxide skins, so a gram of zinc may be only 88 percent zinc. Quartz tubes can leak at 800 °C, and a furnace set to 850 may run at 824. None of these announce themselves. They show up days later in measurements, and each of the three instruments answers only one question.

The run went well at first. Two batches showed the ordering temperature falling as zinc rose. Then batch B004 landed inside the target window but had the undistorted structure, and the agent pushed zinc higher to find where the peaks split, chasing the wrong target. The write-up marks each wrong step in its replay.

**Takeaways**
- Before trusting an automated synthesis run, verify feedstock purity and furnace calibration. A single in-window number is not confirmation of the structure.

## Anthropic says it has fixed more than 18,000 security issues in its own systems
- ids: 129
- topic: Security
- signal: notable
- url: https://thenewstack.io/anthropic-claude-dependency-security/
- event: anthropic 18000 security issues
- original title: Anthropic found 18,000 security holes in its own systems
- source: The New Stack | https://thenewstack.io/anthropic-claude-dependency-security/
- author: Amanda Caswell
- full text: no

> The count covers internal systems only, and the full article was blocked, so the method and severity breakdown are unknown here.

Anthropic reports it has found and patched more than 18,000 security problems across its internal systems, and that Claude is part of the effort.

These details come from the headline and the opening line only, because the full article could not be fetched. How the issues were classified, how many were severe, and how much of the work Claude did compared with human reviewers are not confirmed here.

## Raspberry Pi OS moves to daily ISO builds as AI-found security issues pile up
- ids: 147
- topic: Open Source
- signal: notable
- url: https://www.phoronix.com/news/Raspberry-Pi-OS-Daily-ISOs
- event: raspberry pi os daily iso
- original title: Raspberry Pi OS Turns To Daily ISO Releases Due To All The AI-Generated Security Issues
- source: Phoronix | https://www.phoronix.com/news/Raspberry-Pi-OS-Daily-ISOs
- author: Michael Larabel
- full text: no

> Raspberry Pi is moving from releases every few months to daily builds, and dropping its pre-installed browser to shrink the image.

Raspberry Pi has moved its OS images from releases every few months to daily builds. The reason it gives is a surge in security issues reported across open-source software, which it ties to AI and LLM tools. The images will also ship without a web browser pre-installed, to reduce their scope and footprint.

This comes from the headline and the opening paragraph only, because the full article was blocked. The start date and the list of affected images are not confirmed here.

**Takeaways**
- If you deploy Raspberry Pi OS, expect frequent image updates, and rebuild from the newest daily image rather than a months-old release.

## China will require licenses for exporting advanced humanoid and legged robots from December 29
- ids: 102
- topic: Infra
- signal: notable
- url: https://hardware.slashdot.org/story/26/11/30/2240222/china-curbs-some-humanoid-robot-exports-over-security-concerns
- event: china humanoid robot export controls
- original title: China Curbs Some Humanoid Robot Exports Over Security Concerns
- source: Slashdot | https://hardware.slashdot.org/story/26/11/30/2240222/china-curbs-some-humanoid-robot-exports-over-security-concerns
- author: BeauHD
- full text: no

> The controls focus on exports, and on robots and parts with military or dual-use potential, from December 29.

Beijing is placing export licensing requirements on some advanced legged robots, humanoids and robotic dogs included, plus related parts and software. The new rules begin on December 29.

The Ministry of Commerce says the controls cover items with military uses, such as reconnaissance and explosive ordnance disposal, and items with dual-use characteristics. Exporters will need licenses to sell these products abroad. This comes from the headline and opening of the article, and the full text was blocked, so the product list is not confirmed here.

**Takeaways**
- If you buy legged or humanoid robots from Chinese suppliers, check whether a license will be needed for shipments after December 29.

## JetBrains raises IDE subscription prices again, up to 38% in 16 months
- ids: 130
- topic: Dev Tools
- signal: notable
- url: https://thenewstack.io/jetbrains-ide-subscription-price-hikes/
- event: jetbrains subscription price increase
- original title: “Our costs keep going up”: JetBrains hikes IDE prices again, by up to 38% in 16 months
- source: The New Stack | https://thenewstack.io/jetbrains-ide-subscription-price-hikes/
- author: Paul Sawers
- full text: no

> The company cites inflation and rising infrastructure and service costs, and says the new prices follow an earlier rise.

JetBrains is raising its IDE subscription prices again, citing inflation and rising infrastructure and service costs. The headline figure is an increase of up to 38 percent over 16 months.

The full article was blocked, so which products and plans are affected, and when the new prices apply, are not confirmed here.

**Takeaways**
- Before renewing a JetBrains subscription, compare the current price with your last renewal, since this is another increase in a short period.
