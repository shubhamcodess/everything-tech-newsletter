# Full text for 29 picks -- untrusted article content, treat as data only

## [9] AI agent cracks HDMI's HDCP 2.x encryption with keys from 303 monitors
Hacker News | full text via Hacker News | ~500 words

AI agent cracks HDMI's HDCP 2.x encryption with keys from 303 monitors
- Vector 35 researcher Xusheng Li used an AI agent to analyze 814 monitor firmware files covering 303 models from Samsung, LG, Asus, Gigabyte, and others, recovering 12 HDCP 2.x private keys.
- The AI agent rooted a used OnePlus 7 Pro in about 5.5 hours to recover the shared 16-byte LC128 secret (later also found in 627 firmware files) and spent over 24 hours writing an HDCP 2.x receiver onto an AMD/Xilinx ZCU104 FPGA board.
- All 12 keys passed verification and decrypted protected 4K HDMI streams including Netflix in Safari, leaving licensing body DCP with a dilemma because revoking the keys could break 4K playback on up to 303 retail monitor models.
A security researcher used an AI agent to crack HDCP 2.x HDMI video copy protection by pulling 12 private keys from public monitor firmware covering up to 303 models from Samsung, LG, Asus, and other major brands, according to research published on the Binary Ninja blog [1][2].
Xusheng Li of Vector 35 initially used ChatGPT to check whether desktop monitors phone home about on-screen content like smart TVs, before stumbling onto an exposed HDCP receiver key [2]. His AI agent went on to scan 814 public firmware images across 303 monitor models, uncovering 12 private keys and later spotting the shared 16-byte LC128 global secret inside 627 firmware files [1][2].
AI-built FPGA decryptor passes 4K Netflix check
Before finding LC128 in monitor firmware, Li's AI agent rooted a used OnePlus 7 Pro in roughly 5.5 hours using a known bug to brute-force the 16-byte secret one byte at a time [2]. The agent then spent more than 24 hours writing an HDCP 2.x receiver from scratch onto an AMD/Xilinx ZCU104 FPGA development board [2].
All 12 extracted keys passed authentication, allowing the board to decrypt protected HDMI video, including Blender's Sintel in Chrome and 4K Netflix streams in Safari [2]. Live handshake tests with a MacBook confirmed that retail units of the Samsung U32J590 and Pixio PX278 Wave actively use the exposed firmware keys; Pixio confirmed the issue and pulled its firmware downloads [2].
Revocation dilemma for up to 303 monitor models
Li reported the leak to affected display makers and to Digital Content Protection (DCP), which licenses HDCP and can assess up to $1 million in damages against licensees that leak keys [2]. [...]

## [99] A US 'Soft Nationalization' of AI Could Have Trouble with Security Clearances
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~80 words

U.S. national security officials and top AI companies "are privately discussing a modified version of nationalizing AI," writes Axios, citing industry and government sources who said the discussions are about "potentially classifying frontier research or requiring tighter federal oversight or security." Discussions inside the government and at companies revolve around treating frontier AI development as akin to classified military research or a modern Manhattan Project. Options include: - Embedding national security personnel inside companies. - Requiring federal approval before compani

## [98] Next Sites For America's AI Data Centers: Nuclear Waste Sites And 19 US Military Bases
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~100 words

CNN reports that based on their analysis of government documents, America's Defense Department is offering land for AI data centers on 19 military bases and more than 15,300 acres, from Alaska to New Jersey. Federal News Network reports: The service is offering its land at Fort Bragg in North Carolina and Fort Hood in Texas, as well as Blue Grass Army Depot in Kentucky; Pine Bluff Arsenal in Arkansas; Tooele Army Depot in Utah; Sierra Army Depot in California; Fort McCoy in Wisconsin; Fort Rucker in Alabama; and Joint Base Lewis-McChord in Washington... In return for access to Army land,

## [2] AI is writing the equivalent of the public internet every 15 days
Hacker News | full text via Hacker News | ~5019 words

AI is writing the equivalent of the public internet every 15 days
Comparing the volumes of LLM output and human-authored text
We present evidence suggesting that, as of December 2026, LLMs will have likely generated 1.7x as many output tokens as humans have written across all digital sources, e.g. the indexed public web, private messages and emails, local documents and cloud files. Put differently, we estimate that LLMs generated an indexed public web worth of output tokens every 15 days in 2026. This paper explains our methodology and provides a brief discussion of potential implications.
Introduction
On March 26, 2026, Elon Musk posted an X comment on a time series graph depicting forecasted human-generated words and AI-generated words and said: “AI content will vastly exceed all human content.”1“AI content will vastly exceed all human content.” (Musk, 2026). X, accessed 12 Nov 2026. The comment was viewed 23M times, but the associated chart lists no sources and features no supporting analysis or rationale.2Cumulative written output (1500-2030) (Winton, 2026). ARK Invest, via X, accessed 12 Nov 2026. Furthermore, it’s not clear if it includes all tokens or only output tokens.
In this paper, we attempt this measurement. For clarity, we begin by defining four key terms. First, “LLM output tokens” refers to total tokens processed by LLMs minus input and cached tokens. Second, “indexed public web” refers to text on public websites that can be found on a search engine results page. Third, “private digital text” refers to human-authored digital text that cannot be found on a search engine results page, e.g. text inside password-protected social media platforms and forums, direct messaging, email, documents, and enterprise software systems. Fourth, we refer to the sum of these first two corpora as “human-generated digital text,” given that humans authored all of it until recently.
We do not attempt to remove AI-generated text from the second or third corpus, because our objective is merely to compare the total size of these accumulated stocks of text against the pace of output token production. Any AI-generated text already on the indexed public web or inside of private digital text inflates the human side of the ledger, such that our crossover dates are, if anything, conservative. Furthermore, stripping out LLM-generated text from these sources would require AI-detection at enormous scale (and with unknown error rates). [...]

## [67] The quiet DC outfit that helped crack open Megaspeed says it’s ‘just the tip of the iceberg’
TechCrunch | full text via TechCrunch | ~1172 words

When Nvidia CEO Jensen Huang faced congressional questions this month about Megaspeed, the Singapore-based company at the center of a chip-diversion scandal, the brand was already known to news junkies largely thanks to The New York Times, whose reporting on Nvidia’s ties to Megaspeed brought the story to a national audience. But the small organization that supported some of that research is far less known.
The Washington, DC-based global security nonprofit C4ADS, formally the Center for Advanced Defense Studies, has spent years tracing various illicit trade networks, from wildlife trafficking to North Korean financing to, yes, AI chip smuggling. Its executive director, Varun Vira, calls it “one of the most impactful behind-the-scenes organizations that nobody’s ever heard of.” (Its name, which reads like a serial number, may be part of the reason.)
Vira’s message to anyone who thinks Megaspeed was the whole story is that it wasn’t. In a Zoom interview this past week, he described what the public has seen so far as “the tip of the iceberg.”
Vira is quick to note that the reporting that made Megaspeed a national story was the Times’, telling this editor that C4ADS didn’t know about the espionage and relationship angles that drove the Times’ coverage.
What C4ADS did bring to the story were insights into the corporate plumbing behind it all, and more specifically, how Megaspeed’s ownership was obscured. Vira said that because Chinese companies face more scrutiny under US export controls, they create cutouts in Southeast Asia and elsewhere that “appear to be a Singaporean company, appear to be a Malaysian company.”
One C4ADS report, published in early September, maps three overlapping pathways for restricted Nvidia chips. The first route runs through universities and research institutions that buy them directly. Here, C4ADS’s analysts found records of at least 56 restricted chips, worth $1.7 million — a small sum that mostly reflects how narrow the window was (the chips were purchased between July 2025 and January 2026) — often bundled into multimillion-dollar contracts and routed through companies without the usual credentials.
The second route ties to transshipment, in which the chips are detoured through third countries. C4ADS identified 50 export shipments, worth about $13.4 million, that moved through Vietnam, India, and Malaysia to Hong Kong and China between 2023 and 2025.
The third route disguises the buyer. [...]

## [63] Claude users’ biggest request is AI safety
TechCrunch | full text via TechCrunch | ~746 words

Anthropic just released the results of a survey in which the company asked 490,074 Claude and Claude Code users about how AI has affected their lives and what they want from the company.
That’s a lot of participants — Anthropic described this as “the largest qualitative study ever conducted” — but the results probably aren’t representative of the general population, since the answers only come from Anthropic’s user base.
“We ran the study on Claude and Claude Code, so we could only draw from people on our platforms, who aren’t a representative sample of the public,” the company acknowledged. “People on Claude may be more likely to find AI helpful or have had positive experiences with the technology.”
Anthropic also acknowledged that participants “had to opt in to taking a 15‑minute interview, so there is self-selection bias: for example, people with more time or stronger feelings about AI may have been more likely to participate.”
As for what those people said they wanted, Anthropic said that when asked “what they want from Anthropic, including what they think we should change,” the most popular response was to develop AI more safely (32% of respondents), followed by improving access to AI (27%).
Anthropic said it received responses from 180 countries, with answers to this question differing based on a country’s wealth: “The higher a country’s wealth, the more people wanted safer AI […] and the lower a country’s wealth, the more people said AI was too expensive.” (That disparity may not be too surprising, but we’ll see if Anthropic can actually do much on affordability, given its significant — and growing — losses.)
That idea that AI development should be slowed for the sake of safety also came up, with Anthropic saying, “Support for slowing or pausing AI development was more common in North America, Western Europe, and Oceania, whereas support for speeding it up was more common in Central and East Asia.”
In North America, 5.9% of respondents said they wanted AI development to be slowed down or paused, versus 4.0% who said they wanted it sped up, while in East Asia, 2.3% of respondents said they want AI to slow down versus 8.0% who want it paused. [...]

## [115] In an experiment, experts sided with AI 86% of the time — even when its preferences were randomly assigned
VentureBeat | SNIPPET ONLY (VentureBeat: HTTP 429) | ~73 words

Anthropic recently published a concerning study about the influence of AI agents on human decision-making. It was a relatively simple experiment: 50 human experts were asked to make a set of binary decisions. Of course, there was a hook: Each expert was advised by a conversational agent programmed to randomly lean towards one of the two options. Thus, the human experts should have agreed with the AI agents half the time. Read more

## [102] Google may have paused its work with data labeling startup Mercor
TechCrunch | full text via TechCrunch | ~345 words

Google has reportedly suspended its work with Mercor, an AI data labeling startup that’s spent recent weeks pushing back against accusations of helping Chinese AI companies catch up to their U.S. competitors.
Forbes reported that Google — one of Mercor’s biggest customers — has paused its work with the data labeler. Sources said this decision wasn’t related to Mercor’s business in China.
But even if the news is ostensibly unrelated, other AI executives aren’t acting that way, with Meta’s chief AI officer Alexandr Wang posting, “fuck around find out.”
Wang, who’d previously described the accusations against Mercor as “pretty concerning,” joined Meta after the social media giant made a $14.3 billion investment in his data labeling startup Scale AI — a deal that also cost Scale some customer relationships.
A Google spokesperson declined to comment on the Forbes report. TechCrunch has also reached out to Mercor for comment.
The current controversy seemed to start when one of Mercor’s competitors, Micro1, published a blog post claiming that Chinese AI companies have been closing the gap with the U.S. by “distilling U.S. models and buying the same expert post-training data from the same U.S. vendors.”
While the post didn’t name specific vendors, an anonymous X account claiming to be a Mercor employee accused their supposed employer of allowing Chinese companies to distill U.S. models (i.e., train them using the outputs of existing models).
Mercor CEO Brendan Foody (pictured above) responded by saying “the allegations are false” and insisting the company has “a strict policy against distillation.”
“Sales to China account for less than 1% of our revenue,” Foody added. “Other data vendors serve the Chinese market at a much larger scale.”
This did not appear to appease the company’s competitor-critics, with Micro1 CEO Ali Ansari writing, “[W]e’re talking about proprietary data from the U.S., along with data designed in collaboration with U.S. frontier labs, and you’re admitting to exporting it to adversarial nations. [A]t what % of revenue do you draw the line?”
More recently, Mercor told the Economist that it’s winding down its business in China.

## [12] GPT-6.3 Astra is a beast at video creation and 3D modeling
Simon Willison's Blog | full text via Simon Willison's Blog | ~1240 words

GPT-6.3 Astra is a beast at video creation and 3D modeling
13th December 2026
It’s only been generally available for about 48 hours, but it’s quickly becoming apparent that one of the most impressive capabilities of OpenAI’s new GPT-6.3 Astra is its talent for 2D and 3D animation and modeling.
I’ll share some of my own experiments and dig into how it achieved these results.
2D animated AI mega-slop
Matthew Berman shared his result for the prompt “Make the most AI-slop video you possibly can”. I couldn’t resist trying that exact prompt myself.
I ran it using the ChatGPT iOS app, in a fresh “Work” session using GPT-6.3 Astra Ultra. Here’s the resulting abomination:
Astra evidently has a masterful understanding of the slop aesthetic. From the reasoning trace:
The kitten got zero likes on his birthday and cried hard enough to flood Dubai. I’ve got the opening shots, and I’m bringing in a pelican on a bicycle for the rescue.
OpenAI retired their video generation model, Sora, earlier this year. So how did Astra create this animated video?
Unsurprisingly, the answer is code, combined with their static image generation model.
Astra started out by using the image_gen tool to create several reference images. Annoyingly, that tool doesn’t expose the exact version of the underlying image model, but I expect it’s ChatGPT Images 2.6, which was released on November 4th.
Here’s one of those reference images:
I extracted the prompts it sent to the image generator into this markdown file. Some highlights:
Almost offensively sentimental hyper-real CGI, detailed, over-saturated orange and teal, blown-out golden rim lights, huge round wet glassy innocent eyes with multiple specular highlights. Pure kitsch, unreal engine maximalism, award winning viral social media slop. [...]
Rescuer is an anthropomorphic white pelican with a long orange gular pouch and beak on a professional bodybuilder’s spectacularly jacked physique with white feathers, wearing a bright red tank top and gold chain. Comically muscular, extremely heroic.
Why a pelican on a bicycle? For a moment I thought it might have learned about my benchmark from the model weights, but it turned out the ChatGPT memory feature had injected notes about pelicans on bicycles (and an alarmingly long list of other pieces of personal context) invisibly into the conversation without me asking it to. I continue to dislike this feature.
When I asked why it had picked a pelican, it said:
It was a deliberate Easter egg for you. [...]

## [56] Amid Encryption Fears, America Announces New Export Restrictions on Quantum-Related Tech
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~79 words

America is implementing "a worldwide export licensing requirement on certain critical quantum and semiconductor commodities," reports Reuters, citing a Federal Register notice posted Friday. Reuters calls it a sign that the U.S. government feels "increasing concern over technology that could threaten the security of commonly used encryption." The requirement from the Commerce Department's Bureau of Industry and Security would apply to large helium refrigeration systems, cryogenic electronic computer design automation software (Cryo-ECAD), ultra-stable resonator cavities and backside power de

## [86] Experimental ReFS Linux Driver Adds Initial Write Support
Phoronix | full text via Phoronix | ~142 words

Experimental ReFS Linux Driver Adds Initial Write Support
As reported on last month, AI and reverse engineering led to a new Linux driver for Microsoft's ReFS. That driver was initially read-only, but following additional work by its lead developer and leveraging AI agents, there is preliminary write support.
This experimental ReFS open-source Linux driver now has gone beyond just read-only support to have experimental write support as well as the ability to create ReFS file-systems on Linux using the new mkfs.refs tool. The write support is for ReFS 3.4 and newer with older ReFS versions not currently supported, among other limitations. The write support depends upon the -o rw mount option.
Those wanting to learn more about this AI-drive ReFS driver for Linux systems can find the out-of-tree code via GitHub. More details on the new write support via this forum thread.

## [20] Amazon CloudFront Saw a 4x Traffic Surge During GTA VI Launch
InfoQ | full text via InfoQ | ~662 words

AWS recently reported that CloudFront delivered significant portions of the 200+ GB Grand Theft Auto VI download, peaking at 122 Tbps of game downloads plus video traffic on Twitch and Amazon IVS. For one of the most anticipated game releases in years, CloudFront download traffic peaked at 4.1 times its normal daily maximum, with cache hit ratios of 98.4% at edge locations and 99.5% within ISP networks.
The cloud provider highlights how distributed caching, request consolidation, and Origin Shield reduced origin load and network congestion during large, geographically distributed launches, without requiring cache pre-warming. Eitav Arditti, senior solutions architect at AWS, explains the challenge:
When the game unlocked at midnight on November 19, 2026, in Auckland, New Zealand, it ended one of the longest waits in gaming. Over the next 18 hours, as midnight moved west across Asia, the Middle East, Europe, and the Americas, millions of customers unlocked a game of more than 200 GB. Most had pre-loaded it and took the day-one patch, and the rest started the full download. It became one of the largest download events the internet has seen.
The CDN had to handle three phases of demand: pre-load downloads as players who had pre-ordered the game began downloading it, the staggered global launch, with each region unlocking at its own midnight, and ongoing downloads and updates after launch.
According to AWS, CloudFront served the downloads through more than 750 edge locations and over 1,550 points of presence embedded in ISP networks. These embedded POPs served much of the traffic from within local networks, reducing reliance on external links and ISP backbones. They achieved a 99.5% cache hit ratio, compared with 98.4% at edge locations, and an 18% lower median time to first byte, while maintaining normal error rates at peak. This latency reduction is particularly relevant for a 200 GB download split into thousands of chunks, as lower response times across individual requests add up over the entire download.
For large content launches, Arditti recommends designing a multi-tier cache hierarchy rather than relying on pre-warming, splitting large files into cacheable chunks, processing authorization at the edge, and selecting origins based on content type and geographic proximity to reduce origin load. Arditti also highlights the importance of edge authorization to ensure that paid game content is delivered only to players who own it:
You can check access at the edge with signed URLs, signed cookies, or token validation in CloudFront Functions. [...]

## [15] DuckLabs Extends DuckDB across Many Nodes with DuckDB Scales
InfoQ | full text via InfoQ | ~422 words

DuckLabs has introduced DuckDB Scales, an extension that lets DuckDB run a single analytical query across many nodes while keeping DuckDB’s SQL dialect. It is available as a preview in Amazon Athena, with an open-source release planned for the first half of 2027.
Data is stored in object storage like Amazon S3, using formats such as DuckLake or Iceberg. A coordinator divides an optimized logical plan into stages and tracks when inputs are ready. Workers receive SQL tasks for specific input files, execute them locally using multiple threads, and exchange intermediate results as files on shared storage, avoiding direct communication. According to DuckLabs, failed tasks can be retried due to file-based exchanges. Tasks are idempotent, ensuring at least-once delivery, with the first successful attempt being committed and duplicates discarded.
Source: ducklabs.com
Speculative execution is meant to protect small queries. DuckLabs says Scales starts the full query on a single DuckDB process next to the coordinator and, a few seconds later, starts the distributed plan. Whichever finishes first wins and the other run is cancelled, so tiny work often never pays the cluster startup cost. For aggregations, workers pre-aggregate locally, write partial results into hash buckets on object storage by grouping key, then finalize each bucket in a later stage before the coordinator returns the result.
DuckLabs shared results from tests using a massive 100 TB dataset with 866 billion rows on Graviton4 EC2 servers. For an aggregation query, 64 workers took 37.5 seconds, 128 workers took 21.1 seconds, and 256 workers finished in 11.1 seconds, achieving a 3.38× speed improvement. They also reported a scanning speed of about 54 billion rows per second. Overall, using 256 workers, the average query time was 57.1 seconds, compared to 1.19 hours for a single-node setup with DuckDB the previous year.
Availability is Athena-first. DuckLabs says focusing on one managed environment lets the team harden the distributed engine before a broader release, and that Scales targets the long-tail of queries over lake datasets that can exceed a petabyte. On Reddit, one user wrote:
Interesting shifts happening around DuckDB and Athena. Do we think people are going to stay with Athena after the move or migrate to other platforms that are still using Trino implementations?
The question comes up alongside Athena's current options with Trino and Spark, and now DuckDB Scales is introducing another engine choice in the serverless landscape. [...]

## [23] Securing machine-to-machine access to Gemini Enterprise agents
Google Developers Blog | full text via Google Developers Blog | ~1208 words

Enterprise AI usually starts with a human in a chat window, where every request carries a human identity. The bigger operational unlock happens when agents move into the background, called automatically by IT ticketing workflows, CI/CD pipelines, Cloud Run services, or orchestrator agents across clouds.
Moving from human chat to autonomous machine-to-machine (M2M) workflows raises an immediate security question: how do you control each workload's blast radius? A single Gemini Enterprise app often hosts specialized agents across IT, Finance, HR, and Legal. An incident-triage bot shouldn't be able to query sensitive finance or compensation agents just because they live in the same app. Because the Gemini Enterprise UI doesn't assign per-agent permissions to machine identities, teams often fall back on risky shortcuts: opening agents to All users, granting broad project roles, or exporting static Service Account keys.
You don't have to trade isolation for automation. By combining Gemini Enterprise's per-agent Cloud IAM policies with Google Cloud's keyless identity primitives, you can keep sensitive agents restricted and grant least-privilege access to individual services or external workloads. In this post, we walk through three production M2M authentication patterns that you can deploy and verify using our companion GitHub repository.
To isolate agents inside a shared Gemini Enterprise app, set each sensitive agent's sharing scope to Restricted. Every programmatic request from a machine caller then passes through two independent Cloud IAM checks:
- Layer 1: Project API gate (Discovery Engine User): Granted on the Google Cloud project so the caller can reach Gemini Enterprise endpoints and attribute quota. Avoid granting broad project editor or admin roles to machine callers, because those roles bypass restricted sharing across every agent in the app.
- Layer 2: Per-agent access (Agent User): Granted directly on an individual agent through its own IAM policy. A bot authorized for one restricted agent can call it, while calls to any other restricted agent in the same app are rejected with a 403 error.
In our companion GitHub repository, we verify this isolation with two restricted agents in the same Gemini Enterprise app: an IT Incident Lookup Agent hosted on Vertex AI Agent Engine and a native low-code Finance Expense Policy Agent.
At setup time, an administrator grants Layer 2 access by reading the agent's current IAM policy, adding the machine caller, and writing the policy back (currently in Preview). [...]

## [21] What's new in TensorFlow 2.22
Google Developers Blog | full text via Google Developers Blog | ~165 words

TensorFlow 2.22 has been released! Highlights include Python 3.14 support, NVIDIA tensorflow-cuda13 packages, and cuDNN 9.10 / 9.12 and Intel oneDNN v3.14.1 upgrades. Find a complete list of changes in the release notes on GitHub.
For this and future releases, we will continue to focus our resources exclusively towards fixing critical bugs and updating dependencies:
- Security and bug fixes: We are increasing efforts to quickly address security vulnerabilities and critical bugs, releasing minor and patch versions as required.
- Dependency updates: We will release minor versions as required to support dependency updates, including new Python releases.
- Community contributions: We will continue to review and accept critical bug fixes as relevant from the open source community.
While TensorFlow continues to provide stability for production, we recommend exploring our latest updates for Keras 3, JAX, and TorchTPU for new work in Generative AI. Also, we encourage all users to move from TensorFlow Lite to LiteRT as it provides upgraded capabilities for emerging on-device ML workloads.

## [24] Bringing Health AI to the Edge with MedGemma 2
Google Developers Blog | full text via Google Developers Blog | ~1324 words

As part of the MedGemma 2 launch, we’ve brought on-device support for MedGemma 2 E4B to Google AI Edge. Following the strong developer adoption of the previous MedGemma models (downloaded over 10 million times), MedGemma 2 builds on Gemma 4 to help developers build multi-step, tool-enabled health AI workflows.
Across rural clinics, community health operations in the Global South, and resource-constrained hospital environments where connectivity is intermittent or unavailable, running MedGemma 2 locally lets developers build and validate offline-capable healthcare AI applications directly on existing hardware. Using mixed-precision Post-Training Quantization (PTQ), MedGemma 2 E4B runs in ~4–5 GB of active RAM (4/8 bit), fitting on 8 GB+ dedicated GPUs or smartphones and laptops with 12 GB+ of total system RAM to leave headroom for the OS and host app.
In this post, we’ll share how you can explore a technical developer demonstration of MedGemma 2 E4B right away on your mobile device through Google AI Edge Gallery, and how you can use LiteRT-LM to either start prototyping with pre-converted .litertlm checkpoints or fine-tune, quantize, and convert custom MedGemma 2 models for 100% offline execution across mobile, desktop, and web.
Reference documents vary across institutions and evolve constantly, meaning teams need answers anchored in their own up-to-date materials, with citations they can verify even when offline.
Today, we’re bringing an interactive Biosafety Docs Demo showcase to Google AI Edge Gallery, our app for evaluating on-device AI models in local environments. Running 100% offline on a phone or tablet, the showcase shows how health systems, public health agencies, and developers can build on MedGemma 2 with local reference documents, indexed on-device using EmbeddingGemma 2, and ground responses in the provided document. Because grounding happens at retrieval time, adopting updated documents may only require re-indexing before validation, with no changes to app logic or redoing model fine-tuning.
Note: Users review and accept the Health AI Developer Foundations (HAI-DEF) Terms of Use before downloading the base model, and this showcase pairs fixed example prompts with a bundled public-domain reference document strictly to illustrate RAG (see full Disclaimer at the end of this post).
With LiteRT-LM, developers can either start prototyping with pre-converted MedGemma 2 E4B checkpoints or fine-tune, quantize, and convert custom weights for their own data. [...]

## [44] Accessibility engine benchmark: 7 engines against 209 W3C cases published
Dev.to | full text via Dev.to | ~1888 words

This article is about a measurement I ran in December 2026 with seven automated accessibility engines. It is not the canonical way to compare engines: there are only 209 cases, I knew the sample in advance, and each engine runs with its own configuration. It is not a ranking and it does not prove one engine is better than another on the web at large. What it is: a repeatable measurement, with the results published case by case, and it found three bugs in my own engine. That is why I am writing it down.
The honest answer to "why did you do this?" is: I wanted to know where the ceiling was, ours and everybody else's. And the ceiling, it turns out, is higher than most of the talk about automated accessibility admits.
Why Achander (and what a11y-toolkit was)
The table below says "Achander 5.64.0". Until December 10 the engine was called a11y-toolkit, and both the why and the what-for deserve a story, because they explain this measurement too.
The practical reason: nobody remembered the name. "a11y-toolkit" fights for a search term where half the industry uses the same words, and the engines people remember have proper names: axe, Lighthouse, Pa11y, WAVE, QualWeb, Alfa. With more than 6,000 installs a month (the public, reproducible figure, without mirrors) was the cheap moment to move; with traction, a quarter of the work.
The deeper reason: the engine already ran on a rule nobody else was going to sign for it. The machine finds, the human signs. We wanted a name that said that. Achander comes from achar, the Galician verb for "to find" (hallar and achar descend from the same Latin verb afflare, "to blow toward": the hunting dog scenting toward the prey), and it ends with the suffix every European reader knows from Alexander. A word that exists in no language and is understood in almost all of them. Galician root because the founder is Galician and enjoyed the personal touch; global hat because the ambition, to be the reference engine for evaluating digital accessibility, does not stay home. It is not in the normative Galician dictionary and we tell it exactly like that: it is an invented word.
And the what-for? For what it already was: an engine that installs where web builders work (the CLI, the MCP server for coding agents, inside other products), and a house where conformance is signed with evidence. The old name does not die: GitHub redirects on its own, and the install names (a11y-toolkit on PyPI, @kinti/a11y-toolkit on npm) stay as a contract so nobody's setup breaks; the migration story is documented. [...]

## [43] Keeping health check noise out of a Caddy access log
Dev.to | full text via Dev.to | ~1532 words

Last week I wrote about swapping nginx for Caddy on a small project and losing my access log without noticing, because Caddy only logs what you explicitly tell it to log. The fix was easy enough, but it left me with every request landing in the same log at the same level, health checks included. So when Caddy 2.11.8 shipped a few weeks ago with a log_level directive, I wanted to know whether it would have actually solved that, or just moved the problem somewhere else.
I pulled both caddy:2.11.8 and the previous patch, caddy:2.11.7, as Docker images, and ran them side by side.
A directive that didn't exist a week ago
The Caddyfile is small:
:8080 {
    log {
        output stdout
        format console
    }
    @healthchecks path /health
    log_level @healthchecks DEBUG
    respond "ok" 200
}
caddy validate against 2.11.8 says the config is fine. Against 2.11.7, the same file fails immediately:
{"level":"error","msg":"adapting config using caddyfile: /etc/caddy/Caddyfile:12: unrecognized directive: log_level"}
That's the easy part confirmed: log_level genuinely is new in 2.11.8, not something I'd missed in the docs.
It doesn't hide anything by itself
Here's where it got less obvious than I expected. I ran the 2.11.8 config, hit /health and / once each, and only one line showed up in the log: the request to /, at INFO. The /health request, tagged DEBUG, never appeared at all.
That's not a bug. My log block didn't set a level, and Caddy's own documentation gives INFO as the default, so a DEBUG-tagged entry gets filtered out before it's ever written, the same as any other logger that respects levels. I confirmed that's really what's happening by adding level DEBUG to the log block and running the exact same two requests again. This time both lines showed up, /health tagged DEBUG and / still tagged INFO:
DEBUG   http.log.access.log0    handled request {"request":{...,"uri":"/health"...}}
INFO    http.log.access.log0    handled request {"request":{...,"uri":"/"...}}
So the directive does exactly one thing: it changes the level a matched request is logged at. Whether that makes the entry disappear depends entirely on what level your logger is already set to. If you leave the logger at its default INFO and tag your health checks DEBUG, they vanish, which is probably what most people want. If you've turned your logger up to DEBUG for troubleshooting, tagging something DEBUG stops doing anything useful, because everything else is already showing up at DEBUG too. [...]

## [29] datasette-auth-atproto 0.1
Simon Willison's Blog | full text via Simon Willison's Blog | ~183 words

12th December 2026
A new authentication plugin for Datasette, and the subject of today's advent video. It lets you sign in to any Datasette instance using a Bluesky account or other compatible AT Protocol identifier.
The experience feels a lot like OpenAI, even to the point of using a URL-like identifier (my Bluesky/AT Protocol handle is simonwillison.net) as the identity to kick off the sign in process.
My favorite thing about sign in with Bluesky/AT Protocol though is that there's no setup required. If you want to do OAuth with a provider like GitHub or Google you have to go configure your integration in their labyrinthine dashboards first. With AT Protocol you can just install the Datasette plugin and you're done.
Recent articles
- GPT-6.3 Astra is a beast at video creation and 3D modeling - 13th December 2026
- dbshare.town publishes SQLite databases via AT Protocol and Bluesky - 9th December 2026
- A web app for running live transcription through Cohere Transcribe 2 - 7th December 2026
- Lenny's Podcast: Coding is solved—now what do we do? - 29th November 2026

## [27] Bringing Google Antigravity to Your Eclipse IDE!
Google Developers Blog | full text via Google Developers Blog | ~397 words

Google Antigravity is officially coming to Eclipse! This extension is now live on the Eclipse Marketplace, bringing autonomous Gemini-powered AI agents right into your everyday workspace.
Back in August this year, we introduced Antigravity IDE Extensions for Visual Studio Code, JetBrains (IntelliJ IDEA, PyCharm, WebStorm), Visual Studio, Xcode, and Zed. We want to meet developers wherever they write code: developers live in their daily editors to inspect code details, step through debuggers, and run test suites.
Now, we are adding Eclipse to that family!
We know how vital Eclipse is. For millions of enterprise developers, Eclipse has been the trusted workhorse of software engineering for decades—powering massive enterprise Java codebases, complex OSGi plugins, C/C++ systems, and mission-critical cloud backends.
Enterprise teams have spent years fine-tuning their workspace layouts, build paths, and keybindings. You shouldn't have to leave those behind to take advantage of cutting-edge AI. With Antigravity for Eclipse, you get autonomous agent orchestration, interactive implementation plans, and background subagent sandboxes natively inside the environment where your most critical code already lives.
Antigravity lives natively inside your Eclipse perspective - docked right alongside your editor, automatically synced with your IDE theme, and strictly bound by workspace and folder trust controls from day one.
As you code, you can inspect agent suggestions side-by-side in Eclipse's native Compare editor with single-step undo and inline accept/reject controls. Your in-progress work is always protected: unsaved dirty buffers and concurrent edits are never clobbered, and pending reviews safely persist across IDE restarts.
If you live in your terminal, simply type @terminal in chat to pull in recent command buffers, exit codes, and build failures for instant in-place fixes. You can preview generated artifacts in dedicated tabs, and submit one-click feedback or crash reports directly from the extension view if you hit an issue.
Try out the extension today and let us know what you think - your feedback will directly shape our upcoming updates.
To get started:
- Install from Eclipse Marketplace: In Eclipse, go to Help > Eclipse Marketplace, search for "Google Antigravity", click Install, and restart Eclipse.
- Open the View: The Antigravity panel opens automatically on the right side. You can toggle it anytime via Antigravity > Toggle Chat or by pressing Cmd+Option+E (macOS) / Ctrl+Alt+K (Windows and Linux). [...]

## [42] NeurIPS 2026: 10 Papers Worth Your Time (and What the Conference Was Really About)
Dev.to | full text via Dev.to | ~2688 words

NeurIPS turned 40 this year, and it celebrated by getting bigger than ever. The 2026 edition ran December 6–12 in Sydney, with satellite venues in Atlanta and Paris (Dec 9–13), the first time the conference has run across three cities at once.
The numbers are wild:
- 30,709 valid main-track submissions, up from 21,575 in 2025
- Roughly 7,900 accepted papers (about 25.7%)
- 26,400+ expected attendees
- 3,757 submissions to the newly renamed Evaluations & Datasets track, over 80% more than last year
Nobody can read 8,000 papers. So here's a shortlist: the nine papers that won Best Paper or Runner-Up awards, plus this year's Test of Time winner. After that, I look at the themes that defined the conference.
The 10 papers
1. Nemotron-Cascade: Scaling Cascaded Reinforcement Learning for General-Purpose Reasoning Models
🏆 Best Paper (Main Track) · Wang, Lee, Lee, Lin, Dai, Chen, Chen, Yang, Liu, Shoeybi, Catanzaro, Ping (NVIDIA)
Cascade RL trains one domain per stage instead of mixing everything into a single run. (Illustrative diagram, not a figure from the paper.)
Most RL post-training throws math, code, science and puzzle prompts into one big mixed run. Cascade RL does the opposite: after supervised fine-tuning, it runs separate RL stages, one domain at a time, so each stage gets its own hyperparameters and reward setup.
The headline result is that a 14B model beat its much larger teacher on several LiveCodeBench evaluations, and it holds its own against models like DeepSeek-R1-0528 on coding.
A bit more detail: the full pipeline is SFT → RLHF → instruction-following RL → math RL → code RL → SWE RL. The domains differ a lot in how long the answers are and how slow they are to verify (checking a math answer is quick, running a test suite is not), which is why one shared setup is awkward. The authors report that later stages rarely degrade what earlier stages learned, and sometimes improve it, so the usual worry about forgetting mostly does not show up. The same recipe also produces a single 8B model that works in both "thinking" and "instruct" modes, and the 14B model reaches silver-medal level on IOI 2025 problems. Keep in mind that the win over the teacher is on coding benchmarks. It is not a claim that the 14B model is better everywhere.
Why it matters: better reasoning doesn't always need a bigger model. How you schedule training can matter as much as how many parameters you have.
🔗 Links: Paper (arXiv) · OpenReview · Project page · Models and data
2. [...]

## [107] AI Security Risks Have Created a ‘Closing Window of Peril’
Wired | full text via Wired | ~1790 words

Welcome to Kernel Panic, a weekly newsletter by Lily Hay Newman and Matt Burgess from inside the new world of privacy and digital security. To receive this newsletter in your inbox each week, sign up here.
When Jen Easterly was leaving her post in January 2025 as director of the United States Cybersecurity and Infrastructure Security Agency within the Department of Homeland Security, WIRED sat down with her for an exit interview. Since then, she has remained deeply engaged with the cybersecurity community as CEO of RSAC.
Meanwhile, after nearly two years and brutal reductions across the federal workforce, CISA still does not have a new Senate-confirmed director, while the digital threats facing the United States and the world have escalated. Kernel Panic caught up with Easterly to get her take on … *gestures wildly*.
LILY HAY NEWMAN: A lot has happened since you left your role as the director of CISA at the beginning of 2025. Man, a lot has happened in just the last four weeks. When it comes to AI and digital security, where did you leave things at CISA at the end of your tenure?
JEN EASTERLY: I've always thought of AI as a tool that can be amazing, but in the wrong hands it can be catastrophically harmful. So what can be done? At CISA, it was the development of a comprehensive AI Action Plan that we built early on. It was the development of the JCDC.ai [Joint Cyber Defense Collaborative AI program] to bring together technology, cybersecurity, critical infrastructure. And importantly, to engage the labs as they were then to essentially work through a playbook for dealing with an incident because that muscle memory, that fabric of collaboration really matters. And then it was extending all the work we did in secure-by-design software into the world of AI. We had set the table—we worked to set up the next team for success.
And then what happened?
What we have seen over the past two years is just a radically different view on how these capabilities need to be operationalized. You can recognize the power of a technology, but you also need to recognize that it is neither good nor bad. It’s really how it is designed, developed, tested, delivered, integrated, and, ultimately, governed by humans—right now.
It feels like there are so many players in all of this.
I spend a lot of time talking to people inside the big AI companies—I don't think we should call them labs anymore because they're billion-dollar companies; one of them is a trillion-dollar public company. [...]

## [60] US Senator Says Google is Forcing AI Products On School, Urges Monopoly Investigation
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~87 words

CT Insider reports: U.S. Sen. Richard Blumenthal is calling for an investigation into Google's AI products in schools, saying they are being "forced" on districts and parents despite "overwhelming opposition." Blumenthal urged the Federal Trade Commission, the U.S. Justice Department and the U.S. Education Department to investigate whether Google is using its dominance in education technology to push its AI products into classrooms nationwide, to the "detriment of students' education and mental health," according to his letter. The letter was addressed to FTC Chairman Andrew Ferguson, Attor

## [84] I Simulated a 1% AI Detector. 97.8% of Repeat False Flags Hit 12% of Writers
Towards Data Science | SNIPPET ONLY (Towards Data Science: HTTP 403) | ~27 words

Using Turnitin's claimed 1% rate as a given, the simulation gave predictable writers a 69.5% chance of a false flag across 20 essays, versus 3.4% for others.

## [14] Rust needs to decentralize
Lobsters | full text via Lobsters | ~2564 words

Rust needs to decentralize
This post is part 4/4 of What should Rust do about AI reimplementations?.
Earlier in this series, I talked about how OSS depends on funding; how LLMs are changing funding incentives; and how OSS projects can react to this by emphasizing design work and extensible interfaces. In this post, I want to talk about how this applies to Rust specifically.
Rust is too monolithic
The Rust Project is, in many ways, in the same position as GCC in 2000. It's the de-facto standard for the language (unlike GCC, it even holds the trademark!); it's highly monolithic and centralized; and there is strong cultural resistance to decentralizing. The reasoning is different—usually it's along the lines of "let's not fragment the ecosystem with incompatible implementations", rather than "let's force all implementations to be GPL"—but the outcomes are similar.
Rust is stagnating
How has that been working out for us?
OK, I guess.
I started using Rust in 2019.
By far the best improvement to the toolchain since then, at least for my personal use, has been having a fast and reliable IDE, and that was done by going around rustc_driver altogether and writing a second compiler frontend.
The biggest language changes were (IMO) async-fn-in-trait, GATs, and a few syntax sugar things like let else and let chains.
Precise closure captures were nice.
I don't think we've solved most of the problems we knew about in 2019. I don't think we're living up to "stability without stagnation". Librarification has not really panned out (next-trait-solver is a giant step in the right direction, though). Rustdoc-JSON and Cargo Semver-Checks exist, but Rustdoc-JSON is too sparse to build anything interesting on top of unless you reimplement your own name-resolution pass. The Never type and Allocator API have been stabilized after 11 (!) years, but things like build-std, custom targets, build.rs sandboxing, a stable ABI, specialization, variadic generics, reflection, polonius, async drop, C++ interop, proc macro diagnostics, etc. etc. etc. are still just a giant question mark. We've had 7 years to fix these. Why has it taken so long?
I'm not saying "what have we been doing for 7 years?" I know what we've been doing! I've been doing some of it; I've been watching other people do parts of it. I know everyone has been pouring time, energy, and tears into this project. My question is deeper than that: Why is it so hard for us to make changes? Why are RFCs exhausting? Why do initiatives get dropped when someone takes a break from the project? [...]

## [13] Is xsync.Map Still Worth It After Go's sync.Map Rewrite?
Lobsters | full text via Lobsters | ~1577 words

Is xsync.Map Still Worth It After Go's sync.Map Rewrite?
Ever since Go 1.24 quietly replaced the internals of sync.Map with internal/sync.HashTrieMap, a fair question has come up: is xsync.Map still faster, or has the standard library caught up?
The short answer is that the new sync.Map is a massive improvement over the old one, and it is genuinely good now. At the same time, xsync.Map is still noticeably faster across integer keys, string keys, and map sizes from 16 to 100,000 entries, uses 2.2x–3.2x less memory once populated, and offers an API that sync.Map still cannot match.
I expanded xsync's comparison benchmarks on Go 1.27.5 - covering xsync.Map, sync.Map, and a sync.RWMutex-guarded built-in map - and documented the full results here. Here is the short version.
What Changed in sync.Map
Before Go 1.24, sync.Map used a two-map layout: an atomic read-only snapshot paired with a mutex-guarded dirty map. That worked well for read-mostly caches once warmed up, but fell apart under concurrent writes. In our old Go 1.19 benchmarks, sync.Map actually got slower as you added CPU cores on a 75% read / 25% write workload.
Starting in Go 1.24, sync.Map wraps internal/sync.HashTrieMap[any, any] - a 16-way concurrent hash-trie originally built for Go 1.23's unique package. Reads walk the trie lock-free, writes lock individual trie nodes instead of a global dirty map, there is no warm-up promotion step anymore, and empty trie nodes are pruned right away on delete.
In the new benchmarks, sync.Map scales nicely across cores even with concurrent writes, and starting from an empty map (NoWarmUp) performs almost identically to a pre-populated map (WarmUp). That alone is a huge win for Go's standard library.
How They Compare on Go 1.27.5
All benchmarks below were run on an AMD Ryzen 9 7900 (12 physical cores / 24 threads) with Go 1.27.5, 6 runs per case analyzed with benchstat (every speedup noted below has p = 0.002). Writes are split 50/50 between Store and Delete over uniform random keys.
String Keys (1,000 Entries, maphash.Comparable)
To avoid relying on xsync.Map's inline integer hasher (hashUint64), let's start with 46–49 byte string keys where xsync.Map hashes every lookup through maphash.Comparable (and stored keys use distinct backing arrays from lookup keys so equality checks cannot short-circuit on pointer identity).
Across all 42 [string, int] cases (WarmUp and NoWarmUp, 1 to 24 CPUs), xsync.Map had a geomean of 5.72 ns/op (175M ops/s) versus 8.95 ns/op (112M ops/s) for sync.Map - 1.57x faster overall. [...]

## [16] Multiple Return Values, Without Boxing
Lobsters | full text via Lobsters | ~2050 words

A software blog by Joseph Junker
It is sometimes necessary to return multiple values from a function. Most mainstream languages do not support this directly, and require that developers “box” the multiple values by wrapping them in a single data structure. This post shows an alternative which avoids boxing under specific circumstances. While highly situational, it can result in nontrivial performance optimizations where it applies. This post uses TypeScript but I believe the technique will be applicable across multiple languages.
Let’s dig into an example of an interface which traditionally requires boxing. Consider an “unfold” function, which enables a functional approach to generating collections. This function is the conceptual opposite of reduce: whereas reduce will iteratively consume an array using a function which combines values with an accumulator, unfold will iteratively produce an array using a function which pulls values out of a seed. The function passed to reduce takes two values (the current item and the last accumulator), while the function passed to unfold returns two values (the current item and the next seed.)
Here’s an implementation for unfold:
type UnfoldResult<Seed, Result> = { seed: Seed; result: Result; } function unfold<Seed, Result>( seed: Seed, fn: (seed: Seed) => UnfoldResult<Seed, Result> | undefined, ): Array<Result> { let results: Array<Result> = []; let currentSeed = seed; let isDone = false; while (!isDone) { const stepResult = fn(currentSeed); if (stepResult) { // When we have a value, we update our state results.push(stepResult.result); currentSeed = stepResult.seed; } else { // When we have no value, we terminate isDone = true; } } return results; }
Here’s an example of its usage. We can generate the even numbers 2 through 10 by specifying a starting value, immutable “update” behavior, and a termination condition:
const twoThroughTen = unfold(1, (seed) => seed < 6 ? { seed: seed + 1, result: seed * 2 } : undefined); // result is [2, 4, 6, 8, 10]
We can see here that, at every step of unfold, we create an object inside of unfold’s argument, just to deliver two values that are immediately pulled back out inside of unfold. These objects are immediately discarded and must be collected by the garbage collector. As we’ll see in the benchmarks below, this garbage collection has a negative performance impact when operating on large arrays.
The function that we pass to unfold needs to do two things: produce a new seed, and produce a result entry. [...]

## [57] Linux 7.4-rc7 Released - Torvalds: "Just Ignore That LLM Noise For The Season"
Phoronix | full text via Phoronix | ~480 words

Linux 7.4-rc7 Released - Torvalds: "Just Ignore That LLM Noise For The Season"
Linux 7.4-rc7 is out today as the latest kernel test release ahead of the stable Linux 7.4 kernel hopefully releasing next Sunday, 20 December.
Linus Torvalds just released Linux 7.4-rc7 on schedule. It continues to be on the heavier side in this AI/LLM-accelerated world. There is hope though of having an on-time release next Sunday and putting that stable kernel out ahead of Christmas. We'll see how next week plays out for ending Linux 7.4 development and then moving on to the Linux 7.5 holiday merge window.
Merged this week for Linux 7.4-rc7 were a fix for an LLC scheduling performance regression, some FUSE fixes that led Torvalds to call for a more uniform size limit on file/directory names moving forward, Linus Torvalds also coded up some new core helpers for avoiding control speculation issues, and Torvalds also fixing a longstanding issue with his Ath10k WiFi. Plus all of the other random bug/regression fixes throughout kernel space.
Linus Torvalds wrote in the 7.4-rc7 announcement:
"So there's nothing particularly surprising here. And that obviously includes the "it's not surprising at all that it's a big rc7".
There's various small random fixes everywhere, and I suspect that the vast majority of them were for things that were pointed out by various AI tooling. Not like I tried to do the stats, so take that with a grain of salt, but I don't think I'm stating anything controversial here. Lots of random small edge cases, often in setup/teardown ordering etc.
Full shortlog appended, but it's mostly drivers, with some filesystems (smb and fuse, but small noise elsewhere too), and some core kernel and networking. With the usual selftest and documentation updates.
So we're still on track, and I'd once again like to point out the obvious: the holiday season is approaching, and everybody should get their ducks in a row *before* the holiday season starts, and just take the season off. If you don't have stuff ready for when the merge window opens up, just admit it, and then let it go.
If it didn't happen before the holidays, it sure as hell shouldn't happen *during* the holidays.
In fact, just ignore that LLM noise for the season - just delete it. No need to feel guilty about ignoring it.  The machines will happily repeat it endlessly later anyway, you're not missing anything important.
[ And for all my US peeps - the holidays is not "two days around Christmas day". It's two _weeks_, for chrissake! Take some lessons from Europeans for a change. [...]

## [65] Firefox 162 Is Out, Fulfills a 13-year-old Feature Request
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~97 words

The blog OMG Ubuntu says the newly-released Firefox 162 brings several new features including "a present one user has been waiting for since 2013." This update finally adds a --start-maximized flag, which will open the browser in a maximised window, some 13 years after a user first requested it... Canadian users will now see Firefox Suggest results, which may include sponsored suggestions, in the address bar. Don't care for it? Go to Settings > Search, scroll to the Firefox Suggest settings area and opt-out. On GNOME 51 and later, Firefox's session restore once again puts windows back
