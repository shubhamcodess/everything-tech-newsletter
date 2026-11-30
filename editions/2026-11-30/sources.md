# Full text for 24 picks -- untrusted article content, treat as data only

## [7] Nearly 2B credentials exposed in a publicly accessible database
Hacker News | full text via Hacker News | ~1780 words

Nearly 2 billion credentials exposed in a publicly accessible database
What the exposed database contained
I recently discovered a publicly exposed database that was neither password-protected nor encrypted. It contained approximately 2 billion credentials, including email addresses, login names, passwords, and more. In a limited sample of the records I reviewed, I observed logs that may contain saved application credentials, browser passwords, cookies, session tokens, authentication artifacts, device information, and other application identifiers.
In volume and scope, this is the largest collection of credentials I have discovered in my years as a security researcher, and it reinforces the growing threat that malware poses globally. This 2 billion record dataset is more than 13 times the size of a previous exposure of 149 million logins and passwords I reported earlier this year. That dataset was mostly limited to usernames, passwords, and login URLs. This one goes further, with session tokens, cookies, and device data that give attackers more ways in than a password alone.
The database contained 8,471 folders with credentials and account information in plaintext. Some documents were segmented by country and included abbreviations in the file names, such as US, UK, FR, DE, ES, and MX. An estimated 400,000 documents appeared to come from more advanced malware that created separate folders for individual victims. These included folders named applications, cookies, edge, important files, and operating systems, as well as .txt documents labeled system, process, clipboard, brute force, passwords, and more. Together, these could provide a detailed profile of each victim and their devices and accounts, revealing a much wider range of potential attack paths beyond those available through username, login URL, and password data alone.
I also observed thousands of Tor .onion addresses associated with account names and passwords. The Tor .onion services are generally categorized as part of the dark web, and these credentials could potentially provide access to private forums, marketplaces, communication platforms, or other hidden services. While .onion accounts alone do not imply criminal or malicious activity, it is estimated that as much as 60% of dark web sites host illegal material and illicit activities. This is the first time I have seen a large number of dark web accounts in breached credentials. It should be noted that legitimate organizations, journalists, whistleblower platforms, and news organizations also operate .onion services to provide anonymity and bypass censorship.
The database contained no information identifying who owned or managed the exposed records. [...]

## [1] Why I can't sell you a €1 email inbox
Hacker News | SNIPPET ONLY (Hacker News: HTTP 403) | ~0 words



## [2] Google Antigravity ACP using "custom-agent" consumes 4x quota per token
Hacker News | SNIPPET ONLY (Hacker News: HTTP 403) | ~0 words



## [4] If you want failover to work well, use it often
Hacker News | full text via Hacker News | ~815 words

There is an old saying about backups: “Your backups are only as good as the last time you restored them.” The same applies to failover.
If you don’t use it frequently enough, it might not work when you need it to.
Warm Standby Might Look Ready, But Is It?
#
Let’s imagine you've got a warm standby environment.
The application is running, the infrastructure is provisioned, and health checks are passing. Everything looks ready for traffic, right?
Maybe, maybe not.
When you start an environment, the application establishes connections to dependencies like databases and caches. Everything works fine at startup, but what happens when that environment sits idle for months?
If you use persistent database connections without appropriate idle timeouts or maximum connection lifetimes, those connections could become stale without your application realizing it.
When a system is idle, dependencies can change, firewall rules can be modified, and credentials can expire without you knowing. Health checks might show the system is working fine, but unless they exercise the same dependencies, network paths, and credentials as real traffic, they might miss important problems.
So when you finally move production traffic to that environment, you might discover problems that have been sitting there for a long time, undetected. It’s never a great feeling finding these problems during an outage.
Active-Active Isn’t a Silver Bullet
#
The easy answer might be to run active-active. Yes, having both environments process traffic avoids most of the scenarios I mentioned in passive environments.
But distributing your traffic across 2 or more environments doesn’t instantly solve all challenges.
During normal operations, your traffic is distributed across multiple environments, and everything seems great. But what happens when traffic grows? Maybe each environment handles its share just fine, but when you fail over, the remaining environment suddenly needs to handle significantly more traffic. Can it actually handle that volume?
You might have planned for this capacity, but having a plan and having it execute in production are two different things. I usually see this with teams running three or more environments. Their normal failover takes them down to two, but sometimes they unexpectedly need to run on just one. And that remaining environment might not be capable of handling the full volume.
Make Failover Part of Normal Operations
#
These challenges become easier to identify and address when you incorporate failover into normal operations. One effective way to do this is to use failover when you make changes.
Software is constantly changing; you’ve always got a new release coming down the pipeline. [...]

## [5] Four federal cases trace $974M in Nvidia chips and servers to China
Hacker News | full text via Hacker News | ~1322 words

Four federal cases filed in the past year describe the same route for Nvidia's banned chips. A shell company buys the hardware. Forged papers hide its true buyer. The boxes pass through a port in Southeast Asia before they land in China.
The Export Control Reform Act already binds any firm that resells Nvidia's restricted chips. A violation carries up to 20 years in prison, plus separate smuggling and money laundering counts1357. Prosecutors have charged eleven people under those counts since November 2025, naming roughly $974 million in diverted chips and servers.
A California reseller's name joined the list on Oct. 1, 2026, the newest case so far7. Prosecutors opened the oldest one against a Tampa company that posed as a real estate office1.
Four Cases, One Playbook
Each case follows three steps. A front company buys the chips under a legal-sounding name. Paperwork names a buyer who skips the hardware entirely. A broker in Southeast Asia reroutes the boxes to China.
Janford Realtor LLC carried a real estate name, but it moved Nvidia chips instead of listings. Hon Ning Ho and Cham Li ran it from Tampa, Florida, and collected $3.89 million in wire transfers from China1. The ring exported 400 Nvidia A100 chips through Malaysia and Thailand. Agents then stopped a second shipment of 50 H200 chips.
John A. Eisenberg leads the Justice Department's national security division. He called the Tampa case "a deliberate and deceptive effort to transship controlled Nvidia GPUs to China by falsifying paperwork, creating fake contracts and misleading U.S. authorities"2.
Hao Global LLC worked the same way out of Missouri City, Texas. Alan Hao Hsu bought Nvidia H100 and H200 chips from a North Carolina supplier, then shipped them overseas labeled as "adapter modules" and "computer servers"4. The scheme moved $160 million in chips before agents caught it3.
Nicholas J. Ganjei, the U.S. attorney for the Southern District of Texas, spoke about the company at a news conference. "Hao Global was a shell company that had virtually no assets or resources," he said.
Supermicro's case moved at a bigger scale. Wally Liaw, Steven Chang and Willy Sun sold $2.5 billion worth of servers to a pass-through firm in Southeast Asia. That firm then forwarded $510 million of that hardware, carrying restricted B200 and H200 chips, on to China56.
Greg Lui's company, Earthmade Computer, shipped servers from Los Angeles to Kuala Lumpur, then on to China. Prosecutors put the scheme's full value at $300 million, with $176 million of that moving through wire payments7.
The Prosecutors' Case
Two men have already admitted guilt. Hsu pleaded guilty in October 20254. On Oct. 30, 2026, the court reset Hsu's sentencing to May 26, 202711. [...]

## [6] TrojanMaxxing: One-shotting VLM backdoors with weight-space programming
Hacker News | full text via Hacker News | ~366 words

Computer Science > Cryptography and Security
  [Submitted on 20 Nov 2026]
Title:TrojanMaxxing: One-shotting VLM Backdoors with Weight-Space Programming
View PDF HTML (experimental)
            Abstract:Recent work shows that large language models (LLMs) can reason directly about the weights of other neural networks. Given only a natural-language objective, an LLM can inspect a model's weights, understand what they compute, and edit them directly without gradient-based optimization. This capability, termed weight-space programming (WSP), has been used to improve model performance on math reasoning, medical QA and other benchmarks. We propose TrojanMaxxing, a novel strategy to backdoor vision-language models (VLMs), by reframing it as a WSP task. We use Claude Opus 5.5 and Mythos 5.2 agents to backdoor VLMs without any optimization or training methods. The agents inspect the model weights, apply targeted edits, and co-design an imperceptible visual trigger that activates the backdoor. We then study the agents' strategies and present a thorough evaluation of the trojaned models on various benchmark datasets. TrojanMaxxing achieves attack success rates of 93%-100% on content moderation and 78%-100% on OCR while maintaining clean accuracy. Perhaps most consequentially, we show that injecting backdoors in a training-free manner is possible by simply, "asking an agent to do it".
    
Additional Features
Current browse context:
cs.CR
References & Citations
    
    Loading...
Bibliographic and Citation Tools
            Bibliographic Explorer (What is the Explorer?)
          
            Connected Papers (What is Connected Papers?)
          
            Litmaps (What is Litmaps?)
          
            scite Smart Citations (What are Smart Citations?)
          
Code, Data and Media Associated with this Article
            alphaXiv (What is alphaXiv?)
          
            CatalyzeX Code Finder for Papers (What is CatalyzeX?)
          
            DagsHub (What is DagsHub?)
          
            Gotit.pub (What is GotitPub?)
          
            Hugging Face (What is Huggingface?)
          
            ScienceCast (What is ScienceCast?)
          
Demos
Recommenders and Search Tools
              Influence Flower (What are Influence Flowers?)
            
              CORE Recommender (What is CORE?)
            
arXivLabs: experimental projects with community collaborators
arXivLabs is a framework that allows collaborators to develop and share new arXiv features directly on our website.
Both individuals and organizations that work with arXivLabs have embraced and accepted our values of openness, community, excellence, and user data privacy. arXiv is committed to these values and only works with partners that adhere to them. [...]

## [64] RuneScape breached, dev says change your password ASAP
The Verge | full text via The Verge | ~186 words

RuneScape and Old School RuneScape went offline Saturday after developer Jagex detected unauthorized access to its systems. It later confirmed a breach that exposed millions of player email addresses and potentially hashed passwords and authenticator information.
RuneScape breached, dev says change your password ASAP
Hackers may have accessed the email addresses, hashed passwords, and authenticator tokens of millions of RuneScape players.
Service has been restored, and Jagex is recommending that all players immediately change their passwords. While it’s very difficult to decrypt a hashed password, it’s best to take precautions. Jagex also said that if you were using an authenticator app for two-factor it has been temporarily disabled, and you’ll need to use email authentication to sign in. Users can set up their preferred method again once logged in.
The company says that no “game information, payment details or other sensitive data has been exposed.” Still, it encouraged players to remain vigilant against phishing scams and has pledged to “Make Good for the time lost.” What that means exactly isn’t clear at the moment, but Jagex says it’ll “have more info for you later this week.”

## [55] Jensen Huang scheduled to testify before Congress this week
The Verge | full text via The Verge | ~194 words

Nvidia’s on-again, off-again CEO is scheduled to testify before both houses of Congress this week. Nvidia General Counsel Tim Teter will also face questioning from members of select House committees in a closed-door session on Wednesday.
Jensen Huang scheduled to testify before Congress this week
Huang will testify behind closed doors Tuesday before facing a public Senate hearing on Thursday
On Tuesday, members of three different House committees, including the intelligence and foreign affairs committees, will sit Huang down for a private session. He is expected to face intense questioning bout his relationship with Alice Huang, a suspected Chinese spy, and the company’s sale of chips to intermediaries who may have been smuggling them to China. On Thursday, Huang will then have to face the Senate Banking Committee in a public hearing.
Lawmakers on either side of the aisle are unlikely to let the issue drop after this week. House Democrats and Senate Minority Leader Chuck Schumer have made it clear that they’re not inclined to let Jensen Huang off the hook. But even Republicans have expressed skepticism about Huang’s return as Nvidia CEO and President Trump’s alleged pressure campaign to have him reinstated.

## [73] Three AI agents share one IAM role. Which one ran up the bill?
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~29 words

Since April, AWS has been able to charge Bedrock inference to an IAM user or role, so Cost Explorer can The post Three AI agents share one IAM role.

## [76] Why giving AI agents more data can actually make them less reliable
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~24 words

There’s a common assumption in agent design: If the model can read everything, give it everything. Load the wiki, the The post Why giv

## [62] Linux Overhauls Documentation For Reporting Kernel Security Bugs
Phoronix | SNIPPET ONLY (Phoronix: HTTP 403) | ~24 words

Merged minutes ago ahead of the Linux 7.4-rc5 release due out later today is an overhaul to the documentation on reporting kernel security bugs...

## [14] A decades-old bug in Knuth's long division
Lobsters | full text via Lobsters | ~5905 words

A long division story
How I received a theorem in Knuth's "The Art of Computer Programming" after finding a decades-old bug in Algorithm D (+ a "bug" in llvm)
I was implementing Algorithm D, the well-known long division algorithm from Knuth's "The Art of Computer Programming", and I stumbled upon an issue that I couldn't let go. The correctness of the algorithm relied on Theorem B, and its proof bugged me. It felt unnatural, it took a very convoluted path to proving a simple statement, and it isolated a special case which was not a corner case and that seemed unrelated to the problem at hand. There was something odd about it, so I tried to prove the theorem myself, and I failed. However, the failure handed me a counterexample to Algorithm D that had passed as correct for decades, and with it a theorem on the correctness of the algorithm carrying my name.
In this post I'll give some background, then cover long division from scratch for those who want it, share my thoughts on how the bug came to be and how it stayed hidden so long, and finish with a preview of more modern ways to implement long division. In the process of writing this blog I also found a "bug" in this algorithm's implementation in llvm, and I will expand on that too. If you're only interested in the bug you can jump directly to The bug.
Contents
How I got here
Preparing for an interview, I decided to do a small project: build a little library for arithmetic over prime fields. This meant fixed-size multiprecision integers, arithmetic operations, some field operations, constant-time, constant memory access, all in all a starting point for modern cryptographic protocols.
As I worked on implementing it, the process turned into a game with one rule: avoid division at all costs. You can get almost all the way there, and to the best of my knowledge cryptographic libraries never execute the division instruction at runtime. Whenever a divide is needed, it is generally substituted by a multiplication followed by a bit of shuffling.1
Why do we go so far out of our way to avoid division? Well, multiplication is very simple, in fact it can be thought of as an axiom of the natural numbers. Division is far more complicated. Firstly, it's not everywhere defined: we can't divide by zero. But we can't divide 5 by 2 either! What we actually have is "division with remainder", a more complicated operation which returns two answers: the quotient and the remainder, the smallest non-negative difference between the dividend and a multiple of the divisor. The issue hides in what "smallest" exactly means, why we choose this particular definition, and why the notion of size enters the picture at all. One may choose differently, say zero-centred remainders. [...]

## [8] Borland's DOS compilers, rebuilt from their own binaries
Hacker News | SNIPPET ONLY (Hacker News: HTTP 403) | ~0 words



## [43] Node can finally mask WebSocket frames without a native addon
Dev.to | full text via Dev.to | ~2075 words

I was going through the Node.js 26 changelog because 26.x went into long-term support at the end of October, and the usual one-line "what's new" summaries never go past the headline items. Buried in the 26.12.0 entry, filed as a plain SEMVER-MINOR line with no explanation, were two new functions on node:http: websocketMask() and websocketUnmask(). I hadn't heard of either, so I pulled them apart over an afternoon.
What they do is narrow: XOR a buffer against a repeating 4-byte key, either in place or into a separate output buffer. That is exactly the masking operation the WebSocket protocol requires every client to apply before sending a frame, and every server to undo on the way in (RFC 6455, section 5.3). Until this release, doing that fast in Node meant installing bufferutil, an optional native addon for the ws package. Without it installed, ws quietly falls back to a plain JavaScript loop and never tells you it happened - I wanted to know what that fallback actually costs.
What ws did before this landed
I pinned ws to version 8.18.0 for this comparison without checking whether that was still current - it wasn't, and what I found when I did check is the best part of this post, further down. 8.18.0 ships its own masking loop in lib/buffer-util.js:
function _mask(source, mask, output, offset, length) {
  for (let i = 0; i < length; i++) {
    output[offset + i] = source[i] ^ mask[i & 3];
  }
}
Interestingly, ws doesn't always prefer the native addon even when it's installed. It only reaches for bufferutil above a size it has picked itself: 48 bytes for masking, 32 for unmasking. Below that it runs the loop above regardless, on the assumption that crossing into native code costs more than the loop saves at that size.
Measuring the builtin against that loop
I ran both functions side by side inside node:26-slim (26.13.1, the current LTS point release), across payload sizes from 16 bytes to 1MB. Each size was warmed up with 5,000 throwaway calls per side before timing - the first draft of this benchmark skipped that and got a noisy, inflated number for the very first size it measured, which is a mistake I should have caught sooner than I did. The script then ran as three separate processes, and the table below shows the median of those three runs for masking:
Unmasking follows the same shape as masking, just with its crossover sitting a size band higher than masking's:
Getting that unmask column right took a second pass: an earlier draft of the script passed half the iteration count into the unmask timing loop but still divided by the full count afterwards, which quietly halved every unmask figure I first had. [...]

## [70] AI Generated, Reverse Engineered NVDRIVER v0.1 Released With Lofty Goals
Phoronix | SNIPPET ONLY (Phoronix: HTTP 403) | ~94 words

In addition to the official NVIDIA Linux graphics driver stack that is with modern open-source kernel modules and the rest of the stack proprietary, the upstream but featured limited Nouveau kernel driver, and the in-development but not yet complete Rust-written Nova driver, there is now yet another NVIDIA Linux driver option... NVDRIVER is reverse engineered with the help of AI and Rust-based while promising great performance -- in some cases even better than the official NVIDIA driver -- and drop-in compatibility with NVIDIA user-space libraries and also supporting the very latest GPUs all t

## [85] SquashFS Seeing A Lot Of Patch Activity To Deal With AI Nuisances
Phoronix | SNIPPET ONLY (Phoronix: HTTP 403) | ~38 words

No area of the Linux kernel is immune these days from seeing bug reports and patches driven by AI/LLMs. One of the latest areas seeing a lot of patches flowing out has been the SquashFS read-only file-system code...

## [72] Rocket, an Indian rival to Lovable and Replit, is shutting down
TechCrunch | full text via TechCrunch | ~690 words

Rocket, an Indian AI startup that sought to compete with the likes of Lovable and Replit in the vibe-coding tools market, is shutting down by the end of December, the company has informed its users.
In a notice emailed to its users, Rocket said it would shut down on December 31 and urged them to download their code and data before that date. The startup has also begun displaying the shutdown date on its website when users attempt to purchase a plan and has stopped accepting new purchases.
A Rocket spokesperson told TechCrunch that the decision to wind down came after investors canceled a planned funding round following a serious medical condition suffered by co-founder and CEO Vishal Virani in late September. The startup had “only a couple of months of runway left” at the time, the spokesperson said.
Founded in 2021 as DhiWise, Gujarat-based Rocket attracted attention last year after pivoting from its earlier model and launching its vibe-coding platform in beta in June. Three months later, it raised $15 million in a seed round led by Salesforce Ventures, with participation from Accel and Together Fund.
At the time of its seed funding announcement, Rocket co-founder and CEO Vishal Virani told TechCrunch that the startup had surpassed 400,000 users and reached $4.5 million in annual recurring revenue. The startup, he said, was targeting $20 million to $25 million in annual recurring revenue by the end of 2025 and $60 million to $70 million within a year. Earlier this year, Rocket also expanded its platform to generate consulting-style reports, offering subscriptions starting at $25 a month.
Last week, Indian outlet Moneycontrol reported that Rocket’s efforts to raise fresh funding had fallen through after financial due diligence reportedly uncovered discrepancies in its revenue figures, marketing spending, and vendor payments.
Rocket had been seeking $40 million to $50 million in fresh funding at a valuation of around $500 million and had presented prospective investors with annual recurring revenue of about $60 million, the outlet reported. However, the due diligence reportedly put that figure in the single-digit millions. Rocket, though, disputed the reported discrepancies at the time, maintaining that its revenue figures were consistent. The startup also said the due diligence process remained incomplete because of Virani’s health issues and that the funding round had been postponed.
The Rocket spokesperson told TechCrunch EY had been appointed to conduct financial due diligence for the proposed funding round, while a law firm had completed legal due diligence with no adverse findings.
Virani suffered “a nearly fatal medical event” in late September and “was diagnosed with a critical heart ailment,” the spokesperson said. [...]

## [48] India’s Astrobase raises $75M to build SpaceX-style reusable rockets
TechCrunch | full text via TechCrunch | ~791 words

Indian space startup Astrobase has raised $75 million in fresh funding as it plans to develop reusable rockets powered by the same advanced engine architecture as Elon Musk’s SpaceX.
The all-equity Series A round was led by Peak XV Partners, the venture capital firm spun out of Sequoia Capital, with participation from the Abu Dhabi Investment Authority’s subsidiary, as well as Indian investors including Stargazer Fund and All In Capital. With this funding, the two-year-old startup has raised $84 million in total equity capital.
Astrobase did not disclose its valuation, but a person familiar with the matter told TechCrunch that the round valued the company at close to half a billion dollars after the investment.
Founded in 2024 by Indian crypto exchange CoinDCX co-founder Neeraj Khandelwal (pictured above, left) and former Indian Space Research Organisation (ISRO) rocket propulsion scientist Devakumar Thammisetty (pictured above, right), Astrobase is developing medium-lift reusable rockets to carry satellites and other payloads into orbit. The Bengaluru-based startup, targeting its first orbital launch in early 2029, has secured a 10-acre site for a new manufacturing facility near the city’s airport and is expanding its rocket engine testing infrastructure across a 360-acre site in the southern Indian state of Andhra Pradesh.
Astrobase is developing what it calls Everest, an 800-kilonewton cryogenic rocket engine powered by liquid oxygen and methane that uses full-flow staged combustion, a complex propulsion technology also used in SpaceX’s Raptor engines. The design routes both propellants through separate preburners and turbines before combustion, potentially improving efficiency and durability — critical factors for rockets intended to fly repeatedly. Astrobase says about 80% of its engine is 3D-printed, with most components manufactured in-house.
The startup has tested individual engine components and major subassemblies but has yet to complete a full-scale integrated engine hot-fire test.
“We are in the middle of the campaign,” Khandelwal told TechCrunch. He added that the milestone could be achieved in the coming months, but cautioned that failures are common in rocket development.
Astrobase’s first rocket is designed to carry up to eight metric tons of payload into low Earth orbit in an expendable configuration, or three metric tons when its first stage is recovered for reuse. The startup plans to build the rocket primarily from stainless steel, a material also used in SpaceX’s much larger Starship, rather than the aluminum-lithium alloy used in Falcon 9. For more context, SpaceX’s Falcon 9 can carry as much as 22.8 metric tons to low Earth orbit in its expendable configuration. [...]

## [20] Pinecone Introduces Open Source Vector Search Extension for PostgreSQL
InfoQ | full text via InfoQ | ~514 words

Pinecone has announced pg_pinecone, an open source PostgreSQL extension that adds vector search to existing pgvector columns without requiring a Pinecone account. Its native engine uses an IVF index with RaBitQ quantization and applies filters during search rather than after candidate retrieval, addressing a limitation of pgvector's HNSW approach for selective queries.
Known primarily for its managed vector database for AI applications, Pinecone says that filters are applied during search, avoiding the need to retrieve a larger set of candidates before filtering. The extension runs entirely within the local PostgreSQL database. Harshita Daddala, staff product manager at Pinecone, and Anthony Mahanna, software engineer at Pinecone, explain how the new extension works:
It indexes the vector columns you already have. Rather than a graph, its index stores a compact summary of each vector, so search stays fast on a small memory footprint and indexes build quickly. It applies the filter during search, not after, so a narrow scope still returns a full set of results.
Source: Pinecone blog
Unlike graph-based indexes designed for static, high-QPS workloads, pg_pinecone's native engine uses IVF to cluster similar vectors and RaBitQ to compress them to roughly one bit per dimension, plus correction values. This approach allows searches to read contiguous memory pages rather than traverse graph nodes. Traditional pg_vector applies filters after retrieving nearest neighbors, meaning highly selective filters can discard most results, returning fewer rows than requested or requiring additional scans that increase latency and may reduce accuracy. Daddala and Mahanna add:
The native engine filters during the search, and picks its strategy based on selectivity. It stores the value of one filter column next to each row’s RaBitQ code and, at build time, counts how many rows carry each value (...) With 10% of rows matching, the native engine uses single-stage filtering and reaches 1.000 recall in 12.3 ms. HNSW with iterative scans reaches 0.920 recall at best, in 5.9 ms.
Adam Hevenor, CEO and founder of hev min, comments:
Filtering during search without leaving Postgres is a useful combination.
In benchmarks using one million 768-dimensional vectors, Pinecone reports a 136 MB index, compared with 2 GB for pgvector HNSW using half-precision vectors. The extension also supports existing pgvector indexes and an optional remote engine that offloads search to Pinecone's managed service without requiring changes to SQL queries. Khalid Alhabibie comments:
The tenant filtering part is interesting. I'd be curious to see how recall and query latency behave when tenant sizes vary a lot. That's where benchmarks can get tricky. [...]

## [58] Microsoft Deprecates Its Telnet App in Windows
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~96 words

Microsoft has announced the deprecation of telnet.exe, its telnet client in Windows, reports BetaNews. They report that Microsoft will stop any active development on the decades-old tool, and it will be completely removed from future releases of Windows, along with the Family Safety app and MTP over Bluetooth. [Microsoft] has not said a great deal about the timeline for the complete removal of the Telnet Client app from Windows — which is an optional tool in the first place, and not installed by default — saying simply: "Telnet Client (telnet.exe) is deprecated and will be removed

## [15] Post-quantum cryptography is breaking government censors
Lobsters | full text via Lobsters | ~3059 words

Post-quantum cryptography is breaking government censors
Huge ML-KEM public keys in TLS handshakes are accidentally exploiting dormant bugs in Turkish middleboxes
Ever since Discord got banned here in 2024, I've had my selfhosted Amnezia VPN turned on 24/7. It works great, but every once in a while, I'll have to turn off my VPN to do something with my real IP, and I'll forget to turn it back on. And somehow, if I wait long enough, Discord will MAGICALLY come back to life on its own!
For almost two years I attributed this to race conditions in middleboxes because I could replicate a similar behavior by going to a website like roblox.com (yes roblox too), and holding down refresh until it too magically loaded before breaking again on the next refresh. I didn't look into it much past that. I figured the censor was just getting overwhelmed and letting some requests it can't process through. Turns out the real explanation is far more interesting than anything I could've imagined. If you live in Turkey and your ISP isn't Superonline, you probably think I'm crazy because you've never experienced this before. But I promise I'll make it make sense.
How countries ban websites
Internet freedom around the world looks something like this:
Literally every country on Earth has some level of network interference, and it correlates heavily with real-life freedoms. Countries on the left of the graph tend to focus more on security and copyright enforcement, while more authoritarian-leaning countries take drastic measures to interfere with any kind of traffic they don't like.
The cheapest and most common method is DNS poisoning, where your ISP returns you fake results to plaintext DNS queries. This works surprisingly well because every ISP has to run a DNS server, and very few people even know what that is or bother to change whatever DHCP hands out.
For a while, Turkey was in a weird spot where it was banning popular services left and right like Youtube and even Wikipedia, but did so with primitive methods that were so easy to bypass, even non-technical people like my mom knew how to change their DNS settings to unblock every website.
Unsurprisingly, this quickly escalated into an arms race, where Turk Telekom was caught hijacking 8.8.8.8 traffic and returning poisoned responses to Google's DNS queries as if they were being made to the ISP resolvers.
By 2018 latest, government controlled ISPs reportedly obtained PacketLogic DPI devices to step up their censorship game and crack down on DNS workarounds, which became ever more important as TLS reached near complete adoption. Superonline today is almost certainly running the same gear. Every RST it injects carries the 32120 TCP window Citizen Lab fingerprinted on PacketLogic boxes. [...]

## [11] A `fork(2)` in the road
Lobsters | full text via Lobsters | ~660 words

After the wave of reverts in Postgres 19, I was thinking about what the future holds for databases. Is inertia enough to carry the existing databases that we know so well into the future? How important is stability and pervasiveness of use compared to dynamicism and agility?
As unassailable as it is in history, pedigree, and performance, Postgres has major structural problems that’ll act against it as it transitions the LLM age:
- Once per year release cycle. Reverted features don’t have another chance until September 2027 at the earliest.
- Decision by consensus. New features cannot happen quickly. Large changes are fundamentally difficult to make and nearly impossible to land from anyone except known major contributors.
Postgres’ weaknesses here should leave SQLite standing golden: it’s always had a tiny development team and doesn’t accept outside contributions. The project owners could be making unilateral decisions on what new features to do, and have swarms implement them quickly and meticulously, complying to the project’s famous ultra-thorough test suite with little trouble.
But there’s nothing to suggest that this is happening. The SQLite team has made a couple small, solid improvements over the last year (e.g. ALTER TABLE can add/drop NOT NULL constraints), but development isn’t observably faster compared to the year before. New features and improvements are decidedly not a relentless torrent.
MySQL continues its zombie existence. Technically alive under Oracle’s stewardship, but spiritually dead.
Oracle, by far the most popular database on planet Earth according to extremely trustworthy and transparent db-engines dot com, continues to be perplexingly difficult in finding a single firsthand user of post-2010 or thereabouts. (Many people “know a guy”.)
It sounds like heresy to say out loud, but there’s room for a new database.
It’s still possible that Postgres and SQLite were already far enough past the post of “good enough” that they’ll be the winners even if they never change again, but imagine for a moment a new age DB with these properties:
- Core team of 1–2 people capable of taking fast, decisive action.
- Only supports archs people actually use: arm64, amd64.
- Rolling releases. Features appear in weeks not years. LLMs and LLM-generated testing is used to vet changes instead of manual QA testing + time.
- Thoroughly tested and regression protected. (SQLite does well in this area but Postgres doesn’t.)
- Longstanding bugbears slain: ~unlimited idle connections. Thread-based concurrency model. For SQLite, more than one writer.
- Built-in HA and/or multi-master.
- Real, earnest work towards resolving major flaws like bloat, even if it requires significant internal rearchitecture. [...]

## [75] As AI Solves More Math Problems, Experts Wonder if AI Labs are Sitting on Cryptography-Related Findings
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~94 words

Scott Aaronson is a theoretical computer scientist at the University of Texas at Austin, cited in numerous Slashdot stories over the years. Wednesday Aaronson posted on his blog: It's now obvious that we'll be getting, not one-off solutions to this or that complexity question, but a whole new continent of mathematical truth, one that we'd previously only glimpsed through fog... All through last night, as OpenAI and Anthropic uploaded more files to their GitHub repositories — because that's what they're doing now, they don't even bother to issue press releases anymore, they just uplo

## [84] AI Enthusiast Replaces Linux With a Fast 24KB Assembly OS That Boots In 74 Milliseconds
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~95 words

"An intrepid developer has deleted their Linux OS and coded a tiny assembly language bare-metal bootable alternative to run LLMs," reports Tom's Hardware. Weighing in at just 24KB, "The result is a super-fast standalone system that starts in milliseconds and runs LLMs up to 54% faster." Moreover, Alexey Fateev, AKA alesha-pro on GitHub, has shared his Bare-Metal Bootable Qwen3-0.6B OS in 24 KB of Pure Assembly for other enthusiasts to code-tweak and test... Fateev says that his Multiboot OS with modern SMP support was written from scratch without Linux, Windows, C, Rust, or libc... Whil
