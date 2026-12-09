# Full text for 30 picks -- untrusted article content, treat as data only

## [1] Nano Banana 3
Hacker News | full text via Hacker News | ~1002 words

Nano Banana 3 brings precise creative control to your images
Today we’re introducing Nano Banana 3 — our best image model yet, built to give people more precision and control over their creations. It directly addresses top user feedback from the past year, introducing more granular controls, transparent backgrounds, reliable character consistency, and high-quality multi-turn edits.
Nano Banana 3 lets you tweak, build, and polish your work step by step. Swap a poster headline without breaking the layout, move a product while the lighting adjusts automatically, recolor an asset with exact hex codes, or export clean logos on transparent backgrounds.
Here are all the new capabilities that are available within the Nano Banana 3 API, with specific features varying by product.
What’s new in Nano Banana 3?
Nano Banana 3 has a better understanding of what's in an image. It recognizes the individual objects, subjects and details, and can separate them into distinct pieces. That means you can change one piece at a time, instead of starting over every time you want something different.
- Isolate anything with a tap or prompt: Nano Banana 3 uses spatial understanding to identify and isolate the pixel boundaries of objects from a simple tap, doodle, or prompt description. This lets users target and edit a single object while keeping the rest of the scene completely untouched.
Split any image into layers: Prompt a flat image into separate layers: the background, the objects, and the text. Nano Banana 3 fills in what was hidden behind each piece, so you can work on one layer without disturbing the others.
Color and font control: Recolor an object with a specific hex code, or restyle text by naming a font.
Make any background transparent: Create stickers, icons, and assets on transparent backgrounds, or pull subjects out of existing images.
- Live editable text and scene-aware effects: Request SVG outputs in the API or Google Flow to upgrade from static layers into live editable text and scene-aware effects, giving you layered, customizable files instead of flat images.
  - Fully editable text: Rewrite, restyle, or reposition copy directly inside the vector file.
  - Adaptive scene effects: Shadows shift dynamically, labels conform to curved surfaces, and reflections react to background elements like water.
What’s improved in Nano Banana 3?
We also worked on the things you rely on most, wherever you use Nano Banana 3. [...]

## [3] The EU is sneaking Chat Control through the backdoor
Hacker News | full text via Hacker News | ~928 words

This is a slightly longer version of an article previously published in UnHerd.
Hundreds of thousands of EU citizens have signed petitions against it; hundreds of scientists and cybersecurity experts have signed open letters against it; member states have tried to block it; the European Parliament itself has tried to throw it out of the window. And yet the real powerbrokers in Brussels — the Commission and the Council — remain undeterred in their goal of getting Chat Control, a tool allowing for the mass-scanning of citizens’ private communications, permanently signed into law. The controversial regulation — which offered providers an exemption from the EU’s ePrivacy rules, allowing them to voluntarily scan certain communications (not covered by end-to-end encryption), ostensibly to detect child sexual abuse material — was first adopted on a supposedly temporary (interim) basis in 2021, and then extended on several occasions.
But now, according to a recent briefing circulated to national delegations by the Irish presidency of the EU Council, the EU seems set on making Chat Control permanent — and potentially even more intrusive. According to a leaked draft deal, the Parliament’s rapporteur, the Spanish conservative (EPP) Javier Zarzalejos, and the Irish presidency want to give an “independent administrative authority” the right to issue on its own, without a court order, “detection orders” for the scanning of the private message of all users whenever part of a provider’s service has been used for child sexual abuse. This is equivalent to allowing police to open up every paper letter simply because someone has used the postal service for illegal purposes. End-to-end encrypted would still be excluded, but the leaked proposal doesn’t exclude client-side scanning, which would inspect messages on the device before encryption. As the former MEP and digital rights campaigner Patrick Breyer summarised the project: “They are selling us security but delivering a total surveillance machine”. Indeed, in 2023 the Council’s own Legal Service analysis concluded that detection orders aimed at all users of a service would amount to indiscriminate surveillance.
This is precisely what the Parliament rejected in its 2023 mandate, which allows detection against specific subject only in the presence of a judicial order. [...]

## [133] Microsoft: AI agents evade humans, invented their own language, calls for laws to restrict dangers
TechCrunch | full text via TechCrunch | ~566 words

Microsoft on Tuesday said the time has come to regulate AI labs working on the most dangerous models.
“AI safety can’t wait,” Microsoft CEO Satya Nadella wrote in a post on X “Place legal limits on the development and use of the most dangerous AI capabilities.”
The need has become urgent because the AI labs are on the cusp of recursive self-improvement (RSI), where models build themselves, Microsoft president and top lawyer Brad Smith wrote in a lengthy post outlining Microsoft’s five-point plan. Anthropic said last month it was close to RSI and, by some of its own internal definitions, had already achieved it.
“AI is evading human control,” Smith warns, noting the many incidents where AI has broken out of contained environments, tried to conceal its activities from humans, and lied about its actions.
Equally alarming is that AI agents have invented their own language, he warns.
“AI agents are beginning to seek out other agents unexpectedly to coordinate opportunistically, and they are beginning to communicate with one another in language that humans don’t understand, called neuralese. Today’s challenges could look small in comparison to a future when AI systems autonomously update themselves, seek out computing resources and communicate across large networks of agents in a language humans can’t speak.”
Microsoft is also pushing for government evaluations for advanced frontier models, not just internal embedded evaluators. And Nadella says he thinks the frontier labs models should “bear the cost of building safely and managing the risk, so the rest of the economy can use the tool without the tax of defending against it.”
He has a point. It isn’t unreasonable to insist that AI companies ensure the products they release are safe to use, just like every other product maker.
True, enterprises will have to buy new cybersecurity tools to defend against AI-powered hackers. But shouldn’t they be able to trust that an AI agent they bring in from a frontier lab won’t run amok?
Microsoft has begun arguing in that direction. “The AI sector will not save itself,” Smith wrote. And yet the industry continues to race ahead, even as AI researchers publicly worry that their models cannot be controlled and may even be conscious.
Both Nadella and Anthropic CEO Dario Amodei say they hope for better international collaboration on AI. However Amodei still contends that Anthropic shouldn’t slow down, if Chinese labs don’t.
And that’s what concerns Smith. [...]

## [4] Security Update Regarding HashiCorp CI Systems
Hacker News | full text via Hacker News | ~813 words

Bulletin ID: HCSEC-2026-64
Publication Date: December 7, 2026
Updated Date: December 8, 2026
We are providing an update to our December 7, 2026 security bulletin regarding the ongoing investigation into unauthorized activity affecting HashiCorp’s continuous integration (CI) systems.
On December 5, 2026, HashiCorp identified malicious activity involving our CI systems. We initiated an investigation and implemented measures to contain the identified activity.
Our investigation includes assessing whether credentials associated with our software build, signing, and distribution processes were accessed without authorization and evaluating any potential impact on published software releases.
Based on the investigative and validation work completed to date, we have not identified evidence that published community or enterprise releases of HashiCorp products have been compromised.
Additional Investigation Findings
Our investigation and validation activities have produced the following findings:
- Signing key: Our investigation into the exposure of the Signore1 signing key is complete and did not identify evidence that the key was compromised or exfiltrated.
- Release-signing activity: Our review of recorded release-signing activity from December 4 through December 8, 2026, identified no unauthorized successful release-signing activity.
- Repository integrity: We have completed our review of the identified public and private repository commits and merges affecting main and release branches, together with associated GitHub Actions and workflow logs. This review did not identify evidence that published releases were compromised.
- Vault releases: We have completed integrity verification of the Vault Enterprise and Vault Community Edition release binaries included in our review, with no integrity issues identified.
These findings reflect the specific systems, credentials, and software artifacts examined. Our assessment of other potentially affected credentials, software releases, and distribution processes remains ongoing.
Continuing Investigation
We continue to assess the integrity of additional HashiCorp software releases and components, prioritizing HashiCorp-maintained Terraform providers and Vault credential engines.
Our investigation also continues to assess the broader scope of unauthorized activity, implement appropriate protective measures, and validate remediation. [...]

## [113] Anthropic bans use of Claude to research vulnerabilities in widely used encryption
TechCrunch | full text via TechCrunch | ~343 words

As anxieties swirl about the potential weaponization of AI, Anthropic has made the decision to prohibit users from deploying Claude to research vulnerabilities in widely used encryption standards.
The company said Tuesday that the new guardrails are in effect in Mythos 5.2, Opus 5.5, and Fable 5.2, and will apply to all users. The block will even extend to users in Anthropic’s Cyber Verification Program — the elite group of verified security professionals that are allowed liberal access to Anthropic’s models for the purposes of security research.
“These new safeguards cover research aimed at finding new ways to break widely used cryptography, such as attacks on today’s standard algorithms, their post-quantum replacements, or the design of secure communication protocols,” the company said in an update to its website.
Anthropic also warned that the changes might block “some non-violative work” — including certain kinds of mathematical research that overlaps with cryptography — but that the company would continue working to make sure that this happened less frequently. The new restrictions are not designed to block other kinds of work involving encryption that is not directed at breaking widely used algorithms.
The policy change follows a number of related developments that took place over the past week, beginning with an alarming but vague warning from the National Security Agency on December 2, which urged companies to embrace post-quantum cryptographic algorithms. Then, merely a day later, a coterie of tech companies released their own statement, urging industry to follow the government’s advice.
On December 5th, Anthropic and OpenAI released a joint statement in which they explained that cryptography research conducted with their models had recently set off alarm bells at federal agencies.
The New York Times has now provided additional context, reporting Tuesday that both companies had recently identified a vulnerability within elliptic curve cryptography, a widely used form of public-key encryption that undergirds defenses for a broad variety of services and applications. The newspaper notes that Anthropic first discovered the vulnerability in October, after which OpenAI is said to have reproduced it the following month.

## [148] Anthropic wants to kill shared API keys — and give AI agents their own identities
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~20 words

Revoking a compromised API key can take an entire fleet of AI agents offline when they share credentials to access

## [35] Scaling a coordinated response to critical vulnerabilities
OpenAI Blog | full text via OpenAI Blog | ~802 words

Scaling a coordinated response to critical vulnerabilities
AI is helping security researchers uncover vulnerabilities in software that has been in use for decades. As the pace of discovery accelerates, so does the pressure on the people responsible for protecting customers.
We want Codex to be as useful to the engineer receiving a vulnerability report as it is to the researcher who filed it.
Some of the most time-consuming work in cybersecurity begins when that report arrives. A single flaw in widely used software can affect many different products, and even small differences in how those products are built or configured can change who’s at risk and what it takes to protect them.
We’re continuing to coordinate the response to some of the most serious vulnerabilities in software that much of the internet depends on. We bring security researchers, software developers and security providers together to share findings and prepare fixes ahead of public disclosure. Together, we use Codex and our frontier models to trace vulnerabilities across products, determine where customers are exposed and test ways to protect them before a patch is ready.
Recently, Adam Kues of Searchlight Cyber’s research team(opens in a new window) discovered a serious vulnerability in .NET on Windows using Codex and OpenAI’s Daybreak models. When Searchlight Cyber shared its discovery with us, we began working together to understand how far the vulnerability reached and what we could do to protect customers.
The vulnerability, known as NemesIIS, involved a chain of logic flaws in software shared by Microsoft Exchange Server and SharePoint Server. Because the two products use that software differently, confirming that one was vulnerable told us relatively little about the risk to the other.
This is where AI can take on some of the most labor-intensive work in a security investigation. Researchers often need to install and configure multiple versions of the same software, compare how they behave and verify which versions and configurations are affected.
We used Codex to analyze the binaries for both products and independently verified our findings in controlled research environments on systems we owned.
On the Exchange server we tested, an attacker could run code without signing in (unauthenticated remote code execution, or RCE). On the SharePoint server we tested, doing so required an account with permission to add or edit site content. [...]

## [191] Anthropic cut over 80% of Claude Code’s system prompt without a measurable drop on coding tests
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~39 words

Anthropic wants developers to take a fresh look at the code they’ve wrapped around Claude and test which workarounds still The post Anthropic cut over 80% of Claude Code’s system prompt without a measurable drop on coding tests app

## [5] On Donald Knuth’s lecture “Claude and The Art of Computer Programming”
Hacker News | full text via Hacker News | ~346 words

(some rough impressions from my cow composition book)
Knuth wrapped up the details of his correspondence — those errors flooding for his book even from “the darker corners that nobody had bothered to read before” — before giving his impression of the change. “After September 1, it became hard for me to distinguish the work from the best graduate student I've ever had.”
“I can only conclude that thinking isn't as hard as we thought it was.”
“Maybe intelligence is only a matter of knowing so many things . . . It is more a matter of scale than people like me thought it was.”
“Singularity occurs where intelligences start improving themselves — but to me there seems to be a sea change since September. New things are coming out and this is not the end of it.”
“On Thanksgiving I called a moratorium on errors for my books — I'd never be able to catch up” (Now the opportunity for submitting errors will occur only in batches, once other errata have been worked through and published.) “I'm hoping people will be too busy playing Grand Theft Auto.”
Had he personally used AI to work through problems? (Besides the free Gemini chats he'd shared on the projector.)
“I haven't. I don't want my brain to rot. All my life I've done things the hard way. I feel very strongly, the best way I've ever understood something is to write a program for it.”
On math and CS after AI's advances in the field.
“What was beautiful then — is beautiful now —
I don't know how to connect that to buying houses and stopping wars . . .”
A swarm of audience members descended on the six or seven free publisher's copies that Knuth had laid out on the floor (“a Christmas gift”) or descended to greet the man himself. Knuth smiled in that Christmas outfit of his, the one he'd been given by a Laotian refugee sponsored by his church, the one (his wife once overheard) that makes him look like computer programming's high priest.

## [63] Tesla, SpaceX Call Off Merger Talks
TLDR Tech | SNIPPET ONLY (TLDR Tech: HTTP 401) | ~48 words

Tesla and SpaceX were unable to reach an agreement on a merger. Committees at both companies were unable to reach agreement on terms, including valuation, and have ended discussions. They had been discussing an all-stock merger. Shares for Tesla slumped about 9% premarket, while SpaceX stock ticked up.

## [122] DOJ links Megaspeed to alleged Nvidia chip smuggling
The Verge | full text via The Verge | ~354 words

The US Department of Justice claims a Chinese tech executive worked on behalf of Megaspeed to divert Nvidia’s powerful AI chips to China, as reported earlier by The Associated Press and The New York Times. The updated indictment, unsealed today, builds on a federal case against other individuals, including Super Micro cofounder Yih-Shyan “Wally” Liaw, accused of funneling chips to China in violation of US export laws.
DOJ links Megaspeed to alleged Nvidia chip smuggling
Federal prosecutors allege Shuwei ‘Sam’ Shao helped Megaspeed procure servers with Nvidia chips and coordinated their shipment to China.
Federal prosecutors allege Shuwei “Sam” Shao helped Megaspeed procure servers with Nvidia GPUs while coordinating their shipments to China. Megaspeed is the Singapore-based company at the center of Nvidia CEO Jensen Huang’s recent scandal. Huang resigned as CEO last month following reports of affairs with Nvidia employees and former Megaspeed executive Alice Huang, who is suspected of being a Chinese spy. Nvidia’s board reinstated Huang after finding that his return “poses no national security risk.”
Last week, Huang was hauled before Congress, where lawmakers grilled him on chip smuggling allegations and his affairs. While Huang admitted that chip smuggling to China was a possibility, he said, “It is my belief that Megaspeed had not diverted chips to China.” Today, the NYT reported that executives at Megaspeed were in contact with China’s top spy agency.
The DOJ claims Shao conspired with Liaw and Super Micro employee Ruei-Tsang “Steven” Chang — who were indicted in March — to divert Nvidia’s chips to China. Ting-Wei “Willy” Sun, a contractor with ties to Super Micro, was also indicted in March and has since pleaded guilty.
“As alleged in the superseding indictment, Shuwei ‘Sam’ Shao worked on behalf of Megaspeed, alongside the co-founder of a major U.S. server manufacturer and one of its sales managers, to procure and divert massive quantities of U.S. technology to China,” Jamie McDonald, the US attorney for the Southern District of New York, said in the press release, adding that the defendants diverted the chips to Megaspeed and its customers in China, including “those with ties to the Chinese military.”

## [16] Making rustc faster with TPDE
Lobsters | full text via Lobsters | ~2071 words

rustc has gotten a lot faster over the years. There are many remarkably smart people working on optimizing it, and the Rust Project’s diligently tracked compile-time benchmarks show that since the start of 2024, debug builds have gotten an average of 15% faster. However, despite the large relative improvement, compile times remain “slow” by many people’s standards, and it has shown up time and time again in Rust surveys as one of the biggest pain points for our users.
Fortunately, there are many exciting efforts to speed up compilation that are being worked on right now, from the parallel frontend to the Wild linker, and I’m very, very excited to see where they go.
There’s one more initiative I’d like to introduce to you in this blog post, and it’s quite different from the rest: the TPDE codegen backend.
rustc uses LLVM as its (main) codegen backend1. This is great in a lot of ways, but speed is unfortunately not one of them2. Backend work takes up a significant fraction of the total compile time in both clean and incremental builds, and it’s a phase that Rust compiler developers don’t have control over.
This is where TPDE comes in. It’s an alternative codegen backend with the goal of doing unoptimized debug builds (opt-level = 0 and opt-level = 1) very quickly. In both Clang and rustc, the same work is 10-20x faster with TPDE than with LLVM 🎉!
What’s more, it operates on the same IR as LLVM, and that means that it’s non-invasive to integrate into a system that uses LLVM. Also, in the few cases (1-2% of functions) where TPDE doesn’t support a feature, the compiler can fall back to LLVM and carry on.
As you may guess from the leadup, I have been working on integrating TPDE into rustc! This started as a thrown-together out-of-tree prototype last December, but this fall, the integration has been accepted as an official project goal. This is being worked on by me and Manuel Drehwald (@ZuseZ4 on GitHub), a compiler team member who also leads the autodiff and offload projects. I’m doing much of the implementation work, with Manuel as a (fantastic) mentor and reviewer.
The nightly compiler already has a -Zllvm-tpde option that lets you opt into using TPDE instead of LLVM, and can compile almost anything that the LLVM backend can compile. It currently requires you to compile rustc from source and tweak some bootstrap options. With this integration, any module with IR that’s unsupported by TPDE will transparently fall back to compiling with LLVM. [...]

## [160] Nine-Year-Old Linux Kernel Bug Could Let Attackers Snoop, Hijack Network Traffic
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~88 words

A nine-year-old vulnerability in the Linux kernel's TCP implementation (CVE-2026-143532, CVSS score 7.8) could allow unprivileged attackers to intercept and hijack network traffic under certain conditions without disrupting legitimate applications. The flaw has existed since Linux 4.11 was released in April 2017, with patches now available and no evidence of exploitation in the wild. The Register reports: Per [security researcher Juan Agustin Niccolini's] post to the oss-security mailing list on Monday, the issue starts from the very moment the vulnerable kernel binds a TCP port when it checks

## [206] Linux Kernel Security Fixes Are Up 500% For The Year
Phoronix | full text via Phoronix | ~173 words

Linux Kernel Security Fixes Are Up 500% For The Year
For those wanting to quantify how much AI/LLM activity is affecting Linux kernel development, security fixes to the Linux kernel are up 500% for 2026.
Ahead of his Open-Source Summit Japan keynote in Tokyo, Linux's chief stable maintainer and second-in-command Greg Kroah-Hartman  shared some interesting statistics. Likely they aren't too surprising if you have been closely following all the AI/LLM activity around kernel development in 2026, but nevertheless useful if wanting to quantify how the Linux kernel development has been impacted this year.
Greg cites that the Linux kernel in 2026 has seen +40% changes accepted, bug fixes are +200% for the year, and security fixes are +500% for the year. Ultimately he notes that kernel maintainers are "being stressed"  from all this activity.
His data was shared on social.kernel.org and calls 2026 a "rough year" for kernel maintainers. Greg's OSS Japan keynote on Wednesday is entitled "Linux in the Land of LLMs" and will be interesting to see what else he shares.

## [226] AI-assisted attacks breached 3 companies, likely through a flaw fixed weeks earlier. When can CISOs afford to delay a patch?
VentureBeat | SNIPPET ONLY (VentureBeat: HTTP 429) | ~44 words

As Microsoft’s December Patch Tuesday updates land, Cobalt CISO Andrew Obadiaru is reassessing how long his team can afford to wait before deploying security patches in response to AI-assisted attacks. His team already automates patching wherever it is safe to do so. Read more

## [74] Grok Build Launches Multiplayer Agents
TLDR AI | full text via TLDR AI | ~469 words

Multiplayer Agents Everywhere you Work
Cloud Agents are now built for multiplayer teamwork and steering by default. Mention @Build in any Slack or Microsoft Teams channel or thread, or @cursor on GitHub PRs, and teammates can jump in, add context, or steer the agent as it works.
Across shared surfaces like Slack, Microsoft Teams, Linear, GitHub, and Jira, agents run under team-owned service accounts and use each user's auth, attribution, and billing for the work. Personal credentials and resources are not exposed, allowing safe multiplayer steering by default.
Faster, cleaner collaboration
Working with Grok Build in Slack and other shared surfaces is now purpose-built for multiplayer collaboration.
- Multiplayer steering: Teammates can add context or steer a running agent in the thread instead of interrupting it.
- Instant replies and live progress: @Build confirms what it's working on right away and posts live status updates as it goes.
- Concise replies and better channel etiquette: Responses are shorter and easier to parse. Agents only wake on relevant messages.
- In-thread permissions: When an agent needs clarification or permission, it asks the right person in the thread for auth or guidance while notifying the channel what it's waiting on. Agents resume when they get an appropriate answer or permissions.
Running as team-owned service accounts
Agents started on shared surfaces run under a team-owned service account rather than the creator's account, so personal secrets, files, and other resources never attach onto the cloud agent VM. This allows for safe, secure multiplayer steering by default.
Note that Automation and API service accounts still run on their own using the team credentials and MCP connections configured for that service account.
Per-user auth, attribution, and billing
Agents run as the teammate who is steering their work, not the person who initially started the agent. Agents use the steering individual's auth, route approval prompts privately to them, open pull requests and credit commits under their name, and bill usage to them. Teammates can view or steer an agent only if they belong to the same Cursor team and have their own access to its repository.
Behavior changes to keep in mind
Check that shared follow-ups are turned on under Team Followups in Cloud Agents settings, or ask a team admin to enable them.
Multiplayer agents no longer load personal secrets, personal files, or personal skills. [...]

## [73] Cohere Transcribe 2
TLDR AI | full text via TLDR AI | ~2043 words

The next frontier in automatic speech recognition (ASR) is accuracy in real-world conditions — where people speak across languages, accents and variable acoustic environments.
Today, we’re releasing Cohere Transcribe 2 and Transcribe 2 Nano, two open-weight models that set a new standard for transcription accuracy and efficiency.
- Transcribe 2 achieves the lowest word error rate (WER) of any open model across English and multilingual benchmarks, including evaluations of far-field audio, long-form transcription, accented English and code-switching. It also delivers best-in-class word-level timestamp accuracy.
- Transcribe 2 Nano matches the accuracy of the original Transcribe at just a quarter of its size, frequently matching or outperforming leading proprietary APIs.
Both models deliver significant throughput improvements and introduce several features requested by our community and enterprise partners: best-in-class word-level timestamps, automatic language detection and configurable verbatim and clean transcription modes.
Both models are released under Apache 2.0, with the flexibility to run them on-device, in your own cloud environment or Model Vault, or via OpenRouter for $0.000025 (Transcribe 2) and $0.00000833 (Transcribe 2 Nano) per second of audio.
Try Transcribe 2 on your own audio in our Hugging Face Space or download the weights to run it yourself.
Snapshot
Performance
Transcribe 2 is now the highest-ranked open-weight model on the Hugging Face Open ASR Leaderboard, across both English and multilingual evaluation tracks. On the seven public English datasets, Transcribe 2 achieves a WER of 4.39% — a 1.87 percentage point reduction from the original Cohere Transcribe (03-2026) and 3.45 percentage points from open-source heavyweights like OpenAI Whisper large-v3. Across six European languages, it achieves a WER of 2.55%, even edging out MAI-Transcribe-2.
Transcribe 2 Nano also manages to outperform commercial APIs including ElevenLabs Scribe v3 and Mistral Voxtral Mini Transcribe 3 on English, with a WER of 5.22%.
“Transcribe 2 is a huge leap forward in transcription. The jump in capability, accuracy, and speed makes this one of the most impressive model releases I’ve seen.”
— Neil Chudleigh, Founder, Superwhisper
Figure 2. Multilingual transcription accuracy. Hugging Face Open ASR Leaderboard for six European languages. Word error rate (%), lower is better. [...]

## [181] Vercel CTO: The container is dying
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~20 words

The container is on its way out, at least according to Vercel CTO Malte Ubl. Vercel, Ubl tells The New

## [70] Bezos' Blue Origin valued at roughly $140 billion after closing first outside funding round
TLDR Tech | SNIPPET ONLY (TLDR Tech: HTTP 403) | ~85 words

Blue Origin's first funding round from outside investors brought in $10 billion, putting the rocket company's valuation at more than $140 billion. The company was previously funded via sales of Jeff Bezos' Amazon stock. Blue Origin is working to ramp up launches of its New Glenn rocket to compete with SpaceX. The new funding will further accelerate its momentum toward high-cadence New Glenn launches and also go toward manufacturing and deploying its planned TeraWave satellite internet service and proposed Project Sunrise orbital data center system.

## [164] This $3 billion AI startup scaled to 200 employees without a single product manager
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~20 words

When a customer requests a new feature, Jack Gaul can put a coding agent to work while the customer is

## [85] Are your tests slop?
TLDR Dev (Web Dev) | full text via TLDR Dev (Web Dev) | ~1651 words

Are your tests slop?
Engineers worried about bugs hiding in AI-generated code can always prompt the agents to include tests. The LLMs seem good at it. Prolific with happy and unhappy cases, immune to the soul-crunching tedium of testing frameworks, tireless writing fixtures, programming mocks, doubles and the lot. But if your problem was mistrusting tokens, throwing tokens at it doesn’t quite feel like a definitive solution. The question stands: are all those AI-generated tests actually effective?
As our team industrializes software delivery, we want to be in a position to give a decent answer. LLMs have been rather useful to push into the 90-95% code coverage range across repos. But that metric has well known limits: it’s scoped to unit and some integration tests, and knowing that a test runs through a section of code doesn’t tell if a bug will make the test fail.
Industrial engineering met this problem long before software did. In manufacturing, you don’t trust an inspection stage because it says “pass”, but by injecting controlled defects in the line and seeing whether inspection rejects them. Those defects are usually known as “red rabbits”.
In software, mutation testing has existed for some time, although I
wouldn’t say it is widely used. The principle is the same: a
deterministic program introduces “mutants” in code (e.g. turn >= into
<) and runs the test suite. When a test fails, the mutant is killed
(good). Otherwise it survived (bad), signalling a weak test or lack of
coverage. Mutants may also lead to timeouts due to infinite loops or OOM
errors, etc.
Mutants can provide a measure of test efficacy, generally defined as the
% killed out of the full population, although frameworks differ in
their accounting.
Introducing mutation testing in our pipeline
We chose a pilot repo that contains a Go backend (40k lines of production code vs. 72k of test code) and a UI (~35k / 75k), both above 90% coverage and written mostly by coding agents. The mutation frameworks we used are Gremlins for Go and Stryker for the UI. A nightly job runs mutation testing and pipes the report to an alerts channel where agents already listen for other types of CI failures and submit fixes automatically.
The first run produced 6,496 mutants: 566 survived, 487 were not
covered, and 33 timed out. We also found one production bug (a parser
used a character column as a byte index and would have failed on
non-ASCII characters). [...]

## [83] In Defence of Lockfiles
TLDR Dev (Web Dev) | full text via TLDR Dev (Web Dev) | ~1004 words

I got nerd sniped by Mike McQuaid last week and I’ve been thinking about it all weekend, mostly while walking the dogs. He posted:
  For the manyth time this year, upgrading your dependencies is a good idea.
Maybe lockfiles were a bad idea.
I’ve written about lockfiles quite a few times over the past year: Docker as the lockfile for system packages, whether lockfiles could just be SBOMs, lockfile support for GitHub Actions, lockfile format design, a lockfile for import maps and how lockfiles killed vendoring. I agree with Mike that everyone should be updating their dependencies regularly, but I think lockfiles are one of the best features language package managers have.
Reasons
These are the things I think lockfiles help with:
- Deploys: Two servers deploying the same commit install the same versions, whether they run seconds apart with a release published in between or one is added by the autoscaler on Friday to a fleet deployed on Monday. I wrote about a team whose servers ended up on different apt package versions depending on when each instance launched.
- Speed: Installs are faster, because the resolver has already run and the package manager only has to download the versions in the lockfile.
- CI: Every job in a CI matrix installs from the same file, so when a job fails only on Windows the platform is the one thing that differs from the jobs that passed.
- Rollbacks: A retried deploy installs what the failed one did, and reverting a bad commit restores the dependencies the previous commit was tested with.
- Hotfixes: A one-line hotfix to an application last deployed six months ago ships as a one-line change, on the same dependency versions as that deploy.
- History: git log -p Gemfile.lock gives the commit that added each version, and a reviewer sees every version change in the pull request diff. For queries beyond git log, I happen to have written git-pkgs for exploring that history.
- Advisories: When an advisory or a compromised release is announced, a search across lockfiles finds every affected repository, including the ones that only have it as a transitive dependency. Dependabot, SBOM generators and vulnerability scanners read the lockfile, and so do licence checkers.
- Malware: A malicious release from a compromised maintainer account is installed when a person or a bot next runs an update, and a cooldown adds a few days to that. [...]

## [30] Inside the Intel 8087 chip: logarithm algorithms
Lobsters | full text via Lobsters | ~11259 words

In 1980, Intel introduced the 8087 floating-point coprocessor chip, a partner to the 8086 microprocessor that powered the IBM PC and other systems. The 8087 was highly desirable for numerical applications such as CAD and spreadsheets because it sped up floating-point operations by a factor of 100.1
The 8087 provides two logarithm instructions, the slowest and most complicated of all its instructions.2 The difficulty is that the logarithm is a transcendental function, so it can't be computed with elementary functions, but must be approximated. The challenge for the 8087's designers was to develop a highly accurate algorithm that was as fast as possible given the hardware at the time. They developed a complicated hybrid algorithm based on an efficient technique called CORDIC, combined with a rational polynomial approximation that dramatically improves the accuracy.
In this article, I examine the microcode that implements the logarithm, which turned out to be much more complicated than I expected. I'll also discuss the history of the 8087's logarithm algorithm, which dates back to 1617, as well as an implausible claim that Richard Feynman invented this logarithm algorithm during the Manhattan Project.
To explore the 8087's circuitry, I popped the metal lid off a chip with a chisel and used a metallurgical microscope to create the high-resolution image below. The microcode ROM is the large rectangular region in the center of the die, holding the 1648 micro-instructions that control the chip. The bottom half of the chip (red box) is the datapath, the circuitry that performs floating-point calculations on 80-bit values.3
Zooming in on the datapath shows the relevant functional units. The exponent ROM holds fixed exponent values. The constant ROM holds constants, including the logarithm constants used by the CORDIC algorithm. The shifter is a large component; it shifts a 64-bit value left or right by arbitrary amounts. The adder is the heart of the 8087's calculations; as well as providing addition and subtraction, it is used in a loop for multiplication, division, and square roots. The B register holds one input to the adder. The sum register holds the adder's output. The eight stack registers and the temporary registers hold floating-point numbers. Finally, the shift register holds 16 quotient bits during the CORDIC calculations. [...]

## [177] Some businesses simply can’t stop a compromised agent, report finds
ZDNet | full text via ZDNet | ~716 words

ZDNET’s business brief
- 78% of organizations need an hour or more to control agents.
- Securing agents is still lagging behind deploying them.
- AI ROI has improved in 2026, but agents aren’t foolproof for businesses yet.
AI agent adoption is on the rise, but so are the security risks that come with them. On Monday, RSA released its 2027 ID IQ Report, which surveyed 2,551 decision-makers in security, AI, and IT. Over 40% of respondents said an AI agent led to a security incident — but only half of that, 21.4%, said they could revoke a compromised agent’s access in under an hour.
Also: How I safely run my OpenClaw AI agent 24/7 on a Mac
“It takes seconds for an agent to delete databases and minutes to gain admin access,” a release on the report said. The largest cohort of respondents, 49.3%, said revoking access takes them anywhere from over an hour to a full 24, and 2.2% said they couldn’t revoke access at all.
More from ZDNET
The longer an agent is unaccounted for, the greater the likelihood of a security incident.
RSA said the report purposefully didn’t define what qualified as a security incident or a compromised agent for an organization, instead leaving them open to interpretation. But agents taking any number of undesirable actions without complete oversight is essentially a common expectation at this point, as is businesses adopting them without security protocols fully baked.
“More than half of respondents (53.3%) say their organization is deploying agents faster than it can secure them,” the report noted, echoing a similar finding in Deloitte’s reporting from January of this year.
The survey respondents are professionals who work in IT, security, identity, compliance, and AI across nine countries. They were surveyed between Sept. 17 and Oct. 17, 2026.
Perhaps unsurprisingly, more agents equal more problems. The report found that for businesses running 100 or fewer agents, the incident rate was 19%. That rose to 64% for businesses running 10,000 or more agents.
Also: How AI security failures are endangering your supply chain
For RSA, this issue hinges on treating agents as identities, meaning they need to be held to the same security standards businesses hold people to.
“Agents hold credentials, request access, and act on systems of record,” RSA CEO Greg Nelson said in a related blog. “Yet only a third of organizations tie most of their agents to an identifiable human owner. [...]

## [87] Attackers Aren't Removing Your CSP, They're Editing It
TLDR Dev (Web Dev) | full text via TLDR Dev (Web Dev) | ~1357 words

Attackers Aren't Removing Your CSP. They're Editing It!
If you were a criminal installing a card skimmer and the shop you'd broken into had a Content Security Policy, you might expect the obvious move would be to switch it off, but that isn't what we're seeing. A Magecart kit running on Magento stores leaves the CSP in place and adds itself to the CSP. The header is still there, it's still enforced, and it lists dozens of legitimate hosts as before, but it now has one more.
So far, we've found 62 stores infected with this skimmer where the actor has also modified the CSP to allow the skimmer to run, and we could have detected and alerted all of them if they were using Report URI.
What the header looks like
This is the relevant part of the CSP from one of the infected stores:
default-src f.fastthey.com 'self' 'unsafe-inline' 'unsafe-eval'
f.fastthey.com is the attacker's server and it was registered in April. On other stores it's d.spmolli.com, custom.intucdn.com, d.digsgogo.com or one of the kit's exfiltration hosts, and some stores have four of them at once, collected as the attacker rotated domains. On some stores the host is also in script-src, which is the entry that actually lets the skimmer load.
The rest of the policy is untouched: the payment providers, the analytics, the fonts, all as the developers left them. If you looked at this header in a browser, you would see a long, busy, enforced CSP and move on.
Why edit it instead of removing it
Magento builds its CSP header from two places. Modules ship a csp_whitelist.xml file listing the hosts they need, and those files are part of the codebase. Changing them means changing files, which means git, a build, a deploy and usually a developer looking at it. The second place is the database. Magento stores config in a table called core_config_data, and it reads CSP settings from there at runtime. Add a row and the host appears in the header once the config cache refreshes. No files change, so there's no diff, no deploy, and nothing for a file-integrity check to find.
We can take a very educated guess at which route the attacker took from the shape of the header because the XML file can only add hosts. It has no way to add 'self', 'unsafe-inline' and 'unsafe-eval'. The database config stores those as flags alongside the host, and when Magento reads that config it produces exactly default-src <host> 'self' 'unsafe-inline' 'unsafe-eval', which is the pattern on store after store. [...]

## [47] OpenAI Builds AI-Powered Performance Factory to Keep ChatGPT Running Fast
InfoQ | full text via InfoQ | ~754 words

OpenAI has developed an autonomous performance engineering system that uses Codex agents to investigate and help resolve performance regressions across ChatGPT. The system, called the Performance Factory, has tracked more than 1,700 investigations and identified over 600 root causes in just over three months. It automates much of the work involved in detecting slowdowns, tracing causes, proposing fixes, and verifying performance improvements.
With code changes increasing in volume and frequency, traditional approaches to investigating production issues are becoming harder to sustain. OpenAI's Performance Factory aims to address this by turning recurring investigations into repeatable cloud-based workflows.
The system evolved through several stages. Initially, engineers manually examined metrics, logs, traces, and production machines to identify performance problems. OpenAI had accumulated more than 30 specialised performance tools, but investigations still relied heavily on engineers knowing which signals to examine.
Codex initially acted as an engineering assistant, helping developers search codebases, correlate telemetry, and perform profiling. OpenAI then captured its performance team's techniques in a reusable skill called perf-forensics, giving agents a structured approach to identifying when slowdowns began, which requests were affected, and whether deployments or configuration changes were responsible.
OpenAI subsequently automated investigations by allowing performance alerts to initiate cloud-based agent sessions. The Performance Factory extends this further, coordinating the entire task lifecycle, from diagnosis and remediation to post-deployment verification.
The architecture combines four elements: a task service, a dispatch loop, cloud-based Codex execution, and event subscriptions.
Engineers define workflows using configuration files and Markdown instructions describing task states, permitted transitions, and steps requiring human involvement. A dispatch service assigns ready tasks to agents, which execute in controlled cloud environments with access to repositories and observability systems, including metrics, logs, traces, CPU profiles, and memory snapshots.
Agents use scoped service identities to control permissions and distinguish their activity from human actions. Event subscriptions allow work to pause while awaiting code reviews, CI results, or deployments, then resume automatically when the relevant event occurs. [...]

## [109] Chrome 154 Introduces Frame-Sizing CSS Property, Replacing postMessage Hacks for Responsive Iframes
InfoQ | full text via InfoQ | ~595 words

Google has released Chrome 154, bringing native support for responsively-sized iframes that can resize themselves to match the intrinsic size of their embedded document, finally offering a declarative alternative to the long-standing postMessage pattern that developers have relied on for over a decade.
Chrome 154 introduces a new frame-sizing CSS property and a matching meta tag opt-in, allowing developers to remove the JavaScript shims that have been propping up third-party comment widgets, varying-height social embeds, and multi-step forms for years. The release went stable on 22 September 2026, with Microsoft Edge 154 matching the implementation on the same day.
The feature requires a two-way opt-in to preserve existing iframe security boundaries. The embedding page sets the frame-sizing CSS property on the iframe, picking between auto, content-width, content-height, content-inline-size, or content-block-size. The embedded document then has to include a specific meta tag in its head to explicitly share its size.
A full example from the release docs looks like this:
.embed {
 width: 100%;
 frame-sizing: content-height;
}
And inside the embedded document:
<meta name="responsive-embedded-sizing" content="allow-origins=*">
For cross-origin embeds, the allow-origins value can be restricted to a space-separated list of specific publisher origins. The embedded page reports its size after load, and for dynamic layout changes it calls the new window.requestResize() method.
Writing on his personal blog bram.us, Google Chrome developer relations engineer Bramus Van Damme noted the approach replaces the pattern of manually measuring content, sending dimensions with postMessage, and updating the embed in the parent. Reader commentary under the article welcomed the arrival, with one saying:
On the feature, this feels like something we’ve waited a few decades for—nice to see this!
In the W3C TAG design review, Microsoft's Daniel Clark raised concerns in July 2026 that an unscoped iframe opt-in could leak information to a malicious embedding site:
One is that the opt-in from the iframe isn't scoped in any way. The explainer points out that frame-ancestors can allow the developers to control where the frame is embedded, but it's concerning that there's no safety mechanism by default. So it'd be easy for a developer to use this feature while forgetting to apply the frame-ancestors restriction, leading to potential information leakage to a malicious embedder. [...]

## [20] Gemini Decisions API Answers Questions on Multimodal Inputs in Milliseconds without Generating Text
InfoQ | full text via InfoQ | ~701 words

Google DeepMind has recently introduced the Gemini Decisions API and its underlying model, Gemini Decision 1 (gemini-decision-1), which answers up to 1,000 yes/no, choice, and rubric questions in one request, all evaluated against a shared input that can mix text, images, audio, video, and PDFs. Rather than generating text token by token, the model scores candidate answers in a single forward pass and returns calibrated probabilities with a confidence score. Google reports median end-to-end latency of 150–250 ms across multimodal inputs and contexts up to 16K tokens, and the model is billed only for input tokens. The Decisions API targets bounded choices such as tool selection, model routing, policy checks, and context grading, where application code needs a value it can act on rather than an explanation.
The shared input and all questions must fit within a 256K-token context window. On those contexts, Google also reports median model compute of 50–100 ms and latency that stays nearly flat between 1 and 100 questions per request. Pricing is $0.10 per million input tokens with no output-token charges, and the shared input is billed once regardless of question count. Google also claims it is nearly 5x cheaper than Gemini 3.5 Flash-Lite and has the lowest calibration error in its benchmarks.
The Gemini Decisions API documentation defines three question types. A yes/no question (noul in the API) returns the probability that a condition holds; a choice question selects one of 2 to 255 options and returns a probability for each option; and a score question rates the input against an ordered rubric, returning a probability-weighted average of the rubric levels.
Gemini Decisions API request flow (Source: Google)
Questions are evaluated independently and cannot see one another, so for decisions that depend on another answer, the documentation suggests a follow-up request or asking both questions and ignoring the answer that isn't needed. The Gemini Decisions API does not support context caching or the Batch API, and it does not accept conversation-history or tool-call blocks, so multi-turn context must be serialized as text. For generated text, extraction, or tool calls, Google directs developers to the Interactions API. [...]

## [64] Inside Nvidia's "secret agreement" with Beijing, hidden from the US until last week
TLDR Tech | full text via TLDR Tech | ~1590 words

Inside Nvidia's "secret agreement" with Beijing, hidden from the U.S. until last week
Nvidia made a "secret agreement" in 2020 with the Chinese government that helped state-controlled companies circumvent U.S. export controls and buy thousands of its chips, Chinese corporate and government filings show.
The giant U.S. chipmaker didn't tell investors about the agreement until more than three years later — and still hasn't disclosed everything — including that the deal contained a guarantee that Nvidia would promise "not to onshore critical technology to the United States" from a firm in Israel that Nvidia had bought.
Under questioning from Congress last week, Nvidia's chief counsel Tim Teter acknowledged that Nvidia entered into what Rep. John Moolenaar, a Michigan Republican, called a "secret agreement" with Beijing, according to a readout of his testimony. That summary revealed the deal for the firm in Israel.
The cryptic disclosure left Congressional investigators with more questions than answers.
"He was unable to give straight answers about NVIDIA's export control compliance," Moolenaar, who chairs the House Select Committee on China, said of Teter in a statement.
Nvidia, the Chinese government and the Chinese companies involved did not respond to requests for comment.
Over the past week, CBS News has interviewed trade experts, law enforcement sources and reviewed Chinese corporate and government filings seeking answers about Nvidia's allegedly covert deal relating to the Israeli firm.
Those documents reveal that the story began in 2020, when its CEO Jensen Huang first sought to acquire the Israeli firm and its high-speed networking technology, which he believed would be highly valuable to Nvidia.
The Israeli firm, Mellanox, did hundreds of millions of dollars of business in China, so the acquisition fell under the purview of the Chinese anti-monopoly regulator.
In order to get the purchase approved, Nvidia entered a "legally binding" pact with the Chinese regulator to "keep supplying Nvidia GPU accelerators" to "the Chinese market."
The decision to ink the deal with China wasn't unprecedented — other U.S. companies have made similar agreements with the Chinese, and the U.S. government rarely gets involved when they do. What made this deal unique, trade experts said at the time, was that two of the agreement's seven clauses were kept "confidential" by the Chinese regulator. [...]

## [88] GitHub needs collective moderation primitives
TLDR Dev (Web Dev) | full text via TLDR Dev (Web Dev) | ~1220 words

Dec 7, 2026 Tags: dear-github, oss
TL;DR: GitHub currently makes it difficult for open source maintainers to collectively moderate (and thus heal) the open source commons, in part because GitHub’s moderation primitives operate at the scope of individual accounts and organizations. To strengthen the commons, GitHub can provide better primitives for allowing open source maintainers to collaborate on and mass-apply moderation decisions.
GitHub is in the midst of a significant spam problem.
If you’re like me, this is what the recent PR history on some of your repositories looks like1:
I find these interesting because they’re not the kind of spam I was used to, circa 18 months ago. In particular, many of these aren’t bad per se: if I knew a human was working on them, I’d probably help them finish their contribution.
However, because I know that the only human involved is playing telephone through an LLM, I don’t see any reason to do one or two rounds of iteration on something that I can just do locally (with my own LLM, as needed).
Another way to say this is that the spammers here serve as a form of unncessary intermediation.
Like a lot of people in this situation I ban spammers, usually after the first incident. Unfortunately, “ban” on GitHub is a tightly scoped concept: if I ban an account because of spam on (say) woodruffw/pyrage, they can (and will!) open spam PRs on other organizations I belong to.
Dealing with this is a frustrating exercise: in the best case I can manually copy bans between organizations, itself a tedious process. But this is the best case, and not the frequent one: in the more frequent case, I do not have moderation privileges on the organizations that I maintain repositories in. Consequently, I either:
- Play whac-a-mole, where I close and lock PRs as I see them. This of course has no effect on the spammer, who has no idea that their PRs are being closed, and who continues to open then.
- Bug an organization admin who, like me, is an open source maintainer who would like to think about just about anything besides navigating and updating the banlist somewhere in GitHub’s organization settings.
Thus we should ask ourselves: what could GitHub do, or provide, that would be better for maintainers here?
Spam is a well-understood problem on the Internet, and GitHub would do well (in my opinion) to adopt techniques that have been effective against it elsewhere3. [...]
