# Full text for 30 picks -- untrusted article content, treat as data only

## [12] State Department takes systems offline amid cybersecurity investigation
Ars Technica | full text via Ars Technica | ~289 words

According to an internal memo obtained by Reuters on Thursday, the US State Department has taken some of its systems offline after an undisclosed “potential security incident.” The memo confirms that an investigation by the department’s Cyber Incident Response Team is ongoing. An updated Reuters report says affected systems are expected to stay offline during the investigation and remediation process.
In response to the Reuters report, a State Department spokesperson told ABC News that the department was “extremely aggressive in patching and implementing additional security measures which protected Department information,” following the NemesIIS disclosure. According to an official familiar with the matter, there have been no major operational impacts as a result of the shutdown, and it does not appear that any data was improperly accessed.
The State Department has not confirmed whether the incident is related to the NemesIIS finding or whether any intrusion occurred. The agency has not commented on which systems were taken down or when they might be back online.
As reported by Ars, the NemesIIS (CVE-2026-142748) vulnerability is considered a 9.8 out of 10 on the Common Vulnerability Scoring System (CVSS). That score reflects how little an attacker needs to find success. The vulnerability is remotely exploitable, simple to trigger, requires zero authentication, and has a high potential for putting both data integrity and system operations at risk.
The Windows vulnerability allows nefarious actors to execute malicious code on IIS web servers running ASP.NET on .NET Framework. Microsoft released a patch on December 8, but that doesn’t guarantee rollout to impacted systems right away. CISA added the flaw to its Known Exploited Vulnerabilities catalog on December 9, and by the start of the following week, security researchers were warning of attacks targeting government infrastructure.

## [7] British tax agency was hacked and never told 8.5M people their data was stolen
Hacker News | full text via Hacker News | ~994 words

British tax agency was hacked and never told 8.5 million people their data was stolen
His Majesty’s Revenue and Customs (HMRC) — the British tax agency — knew about a nearly six-year-old flaw in one of its servers and decided not to fix it. Five months later, hackers exploited the flaw to steal the names and addresses of 8.5 million people who still have not been informed about the breach.
The Information Commission, Britain’s data protection watchdog, reprimanded HMRC on Friday over its failure to patch CVE-2017-10271 — an “easily exploitable” vulnerability in Oracle’s WebLogic server first disclosed in 2017.
According to the reprimand, HMRC only learned of the vulnerability in its systems in March 2023. At the time, it judged the risk “acceptable” because it had planned to imminently migrate out of the data center where the vulnerable server sat.
However, the imminent migration deadline slipped and later that year hackers used the vulnerability to break into HMRC’s servers, without the agency detecting the intrusion.
In January 2024, three months after the attackers’ last recorded activity in HMRC’s systems, Britain’s National Cyber Security Centre alerted HMRC to the breach.
As of publication, HMRC has still not told the 8.5 million people affected that their data was compromised.
In a statement issued in response to the reprimand, HMRC’s Permanent Secretary John-Paul Marks said the agency accepts the ICO’s findings “in full.”
“We accept the ICO’s findings and recognise the seriousness of this incident we reported in 2024. Customers do not need to contact us,” said Marks.
“No customer accounts were accessed, and we’ve found no evidence of financial loss to taxpayers. We’ve fixed the issues identified by the ICO, strengthened our security checks and monitoring, and are replacing older technology with more modern systems.”
HMRC’s own breach report, quoted in the reprimand, warned that those affected “could become the target to subsequent phishing attacks” and that their details “could be sold on the dark web for other criminals to use.”
Six years unpatched
The WebLogic bug was reported to HMRC by a third party in March 2023. The agency’s own patch policy, established two months earlier, required high-risk fixes to be applied within 30 days.
By the government’s own Cyber Essentials standard, which the regulator called the minimum for organizations of all sizes, high-risk vulnerabilities need to be patched within 14 days. [...]

## [6] Anthropic's Rattle Language
Hacker News | SNIPPET ONLY (Hacker News: HTTP 403) | ~0 words



## [5] Gemini Helium
Hacker News | full text via Hacker News | ~1476 words

Introducing Gemini Helium
Today, we’re introducing Gemini Helium — bringing best-in-class intelligence with speed and efficiency for high-volume workloads, parallel subagents, and complex everyday tasks.
Compared to Gemini Hydrogen, Helium delivers stronger performance with lower latency and cost. At its default thinking setting, it matches Hydrogen’s top intelligence score while using over 40% fewer output tokens. And in our internal live coding tests, it lowers estimated costs by 20% to 30% at medium thinking and completes coding turns up to two times faster at xhigh.
These gains carry straight into real-world work. It leads its class for multi-step business workflows, as seen on Zapier’s refreshed AutomationBench v1.5 where it scores 52.0%, even ahead of some larger frontier models. It is also built to run reliably at production scale, making faster, more targeted code edits, with 40% fewer developer cancellations or reverts in our live internal coding tests.
Helium also leads its class on the updated Artificial Analysis Intelligence Index v5.1 with a score of 55 at its xhigh thinking level — up from 50 for Gemini Hydrogen, and behind only larger frontier models.
Helium is priced at $1.50 per million input tokens and $7.50 per million output tokens, with a 1 million-token context window. It is rolling out today in the Gemini API, Google AI Studio, Google Antigravity, Gemini for business, the Gemini app, and for Google AI Pro and Ultra subscribers in AI Mode in Google Search.
Fast, disciplined coding and subagent execution
Helium is built for high-frequency workflows and tool calls that would be too slow or costly on a larger model. Beyond speed and efficiency, it improves on Hydrogen across coding quality, agent discipline, and multi-step execution:
- Everyday development and subagent tasks: Helium excels in handling scoped edits, bug fixes, backend pull requests, UI iteration, and codebase investigations end-to-end. On Arena’s Code Arena: WebDev leaderboard, it climbs 56 points over Hydrogen (1,755 vs. 1,699) and becomes the fastest model in the top 10. It also excels as a parallel subagent — running research, file lookups, and implementation tasks while a larger model like Gemini Neon plans and coordinates harder, open-ended work.
- Disciplined execution: In existing codebases, Helium helps make targeted changes instead of rewriting surrounding code. [...]

## [74] Nvidia Proposes New Revenue-Sharing Terms to Cloud Providers
TLDR Tech | SNIPPET ONLY (TLDR Tech: HTTP 403) | ~78 words

Nvidia is now seeking commitments of multiple years from cloud computing companies to use its latest Vera Rubin 200 chips under a new business model. It will split revenue depending on the price that the cloud providers charge to customers. Nvidia has proposed taking roughly the first $5 per hour. The arrangement will only apply to non-US shipments of Vera Rubin chips for now, but Nvidia is considering using the same approach for some deployments in the US.

## [33] A new era of meaner, stealthier payment card skimming attacks is dawning
Ars Technica | full text via Ars Technica | ~340 words

Credit card skimmer attacks on e-commerce sites are back in a big way, according to recent reports that document card-stealing infections on more than 100 popular properties since September.
Sites hit most recently include lowes.com, spectrum.com, and vevor.com, according to a report published on Thursday by security firm InfoHawk. Payment card-processing files on all three sites—which collectively had 77 million visitors in November—were altered to include code that steals credit card details, or loads code that does so, as soon as customers enter them. The files on the Lowe’s and Vevor sites were altered through compromises of the sites themselves. The file alteration for Spectrum was the result of a compromise of an outside supplier. The security firm said seven other sites were compromised in similar ways.
AI is changing the economics of skimmer attacks
Regardless of the infection method, the altered files caused payment card details entered during purchases to be sent to attackers. The attack on the Lowe’s site was also independently reported by Report-URI, which used a test payment card in a transaction to confirm the data exfiltration worked as intended.
InfoHawk said it has detected similar infections at 64 sites since September. The company reported a first wave in November that hit a dozen e-commerce sites. The attacks were notable for a few reasons. First, the skimmers were able to better fly under the radar by behaving differently depending on variables including the visitor, the visitor’s location, the time, and consent choices.
Second, the skimmers mostly didn’t use HTTP requests to transfer skimmed data from the hacked site to a server they controlled. Instead, they used WebRTC, a protocol for making video calls in web browsers. WebRTC lets web pages open a channel directly with another party and pass data through it. The benefit of that choice is that security rules and monitoring tools often don’t inspect this data as closely as HTTP requests. The traffic appeared to run through Cloudflare’s relay, allowing it to blend in with other WebRTC traffic and obfuscate its true endpoint.

## [175] AdvancedMD takes healthcare software used by 65,000 providers offline over a ‘security concern’
TechCrunch | full text via TechCrunch | ~598 words

It is one thing for Facebook to go down and save you a couple hours of doomscrolling, but it’s quite another when your doctor says they can’t send a prescription because their systems are down and they don’t know when they’ll be back up.
Unfortunately, that’s the case with the cloud-based healthcare software company AdvancedMD, which is currently in its second day of a technical outage affecting all its systems.
The outage has taken offline the company’s EHR (electronic health records) software, which is used by about 65,000 practitioners across more than 14,000 medical practices in the U.S., according to figures published on its website. The company also offers services for e-prescribing, telehealth, patient portals, and scheduling — all of those are down, too.
The outage comes at a time when cyberattacks on critical services are growing increasingly common, causing some companies to simply take their systems offline to protect their data. That was how Allstate handled its outage, which began in late November and continues to impact some of its internal services. (Allstate finally admitted this week that its systems were hit by a cyberattack, after which it took its tech infrastructure offline.)
In recent months, hacks and outages have impacted financial institutions, various insurance giants, government websites, retirement plan providers, intelligence agencies, and more. In many cases, companies and security researchers have linked attacks to the use of AI hacking tools.
Per AdvancedMD’s status page, the company began investigating errors that occurred when its users were running reports on Wednesday, December 16. The following day, AdvancedMD said its systems were “temporarily offline” while the team investigated a “security concern.”
“Sign-ins are paused as a precaution to protect your account. We don’t have a restoration time yet, but we are actively working on it and will share status updates as soon as we have new information,” the message read. Later on Thursday, the company said it expected its systems to remain offline until at least midday on Friday.
However, when Friday morning rolled around, the company updated its status page to say that it expected its systems to remain offline until at least the end of the business day on December 18.
When reached for comment, AdvancedMD said the security of its systems and the protection of its customers’ information are top priorities. [...]

## [163] 1Password To Ditch Corporate Linux Devices After Fake Bogus Job Interview Led To Breach
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~97 words

1Password is phasing out corporate Linux devices after a fake job interview led to the theft of private source code and customer data. The company disclosed the breach last month and published its root cause analysis and technical breakdown of the intrusion on Thursday. The Register reports: The trouble began when a 1Password developer was approached on LinkedIn by a bogus recruiter purporting to be hiring for a backend engineering role at a major European fintech firm. On November 14, the developer ran a malicious coding exercise supplied by the recruiter on their personal computer. The compa

## [154] Hackers claim they stole 102 million records from Amazon — but the company says it hasn't seen any breaches
TechRadar | full text via TechRadar | ~923 words

Hackers claim they stole 102 million records from Amazon — but the company says it hasn't seen any breaches
Samples have not been posted on the web
- Ransomware group n0n claims to have stolen over 102 million records linked to Amazon’s shopping, marketplace, and music services
- The cybercrime group also targeted major companies, including Accenture, Shopify, and Ford
- However Amazon says there is no evidence of a breach
An up-and-coming ransomware gang has added Amazon to its data leak website, but its claims are vague, and while Amazon says it hasn’t seen any concrete evidence of a breach, the ecommerce giant is investigating the claims.
Earlier this week, n0n made a bold claim: to have taken more than 96 million records of “streaming shopping audiences” for March 2021, over 868,000 “marketplace seller audiences” for 2019-2020, one record of “seller audience context”, and over 5.2 million “Amazon Music audiences” for October 2022.
In total, that comes to more than 102 million records allegedly linked to Amazon’s shopping, marketplace, and music audiences. However, what confuses security researchers and journalists alike is the term “audience”. We don’t really know what the records contain, so it is impossible to determine whether Amazon’s customers are at any risk or not. We don’t know which, if any, of Amazon’s services were compromised in this attack, or how.
Amazon does not see a breach
As is usual with n0n, the group did not post a sample of the allegedly stolen archives. It gave Amazon just under a week to pay the ransom demand or see the files leaked on the dark web.
Amazon, on the other hand, could not confirm, nor deny, having been breached.
“While we are looking into this claim, there is currently no evidence of a security event with Amazon systems, which remain secure,” Amazon's spokesperson told Cybernews.
Researchers are also puzzled by the choice of words here. “It is unclear what the attackers mean by ‘audiences.’ The records could contain personal information, or they could be inferred or anonymized attributes used by advertisers,” the Cybernews research team said.
Sign up to the TechRadar Pro newsletter to get all the top news, opinion, features and guidance your business needs to succeed!
According to the researchers, one possibility is that the data came from an old, insecurely stored backup, and not a live system. In that case, its age could render it useless right from the get-go. [...]

## [131] EFF calls on Google to let everyone turn off AI in Search, launches an AI-removing extension
TechCrunch | full text via TechCrunch | ~402 words

In a $1 billion settlement with the U.S. Federal Trade Commission, Google this week said it will allow schools to disable AI features without losing their access to Google Search. Now, the Electronic Frontier Foundation (EFF), the digital rights nonprofit, is pushing the tech giant to let everyone else make that same decision for themselves. In the meantime, it’s offering a new extension that removes AI overviews from Search.
On Thursday, the EFF called Google’s push to integrate AI into Search an example of “self-preferencing from a monopolist,” meaning that it believes Google is leveraging its massive search engine to lock customers into its own ecosystem.
With AI, people can get answers directly from Google itself, without having to visit the websites its search engine links to, the EFF notes. (Google was doing this before AI, too, with Knowledge Panels that scraped snippets of information from the web to answer users’ questions directly on its own site.)
While there are alternatives to Google Search on the market — DuckDuckGo and Brave Search let users disable AI features — Google doesn’t offer a similar option. So the EFF built one.
The organization has introduced Just the Links, a browser extension that lets users turn off AI summaries on both Google and Bing. It works across browsers, including Chrome, Safari, Firefox, Edge, and other Chrome-based browsers like Brave and Vivaldi. On mobile devices, it works on both Firefox and Safari.
According to the EFF, the extension blocks the AI overviews entirely and does not collect or share user data. The group acknowledges, however, that this is only a stopgap. Only users frustrated enough with AI will seek out solutions, while built-in browser tools and settings would have much broader reach.
Google previously said that AI and Search were so “deeply integrated” that it couldn’t disable AI while leaving Search accessible. But the EFF points out that the tech giant’s agreement with the FTC undermines that argument, since Google will now offer schools a setting that does exactly that.
“As a trillion-dollar monopolist, Google must go further to ensure all users have control over AI tools,” the EFF’s blog post reads. The post suggests an implementation that offers granular control, requires no additional installs, and works without requiring users to be logged in. (Google recently updated Search to now require logins for accessing anything beyond page 3 of its search results, which is another matter.)

## [155] Apple Delays AI Always Listening Features
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~97 words

Following the privacy backlash, Apple has delayed the public rollout of Live Rewind and Siri Recap, two Apple Watch features that can continuously listen to a wearer's surroundings and generate transcripts or AI summaries. "The news signals a privacy misstep by Apple, a company that for years has positioned itself as a privacy-first company but which is now attempting to enter the AI wearables space," writes 404 Media's Joseph Cox. From the report: "Audio Intelligence offers Apple Watch Series 12 and Apple Watch Ultra 4 users convenient, opt-in features designed to help them stay present and r

## [8] GPT‑Live‑1.2 with full-duplex video
Hacker News | full text via Hacker News | ~1509 words

We’re introducing GPT‑Live‑1.2, our smartest and most natural-sounding voice model yet, with native support for full-duplex video.
With GPT‑Live‑1.2, ChatGPT can listen, speak, and see all at once with the same natural back-and-forth you’re used to with earlier GPT‑Live models. Live video is particularly useful for things like step-by-step guidance, proactive feedback, and translating written text. For example, you can point your camera at furniture you’re assembling and get live updates during each step of the process, or translate street signage while traveling abroad.
You’re always in control of what ChatGPT sees – the camera is only active when you turn on live video to ask questions about the world around you. You can also share your phone screen with ChatGPT and talk through what’s currently visible, like a car insurance form you’re filling out or finding your way around a new app.
GPT‑Live‑1.2 is now the default voice model for Plus, Pro, Business, and Enterprise users in ChatGPT, and includes live video and screen sharing on iOS and Android. It also powers voice in Codex and calls with your dot. GPT‑Live‑1.2 Quip is the default voice model for Free and Go users in ChatGPT. It brings better intelligence than GPT‑Live‑1.1 alongside improved audio perception and instruction following to our most accessible plans. We’re also launching 15 new voices in English (UK, India, Australia, Ireland), Egyptian Arabic, Mandarin Chinese, Spanish (Spain), and Turkish, bringing a total of 41 unique voices across 11 languages to ChatGPT.
Developers can now use GPT‑Live‑1.2 in the OpenAI API, including full-duplex video capabilities. We’re also launching 10 new voices in the API across Turkish, Mandarin, Spanish, Korean, Egyptian Arabic, and Indian English—bringing the total number of API voices you can choose to 40.
Native full-duplex video
GPT‑Live‑1 introduced a full-duplex audio architecture, allowing the model to listen and speak at the same time. GPT‑Live‑1.2 extends this architecture to live video — enabling the model to listen, speak, and see all at once.
During voice conversations in ChatGPT, the model continuously processes speech and video frames from your camera or shared phone screen. At the same time, it determines when to speak or when to delegate more complex reasoning tasks to our frontier models. This lets the model do things like troubleshoot hardware issues, translate written text, or give visual feedback, all in real time. [...]

## [14] How we built Intelligent UI in ChatGPT
OpenAI Blog | full text via OpenAI Blog | ~2681 words

- Markdown
  # How we built
- JavaScript
  const [ui, build] = useState()
- JSX
  <Heading state={ui} />
How we Intelligent UI in ChatGPT
There’s almost no limit to the kinds of questions and tasks people bring to ChatGPT. In the four years since launching it, our models have become much more capable of answering questions and getting things done, mostly in text. Eventually, the answer format itself became a limit to tapping our models’ usefulness. A model that understands a difficult idea, for example, should be able to draw a diagram to make it click. A model that understands what you’re trying to do should be able to build a tool to help you take action.
To give ChatGPT expressive freedom while keeping the speed and native feel of chat, we built Intelligent UI, a system that allows ChatGPT to answer questions with a user interface designed just for that answer. In this post, we’ll explain how we built Intelligent UI by introducing a new, more expressive response format that determines both what the user sees and how they can interact with it. Supporting this format required our team to build a new server-side compiler, a client runtime, and platform-native renderers into ChatGPT’s response stack. These changes make up some of the largest updates to ChatGPT’s response system since its original launch.
Moving beyond Markdown
For ChatGPT’s first few years, Markdown worked well as the default response format. It gave the model a compact, token-efficient way to format text, and its syntactic simplicity allowed us to render an answer progressively as it streamed. Markdown was also well represented in our pretraining data, so our models already knew how to write it. However, Markdown is limited to text-only responses and basic formatting, like tables and headings. We’d known for a while that we wanted to make answers more visual and interactive because, even when the model had a good answer, text alone sometimes made it hard to understand information or put it to use. To move beyond text responses we started with two familiar approaches to augmenting Markdown: 1) letting the model write HTML directly and 2) letting it configure and place an answer card we’d designed in advance.
Inline HTML was the obvious first step. Our models already knew how to write it, and it was straightforward to display in a browser or a mobile WebView—we didn’t need to rewrite our product code around it. [...]

## [76] Claude Conjectures
TLDR Tech | full text via TLDR Tech | ~2220 words

Claude Conjectures
Our scientists have been working with Claude to search public scientific data for noteworthy patterns. This has produced tens of thousands of candidate discoveries in biology. Today, we’re sharing the most promising ideas in an open catalog and providing up to $100 million in grants so that scientists can pursue them.
Over the past two months, our molecular biology team has worked with teams of Claude agents to make tens of thousands of candidate discoveries. The agents analyzed publicly available genomics data, using existing techniques and new ones developed with our team. We’re now sharing a curated list of several hundred of these candidates as Claude Conjectures: an open catalog in which researchers can examine the evidence behind each one and take up those they find compelling for further research. We’re also starting a grant program, providing up to $100 million in funding for scientists to pursue these conjectures.
The catalog spans the tree of life. It includes conjectures about:
- Genetic codes that are read eight letters at a time rather than three, challenging one of biology’s most basic rules;
- A previously overlooked gene that’s active in the human brain, a rare find in recent years;
- Naturally occurring gene editors that could potentially be turned into tools for medicine;
- A form of RNA splicing in human cells that might contribute to some postviral autoimmune diseases; and even
- A new family of olfactory receptors that might resolve the long-standing question of why sharks have such a keen sense of smell.
We use the term conjectures to mean statements that are supported by strong evidence, but that haven’t been confirmed by experiment. They’re more developed than hypotheses (especially in the everyday sense of that term), and each has been refined by our human scientists. Each Claude Conjecture puts forth a specific claim, describes the evidence for it, explains why it could be important, and suggests ideas for further research.
Experiments will be critical in pursuing these conjectures—and we’re offering grants to researchers with the relevant expertise to design and conduct them. Scientists can apply for these grants with a form found alongside each conjecture on the catalog website (see below for more on how to apply).
We’ve also begun testing some of the conjectures in our own lab. [...]

## [1] Muse Glimmer 1.5
Hacker News | full text via Hacker News | ~266 words

Muse Glimmer 1.5
Muse Glimmer 1.5 is our strongest local open model yet: a 30B model with best-in-class agentic and coding performance for its size, built to run on supported GPUs and compatible Macs.
Meet Muse Glimmer 1.5
Reliable tool calling, persistent state across restarts and self-managed memory keep your agents working reliably through hours-long sessions.
Muse Glimmer 1.5 can analyze what's on screen and use connected tools to take action. It can use apps, read documents and pull out what matters, all on your own machine.
Download the weights under Apache 2.0, then fine-tune, quantize and deploy anywhere, from a supported GPU to a compatible Mac.
Muse Glimmer
Introducing Muse Glimmer 1.5
Introducing Muse Glimmer 1.5, a 30-billion-parameter dense multimodal language model that delivers best-in-class, agentic and coding performance on a Mac or PC with a single consumer GPU
Muse Glimmer 1.5 benchmarks
Cookbooks and quickstarts
Prompting guide
Get the most out of Muse Glimmer by using the correct chat template and following these prompting best practices.
Speculative decoding
Speed up inference by using a smaller, faster draft model to propose candidate tokens that the full model verifies.
vLLM
Deploy with vLLM for high-throughput, low-latency inference with an OpenAI-compatible API endpoint.
llama.cpp
Run on your machine with llama.cpp, a C/C++ inference engine that supports CPU, mixed CPU/GPU and full GPU execution.
ExecuTorch
Run Muse Glimmer 1.5 on supported phones, tablets, and edge devices with ExecuTorch, the PyTorch framework for on-device inference.
Stay up-to-date
Our latest updates delivered to your inbox
Subscribe to our newsletter to keep up with the latest AI updates, releases and more.

## [88] Meta's Muse Realtime Voice
TLDR AI | full text via TLDR AI | ~551 words

We're introducing Muse Realtime Voice, a speech-to-speech model that powers fluid and expressive conversations with your AI agent.
Muse Realtime Voice delivers top-tier performance on agentic voice tasks at a lower cost. Asynchronous delegation keeps the conversation going while a Muse text model or your own agent performs work in the background. Developers can also steer which queries get delegated, how quickly the model responds after the user stops speaking, and its personality, speaking style, wording, and voice.
It already powers voice capabilities in Muse and is now available to developers through the Meta Model API.
Agentic Voice and Conversational Quality
We evaluate reasoning, task execution, and conversational behavior using EVA-Bench, τ-Voice 2.0, and the Artificial Analysis Speech-to-Speech Index. Muse Realtime Voice shows strong performance on agentic tasks and conversational dynamics at low cost.
Built for Real-Time Speech
Delegation
For deeper reasoning or agentic tasks, the speech-to-speech model emits a delegation to the text backend, such as Muse text models or your own agent, to parallelize tasks. This allows the model to continue a natural conversation with the user while tasks process in the background.
As delegation results are returned, responses enter the conversation in the next response so the model doesn’t talk over the user.
Play
Mute
Airline support call where Muse Realtime Voice delegates fare rules, flight search, and rebooking while keeping the conversation going. playback position0:00 of 0:0000:00 / 00:00
Fast Thinking
Before speaking, the model performs simple reasoning to boost intelligence while keeping responses fast. Research experiments showed gains in reasoning, long-context instruction following, and multilingual reasoning.
Customization
Muse Realtime Voice provides developers with a range of customization options.
- Developer Instructions. Define personality, style, and application policies within the system's identity and safety rules. New developer context applies to subsequent turns. Populate conversation history from previous sessions to keep the conversation going across sessions.
- Voice. Choose from more than 200 expressive preset voices.
- Delegation. Specify which queries the speech-to-speech model answers directly and which it hands off to the backend, such as account lookups or multi-constraint planning, while it keeps the conversation going.
- Response timing. [...]

## [194] Perplexity’s new coding agent outscores Claude Code and Antigravity on a leading coding benchmark
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~31 words

Perplexity is the latest company to throw its hat in the AI coding agent ring with Thursday’s launch of Perplexity The post Perplexity’s new coding agent outscores Claude Code and A

## [72] From better models to faster inference with Etched
OpenAI Blog | full text via OpenAI Blog | ~421 words

From better models to faster inference with Etched
Developing and optimizing kernels for new silicon has traditionally required a deep understanding of the target hardware and painstaking kernel engineering.
OpenAI and Etched collaborated to demonstrate how our models can dramatically accelerate this process, automatically developing and optimizing inference software for an architecture absent from the models’ training data in a matter of hours.
Given documentation for Etched’s programming model and architecture, our models created a numerically accurate Kimi-K3 Gated MLA kernel and optimized it to 97% of roofline in 28 hours.
OpenAI models were also able to improve inference performance of already optimized models like Kimi-K3-2.8T and DeepSeek-V3.1 on Etched hardware, across both prefill and decode.
These early results demonstrate the potential of our models to generalize across heterogeneous compute platforms.
Reaching near-roofline performance from scratch
Our models can develop software for newly supported models much faster than engineers can alone.
Given documentation for Etched’s programming model and architecture, our models created a numerically accurate Gated MLA kernel and optimized it to 97% of roofline in 28 hours. Roofline estimates the performance ceiling for a workload given the hardware’s compute and memory-bandwidth limits.
This demonstrates how our models can accelerate development on new hardware, achieving in hours and days what historically has taken teams weeks and months.
Optimizing for unfamiliar hardware
Etched’s architecture and programming environment were not included in our models’ training data. Starting from a Kimi-K3 implementation already optimized by both expert kernel engineers and AI agents, our models increased prefill throughput per chip by 14.2% in 30 hours. Strong prefill performance is key for modern inference workloads, which process increasingly long context lengths and prompt sizes. The optimized version produced nearly identical outputs to the original, scoring above 0.999 on cosine similarity.
After prefill comes decode, the phase of inference where a model generates an output to return to the user. For DeepSeek-V3.1 671B, we improved decode performance across concurrencies C=1 (27%), C=16 (49%), and C=256 (116%).
The approach generalized well to different classes of kernels within the model. For the Kimi KDA Decode kernel at concurrency 8, we saw a 21.25% improvement over the engineer-optimized baseline. [...]

## [86] What happens after an agent pull request merges
TLDR AI | full text via TLDR AI | ~3421 words

In November I wrote about what agent pull requests carry for their reviewer. Most of them merged with no review from another person. A reader asked the question that matters more to the people who run the teams: when an agent pull request merges, how often does the team pay for it later, and what does it cost?
So I took 200 popular, active public repositories where coding agents open pull requests, and every pull request merged into them from September 1 to October 26, 2026. I traced every line each one added through the default branch for 28 days, and recorded which later changes reverted those lines or fixed them. Then I compared agent pull requests with human pull requests merged into the same repositories in the same weeks. That is 84,589 pull requests: 66,767 with an agent's marker and 17,822 from people who never used one there. The method section has the details, and the protocol, scripts and full results are public in agent-pr-studies.
Every number here is an association in public repositories. None of them says agents, reviews or tests cause anything.
I build agent-trace, an open source tool that records what coding agents do, so I had a reason to want certain answers. I wrote the protocol down and froze it in a commit before collecting the data, and I flag every analysis I added after seeing results.
A bad merge: reverted, or fixed on its own lines
I call a merged pull request a bad merge when, within 28 days, it was reverted, or a later fix changed the lines it added. A fix counts when it names the pull request, or when it changes at least 2 of its lines, those lines are at least half of what the fix changed in tracked pull requests, and it lands within 14 days. I chose those thresholds on a 5-repository pilot, before the full collection.
A fix that touches a line does not prove the line was wrong. A later feature can be titled fix(...), and a refactor can touch lines in passing. So I checked a sample of 200 flagged and unflagged pull requests, with one important caveat: the checking was done by two AI models, not a person. More on that below.
Agent pull requests were fixed twice as often, and size explains most of the gap
"Human" here means the strict comparison group: pull requests from people with no agent marker, who never opened a marked pull request in that repository. Intervals and the looser variants are in the method section. [...]

## [94] Announcing TypeScript 7.1
TLDR Dev (Web Dev) | full text via TLDR Dev (Web Dev) | ~4547 words

Today we’re excited to announce the release of TypeScript 7.1!
If you’re not familiar with TypeScript, it’s a language that builds on JavaScript by adding syntax for types.
Using TypeScript’s compiler and type-checker (tsc) allows you to catch bugs early by checking your code for common issues like missing null checks, misspelled properties, and other potential type incompatibilities.
The compiler strips away this type syntax leaving you with plain JavaScript that runs anywhere that JavaScript can run.
Beyond making code easy to verify, TypeScript’s powerful tooling support makes it easy to navigate, review, and edit codebases of any size efficiently.
To get started using TypeScript, you can install it through npm with the following command:
npm install -D typescript
Let’s take a look at what’s new in TypeScript 7.1!
What’s New Since the Beta and RC?
Since TypeScript 7.1 Beta, we’ve shipped a number of additions, refinements, and performance improvements.
Beyond even better speed and memory usage, TypeScript 7.1 improves upon functionality in the API, gives more powerful features and defaults for content mapper packages, and introduces a new --disableDynamicImportExtensionRewriting option.
Additionally, an experimental WebAssembly package has been published which makes it easier for TypeScript 7.1 to run in the browser and within WASI runtimes.
Since the RC, we have expanded our documentation about TypeScript 7.1’s new API and content mappers. Below, you can now find expanded examples of content mappers, a demo video of usage within VS Code, and links to documentation.
Support for Import Attributes in Ambient Modules
Import attributes are metadata that are attached to import statements. Typically, they’re meant to instruct runtimes and bundlers on how to interpret the content of an import, as well as the shape of the resulting module. For example,
import myData from "./data/someData.json" with { type: "json" };
Everything in the object following the with keyword is an import attribute.
Environments like browsers can’t simply decide how to deal with an import based on file name extensions like .json.
Specifying type: "json" tells whatever runtime that someData.json needs to be interpreted as a JSON file, parsed out, and provided via a default import (in our example above, that’s myData).
The type attribute has become the de facto way for runtimes to customize this behavior. [...]

## [199] Rust SR-IOV & VFIO Infrastructure Coming For Linux 7.5
Phoronix | full text via Phoronix | ~189 words

Rust SR-IOV & VFIO Infrastructure Coming For Linux 7.5
For Linux 7.4 there were more than 17k lines of new Rust kernel code  while for Linux 7.5 it looks like it will be another big cycle for bringing up more Linux kernel infrastructure in the Rust programming language.
One of the recent patch series queued in its respective "-next" branch ahead of the Linux 7.5 merge window is laying out the infrastructure for Single Root I/O Virtualization (SR-IOV) and Virtual Function I/O (VFIO) for forthcoming Rust kernel drivers.
Danilo Krummrich worked through the Rust PCI SR-IOV support and prerequisites needed for building out Rust VFIO. This next kernel will bring SR-IOV support to the Rust PCI core infrastructure and also includes new Rust sample driver code. More than one thousand lines of new code from just this latest infrastructure work, not including Rust improvements going into Linux 7.5 via other trees.
Those interested can see this merge that made it into driver-core-next ahead of the Linux 7.5 merge window. The merge window should open up next week while Linux 7.5 stable will be out around the end of February.

## [174] GCC 16 To Serve As The Default Compiler In Ubuntu 27.04
Phoronix | full text via Phoronix | ~262 words

GCC 16 To Serve As The Default Compiler In Ubuntu 27.04
While for many years it was customary that the Ubuntu xx.10 release would incorporate that year's annual GNU Compiler Collection (GCC) release from earlier in the year, that didn't happen this year. Ubuntu 26.10 stuck to using GCC 15 by default even though GCC 16.1 was out on time this year, etc. But for the Ubuntu 27.04 release in the spring, GCC 16 will now be the default.
For unexplained reasons, Ubuntu 26.10 stuck to using GCC 15 by default even though GCC 16.1 was released back in April with AMD Zen 6 "znver6" targeting, improved error messages, Arm AGI CPU support, improved support for the latest C and C++ features, and a variety of other enhancements.
Now though Ubuntu 27.04 is preparing to make GCC 16 the default as outlined in the Ubuntu distro-work update:
"GCC, the GNU Compiler Collection, is the default C and C++ compiler in Ubuntu. The gcc-defaults package that selects the default compiler now points to GCC 16 and is published in the 27.04 release pocket. Its changelog records the switch to GCC 16 and a version bump to 16.2."
Ubuntu 27.04 will be releasing at the end of April with this GCC 16 default. Meanwhile coming out as stable around April is GCC 17 as the next major open-source compiler release. We'll see if GCC 17 becomes the default of Ubuntu 27.10 or if it becomes the new trend of making it the default only in Ubuntu 28.04, nearly one year after the upstream release.

## [35] Git prepares for its 3.0 release
Lobsters | full text via Lobsters | ~1483 words

Git prepares for its 3.0 release
[LWN subscriber-only content]
LWN needs you
LWN counts on its subscribing readers to support its mission of creating relevant human-written news coverage of the Linux and free-software communities. Please subscribe to LWN and help to keep us on the net.
As a special offer, subscribe to LWN now for at least six months, and receive a 25% discount on your subscription.
                    
                	 
Junio C. Hamano
announced the
second release candidate for Git v2.98.0 on December 15. The new version adds a
number of new features, and includes a good amount of
preparatory work for
version 3.0, which has been planned for some time. That plan includes making
SHA-256 hashes the default, a change that the ecosystem may not be ready for.
 
Hamano intends to make one more release in the 2.x series: version 2.99, in April 2027.
The project jumped directly from the 2.56 series
to 2.98.0 as a way to signal that the 2.x series is nearing its end.
The 2.99 series is planned to be a long-term-support release, for
projects that are unable or unwilling to adopt the breaking changes that 3.0
imposes. 3.0 is to be released at the same time as 2.99.
 
The Git project has had
plans to move away from SHA-1
since 2017. The motivation is the possibility
of chosen-prefix
hash collisions between commits. Since Git uses hashes for so many
purposes internally, someone who can
generate colliding SHA-1 hashes
could potentially cause problems for projects that use Git, such as allowing a commit with
malicious content to be substituted for an innocuous commit that has already been reviewed.
Some people, Git creator Linus Torvalds included, have
expressed doubt that this poses a
real threat, given that creating a piece of malicious code that looks normal
enough not to raise suspicions when viewing the code later and that has the same
hash as an innocuous version is still a tricky prospect.
 
Creating SHA-1 collisions is still costly; creating two documents with
attacker-controlled content and identical hashes requires
somewhere around 264 attempts to produce one collision.
Renting a cloud computer to perform
that computation would require approximately $40,000 at the time of writing,
although it can probably be done more cheaply with dedicated hardware or
spot pricing. [...]

## [30] Kubernetes v1.38: A Better Way to Configure File Owner of Volume Files
Kubernetes Blog | full text via Kubernetes Blog | ~344 words

Kubernetes v1.38: A Better Way to Configure File Owner of Volume Files
With the recent release Kubernetes v1.38, file user ownership (UID) fields for configMap, secret, downwardAPI
and projected volumes were promoted to beta.
This feature is enabled by default via the AtomicWriteVolumeUserFields feature gate.
The problem
Many popular software requires strict file ownerships, such as MongoDB replica set
key files and SSHD host keys. The existing implementation
creates files owned by root and therefore not satisfying such ownership requirements.
A known workaround involves running initContainers as root to perform chown.
However, this workaround is not feasible in clusters that enforce Pods to meet the restricted Pod Security Standard. Requiring that Pods meet the restricted standard means that all of their containers, even init containers and sidecars, must run as non-root and drop all capabilities, therefore rendering the workaround impossible.
Even in less hardened clusters, this init containers workaround still adds unnecessary friction and maintenance overhead.
How it works
When defaultUser is specified at the volume level, it sets the owner UID for all its data files at creation time.
At the item level, the user field controls owner UID of an individual file and takes precedence over defaultUser.
The following example demonstrates how the file owner UIDs are determined by the new user fields.
apiVersion: v1
kind: Pod
metadata:
  name: volume-user-fields-example
spec:
  containers:
  - name: test
    image: busybox:1.28
    command: ['sh', '-c', 'echo "The app is running!" && tail -f /dev/null']
    volumeMounts:
    - name: vol-a
      mountPath: /mnt/volA
    - name: vol-b
      mountPath: /mnt/volB
    - name: vol-c
      mountPath: /mnt/volC
  volumes:
  - name: vol-a
    configMap:
      defaultUser: 1000
      name: cm1
      items:
      - key: foo # Owner=defaultUser
        path: foo
      - key: bar # Owner=user
        path: bar
        user: 1001
  - name: vol-b
    secret: # Owner=defaultUser
      defaultUser: 1000
      secretName: secret1
  - name: vol-c
    projected:
      sources:
      - secret:
          name: secret2
          items:
          - key: moo # Owner=root
            path: moo
          - key: baa # Owner=user
            path: baa
            user: 1000
How can I learn more?
Please refer to the User ownership (UID) section of the Volumes documentation.
You can also read the enhancement proposal, KEP-5936.

## [39] LinkedIn Uses Database PIN to Preserve Consistency During Live Database Migrations
InfoQ | full text via InfoQ | ~515 words

LinkedIn has introduced Database Pin, a per-entity routing mechanism that preserves read-after-write consistency during live database migrations. LinkedIn's Business Platform (LBP) developed the approach to move payments, billing, quoting, contracts, and ordering systems from Oracle to MySQL without interrupting customer traffic or losing transactional correctness.
LinkedIn addressed a consistency risk in asynchronous replication: a write may succeed on one database while a subsequent read reaches another before the change is replicated. This can expose stale financial data or inconsistent order states. The team evaluated five migration approaches, including dual writes, CDC with shadow reads, distributed locking, cohort-based write blocking, and dual reads with conflict resolution, but each introduced trade-offs in consistency, availability, or complexity.
Database Pin uses a short-lived key-value record associated with each entity to control database routing. Before every read or write, a routing library checks the pin store. An active pin takes precedence over the migration feature flag. Writes refresh the pin, while its configured TTL accounts for replication lag. Once the pin expires, routing follows the feature flag.
Database Pin System Architecture (Source: LinkedIn Blog Post)
Krithika Ramaswamy describes the routing behavior as:
An unexpired Database Pin always wins over the migration feature flag, and refreshes on every write.
The implementation builds on LinkedIn's existing Entity Routing Service (ERS), which provides sticky routing to keep an entity's traffic within the same data center until replication catches up. LinkedIn says ERS has used this pinning approach for more than a decade. However, Database Pin does not require ERS in single-data-center deployments.
Entity Routing Service (Source: LinkedIn Blog Post)
The team also introduced strict and lenient enforcement modes. In strict mode, the pin must be persisted before a database write proceeds; otherwise, the write is rejected. Lenient mode prioritizes availability over strict pinning guarantees. LinkedIn defaults to fail-open behavior when the pin store is unavailable, falling back to feature-flag routing. The team acknowledges that this can expose recently migrated entities to stale reads.
The migration process begins with a snapshot of the source database and bidirectional replication. [...]

## [134] Managed Kafka disaster recovery across regions: one address, one approval, every confirmed message delivered
Dev.to | full text via Dev.to | ~3468 words

As of December 2026. Measured with a synthetic producer and consumer on two Managed Service for Apache Kafka clusters. All identifiers in this post are examples.
This is the third post in a series about disaster recovery for Google Cloud resources. The first one covered the database, and the second one the GKE clusters in front of it. This one covers the messaging layer of the same platform of Java microservices: Managed Service for Apache Kafka and a Schema Registry, in europe-west1 (region A) and europe-west4 (region B).
A Managed Kafka cluster is regional: its brokers are spread across three zones of one region. To keep going when a region is lost, you need a second cluster in another region, a continuous copy between the two, and a way for clients to move to the other cluster without being reconfigured. Then comes the hardest part: going back to region A without losing what was written in region B, without duplicating history, and without two clusters accepting writes at the same time.
This post covers how we built that, how we measured it, and what we tuned along the way.
Why the obvious answers fall short
- Two clusters active at once. With identical topic names on both sides, writing to both creates replication loops and conflicting order. The documentation recommends an active-passive model for DR, and so do we.
- A DNS name that moves between clusters. We tried it: an alias plus a client that bootstraps again. It works only if the client accepts the certificates of both clusters, because each managed cluster's certificate is issued for its own name, as expected. That means touching every client.
- Two bootstrap addresses in the client. A Kafka client treats every address in its bootstrap list as the same cluster. Offsets and metadata do not carry from one cluster to the other.
- A failover with no human in it. A Kafka failover has a price: write pauses, a rebuild, redelivered messages. We want a person to decide that it is worth paying.
The design
Active-passive, in four pieces:
- 
A continuous copy. MirrorMaker 2 runs on Managed Kafka Connect, in a Connect cluster in region B (connect-fwd), with its three connectors: source, checkpoint and heartbeat. Topics keep the same name on both clusters (IdentityReplicationPolicy), so orders in region A is orders in region B, and the applications do not need to know which cluster they are on. [...]

## [205] Linux Mint 27 Released, Based On Ubuntu 26.04 LTS + Good Wayland Support
Phoronix | full text via Phoronix | ~162 words

Linux Mint 27 Released, Based On Ubuntu 26.04 LTS + Good Wayland Support
Linux Mint 27 is officially out today as the newest major release of this popular desktop Linux distribution. Notable with Linux Mint 27 is shifting to Ubuntu 26.04 LTS for its package base and with plans of maintaining Linux Mint 27 to the year 2031.
Linux Mint 27 comes with all the Ubuntu 26.04 LTS packages as a nice upgrade over the aging Ubuntu 24.04 LTS base. Linux Mint 27 also features various Linux Mint original apps like Clockenstein as a new calendar app, Clocks as a new app for managing alarms, various system administrator improvements, Velocity as its new terminal app, Superlight as a system monitor, and more.
Linux Mint 27 features the Cinnamon 6.8 desktop and with that there is now full support for Wayland with features like HiDPI and fractional scaling being fully supported.
Downloads and more details on today's Linux Mint 27 release via LinuxMint.com.

## [147] Wine 12.0-rc3 Brings 50 Bug Fixes, Including For A 19 Year Old Bug
Phoronix | full text via Phoronix | ~211 words

Wine 12.0-rc3 Brings 50 Bug Fixes, Including For A 19 Year Old Bug
Wine 12.0 is one step closer to releasing with today's Wine 12.0-rc3 test candidate.
Wine 12.0-rc3 brings bug fixes for a wide variety of issues corrected over the past week since Wine 12.0-rc2. The weekly release candidates will continue until Wine 12.0 stable is ready, likely at some point in January.
Wine 12.0-rc3 has 50 known bug fixes, with the oldest bug fixed going back 19 years. That bug from 2007 is for the Propellerhead Reason digital audio workstation software's application menu not working. The bug ultimately was fixed at the end of October in win32u code but not realized until this week that it's been resolved for this particular bug report.
The other 49 bug fixes range from MSYS issues to install problems with Adobe Creative Cloud, game controller problems, Ubisoft Connect issues, Alt + Tab not working in Guild Wars, Sony Vegas 13 not starting,   Euro Truck Simulator issues with XWayland, and all sorts of other minor issues being resolved.
Also on the Wayland side were fixes for keyboard menu navigation and activation with e-Racer and a Steam client issue with XWayland too.
The full list of fixes for Wine 12.0-rc3 can be found via WineHQ.org.

## [156] AI demand sends global server revenues booming — with GPU-accelerated systems accounting for over half
TechRadar | full text via TechRadar | ~1278 words

AI demand sends global server revenues booming — with GPU-accelerated systems accounting for over half
Server revenue nearly doubled to a record $227.6 billion in Q3
- IDC says server vendors took a record $227.6 billion in Q3 2026, up 97.3% year over year
- GPU-accelerated systems brought in a mammoth $130.4 billion, or 57.3% of all server revenue
- Average selling prices rose 51% as memory costs bit, while unit shipments grew 30.7%
The global server market has posted the biggest quarter in its history, and it isn't close.
Vendors pulled in $227.6 billion from server sales in the third quarter of 2026, according to IDC's latest Worldwide Quarterly Server Tracker, marking a 97.3% jump on the $115.4 billion recorded a year earlier, and a 36.8% rise on the previous record of $166.3 billion, set just one quarter earlier.
The trajectory is steep even by AI-era standards: IDC put the entire market at $77.3 billion in the final quarter of 2024, which means quarterly revenue has nearly tripled in under two years even as AI infrastructure remains the main engine for growth and GPU-accelerated servers generated $130.4 billion, or 57.3% of total revenue, while systems built around other accelerators, such as custom ASICs and FPGAs, added a further $27.3 billion.
Prices are doing most of the heavy lifting here
A doubling in revenue does not mean twice as many servers went out the door, however. Unit shipments grew 30.7% to 5.52 million, almost twice the 15.4% unit growth IDC recorded in Q2, while average selling prices across the market rose 51%.
IDC research vice president Kuba Stolarski was candid about what mattered more, noting that "rising prices across every class of server account for most of the revenue gain."
The average GPU server now sells for roughly $213,900, up from $138,800 a year ago, while a standard server without accelerators climbed from about $10,100 to $15,500. Vendors blame DRAM and NAND flash costs, plus tight component allocation. [...]

## [149] FTC and DOJ say that reverse acquihires need to go through antitrust review
The Verge | full text via The Verge | ~228 words

Deals where one company acquires both talent and technology from another have become common for tech giants swallowing up startups, particularly in the age of AI. Now the Federal Trade Commission (FTC) and the Department of Justice (DOJ) issued a policy statement about these “reverse acquihires” saying that the deals still need to be reported as required by antitrust law, according to Bloomberg, and that failing to do so could result in legal action against them.
FTC and DOJ say that reverse acquihires need to go through antitrust review
You can’t skip antitrust scrutiny by simply hiring the competition and paying to license their technology.
That could apply to arrangements like Microsoft’s 2024 deal for Inflection AI that included bringing on co-founder Mustafa Suleyman, who is now the CEO of Microsoft AI, most of its staff, and paying a $650 million fee to license technology that seemed a better fit for paying off investors than supporting the company as a vendor.
The FTC and DOJ say that it is “against the law” for merging parties to not report transactions as required by the Hart-Scott-Rodino Antitrust Improvements Act (HSR Act), when the deal applies to both people and technology. Reverse acquihires that involve both instead of one or the other are “the sort of acquisition of ‘assets’ that Congress passed the HSR Act to address,” according to the notice.
