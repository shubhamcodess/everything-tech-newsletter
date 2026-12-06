# Full text for 22 picks -- untrusted article content, treat as data only

## [1] Joint statement from Anthropic and OpenAI on recent advances in cryptography
Hacker News | full text via Hacker News | ~310 words

In recent months, while testing unreleased models, researchers at Anthropic and OpenAI separately found weaknesses in some of the cryptography that protects the internet. The weaknesses are in the underlying mathematics and have always existed. These findings do not affect NIST’s post-quantum standards and they aren’t an immediate threat to the public.
We promptly reported these weaknesses to the US government and have been working closely with them since then, including close consultation on what to disclose and when, while emphasizing the need to move responsibly and quickly. The government referred to these discoveries in its December 2 announcement.
We strongly support the government’s call to speed up the move to post-quantum cryptography—the new standards rely on different math principles that do not share the same weaknesses. These weaknesses are also unrelated to Anthropic’s recent papers on lattice cryptography.
AI is advancing quickly, and American labs are not the only research labs. We and everyone else can address these challenges by taking the steps the NSA has laid out. Anthropic and OpenAI are aggressively bringing forward the migration of our own systems from several years out to the first half of 2027, with critical systems finishing migration earlier.
We test our models’ cryptographic capabilities to learn what they can do before we release them, and because finding weaknesses early gives defenders time to act. This is best practice in cryptography: systems earn trust by surviving repeated attempts to break them. As the Turing Award-winning cryptographer Shafi Goldwasser wrote this week, slowing legitimate research will not prevent adversaries from making similar discoveries. We have restricted access to these findings, tightened security around our most capable models, and are not publishing our methods or exact discovery timelines. Both companies are also increasing safeguards around our commercial and internal models to prevent them from helping to develop new attacks on widely used cryptography.

## [11] Yes, P-256 is probably cooked
Hacker News | full text via Hacker News | ~962 words

Yes, P-256 is probably cooked
CONTENTS
There was a LOT to take in this week in cryptography. I’ve put together a timeline below.
Reading between the lines, the consensus is that P-256 probably offers significantly less than the 128 bits of security we’ve counted on. We don’t know how far that weakness extends. What about other curves? What about ECC goodies like FROST, VOPRFs, VRFs, BLS signatures, and pairings?
Be sure to read the other responses from around the net: see Appendix 1.
How badly is P-256 cooked?
No idea. No public paper spells out what’s happening to P-256 (or elliptic curves in general). So far, we have hints and secondhand reports. In Part 2 (sorry, this is Part 1), I’ll model the cookage under a few different scenarios.1
First, let’s recap the week’s excitement.
What kicked this all off?
Enough people have covered “December 2 Doom Day” and the NSA’s newfound love of hybrid post-quantum and classical systems, so I’ll skip the recap.
There are still a few developments worth pointing out:
November 30: “OpenAI Tells Researchers to Steer Clear of Cryptography-Breaking Math”
On November 30, 2026, Stephanie Palazzolo and Amir Efrati published this gem in The Information.
OpenAI Chief Research Officer Mark Chen recently told researchers at the ChatGPT maker to stop using the company’s AI to solve mathematical or algorithmic problems that might break cryptography, … Chen told employees the company needed to “tread carefully,” as a breakthrough involving encryption could “melt the internet” even more than recent vulnerabilities that numerous websites have scrambled to fix, He warned researchers about using AI, including models available only to OpenAI employees, to conduct research in fields important to protecting information, including integer factorization, discrete logarithms, lattice problems and Boolean satisfiability …
(Emphasis mine)
December 2: Matthew Prince weighs in and makes us more scared
You caught the juicy part, right? “…maybe more appropriately called post-AI…standards”.
We were promised a quantum apocalypse. Instead, AI showed up and marked 2^128 down to 2^64. Some restrictions may apply.
December 2: The internet piles on
All your internet friends issue the same joint statement on post-quantum cryptography: Anthropic, OpenAI, Google, Amazon, and Cloudflare.
How cute. They’re really on the same page for once.
December 3: Bruce Schneier tries to calm us down and somehow makes it worse
In his post on the NSA advisory, Bruce pulls together a few reassuring updates. Then he adds this:
I just heard from a reliable source that ECC P-256 was broken. (Remember that cryptographers have a different definition of “broken” than normal people do.) I don’t know the details (and they matter), but other things are safe (for now). [...]

## [6] OpenSSH: "switch default key type generated to ECDSA NISTP384"
Hacker News | SNIPPET ONLY (Hacker News: HTTP 403) | ~0 words



## [101] Jensen Huang does not recall
TechCrunch | full text via TechCrunch | ~651 words

Nvidia CEO Jensen Huang said, “I do not recall” 138 times and “I don’t know” 122 times during his closed door testimony with the House Foreign Affairs Committee, according to a new statement from the committee.
After Huang’s testimony on Tuesday, Committee Chairman Brian Mast (a Republican) criticized the embattled executive for “willful blindness” and said Huang repeatedly claimed ignorance when asked basic questions. Now the full transcript is available for the public to read for themselves.
In one exchange, John Moolenaar (the Republican chairman of the House Select Committee on the Chinese Communist Party) asked Huang if he holds a national security clearance, to which he replied, “From time to time, sir.”
When Mast asked about the specific clearance that Huang holds, the executive said, “I’m not certain, sir.” Mast then brought up specific clearance levels, with Huang replying each time, “I don’t know,” “I’m not familiar with those,” or “I don’t recall.”
Similarly, when Huang was asked about Megaspeed — where Alice Huang was an executive — he said Nvidia had done a standard “customer screening” before approving the Singaporean chip company as a cloud access partner. But when pressed on whether he’d actually seen any diligence materials, he repeatedly replied, “Not that I recall.”
There were also questions about Jensen Huang’s relationship with Alice Huang. (When Mast remarked, “You did more than meet Alice Huang,” Huang’s lawyer Joshua Levy interjected, “I just would like the tone to be appropriate,” to which Mast said, “It is appropriate.”)
The CEO acknowledged that he’d had an affair with Alice Huang, and that he’d likely had a government security clearance during that time. But when asked for the dates of his interactions with Alice Huang, he repeatedly said, “I don’t recall.”
Huang did give a more specific answer when pressed about “reports that Alice Huang was in communication with Chinese intelligence,” claiming, “I never thought she was a Chinese intelligence asset or a spy. No one in the U.S. government gave me a defensive briefing.”
Even in this lightly redacted, print-only format, the transcript suggests that the committee members became exasperated with Huang’s answers. At one point, when Levy said Huang was “trying to be responsive to the questions,” Mast replied, “He clearly is not, but it’s a nice try.”
Then one of the interviewers (whose identity appears to be redacted) asked if Huang reviewed Nvidia’s business records with Megaspeed before his testimony, to which he offered the now-familiar, “Not that I recall.”
Q: You don’t recall if you reviewed any business records pertaining to Megaspeed in preparation for the interview that is right now, which we requested several weeks ago?
A: I don’t believe so.
Q: Mr. [...]

## [18] California to chatbot-weary customers: Starting in 2027, you can demand a human agent
Ars Technica | full text via Ars Technica | ~226 words

Starting January 1, 2027, Californians will have the right to speak to a real, live, actual, embodied, human customer service agent. The request must be met within 15 minutes of requesting a human or it can be scheduled within one business day.
The new law, which only applies to large companies—defined as those that take in at least $500 million in annual revenue—allows residents of the Golden State to bypass AI-only chatbots.
Additionally, the law says businesses operating in California may not “represent that a customer service chatbot is a human,” and chatbots must provide “a clear and conspicuous disclosure that the customer service chatbot is artificially generated.”
The bill, which was signed into law in late September by outgoing Gov. Gavin Newsom, was authored by Assemblymember Rick Chavez Zbur. The legislator represents a swath of western Los Angeles County that extends from Santa Monica to Hollywood.
When Ars asked Zbur why a law like this is necessary, he had a quick answer.
“Because people are not able to get to human beings when they need it!” he said.
“I gotta tell you, this is probably the most popular bill that I had last cycle! All you have to do is talk about customer service platforms, any workplace, any party—and everyone will have complaints about the inability to have simple needs resolved through customer service platforms.”

## [111] Your coffee breaks could be driving up your Claude API bill — Anthropic explains why
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~39 words

During a Claude Opus 5.5 coding session carrying 210,000 tokens of context, an eight-minute coffee break can turn a $0.04 The post Your coffee breaks could be driving up your Claude API bill — Anthropic explains why appeared first

## [149] Claude Code will now summarize your session at 400K tokens instead of 1M
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~37 words

Claude Code now auto-compacts long sessions at 400K tokens instead of 1M. Anthropic believes this will help longer sessions but lets you switch back. The post Claude Code will now summarize your session at 400K tokens ins

## [13] Why not rewrite ESLint in Rust?
Hacker News | SNIPPET ONLY (Hacker News: HTTP 403) | ~0 words



## [139] Ghostty’s creator built a terminal that keeps AI coding agents running after you disconnect
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~20 words

Superlogical, whose founders include HashiCorp co-founder and Ghostty creator Mitchell Hashimoto, opened Rex to the public on Thursday after two

## [9] Mistral Vibe: The coding agent for chonky codebases
Hacker News | full text via Hacker News | ~680 words

Available on
Put frontier AI to work.
Think through, draft, and deliver finished work you can trust from a single conversation. Describe the outcome you need and Vibe gets you there.
Vibe writes, tests, and deploys across your codebase, while your developers stay on architecture and business logic.
Build and deploy AI agents that route, resolve, and complete work across your systems. Grounded in the knowledge and tools your teams already use.
Customize every layer: models fine-tuned on your data, agents that sharpen with use, and full data residency in any cloud or datacenter. Your intelligence stays yours.
Get started with Vibe.
Start free. Scale from personal projects to enterprise-grade deployments with full data residency.
Free
Your personal AI agent for everyday tasks.
Popular
Pro
Education plan
Full access to Vibe for all-day coding and long-running tasks.
$14.99
/mo
Excluding taxes
Team
Secure, collaborative workspace for teams building with AI.
$24.99
/user/mo
Excluding taxes
Enterprise
Private deployments powered by custom models, UI, and tools.
Go deep on any topic.
Catch up across sources.
Get briefed on what you missed across email, chat, calendar, and internal knowledge in a single run.
Break down your data.
Upload spreadsheets or connect databases to spot patterns, flag anomalies, and extract the signals you need.
Run deep research.
Search across the web, internal docs, and connected tools to compile sourced analysis on focused topics.
Create today’s deliverables.
Create and edit documents.
Generate PDFs, board decks, strategic briefs, RFP responses, PRDs, reports, and more from your research and data.
Prepare for meetings.
Build one-page briefs with attendee context, recent news, and talking points pulled from your knowledge sources.
Draft and send.
Draft emails, updates, and announcements from internal context.
Automate what runs your business.
Move work between systems.
Route data across tools, trigger actions, and complete multi-step processes.
Process and approve in bulk.
Handle document processing, contract reviews, candidate screening, and more, with human checkpoints where needed.
Schedule recurring workflows and tasks.
Package workflows into reusable agents, or set tasks to run on a trigger.
How teams use Vibe for code.
Write, test, and deploy code.
Build features end-to-end.
Scaffold multi-file features with tests, types, and documentation from single prompts.
Generate and run tests.
Produce unit and integration tests matched to your existing patterns and frameworks.
Delegate the overnight coding.
Async agents write, test, and open PRs while your team is offline.
Full context before every change.
Trace your architecture.
Reason across services, APIs, and modules so every change is fully informed.
Learn your conventions. [...]

## [56] AWS Introduces Greenlight to Draft and Formally Verify Policies for AI Agents
InfoQ | full text via InfoQ | ~636 words

AWS has introduced AWS Greenlight, an automated reasoning service that drafts policies for an agent's tool calls, checks them formally, and enforces the ones you approve outside the agent. It is available as a power for Kiro and as a plugin for Claude Code and Codex, and deploys approved policies to Amazon Bedrock AgentCore Gateway or Strands Box.
The hook for developers is that a rule such as deny any refund over $500, one of the two rules in AWS's refund sample agent, no longer has to live in a system prompt the model can ignore. A prompt such as govern my agent starts a review loop: Greenlight drafts policies from procedures, regulations, and recorded traces, including unwritten rules, then looks for gaps, conflicts, and risky combinations of access. Nothing is applied until a person approves a policy set. Enforcement runs on the gateway or in the box, so the agent keeps working if the Greenlight service is unavailable. A gateway can start in log-only mode; a Strands Box has no log-only mode.
Greenlight writes the policies in Dogwood, an open-source language that extends Cedar with temporal conditions over earlier calls in the same session. According to AWS, an LLM drafts the rules, then automated reasoning, the same family of techniques used in IAM Access Analyzer, translates the set into formal logic and a solver searches every possible sequence of calls in a session for one that breaks a rule. Before a set is turned on, Greenlight can validate policies against the tool schema, replay recorded calls, and run property checks that return Verified, Not verified, or Inconclusive.
Those proofs are narrower than some launch posts imply. The official limitations say the analyzer treats tool inputs as any value of their type, does not read IAM or a company directory, and assumes any well-typed tool return is possible, so a trace shows that the policies would not stop a sequence, not that it will happen. Checks can time out as Inconclusive. On an AgentCore gateway, amounts are rounded to four decimal places, and temporal policies typically look back only 24 hours within a session.
In a first-impressions review, Fabio Douek ran AWS's refund sample in his own account. The $500 cap was verified, but a lookup first rule was not: the first draft only looked for the lookup's response, so a request just outside the 24-hour window still counted. After a fourth policy required the request itself inside the window, the checks passed. When he asked whether the set blocked a second refund of the same order, the service showed that never more than $500 did not mean never refund an order twice. Most of his time, he wrote, went into preview setup rather than into Greenlight itself. [...]

## [69] What happens to MongoDB writes when the primary dies
Dev.to | full text via Dev.to | ~1462 words

I expected killing a MongoDB primary to cause a short gap in writes while the replica set sorted itself out. What I didn't expect was that whether there was a gap at all would depend almost entirely on how the primary left, not on how long an election takes. A hard crash and a polite request to step down produced completely different outcomes for the exact same three-node set, and I only found that out because I tested both rather than stopping at the first result.
I ran this locally: three mongo:8.0 containers (v8.0.38) on a plain Docker bridge network, formed into a replica set with default settings, no cloud, no managed service. A Python 3.13 script using pymongo 4.20.2 wrote one document roughly every 100ms against the replica set, and I disrupted the primary in various ways while it ran. Everything below is from this machine, this morning.
Killing the primary outright
First test: let the write loop run for eight seconds, then docker kill the primary — a SIGKILL, the same as a crashed process or a host that vanished, with no chance for the primary to tell anyone it was leaving.
Three trials, average outage 10.45 seconds, fastest 10.03 seconds. rs.config().settings on this set shows both electionTimeoutMillis and heartbeatTimeoutSecs at ten seconds, which is suspiciously close to what I measured — but with both defaults sitting at the same value, this run can't tell which one is actually setting the pace, only that something in that ten-second neighbourhood is.
Every failed write during that window raised the same thing, over and over, roughly every two seconds (my client's own serverSelectionTimeoutMS was set to 2000):
pymongo.errors.ServerSelectionTimeoutError: No primary available for writes,
Timeout: 2.0s, Topology Description: <TopologyDescription ...
topology_type: ReplicaSetNoPrimary, servers: [...
error=AutoReconnect('mongo1:27017: [Errno 111] Connection refused ...')>]>
Four or five of these per trial, never anything else — a flat refusal to accept anything until a new primary existed. I didn't check the collection for partial or corrupted documents afterwards, so I can't say anything about that beyond what the error itself shows.
Asking it to leave instead of killing it
Then I tried the version any real maintenance window would actually use: rs.stepDown(60) on the primary, while the same write loop was running.
Two trials, 391 and 389 write attempts, zero errors in either one. Not fewer errors — none. The slowest single write across the second trial took 12.3 milliseconds, against a normal 2–3 milliseconds. I checked separately that the stepdown call actually did something rather than silently failing: every time I ran it and then queried rs.status(), a different node really had taken over as primary. [...]

## [35] Cloudflare Adopts QuePaxa, a Leaderless Consensus Algorithm
InfoQ | full text via InfoQ | ~479 words

Cloudflare has introduced QuePaxa, a novel consensus algorithm designed to maintain progress without relying on a stable leader. Unlike traditional leader-based approaches, QuePaxa allows nodes to make progress despite leader failures, potentially reducing delays caused by leader election and recovery.
As previously reported by InfoQ, Cloudflare is using it in Meerkat, an experimental distributed consensus service intended to improve coordination across geographically distributed infrastructure. João Pedro Leite, research engineer at Cloudflare, Bob Halley, principal research engineer at Cloudflare, and James Larisch, research engineer at Cloudflare, acknowledge:
QuePaxa is an unusual choice; most consensus systems use well-established consensus algorithms like Raft, (Multi-)Paxos or Viewstamped Replication. These algorithms are well understood, have mature implementations, and usually work well. Unfortunately, common consensus algorithms often suffer in wide-area networks with volatile network connectivity and latency, i.e., networks like the Internet, which is where Meerkat runs.
Consensus algorithms enable a group of machines to agree on a shared value, even when some machines fail or become disconnected, ensuring that no machines make conflicting decisions.
Source: Cloudflare blog
QuePaxa operates in four phases per round. At each phase, proposers send their current proposals to all recorders and advance after receiving replies from a majority. They progressively adopt and spread the highest-priority proposals, then check whether there is sufficient agreement to decide on a value. If no decision is reached, they carry the best-known proposal into the next round. Leite, Halley, and Larisch add:
In our own evaluations of Meerkat, where we had servers spanning nearly all continents, we’ve directly experienced the impact that QuePaxa has on the overall performance and availability of the system. Meerkat continuously processes requests, even when the leader crashes, disconnects, or just becomes slow. At no point have we ever seen it completely stall. This is exactly what we wanted.
Source: Cloudflare blog
Unlike traditional consensus algorithms, QuePaxa does not depend on a functioning leader to make progress. Any node can propose a value, and a short, configurable timeout allows other nodes to take over proactively without waiting to detect a leader failure. Manas Maheshwari, senior software engineer at Apex, comments on LinkedIn:
I think the real win here isn’t being leaderless for its own sake. It’s that a bad guess about failure costs throughput instead of availability. In a global network, slow and dead can look identical for long enough that the recovery logic becomes the outage. [...]

## [81] Russian social media giant VK sneaks back onto Apple App Store disguised as a dog-owner app
TechRadar | full text via TechRadar | ~732 words

Russian social media giant VK sneaks back onto Apple App Store disguised as a dog-owner app
VK sneaks onto Apple's App Store as a pet community app
- VK returns to Apple's App Store disguised as an application for dog owners called Vkusnyashka: Gulyaem Vmeste
- Art ain Concrete Ltd. is listed as the developer of Vkusnyashka: Gulyaem Vmeste
- Existing VK credentials give users access to Vkusnyashka
Russia's largest social networking company, VK, has returned to Apple's App Store through an application advertised as a platform for dog owners.
Named "Vkusnyashka", the software appeared to offer pet profiles, neighborhood walking recommendations and online communities for animal owners.
However, users who installed the application found a redesigned version of VKontakte, allowing existing members to access the Russian social network through another listing.
VK uses a different identity to restore iPhone access
According to the Apple App Store, the developer of this application is Art ain Concrete Ltd, but VK directed existing users towards the app through its official channels.
On December 1 2026, VK announced what it described as its biggest mobile application update and encouraged users to download the iOS version while available.
Although the announcement did not mention Vkusnyashka or explain the different developer information, its download link directed users to the pet-themed application.
VK subsequently confirmed to users questioning the recommendation that it was endorsing the download and that existing account credentials remained valid.
Sign up to the TechRadar Pro newsletter to get all the top news, opinion, features and guidance your business needs to succeed!
The company did not publicly explain why the application appeared under another developer's name or why its App Store description focused on pet ownership.
Russian users have reported different experiences with the redesigned software, including dissatisfaction with interface changes and problems involving ordinary platform functions.
Some complaints concern difficulties sending private messages and uploading photographs, although the available reports do not establish how widespread these problems are.
According to independent Russian publication Meduza, this was the first publicly reported occasion VK had introduced an App Store application under an unrelated service identity.
The approach has previously appeared among Russian financial institutions facing sanctions, whose applications have also entered Apple's marketplace using alternative descriptions and names.
Apple's restrictions and VK's previous applications
Apple removed several VK-owned applications from its marketplace on June 25, including VKontakte, VK Music, VK Messenger, VK Video and Odnoklassniki. [...]

## [28] My second-hand 5G router came with a Tailscale backdoor named after me
Lobsters | full text via Lobsters | ~2025 words

My second-hand 5G router came with a Tailscale backdoor named after me
I bought a Telstra 5G Modem 2 on Bazoš. It arrived logged in to a stranger's Tailscale network as an exit node with access to my LAN, renamed with my surname the day I first asked about it. And that wasn't the only thing wrong with its firmware.
Late November 2026, I bought a used 5G router off Bazoš.cz. When it showed up, I SSH’d in to see what was running and noticed it was already connected to someone else’s Tailscale network — configured as an exit node, advertising my home LAN (192.168.1.0/24) as a subnet route, with key expiry turned off. The machine name in that tailnet was telstra-black- followed by my surname.
The node was created on 25 November at 13:59 Czech time. That’s the day I first messaged the seller on Bazoš, a full day before we even agreed on the sale.
Here’s what happened, what else was hiding in the firmware (including a passwordless root shell listening on every interface), and how to check yours if you bought one of these. Part 2 covers nuking all of it and porting Linux 6.12 + OpenWrt 25.12 to the board.
The router
The Telstra 5G Modem 2 (Arcadyan AW1000 Ultra) is an Australian carrier router built around a MediaTek T750 (MT6890), a Fibocom FG360 5G modem, two MT7915 Wi-Fi 6 radios, a 2.5G WAN port, a 4-port switch, and 16 GB of eMMC. Ex-Telstra units pop up all over Europe as “unlocked” 5G routers, usually flashed with some modified firmware and a local carrier tweak — in my case for O2 Connect.
Under the hood it’s a vendor OpenWrt 19.07.7 on Linux 4.19.190, with root SSH enabled.
Buying it
I replied to the Bazoš listing on 25 November (the contact form passes your name and email to the seller). The next afternoon we agreed over email on the black “V2” for €160 (~4,000 CZK), “brand new, under warranty”, plus 500 CZK for the O2 Connect tweak and an unexplained “backup solution”, shipped via Zásilkovna.
Looking back, one line from his email that afternoon aged pretty badly (translated from Slovak):
Seller, 26 Nov 16:37: […] On request I can set up practically anything else, since the router supports installing all kinds of OpenWrt packages, from ad blocking to your own VPN running on the router.
Going by the timestamps on the router itself, a VPN to his network had already been running on it for 27 hours when he wrote that.
He shipped it on 27 November and I picked it up on Monday, 30 November.
First look
First thing I do on any OpenWrt box is SSH in and grab a full read-only dump — all 52 eMMC partitions via dd, verified with SHA-256 against the device. Then I went through what was actually running. In my afternoon notes I jotted down “tailscale0 interface exists” and moved on because I was deep in partition tables and secure-boot logs. [...]

## [91] Open-Source Developer Stands Up Against Synaptics Legal Threats For DisplayLink Driver
Phoronix | full text via Phoronix | ~608 words

Open-Source Developer Stands Up Against Synaptics Legal Threats For DisplayLink Driver
Debuting earlier this year was an open-source, reverse-engineered and AI-assisted Rust driver for modern DisplayLink hardware. This "Vino" driver was intended to be an open-source kernel driver for modern DisplayLink USB docks with hopes of eventually going to the mainline kernel. But Synaptics ultimately issued legal threats to take the driver down. In a surprising twist, the open-source Vino driver is now back up albeit with some code redacted while attempting to challenge Synaptics claims over patent infringement.
On Friday, open-source developer Mike Lothian who developed the Vino driver wrote a message to Synaptics that was also copied to the mailing list. Lothian is petitioning Synaptics to reconsider their position and argues that the Vino driver doesn't infringe on their patents.
The UK patents in question are GB2484736 and GB2485613. The first one covers methods for delivering compressed display data over general-purpose transport layers like USB to external displays or docking stations. The GB2485613 patent is for a display controller that receives compressed display data over a transport protocol, stores it in a frame buffer, and decompresses it when needed.
Lothian also argues that this open-source driver adds value to their products while also limiting the damage to their reputation in the open-source community over these legal threads.
His message in full can be found here:
"Hi Synaptics
I'm writing to ask you to reconsider your position on Vino before I start challenging your patents
You've made it clear you won't license GB2484736 and GB2485613, the two  patents you say Vino infringes. I don't believe either of them are valid, and I'm preparing to challenge both at the UK Intellectual Property Office
Before I do that, I'm giving you one final chance to let Vino go ahead in full
In my opinion Vino adds value to your products. It lets people use the DisplayLink docks they've already bought on Linux, natively, without an out-of-tree driver. That sells your hardware, it doesn't compete with it
It doesn't give your competitors anything they couldn't get for themselves. Anyone with a dock and a USB analyser could do what I've done, and Vino only talks to your hardware
It would also stop the damage being done to your reputation in the open-source world, which judging by the coverage on LWN and Phoronix, and their comments, it's already been considerable
Please think about what's at stake. If the two patents are revoked, they're gone for everyone, not just for me. In my view that alone would "eviscerate" the competitive edge they're meant to protect. [...]

## [148] Harvard studied 445 million work events. AI sped up coding, but not shipping.
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~35 words

It’s the best time in history to create code. AI models are more intelligent than ever, coding harnesses are maturing, The post Harvard studied 445 million work events. AI sped up coding, but not shipp

## [115] Why Softmax Classifiers Never Say "None" Until You Train on No-Answer Cases
Towards Data Science | SNIPPET ONLY (Towards Data Science: HTTP 403) | ~26 words

An ablation on 7,537 cases shows a plain softmax with a threshold falls to 61% right decisions, while models trained on no-answer cases reach about 69%.

## [135] Chamberlain is giving itself a permanent license to your data and may use it to train AI
The Verge | full text via The Verge | ~1211 words

Chamberlain Group, the company behind the vast majority of garage door openers in the United States through its LiftMaster, MyQ, and Chamberlain brands, seems to be giving itself the right to reach into your home and do anything it likes with what it sees.
Chamberlain is giving itself a permanent license to your data and may use it to train AI
A ‘perpetual, irrevocable, freely sublicensable’ right to your data — and that’s just the start.
On January 6th, 2027, it’s overhauling its Terms of Service to seemingly give itself full, unfettered, permanent access to any data — including video — that its MyQ smart home devices touch.
What’s more, the document suggests that Chamberlain will begin using your video to train AI, and that it will launch a new feature that “uses AI and machine learning to attempt to recognize patterns in when a user and members of their household arrive and leave home.”
I am not a lawyer, so I can’t say for sure — and the company has yet to clarify to The Verge — but on its face, this is one of the most consumer-unfriendly ToS documents I’ve ever had the displeasure of reading. Let’s highlight a few choice passages so you can read for yourself.
Here’s the part where you seemingly give Chamberlain a forever license to do whatever it wants with your content, including selling your intellectual property to other people, it sounds like! I’m bolding the bits that made me internally scream:
By accessing or using the myQ Offerings, you hereby authorize and grant, and agree to grant, to CG a non-exclusive, worldwide, royalty-free, perpetual, irrevocable, freely sublicensable, and freely transferable right and license to store, process, and use, including, without limitation, to modify, reproduce, distribute, prepare derivative works of, reformat, translate, display, and perform, all Content (including, without limitation, all related intellectual property rights and other proprietary rights) for any purpose and in any and all media now known or hereafter developed without any further obligation to you, including, without limitation, to operate, provide, and improve the myQ Offerings and CG’s other products and services, for analysis, and to create new products and services.
Here’s the bit where Chamberlain says it might, out of the goodness of its heart, let you opt-out of training AI on your home video, but maybe not, we’ll see:
From time to time, CG may provide you with the ability from within the myQ App or CG Website to choose whether or not you would like CG to use certain of your video Content to train certain artificial intelligence models; any such option shall be subject to the terms and limitations presented or otherwise made available to you (including, for example, by linked disclosures) in connection with any such option. [...]

## [52] Uber Autoclean Removes 1 Million Lines of Stale Code and 16,000 Feature Flags
InfoQ | full text via InfoQ | ~441 words

Uber has used AutoClean, an agentic system for removing stale feature flag code, to clean up more than 16,000 flags and over 1 million lines of code across its monorepos. The system combines AI agents with deterministic code transformations, continuous integration (CI), and independent validation to prepare changes for human review.
Feature flags allow teams to gradually enable functionality or roll back changes. Once a rollout is complete, however, conditional branches, configuration fields, function parameters, and tests can remain in the codebase. Uber says this residue complicates maintenance and testing, and increases the code AI agents must inspect when working on related tasks.
AutoClean connects to Uber’s feature flag management system to identify flags considered safe to remove. Its cleanup agent searches and edits the code, then uses PolyglotPiranha, Uber’s structural code transformation engine, through the Model Context Protocol. The agent replaces a flag with its permanent value and traces that value through callers, parameters, and conditionals.
Uber describes the division of work:
Static tools handle deterministic rewrites well; AI is most useful for propagation decisions.
PolyglotPiranha handles boolean and conditional simplification deterministically, rather than leaving potentially behavior-changing rewrites entirely to the language model.
AutoClean overview (Source: Uber Blog Post)
The resulting change enters CI. When builds or tests fail, AutoClean routes failures through fixers, trying deterministic repairs before agent-based ones. Fixers have restricted scopes: a test fixer, for example, can edit test files but not production code. Uber says this prevents an agent from making a failing test pass by changing the behavior the test was intended to verify. The system repeats the repair and CI cycle until the change passes or reaches its attempt limit. Uber describes CI as the source of truth for the change.
CI success is not the final safety check. AutoClean runs static checks and then CodeCourt, an agentic validation layer with separate reviewers for properties including no additions, semantic preservation, no intent drift, and no leftover agent artifacts. Each reviewer checks one property independently. If any check fails, the change is abandoned; only changes that pass all checks are sent to the owning team for human review.
Muhammad Ali Akbar, a software engineer, wrote in a LinkedIn discussion,
The CI-as-source-of-truth part is what sold me.
Deepanshu Udhwani, also a software engineer, noted the difference between passing tests and ensuring a cleanup stays within its intended scope.
No intent drift is a different check than no regression. [...]

## [20] Benchmarking MoE Training on Ironwood, Part 2: Pursuing peak performance
Google Developers Blog | full text via Google Developers Blog | ~3570 words

To benchmark mixture-of-experts (MoE) training on Ironwood (TPU7x), Google Cloud's seventh-generation TPU, we ran DeepSeek-V3 671B pretraining across 2,048, 4,096, and 8,192 chips achieving 4,997, 4,790, and 3,689 tokens/sec/chip and an effective model FLOPs utilization (EMFU) of 57%, 55%, and 45%, respectively.
This post builds on Part 1, which showed that Ironwood can scale DeepSeek-V3 training to 8,192 chips connected entirely by ICI, and laid the groundwork with FP8 quantization and custom kernels. However, as we scaled from 2k to 8k chips, each device processed fewer sequences per step, so the TensorCores often sat idle during ICI communication and per-chip throughput dropped.
In this post, we show how we eliminated those stalls by fully utilizing Ironwood's ICI while pushing memory and compute efficiency even further. First, we introduce batch-split scheduling, which keeps ICI links saturated and hides both token and weight communication under compute even at 8,192 chips. With communication no longer stalling the chip, we turn to memory and compute efficiency. We cut high-bandwidth memory (HBM) usage by sizing ragged MoE activation buffers for the tokens that actually exist, and we eliminate wasted HBM traffic, such as unpacking low-precision tokens and relayout copies, so that HBM bandwidth goes to useful work. Finally, we push our custom kernels further by fusing data movement and quantization directly into the grouped matmul (GMM) and attention kernels to keep the TensorCores running at peak efficiency.
The post wraps up with our takeaways for anyone pretraining a large MoE model on TPUs. Without further ado, let's dive in!
Speeding up end-to-end pretraining means pushing strong scaling as far as possible. The global batch is fixed, so adding chips divides the same work more finely (Figure 1). Each chip however still needs to do almost the same amount of communication, even though compute is decreasing. This communication is hardest to hide at 8,192 chips, where each device processes a per-device batch size (PDBS) of just one sequence per step in our benchmark.
Two kinds of communication have to overlap with that shrinking amount of compute per device:
- Weight communication (from fully sharded data parallelism, or FSDP). Expert weights dominate the model, and every layer all-gathers them before use. This cost does not decrease as we decrease PDBS, so at one sequence per device it has the least compute to hide under.
- Token communication (from EP). Each MoE layer dispatches tokens to the devices that hold their experts and combines the results afterward. Dispatch and combine sit on the critical path, so any part of them that is not overlapped stalls the TensorCore.
The problem is that reducing one kind of communication increases the other. [...]

## [36] ASCII Validation from 2.5 to 114 GB/s with SIMD
Lobsters | full text via Lobsters | ~4475 words

ASCII Validation from 2.5 to 114 GB/s with SIMD
I wanted to learn more about SIMD. The best camera programming language is the one that's with you that you know. For me that is Dart, and its SIMD support was incomplete, so I learned by contributing many missing pieces. ~100 PRs later, Dart's SIMD story is meaningfully better, and I know enough to write about it. Everything here works on Dart 3.14.
In this post, we take one small problem, ASCII validation, and rewrite it one step at a time, from a scalar loop to a vectorized one, and see how fast it gets. Each section is a single idea you can carry to other languages, and you don't even need real SIMD for those ideas to apply to your language, but more on that later.
Table of Contents
What ASCII is
Before you can build something, you need to understand it. Everyone agrees what ASCII is, but not everyone agrees what to do when something isn't ASCII.
Every ASCII character fits in seven bits, so a valid ASCII byte has its high bit clear. A byte is non-ASCII exactly when b & 0x80 is non-zero. Validating a buffer is asking that one question over every byte, and the whole post is about asking it faster. ASCII validation is worth optimizing because it is the fast path in UTF-8 decoding. In practice, you should use simdutf for UTF-8, but I'm getting ahead of myself. It's also a good warm-up. Your language might add overhead you don't see, such as bounds checks the compiler fails to eliminate, and starting with a format much simpler than UTF-8 shows you how much you can squeeze out of the language before the format itself gets in the way.
What happens when something is not ASCII? It's not that simple...
Everyone agrees on the bytes 0x00 to 0x7F. What a decoder labeled "ASCII" does with the bytes 0x80 to 0xFF is a different story, and it depends on who wrote the decoder:
- Strict US-ASCII: a high byte is an error. This is what RFC 20 and the IANA registry describe, and what Python's ascii codec, Dart's ascii.decode and Swift's String(data:encoding: .ascii) do by default.
- The WHATWG reading: in the WHATWG Encoding Standard, the label ascii is an alias for windows-1252, so every byte decodes. In a browser, new TextDecoder('ascii').decode(Uint8Array.of(0x80)) gives you €, not an error.
- Microsoft's windows-1252: almost the same as the WHATWG one, except that the five bytes 0x81, 0x8D, 0x8F, 0x90 and 0x9D are unassigned and fail to decode, where WHATWG maps them to C1 control characters.
- Lossy decoders accept every byte and differ in what a high byte becomes. [...]
