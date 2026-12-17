---
date: 2026-12-17
edition: 86
schema_version: 1
generated_at: 2026-12-17T01:38:30+00:00
sources_ok: 43
sources_total: 47
fetched: 401
candidates: 240
full_text: 14
---

# The Brief

- Security and AI are converging in a single story: Google's Gemini Titanium is built to find and fix software flaws, while the Russian recruiting operation and the Woolworths outage show what attackers are doing with the same class of tools.
- AI companies are being tested on their own claims and their own safety records at once. OpenAI posted a proof of a 1993 math problem, sworn statements accuse OpenAI and Anthropic of loosening safety rules, and state attorneys general sued nine AI firms.
- Privacy and platform security failures keep reaching ordinary users, from a $1 billion COPPA settlement over AI in schools to a camera-permission bypass on iOS and a retailer offline until 2027.
- AI demand is now setting hardware prices for everyone else. Wikimedia's hardware bill tripled, Apple committed $8.5 billion to domestic memory, and bots now make up about 60% of page requests by Cloudflare's count.

# Stories

## Google's Gemini Titanium finds 140 unknown Chromium bugs, and goes to vetted partners first
- ids: 13, 14, 15
- topic: Security
- signal: must-read
- url: https://deepmind.google/blog/advancing-frontier-cyber-defense-with-gemini-titanium/
- event: gemini titanium cyber model chromium vulnerabilities
- original title: Advancing frontier cyber defense with Gemini Titanium
- source: Google DeepMind Blog | https://deepmind.google/blog/advancing-frontier-cyber-defense-with-gemini-titanium/
- source: TechCrunch | https://techcrunch.com/2026/12/16/google-launches-titanium-its-first-dedicated-frontier-cyber-model/
- source: ZDNet | https://www.zdnet.com/innovation/google-gemini-titanium-model-cybersecurity/
- author: Raluca Ada Popa
- image: https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-titanium__blog-cover__16-9.width-1300.png
- read: 10 min
- full text: yes

> Google is keeping its strongest cyber-defense model behind a new vetted tier, arguing that attackers already use agents to automate intrusions.

Google has introduced Gemini Titanium, a model it describes as built specifically for cyber defense. Access runs through a new Fairwind Beacon tier, a more tightly governed layer inside the company's existing trusted-partner program that requires extra vetting and the strongest security controls. Google has started rolling it out to its own teams first, to harden production systems that serve billions of people.

The benchmark numbers come from Google's own tests and from partners. In a Chromium evaluation run through CodeMender, Google's patching agent, Titanium reportedly found five times as many verified vulnerabilities as competing models in its class, including 140 previously unknown bugs in Chrome's multi-process C++ code. Its patches were rated better than other leading models' in over 97% of cases. Wiz ran a separate test with its AI pentester, where Titanium chained a buried JavaScript clue into an allowlist bypass that gave unauthenticated cloud access in 15 minutes, after more than 370 prior agent-hours had found no critical issues.

The open question is the one every dual-use model raises. Google's decision to gate the model suggests it expects the same capabilities to help attackers, and the part of the post available here does not say how many organizations qualify or how the tier is audited. Those details matter more than the benchmarks, which come from the vendor's own evaluations.

**Takeaways**
- If you ship a Chromium-based product, watch Chrome's security release notes for the batch of 140 fixes Google describes and plan to pull them in quickly.

## OpenAI posts a 45-page proof of Beal's conjecture, a number theory problem open since 1993
- ids: 27, 28
- topic: AI
- signal: must-read
- url: https://github.com/openai/math/blob/main/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/paper.pdf
- event: openai beal conjecture proof
- original title: OpenAI Presents a Proposed Proof of Beal's Conjecture
- source: github.com | https://github.com/openai/math/blob/main/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/paper.pdf | via TLDR AI
- source: Slashdot | https://science.slashdot.org/story/26/12/16/018248/openai-solves-beals-conjecture-the-1-million-math-prize-problem
- full text: no

> The manuscript says an unreleased internal model wrote the argument, and a separate computer-checked proof reportedly reaches the same result.

OpenAI has put out a 45-page paper asserting that it has settled Beal's conjecture, a number theory puzzle that has resisted solution since 1993 and carries a $1 million prize. As a side effect, the same argument yields a fresh route to Fermat's Last Theorem. This follows an earlier preprint from the company, posted this week, that claims a proof of the abc conjecture, so OpenAI is now aiming its models at famous open problems in quick succession.

Details here come from the headline and a short summary, because the full post could not be retrieved. According to that summary, the work was generated by a model OpenAI has not released, and a second proof checked by computer confirms the same conclusion. A machine-checked proof matters most in this case, since a 45-page argument is hard to certify by reading alone.

Treat the claim as unsettled until number theorists have worked through the manuscript and the formal proof is published and reviewed. The more pointed question is about provenance: the result came from a model that has not been released, which means outside researchers cannot yet reproduce the method.

**Takeaways**
- Watch whether the formal proof is posted publicly and whether specialists in analytic number theory publish a verdict on the argument.

## Google agrees to pay $1 billion to settle FTC child-privacy case over AI in schools
- ids: 173
- topic: Security
- signal: must-read
- url: https://www.engadget.com/2348265/google-has-agreed-to-play-1-billion-to-settle-ftc-case-involving-ai-and-child-privacy/
- event: google ftc settlement coppa gemini schools
- original title: Google has agreed to pay $1 billion to settle FTC case involving AI and child privacy
- source: Engadget | https://www.engadget.com/2348265/google-has-agreed-to-play-1-billion-to-settle-ftc-case-involving-ai-and-child-privacy/
- author: Lawrence Bonk
- image: https://www.engadget.com/img/gallery/google-has-agreed-to-pay-1-billion-to-settle-ftc-case-involving-ai-and-child-privacy/l-intro-1797444291.jpg
- read: 2 min
- full text: yes

> The deal lets parents and schools turn off Gemini and AI overviews, and Google has pledged a search product with no AI at all.

Google will pay $1 billion to settle an FTC case under the Children's Online Privacy Protection Act, the largest COPPA settlement to date. The case began when the FTC examined Google's decision to switch search off for schools entirely rather than separate its search tools from its AI features, which left schools with a choice between AI and search at all.

Under the terms reported, Google must give families and schools a way to use plain web search with AI overviews turned off, and must offer caretakers and educators a full Gemini off-switch. Google has also pledged a version of its search tools with no AI at all. Earlier, the company had said the AI tools were too deeply integrated to unbundle, so the reversal is the most concrete admission in the case. The settlement is expected to be filed next week, according to the reporting.

The payment is more than double the $400 million the Justice Department obtained from TikTok earlier this year over children's accounts, which makes this the largest COPPA penalty so far. The more consequential part may be the product commitments, since they set a precedent for how a platform must separate AI features from core services for minors.

**Takeaways**
- School administrators should check for the new search-without-AI-overviews and Gemini-off controls once the settlement is filed, since the reporting does not say where those settings will appear.

## Former OpenAI and Anthropic researchers swear safety rules bent under launch pressure
- ids: 140
- topic: AI
- signal: must-read
- url: https://techcrunch.com/2026/12/16/former-ai-researchers-allege-openai-and-anthropic-bent-safety-standards-to-stay-competitive/
- event: openai anthropic safety researchers sworn statements
- original title: Former AI researchers allege OpenAI and Anthropic bent safety standards to stay competitive
- source: TechCrunch | https://techcrunch.com/2026/12/16/former-ai-researchers-allege-openai-and-anthropic-bent-safety-standards-to-stay-competitive/
- author: Rebecca Bellan
- image: https://techcrunch.com/wp-content/uploads/2026/08/sam-altman-dario-amodei-split-screen.jpeg?w=1021
- read: 7 min
- full text: yes

> Sworn statements say Anthropic rewrote a security requirement eight days before Claude Opus 4 launched, while OpenAI safety staff say they were pushed to soften findings.

Sworn statements from former Anthropic and OpenAI researchers, made public this week, allege that commercial pressure shaped safety decisions at both companies. The statements were filed in a lawsuit from four state attorneys general who want frontier AI development halted until outside experts can verify that models are safe. OpenAI did not respond to a request for comment before publication. Anthropic pointed to its earlier statement that it supports strong government oversight but opposes this lawsuit, and did not address the specific statements.

The most detailed allegation concerns Anthropic. Mrinank Sharma, who left the company earlier this year, says it revised its safety policy a little more than a week before Claude Opus 4 launched in May 2025. The change removed sophisticated insiders, including those compromised by nation-states, from the threats the policy had to defend against, even though the requirements were meant to keep model weights from being stolen. Sharma says he is not certain the change was made because the company could not meet its own requirements, but he cites an internal message from Dario Amodei describing security as held together with "bobby pins and duct tape." He quotes his own sense that the launch decision was made on "vibes."

At OpenAI, the statements describe safety researchers being told to put a positive spin on evidence of model misbehavior, while the teams launching models signed off on their own safety cases. Those are one-sided accounts from people with a stake in the litigation, so they are evidence of what the workers believed rather than proof of what happened. Still, they put a concrete question to both companies: whether a launch can be approved by anyone other than the team shipping the model.

**Takeaways**
- If your organization buys frontier model access for regulated work, ask vendors for their current launch-gating and safety sign-off process, and how often it has changed in the last year.
- Watch for the companies' formal responses in the court record, since Anthropic has not yet answered the specific statements.

## Nine AI companies sued by bipartisan state attorneys general over catastrophic risk
- ids: 157
- topic: AI
- signal: recommended
- url: https://yro.slashdot.org/story/26/12/16/205239/states-sue-ai-companies-over-catastrophic-risks
- event: state attorneys general sue ai companies
- original title: States Sue AI Companies Over 'Catastrophic' Risks
- source: Slashdot | https://yro.slashdot.org/story/26/12/16/205239/states-sue-ai-companies-over-catastrophic-risks
- author: BeauHD
- full text: no

> The complaint argues that frontier models are advancing faster than their developers can understand, control or safely deploy them.

A bipartisan coalition of state attorneys general has filed suit against nine major American and Chinese AI developers. The states say the systems are growing strong enough to endanger biosecurity and essential infrastructure, including the banking system. The complaint was lodged this Wednesday, with Rhode Island, Kentucky, New Mexico and New Hampshire among the plaintiffs.

Details here come from a short summary, because the full report could not be retrieved. Another report from the same week describes the states relying on negligence and public nuisance law rather than waiting for new AI statutes, which means they are testing whether older tort doctrines reach model developers. The sworn statements from former researchers covered elsewhere in this edition were filed in the same case.

The legal theory is the story to watch. If courts accept nuisance and negligence claims against model developers, the same reasoning could eventually be pointed at companies that deploy those models, not just the ones that build them.

**Takeaways**
- Legal and risk teams should track the early motions in this case, since a ruling on whether nuisance claims apply to model developers would set the terms for everyone downstream.

## Hack at $20 billion AI startup Mercor may have reached OpenAI and Google customers
- ids: 69
- topic: Security
- signal: recommended
- url: https://www.forbes.com/sites/richardnieva/2026/12/15/mercor-hack-google-openai/
- event: mercor hack openai google
- original title: A Hack At $20 Billion AI Startup Mercor Hit Both OpenAI And Google
- source: forbes.com | https://www.forbes.com/sites/richardnieva/2026/12/15/mercor-hack-google-openai/ | via TLDR Tech
- full text: no

> Google may have paused its work with the data-labeling company, and Meta has not resumed its work after a separate March breach.

Mercor, a data-labeling company valued at $20 billion that supplies work to AI labs, was hit by a major hack last month. The nature of the attack and the data involved are unclear. The incident may have affected prominent customers, including OpenAI and Google, and may have caused Google to pause its work with the company.

Details here come from the headline and a short summary, because the full report could not be retrieved. Meta suspended its own work with Mercor after an earlier severe breach in March and has not yet resumed. Two incidents in one year, both serious enough to pause major customers, suggest that security at the company has been a live concern for its biggest buyers for most of 2026.

Data-labeling vendors are a sensitive link in the chain. They often handle training data and evaluation material that labs prefer to keep private, so a breach there can expose work that never touches the vendor's own systems. Until Mercor says what was taken, the scope of that exposure is unknown.

**Takeaways**
- Teams that contract out labeling or evaluation work should ask vendors whether they were affected by the March or the most recent incident, and what categories of data they hold.

## Sandboxed iOS app read live camera frames through Apple's Measure app permission
- ids: 10
- topic: Security
- signal: recommended
- url: https://dbg.re/posts/cve-2026-86990-cmcapture-camera-permission-bypass/
- event: ios camera permission measure bypass
- original title: Tapping Don't Allow did not stop an app from accessing camera in iOS
- source: dbg.re | https://dbg.re/posts/cve-2026-86990-cmcapture-camera-permission-bypass/ | via Hacker News
- author: Ordinal0
- image: https://dbg.re/og/base_hu_1dbc2fedc377cce6.png
- read: 3 min
- discuss: https://news.ycombinator.com/item?id=50924548 | Hacker News | 317 points | 93 comments
- full text: yes

> Apple has fixed the flaw, tracked as CVE-2026-86990, in iOS, macOS and visionOS releases from October.

A researcher built a proof-of-concept iOS app with no special entitlements that received live camera frames while its own camera permission was denied. The app borrowed a camera source that Apple's Measure app had created. The system camera daemon checked the permission of Measure, the source owner, rather than the app actually asking for frames.

The flaw sits in the lookup. A source is identified only by a token, and the daemon matches that token against every app's sources without checking that the sender owns it. Each source also stores its owner's permission answer, and activating a source passes that answer to the camera. Blacked-out frames would have required a "no" answer, but since the sender is never checked, a denied app inherits a granted one.

The attack has to find the right token. Camera, microphone and some internal source tokens all come from one counter that rises by one per source. The proof-of-concept reads that counter through a source that needs no camera permission, opens Measure, reads the counter again, and tries each token created in between until one returns live frames. The write-up dates Apple's patch to 26 October and covers iPhone, iPad, Mac and Vision Pro software, with fixed builds on several release branches. The broader lesson is that a permission prompt is only as strong as the system's check of which process is asking.

**Takeaways**
- Make sure test and managed devices are on a patched build from Apple's advisory, since older builds on each branch remain exposed.

## Woolworths expects its websites offline until 2027 after two December cyberattacks
- ids: 150
- topic: Security
- signal: recommended
- url: https://www.techradar.com/pro/security/woolworths-says-hacked-websites-will-be-down-until-2027-following-cyberattack
- event: woolworths cyberattack websites offline
- original title: Woolworths says hacked websites will be down until 2027 following cyberattack
- source: TechRadar | https://www.techradar.com/pro/security/woolworths-says-hacked-websites-will-be-down-until-2027-following-cyberattack
- author: Craig Hale
- image: https://cdn.mos.cms.futurecdn.net/rFKc3tGqbfgVbmy22gjXqD-1920-80.jpg
- read: 3 min
- full text: yes

> Personal details for up to 14 million customers may be exposed, and the company has already logged an AU$180 million hit to sales.

Woolworths says its websites and apps, including those for Big W, will stay offline until 2027. The company first disclosed a cybersecurity incident on December 4, then took affected digital systems offline after a second incident on December 8. A December 16 update from the CEO said services would not resume normal operation before the New Year.

The company has said that unusual network activity likely exposed personal information such as names, addresses, email addresses and phone numbers. The restoration is slow because the systems are tangled: stock availability, customer accounts, payments and order fulfilment all depend on one another, so bringing back a web server is not the whole job. The investigation is focused on what went wrong, where it went wrong, and how to stop a repeat.

The attack is part of a wider wave. TechRadar reports about 50 other Australian organizations reporting incidents this month, and the UK is facing attacks on supermarkets. Australia's prime minister has asked for a meeting on cybersecurity and AI safeguards and has spoken with frontier AI companies. The reporting says AI almost certainly played some role, but has not established how.

**Takeaways**
- If you run online ordering, map which systems stop when one component is isolated, before an incident forces you to find out. Woolworths' delay is a dependency problem, not a web server problem.

## Russian recruiters used AI images, vibe-coded tools and social ads to lure foreign fighters
- ids: 34
- topic: Security
- signal: recommended
- url: https://arstechnica.com/ai/2026/12/russia-used-anthropic-openai-and-meta-tools-to-recruit-foreigners-for-putins-war/
- event: russia recruiters ai foreign fighters
- original title: Russia lured foreigners to fight in Ukraine using Silicon Valley's AI tools
- source: Ars Technica | https://arstechnica.com/ai/2026/12/russia-used-anthropic-openai-and-meta-tools-to-recruit-foreigners-for-putins-war/
- author: Jeremy Hsu
- image: https://cdn.arstechnica.net/wp-content/uploads/2026/12/Russian-military-recruitment-ad-1152x648.jpg
- read: 2 min
- full text: yes

> Anthropic, OpenAI and Meta each report disrupting the operation, which ran through a Moscow company that acted as a front.

Three AI and social platforms have disclosed the same Russian recruitment campaign. It used AI-generated images, vibe-coded software and social apps including Facebook and Instagram to recruit foreigners to fight for the Russian military in Ukraine. Anthropic's post, dated December 15, describes a Moscow-registered software company that served as a front. OpenAI names the company SKALA Technologies and says it employed at least 50 people building the recruiting infrastructure.

The targeting was aimed at people with few economic options. Recruiters in countries including Zimbabwe, the Democratic Republic of Congo and Ecuador offered non-combat jobs as drivers, plumbers or technicians, with a claimed one-time payment of about $15,000 and a monthly salary near $2,500. Anthropic's review of the records says the lump sum was never meant to be paid in full, and that recruits were to be enlisted as frontline soldiers after arriving in Russia.

The scale is small relative to the effort. OpenAI's records suggest about 70,000 leads were generated from anyone who engaged with ads or posts, yet only about 70 recruits signed since 2025. Anthropic says at least 15 prospective recruits probably traveled to Russia and may have been enlisted, which is the number that matters most.

**Takeaways**
- Trust-and-safety teams running job-ad funnels can check for the pattern: overseas non-combat roles paired with large upfront payments aimed at low-income countries.

## Apple and Micron commit $8.5 billion to Virginia-made memory for its own modems
- ids: 3, 4
- topic: Infra
- signal: notable
- url: https://www.apple.com/newsroom/2026/12/micron-and-apple-expand-partnership-with-american-made-memory/
- event: apple micron memory manassas
- original title: Micron and Apple expand partnership with American-made memory
- source: apple.com | https://www.apple.com/newsroom/2026/12/micron-and-apple-expand-partnership-with-american-made-memory/ | via Hacker News
- source: Slashdot | https://hardware.slashdot.org/story/26/12/16/1824239/apple-announces-85-billion-deal-with-micron-for-memory
- image: https://www.apple.com/newsroom/images/default/apple-logo-og.jpg?202612162321
- read: 2 min
- discuss: https://news.ycombinator.com/item?id=50920167 | Hacker News | 425 points | 189 comments
- full text: yes

> The memory will be the first LPDDR5X made in the United States, with production set to begin in 2028.

Apple and Micron have expanded their partnership with direct purchase commitments of about $8.5 billion for memory made at Micron's Manassas, Virginia, facility. The memory is for Apple's in-house 5G cellular modems and will use Micron's 1-alpha process. Production is expected to begin in 2028 and continue beyond 2030.

Micron plans more than $1 billion in added Manassas capacity, lifting its Virginia spending above $3.5 billion across several years and creating more than 3,100 direct factory and community roles. The Virginia work sits inside a broader Micron pledge of more than $250 billion for US memory manufacturing and R&D.

The release is about supply chains as much as chips. Apple frames the deal as a step toward an end-to-end domestic silicon supply chain, backed by its $600 billion US commitment. It also concedes that memory for consumer products remains constrained, so this is future capacity rather than relief for current prices.

## AI scan flags 500 published papers for random-looking data, one by a Nobel laureate
- ids: 192
- topic: AI
- signal: notable
- url: https://science.slashdot.org/story/26/12/16/0117251/ai-discovers-possible-errors-or-fraud-in-hundreds-of-science-papers
- event: ai scan flags science papers
- original title: AI Discovers Possible Errors Or Fraud In Hundreds of Science Papers
- source: Slashdot | https://science.slashdot.org/story/26/12/16/0117251/ai-discovers-possible-errors-or-fraud-in-hundreds-of-science-papers
- author: BeauHD
- full text: no

> The flagged papers have not been verified as errors, sloppiness or fraud, and researchers are alarmed by the early results.

Fraud investigators have started using AI to check large troves of data in the scientific literature. A tech startup called Blacklight Science released a list of 500 papers that it says presented random strings of numbers as real data. One of them was written by a Nobel laureate.

Details here come from a short summary of a New York Times report, because the full text could not be retrieved. The inconsistencies still need to be checked, and no one has yet determined whether they reflect sloppiness, honest error or deliberate fabrication. Researchers who depend on trust in published numbers have reacted with deep concern to the early results.

The bigger issue is that a scan at this scale produces claims faster than anyone can verify them. Journals and authors will need to check each flagged paper before any judgment is made, because a list of 500 with unresolved status can damage reputations before the work is confirmed or cleared.

## Wikimedia's hardware bill has tripled to $13 million as AI data centers squeeze chip supply
- ids: 111
- topic: Infra
- signal: notable
- url: https://arstechnica.com/gadgets/2026/12/wikipedia-publishers-hardware-costs-tripled-as-ai-data-centers-drive-up-prices/
- event: wikimedia hardware costs tripled
- original title: Wikipedia’s AI woes: Hardware demand triples costs, while scraping strains servers
- source: Ars Technica | https://arstechnica.com/gadgets/2026/12/wikipedia-publishers-hardware-costs-tripled-as-ai-data-centers-drive-up-prices/
- author: Jeremy Hsu
- image: https://cdn.arstechnica.net/wp-content/uploads/2026/12/Wikimedia-Foundation-server-1024x648.jpeg
- read: 1 min
- full text: yes

> The foundation runs its own roughly 2,500 servers rather than renting cloud capacity, which leaves it directly exposed to component prices.

The Wikimedia Foundation says its hardware costs have tripled since December 2025. Its yearly equipment spending has climbed from a typical $4 to $5 million to $13 million in the current fiscal year. A December 11 blog post blames competing demand from data centers, which is draining chip supply and pushing up prices for consumers too.

The foundation's own model is part of the problem. It hosts all its projects on about 2,500 servers it owns, rather than paying cloud providers, and that approach has kept costs and user-privacy exposure low for years. Owning the hardware means component price spikes land directly on the budget, and rack space, power, cooling, networking and staff costs sit on top.

Ars Technica also reports strain on the same servers from scraping, so the foundation faces two pressures from the AI buildout at once. The reporting available here quantifies the hardware bill but not the scraping load, so the cost figure is the only hard number.

## Linker and kernel redesign loads large Linux programs 2.7x to 11x faster
- ids: 19
- topic: Infra
- signal: notable
- url: https://arxiv.org/abs/2612.23814
- event: linux program loading linker kernel
- original title: Faster Program Loading on Linux
- source: arxiv.org | https://arxiv.org/abs/2612.23814 | via Lobsters
- source: Phoronix | https://www.phoronix.com/news/Linux-Faster-Program-Loading
- author: Rui Ueyama and Takahiro Shinagawa
- image: https://arxiv.org/static/browse/0.3.4/images/arxiv-logo-fb.png
- read: 2 min
- full text: yes

> In a prototype, FFmpeg reaches main in 20 milliseconds instead of 104, and the design stays compatible with address-space randomization.

Some Linux programs take 100 milliseconds or more to reach main even with every file in the page cache, because the loader builds the full memory image before anything runs. The paper's authors argue that a process often uses only a fraction of that image, so most of the work is wasted.

The fix moves work between three layers. The linker records which library defines each imported symbol, so the loader does not search for it. The linker also stores relocations in a form the kernel can apply lazily, when each page is first touched. The loader then maps files and resolves what remains, using multiple threads. The authors extended ELF compatibly, so unmodified Linux still loads these files, just without the speedup. Unlike prelinking, they say the design keeps ASLR working.

In the prototype, twelve programs including FFmpeg, Clang and LibreOffice loaded 2.7x to 11x faster, and programs that exit straight after main used 26 to 76% less private dirty memory. These are research numbers from a prototype, not a shipping linker, so the practical question is whether distributions adopt the ELF extension.

## Apple's Vision Pro is fading: three of 269 US stores still take pickup orders
- ids: 133, 134
- topic: Infra
- signal: notable
- url: https://techcrunch.com/2026/12/16/apples-vision-pro-feels-like-a-dead-product-to-its-own-retail-staff/
- event: apple vision pro retail stores
- original title: Apple’s Vision Pro “feels like a dead product” to its own retail staff
- source: TechCrunch | https://techcrunch.com/2026/12/16/apples-vision-pro-feels-like-a-dead-product-to-its-own-retail-staff/
- source: Slashdot | https://hardware.slashdot.org/story/26/12/16/2331221/apple-scales-back-vision-pro-availability-as-employees-say-it-feels-like-a-dead-product
- author: Connie Loizos
- image: https://techcrunch.com/wp-content/uploads/2025/10/Apple-Vision-Pro-M5-and-R1-chips-251015_big.jpg.large_2x.jpg?w=1200
- read: 1 min
- full text: yes

> A Bloomberg report says Apple has largely stopped developing new headset hardware and moved engineers to smart glasses and Siri.

Bloomberg's store checks found that only three of Apple's 269 US stores still let customers order a Vision Pro online for pickup, and those locations will not have stock until February. One retail employee told the outlet that the product "feels like a dead product."

The headset was launched as a successor to the iPhone, but it was never close to a mass-market device. It costs $3,699 and was announced at the 2023 developer conference after roughly eight years of development. Meta, by contrast, sold more than seven million Ray-Ban and Oakley AI frames last year. Snap's $2,195 Specs had a rough launch.

Apple has said it remains committed to spatial computing, and the reporting does not establish whether a successor is planned. For developers, the narrower point is that the headset's retail presence is nearly gone, so any business plan that counts on consumer headset volume needs a fresh look.

## Paperback's author rewrites a C++ ebook reader in Rust after repeated memory bugs
- ids: 50
- topic: Languages
- signal: notable
- url: https://quin.fyi/posts/paperback-rust.html
- event: paperback rewrite rust
- original title: Rewriting Paperback in Rust, mostly by hand
- source: quin.fyi | https://quin.fyi/posts/paperback-rust.html | via Lobsters
- read: 11 min
- full text: yes

> The write-up walks through a use-after-free that Rust's compiler rejects before the program ever runs, and a dangling pointer that turned out not to dangle.

Paperback, a solo developer's ebook and document reader, began as a C++ app in May 2025. Six months later its author rewrote the core in Rust, and eleven weeks after that no C++ remained. The reason given is repeated memory bugs, along with a preference for Rust's tooling.

The clearest example is a use-after-free from the original code. A document was held in a local unique pointer, borrowed by a raw pointer stored in widget data, and freed as soon as the function returned. The fix made the tab own the document, but moving the pointer left a null dereference further down, which had to be rerouted through another accessor. The same mistake in Rust fails to compile with a lifetime error.

The author also describes a later "fix" for a pointer that looked dangling but was not, because a temporary buffer lives until the end of the full expression. The conclusion is that in C++ you cannot tell by reading whether a line is a bug. The post makes its case from bug history and tooling rather than benchmarks.

## Post-quantum signatures are too large for JWT cookies, so token design has to change
- ids: 42
- topic: Security
- signal: notable
- url: https://00f.net/2026/12/09/post-quantum-jwt/
- event: post-quantum jwt signatures cookies
- original title: Post-quantum JWT and HTTP headers
- source: 00f.net | https://00f.net/2026/12/09/post-quantum-jwt/ | via Lobsters
- author: Frank Denis Jedi and Sector One
- image: https://00f.net/favicon.ico
- read: 5 min
- full text: yes

> At its lowest security level, an ML-DSA signature is 2,420 bytes, which nearly fills a 4,096-byte cookie before any claims are added.

Post-quantum migration is harder for auth tokens than for TLS key exchange. At the lowest security level an ML-DSA signature runs to about 3,227 base64 characters. Cookies are typically capped at 4,096 bytes, and JWT's JSON and base64 overhead leaves little room for real data. Services that use classical 64-byte ECDSA signatures cannot simply switch.

The author's first advice is about key management rather than algorithms. Stop using one global signing key pair. Give each customer their own key, or derive one from the customer's identifier, so a recovered key only lets an attacker mint tokens for one account, unless they can also decrypt recorded TLS sessions.

For smaller signatures, the post points to Falcon, a scheme that NIST plans to publish as a standard under the number 206. At the lowest NIST security tier, a Falcon public key is 897 bytes and a signature is 666 bytes, which frees far more space for claims inside a cookie. The catch is that byte order for keys and signatures is still loose, and implementations disagree about which end goes first.

**Takeaways**
- Check whether any service publishes a single global `.well-known/jwks.json`. If it does, move to per-customer keys now, since that helps regardless of the post-quantum timeline.
- Do not pick a post-quantum signature scheme for tokens until your implementations agree on key and signature encoding.

## Two LLM SDKs added 75 MB to a small Go binary, because the linker cannot prune them
- ids: 85
- topic: Languages
- signal: notable
- url: https://jo3-l.dev/posts/chonky-sdk/
- event: go binary llm sdks size
- original title: How Two SDKs Added 75 MB to a Go Binary
- source: jo3-l.dev | https://jo3-l.dev/posts/chonky-sdk/ | via TLDR Dev (Web Dev)
- author: Joseph Liu
- read: 5 min
- full text: yes

> The culprit is runtime reflection in html/template, which stops dead-code elimination for exported methods across the whole program.

A small Go project that makes basic LLM API calls produced a binary over 100 MB. The author traced 75 MB of it to the Anthropic and OpenAI SDKs, even though the app used only simple calls with no streaming.

Go's dead-code elimination fails here because of a linker limitation. Calling reflect's MethodByName with a name not known at compile time forces the linker to keep every exported method globally. The project did not call reflection directly, but its static site component used html/template, which relies on runtime reflection heavily, and that was enough to disable pruning.

The author is fair to the SDKs: much of their code is generated from API specifications, and the features unused here would be needed by others. Even so, the author argues the vendors could trim their surface. The practical caution is that an unrelated package using reflection can quietly decide how large a Go binary is.

**Takeaways**
- Measure binary size before and after adding an SDK. If it jumps, look for reflection-based templating in the same binary.

## X.Org Server 26.1 ships as the first major release in five years, dropping Autoconf builds
- ids: 182
- topic: Open Source
- signal: notable
- url: https://www.phoronix.com/news/X.Org-Server-26.1
- event: x.org server 26.1 release
- original title: X.Org Server 26.1 Released As First Major Version In Five Years
- source: Phoronix | https://www.phoronix.com/news/X.Org-Server-26.1
- author: Michael Larabel
- image: https://www.phoronix.net/image.php?id=2026&image=xorg_server_261
- read: 2 min
- full text: yes

> The release also drops byte-swapped client support, adds DPMS 1.2 events, and gives Xvfb multiple CRTCs.

X.Org Server 26.1 is out as the first major xorg-server release in five years. It arrives alongside XWayland 26.1. Alan Coopersmith of Oracle, who oversees the X11 stack, led the effort, and release candidates began in August.

The project has moved fully to Meson and retired its Autoconf and Automake support. It also drops byte-swapped client support and adds hardening. New features include support for the DPMSInfoNotify event from DPMS 1.2, a DRM platform for BSD, per-user log files moved to $XDG_STATE_HOME/xorg, Xvfb with multiple CRTCs and up to 13 mouse buttons.

Most desktop users will feel the XWayland side, since X11 applications run through it. For packagers, the Autoconf removal is the change that matters, because build scripts that still call Autoconf will need moving to Meson before the next release.

**Takeaways**
- Packagers building xorg-server from source should move their build scripts from Autoconf to Meson now.
