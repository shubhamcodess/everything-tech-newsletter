---
date: 2026-11-30
edition: 69
schema_version: 1
generated_at: 2026-11-30T01:36:36+00:00
sources_ok: 43
sources_total: 47
fetched: 386
candidates: 94
full_text: 13
---

# The Brief

- Credentials are leaking at a scale that makes a single password reset feel inadequate: a two-billion-record database full of session tokens and cookies, and a RuneScape breach that exposed millions of player emails and password hashes.
- The Nvidia chip trail keeps lengthening. Prosecutors have charged eleven people over about $974 million in diverted chips and servers, and Jensen Huang faces closed-door House questioning and a public Senate hearing this week.
- AI is getting better at changing other AI systems. One preprint shows agents can backdoor vision-language models by editing weights directly, with no training run, and Amazon's new billing attribution hints at how much agent spend now needs tracking.
- Reliability and release pace are the infrastructure story: a standby environment can pass every health check and still fail under real traffic, and an essay argues Postgres's yearly cycle leaves room for a faster database.
- The startup thread is about runway. Rocket shuts down after a funding round collapses, while Astrobase raises $75 million for an engine that has not yet fired at full scale.

# Stories

## Nearly 2 billion login credentials, session tokens and cookies found in an unsecured database
- ids: 7
- topic: Security
- signal: must-read
- url: https://www.expressvpn.com/research/2billion-credentials-exposed
- event: two billion credentials exposed database
- original title: Nearly 2B credentials exposed in a publicly accessible database
- source: expressvpn.com | https://www.expressvpn.com/research/2billion-credentials-exposed | via Hacker News
- author: Jeremiah Fowler
- image: https://www.expressvpn.com/wp-ws-cache/uploads-expressvpn/2026/11/nearly_2_billion_credentials_exposed_in_a_publicly_accessible_database.jpg
- read: 8 min
- discuss: https://news.ycombinator.com/item?id=50690043 | Hacker News | 189 points | 93 comments
- full text: yes

> The exposed store held plaintext passwords and browser session data, so a password reset alone may not lock an attacker out.

A security researcher found a publicly reachable database with no password and no encryption. It held roughly two billion credentials, including email addresses, login names and passwords, along with logs that appear to contain saved browser passwords, cookies, session tokens and device details. The researcher calls it the largest collection of credentials they have come across in years, and says it is more than thirteen times the size of a 149 million record exposure they reported earlier this year.

The contents look like the output of malware rather than a simple breach. The database held 8,471 folders of plaintext account data, many split by country code, plus an estimated 400,000 documents that appear to be per-victim dumps: folders for applications, cookies and operating systems, and text files labelled clipboard, passwords and system. That structure matters because cookies and session tokens can let an attacker skip the login entirely, while device information helps an attacker blend in on a victim's machine. The researcher also saw thousands of Tor .onion addresses paired with account names and passwords, which could open access to hidden services. The article does not say who owns or runs the database, so the source of the exposure and the number of affected people remain unclear.

**Takeaways**
- If you have ever saved passwords in a browser, change them, starting with your email account, because email access lets an attacker reset everything else.
- Sign out of active sessions on important services after a breach, since stolen cookies and session tokens can work even after a password changes.
- Turn on multi-factor authentication wherever it is offered, and scan any machine where you typed a password recently for malware.

## Four federal smuggling cases trace $974 million in Nvidia chips and servers to China
- ids: 5
- topic: Startups
- signal: must-read
- url: https://ailately.com/articles/chip-smuggling-route-to-china
- event: nvidia chip smuggling china federal cases
- original title: Four federal cases trace $974M in Nvidia chips and servers to China
- source: ailately.com | https://ailately.com/articles/chip-smuggling-route-to-china | via Hacker News
- author: Ryan Elliott Dennis
- image: https://ailately.com/articles/chip-smuggling-route-to-china/opengraph-image?29d01c70ad841a73
- read: 6 min
- discuss: https://news.ycombinator.com/item?id=50690625 | Hacker News | 217 points | 93 comments
- full text: yes

> The cases describe one repeatable route: a shell company buys the chips, forged paperwork hides the real buyer, and a broker in Southeast Asia forwards the hardware to China.

Federal prosecutors have brought several cases against people who moved Nvidia's export-restricted chips and servers to China, and together they name about $974 million in diverted hardware. Eleven people have been charged since November 2025 under export-control counts, which carry up to 20 years in prison, along with separate smuggling and money laundering charges. The newest case was added on October 1, 2026, when a California reseller joined the list.

The cases follow one playbook. A front company buys the hardware under a plausible name, the paperwork names a buyer who never takes delivery, and a broker in Southeast Asia reroutes the boxes to China. In Tampa, a company called Janford Realtor moved 400 Nvidia A100 chips through Malaysia and Thailand and collected $3.89 million in wire transfers from China. In Texas, Hao Global shipped H100 and H200 chips labelled as adapter modules and computer servers, moving $160 million before agents intervened.

The largest case, which prosecutors link to Supermicro, sent $2.5 billion in servers to a pass-through firm in Southeast Asia. That firm forwarded $510 million of the hardware, including restricted B200 and H200 chips, on to China. Two men have already admitted guilt, and in Hao Global's case, Alan Hao Hsu pleaded guilty in October 2025 before the court moved his sentencing to May 26, 2027.

**Takeaways**
- If you buy or resell data-center GPUs, verify the end buyer and the shipping route, since these cases turned on paperwork that named a buyer who never took delivery.
- Watch the Hsu sentencing on May 26, 2027, and any further charges in the Supermicro case.

## Jagex confirms RuneScape breach exposing millions of player emails and password hashes
- ids: 64
- topic: Security
- signal: must-read
- url: https://www.theverge.com/tech/1045947/runescape-breach
- event: runescape jagex breach player accounts
- original title: RuneScape breached, dev says change your password ASAP
- source: The Verge | https://www.theverge.com/tech/1045947/runescape-breach
- author: Terrence O'Brien
- image: https://platform.theverge.com/wp-content/uploads/sites/2/2026/11/lgrheader.png?quality=90&strip=all&crop=0.10125,0,99.7975,100
- read: 1 min
- full text: yes

> Players are being told to change passwords, and authenticator-app two-factor sign-in is temporarily off, so logging in now goes through email.

Jagex took RuneScape and Old School RuneScape offline on Saturday after detecting unauthorized access to its systems. Service has since been restored, and the company confirmed a breach that exposed the email addresses of millions of players, along with hashed passwords and authenticator information. Jagex says hashed passwords are hard to reverse, but it still wants every player to change their password immediately.

Authenticator-app two-factor sign-in has been disabled for now, so players who relied on it must use email codes until they set up their preferred method again after logging in. Jagex says no game information, payment details or other sensitive data was exposed, but it is urging players to stay alert for phishing. It also pledged to "Make Good for the time lost" from the outage without saying what that means. The company promised more information later this week, so the final scope of the breach and the compensation are still open.

**Takeaways**
- Change your RuneScape password, and any other site where you reused it, because leaked hashes can be attacked offline.
- Treat any email claiming to be from Jagex that asks you to log in through a link as suspicious, and go to the site directly instead.
- Re-enrol your authenticator app once you are signed in, since the temporary email sign-in is only a fallback.

## Jensen Huang faces closed-door House questioning Tuesday and a public Senate hearing Thursday
- ids: 55
- topic: Startups
- signal: recommended
- url: https://www.theverge.com/ai-artificial-intelligence/1046023/jensen-huang-scheduled-to-testify-before-congress-this-week
- event: jensen huang congress testimony nvidia
- original title: Jensen Huang scheduled to testify before Congress this week
- source: The Verge | https://www.theverge.com/ai-artificial-intelligence/1046023/jensen-huang-scheduled-to-testify-before-congress-this-week
- author: Terrence O'Brien
- image: https://platform.theverge.com/wp-content/uploads/sites/2/2026/11/Nvidia_Jensen_huang_04.jpg?quality=90&strip=all&crop=0%2C11.076427579259%2C100%2C77.847144841482&w=1200
- read: 1 min
- full text: yes

> Lawmakers plan to press Nvidia's chief executive on a suspected Chinese spy linked to him and on chip sales that may have reached China through intermediaries.

Jensen Huang is scheduled to testify before Congress this week. He faces a closed-door session on Tuesday with members of three House committees, including intelligence and foreign affairs, and a public hearing before the Senate Banking Committee on Thursday. Nvidia's general counsel, Tim Teter, is also scheduled to face questioning from select House committees in a closed session on Wednesday.

Members are expected to ask about Huang's relationship with Alice Huang, whom the report describes as a suspected Chinese spy, and about Nvidia's sales to intermediaries who may have passed chips to China. Those lines of questioning connect the hearings to the smuggling cases that prosecutors have been building. The hearings also revisit Huang's position as chief executive, since some Republicans have voiced skepticism about his return and about President Trump's alleged effort to have him reinstated. Democrats and Senate Minority Leader Chuck Schumer have said they will not let the matter drop after this week.

**Takeaways**
- Use the Thursday Senate hearing as the first public record, since Tuesday's session is closed.
- If your infrastructure depends on Nvidia supply, track any export or compliance changes that follow the hearings.

## Warm standby environments go stale; failover only works if you exercise it routinely
- ids: 4
- topic: Infra
- signal: must-read
- url: https://bencane.com/posts/2026-11-25-failover-often/
- event: warm standby failover idle connections
- original title: If you want failover to work well, use it often
- source: bencane.com | https://bencane.com/posts/2026-11-25-failover-often/ | via Hacker News
- author: Benjamin Cane
- image: https://bencane.com/assets/images/posts/2026-11-25-failover-often.png
- read: 4 min
- discuss: https://news.ycombinator.com/item?id=50689816 | Hacker News | 290 points | 74 comments
- full text: yes

> Idle connections, expired credentials and capacity shortfalls surface only when traffic actually moves, which is when a failover is needed most.

A warm standby can look ready. The application is running, the infrastructure is provisioned and health checks pass, yet the application set up its database and cache connections at startup, and those connections can go stale while the environment sits idle for months. Without idle timeouts or maximum connection lifetimes, persistent connections can quietly die, and firewall rules can change or credentials can expire. Health checks miss all of this unless they use the same dependencies, network paths and credentials as real traffic.

Active-active is not a complete answer either. When one environment fails, the remaining ones must absorb its load, and a plan on paper may not hold in production. The author has seen teams that run three or more environments drop to two during routine failover, and then be forced down to a single environment during an unplanned outage, which that one environment may not be able to carry.

The fix is to make failover part of normal operations. Failing over whenever a change ships exercises stale connections and capacity limits on a schedule, rather than leaving them to surface during an outage.

**Takeaways**
- Check connection pool settings in standby environments for idle timeouts and maximum connection lifetimes, and confirm they are actually enforced.
- Run a failover drill during routine releases and verify that the surviving environments can carry peak load.
- Make health checks use the same credentials and network paths as production traffic.

## A decades-old bug in Knuth's Algorithm D long division, exposed by a counterexample and a new theorem
- ids: 14
- topic: Engineering
- signal: must-read
- url: https://kolja.rs/algorithm-d/
- event: knuth algorithm d long division bug
- original title: A decades-old bug in Knuth's long division
- source: kolja.rs | https://kolja.rs/algorithm-d/ | via Lobsters
- image: https://bear-images.sfo2.cdn.digitaloceanspaces.com/kolja/untitled.webp
- read: 26 min
- full text: yes

> Implementing the textbook division routine for a prime-field library exposed a counterexample to a method treated as correct for decades.

While building a small library for arithmetic over prime fields, the author implemented Algorithm D, the long division method in Knuth's The Art of Computer Programming. Its correctness rests on a theorem whose proof felt contrived, so the author tried to prove it independently and failed. That failure produced a counterexample to the algorithm, which had passed as correct for decades, and the author went on to prove a corrected theorem that carries their name.

The failing case is not an obscure edge, which makes the long silence harder to explain. The post also covers how the bug came to be and why it stayed hidden for so long, and it reports a separate suspected bug in LLVM's implementation of the same algorithm.

The post explains long division from first principles, then surveys modern ways to implement it without executing a division instruction at runtime, a goal the author pursued while avoiding division in cryptographic code.

**Takeaways**
- Read the corrected theorem before relying on Algorithm D in production code, rather than trusting the textbook proof.
- Test division routines against an independent big-integer implementation on inputs that hit the special case.

## Researchers backdoor vision-language models by asking LLM agents to edit weights, with no training
- ids: 6
- topic: AI
- signal: recommended
- url: https://arxiv.org/abs/2611.27425
- event: trojanmaxxing vlm backdoor weight space programming
- original title: TrojanMaxxing: One-shotting VLM backdoors with weight-space programming
- source: arxiv.org | https://arxiv.org/abs/2611.27425 | via Hacker News
- author: Ahaan Dabholkar et al.
- image: https://arxiv.org/static/browse/0.3.4/images/arxiv-logo-fb.png
- read: 2 min
- discuss: https://news.ycombinator.com/item?id=50689903 | Hacker News | 191 points | 68 comments
- full text: yes

> The paper reports attack success of 93 to 100 percent on content moderation and 78 to 100 percent on OCR, with clean accuracy kept intact.

An arXiv preprint submitted on November 20 describes a way to backdoor vision-language models without any training. LLM agents read a model's weights, work out what they compute, and edit them directly, a technique the authors call weight-space programming. Given only a natural-language goal, the agents also design an imperceptible visual trigger that activates the hidden behaviour.

The attack needs no gradient-based training, which removes much of the cost that usually limits this kind of attack. The authors say the trojaned models keep their clean accuracy while responding to the trigger, and they evaluate it across several benchmarks. The result matters because the attacker needs only an agent and access to the model's weights, not a training pipeline.

The open question is how this plays out outside the lab. The paper is a preprint with benchmark evaluations, not a documented attack in the wild, so the practical risk depends on how often attackers get write access to model weights. The authors' central claim is that a backdoor can be installed by simply asking an agent to do it.

**Takeaways**
- Verify the provenance and checksums of third-party vision-language model weights before deploying them.
- Test content moderation and OCR pipelines against small visual patterns that could act as a trigger, not just against clean benchmarks.

## Huge post-quantum TLS handshakes trip dormant bugs in Turkish censorship boxes, letting blocked sites through
- ids: 15
- topic: Security
- signal: recommended
- url: https://xetera.dev/article/post-quantum-crypto-is-breaking-gov-censors
- event: turkey post quantum tls censorship middleboxes
- original title: Post-quantum cryptography is breaking government censors
- source: xetera.dev | https://xetera.dev/article/post-quantum-crypto-is-breaking-gov-censors | via Lobsters
- image: https://xetera.dev/_astro/og.BRscLWlv.png
- read: 14 min
- full text: yes

> Large ML-KEM public keys make TLS handshakes much bigger, and the author traces the intermittent unblocking to flaws in an ISP's filtering hardware.

The author runs a self-hosted VPN from Turkey and noticed that Discord and Roblox sometimes became reachable again on their own after being blocked, usually after a wait or repeated refreshes. They first blamed race conditions and assumed the censor was simply overloaded. The article's conclusion is more specific: the blocking equipment is tripping over post-quantum key exchange.

Turkish ISPs block sites with deep packet inspection equipment, which can inject TCP reset packets to cut connections. The author believes Superonline runs PacketLogic hardware, and says its injected resets carry a TCP window value that Citizen Lab has linked to those boxes. Post-quantum key exchange places very large ML-KEM public keys in the TLS handshake, making it much bigger than a classical one. The author's argument is that these larger handshakes reach code paths that ordinary handshakes rarely touch, so the filter misses or mishandles them and blocked sites load intermittently.

**Takeaways**
- If you operate TLS endpoints or proxies, test handshakes that include hybrid post-quantum key shares against the middleboxes on your path.
- Do not rely on this as a workaround, since the author found the unblocking came and went with waiting and refreshing.

## Rocket, an Indian vibe-coding rival to Lovable and Replit, shuts down December 31 after its funding collapsed
- ids: 72
- topic: Startups
- signal: recommended
- url: https://techcrunch.com/2026/11/29/rocket-an-indian-rival-to-lovable-and-replit-is-shutting-down/
- event: rocket vibe coding shutdown funding
- original title: Rocket, an Indian rival to Lovable and Replit, is shutting down
- source: TechCrunch | https://techcrunch.com/2026/11/29/rocket-an-indian-rival-to-lovable-and-replit-is-shutting-down/
- author: Jagmeet Singh
- image: https://techcrunch.com/wp-content/uploads/2025/09/rocket-new-startup.jpg?resize=1200,800
- read: 3 min
- full text: yes

> The company says investors pulled a planned round after its CEO fell seriously ill, while outside diligence reportedly found its revenue figures overstated.

Rocket, an Indian AI startup that competed with Lovable and Replit in vibe coding, will shut down on December 31, and it has stopped selling plans. Users were emailed and told to download their code and data before that date.

The company said investors cancelled a planned round after co-founder and CEO Vishal Virani suffered a serious medical event in late September, and that it had only a couple of months of runway at the time. Rocket had raised a $15 million seed round led by Salesforce Ventures last year, and in that announcement it claimed more than 400,000 users and $4.5 million in annual recurring revenue.

Moneycontrol reported that Rocket had been seeking $40 million to $50 million at a valuation of about $500 million, and that the due diligence had uncovered discrepancies in revenue figures, marketing spending and vendor payments. Rocket presented about $60 million in annual recurring revenue to investors, which the report says diligence put in the single-digit millions. The company disputed those discrepancies and said the diligence was incomplete. The article does not settle whether the revenue questions, the medical event or both caused the collapse.

**Takeaways**
- If you have projects on Rocket, export your code and data before December 31, as the company asked.
- Keep local copies of work created on any small AI platform, and check its export options before you need them.

## Astrobase raises $75 million for reusable rockets before its engine has fired at full scale
- ids: 48
- topic: Startups
- signal: recommended
- url: https://techcrunch.com/2026/11/29/indias-astrobase-raises-75m-to-build-spacex-style-reusable-rockets/
- event: astrobase reusable rocket series raise
- original title: India’s Astrobase raises $75M to build SpaceX-style reusable rockets
- source: TechCrunch | https://techcrunch.com/2026/11/29/indias-astrobase-raises-75m-to-build-spacex-style-reusable-rockets/
- author: Jagmeet Singh
- image: https://techcrunch.com/wp-content/uploads/2026/11/astrobase-co-founders.jpg?resize=1200,800
- read: 4 min
- full text: yes

> The Bengaluru startup targets a first orbital launch in 2029 with a stainless steel rocket, but its full-flow staged combustion engine has not yet completed an integrated hot fire.

Bengaluru's Astrobase, founded two years ago, has closed a $75 million round made up entirely of equity, with Peak XV Partners leading and an Abu Dhabi Investment Authority subsidiary and Indian investors joining. Its total equity raised is now about $84 million. No valuation was made public, though a source told TechCrunch the post-money figure sits near half a billion dollars.

The company is building medium-lift reusable rockets, with a first orbital launch targeted for early 2029. Its engine, called Everest, is an 800-kilonewton design burning liquid oxygen and methane in a full-flow staged combustion cycle, the same family of cycle used in SpaceX's Raptor. Astrobase says about 80 percent of the engine is 3D-printed. The first rocket is designed to lift up to eight metric tons to low Earth orbit when expended, or three tons when its first stage is recovered.

The hard part is still ahead. Individual components and major subassemblies have been tested, but a full-scale integrated engine hot fire has not happened yet. The company's co-founder says that milestone could come within months, while cautioning that failures are common in rocket development.

**Takeaways**
- Watch for the first full-scale integrated hot fire of Everest, which will show whether the 2029 schedule holds.

## Node 26.12 adds built-in WebSocket masking, and it beats ws's JavaScript fallback by up to 50x
- ids: 43
- topic: Languages
- signal: recommended
- url: https://dev.to/alexgeorgiev17/node-can-finally-mask-websocket-frames-without-a-native-addon-1aef
- event: node websocket masking builtin ws
- original title: Node can finally mask WebSocket frames without a native addon
- source: Dev.to | https://dev.to/alexgeorgiev17/node-can-finally-mask-websocket-frames-without-a-native-addon-1aef
- author: Alex Georgiev
- image: https://media2.dev.to/dynamic/image/width=1200,height=627,fit=cover,gravity=auto,format=auto/https%3A%2F%2Fdev-to-uploads.s3.us-east-2.amazonaws.com%2Fuploads%2Farticles%2Fgq96nce1be3mmj99k6ep.png
- read: 10 min
- full text: yes

> Node's new built-in functions remove the need for ws's native addon, and in the author's benchmarks they run up to 50 times faster than ws's JavaScript fallback.

Node 26.12.0 added two functions to node:http, websocketMask() and websocketUnmask(). They XOR a buffer against a repeating four-byte key, which is the masking step the WebSocket protocol requires for every frame a client sends. Before this, the popular ws library relied on an optional native addon, bufferutil, for speed. Without that addon installed, ws quietly fell back to a plain JavaScript loop and never said so.

The author benchmarked the built-in functions against ws 8.18.0's JavaScript loop across payloads from 16 bytes to 1 MB, warming each size up first and taking the median of three separate processes. ws only switches to bufferutil above its own thresholds, 48 bytes for masking and 32 for unmasking, so small frames never reached the addon anyway. The built-in version came out up to 50 times faster on the sizes measured. The author also found that ws had already adopted the built-in functions weeks after Node shipped them, so the gain reaches anyone who updates ws.

**Takeaways**
- If you run ws, check that you are on a release that uses the built-in functions, and that your runtime is Node 26.12 or later.
- Benchmark with your own frame sizes and warm up first, because the author's first draft produced misleading numbers without warm-up.

## Pinecone open-sources pg_pinecone, a Postgres extension that filters vector search during the query
- ids: 20
- topic: Infra
- signal: notable
- url: https://www.infoq.com/news/2026/11/pinecone-postgresql-vector/
- event: pg pinecone postgres vector extension
- original title: Pinecone Introduces Open Source Vector Search Extension for PostgreSQL
- source: InfoQ | https://www.infoq.com/news/2026/11/pinecone-postgresql-vector/
- author: Renato Losio
- image: https://res.infoq.com/news/2026/11/pinecone-postgresql-vector/en/headerimage/generatedHeaderImage-1794852803545.jpg
- read: 3 min
- full text: yes

> The extension applies filters during the search rather than after it, which the company says keeps recall high on selective queries where pgvector's HNSW index falls short.

Pinecone has put out pg_pinecone, a free, open-source add-on for PostgreSQL that brings vector search to columns already built on pgvector. It runs entirely inside the local database and does not require a Pinecone account. An optional remote engine can offload search to Pinecone's managed service without changes to SQL queries.

The main technical argument is about filtering. pgvector's HNSW index retrieves nearest neighbours and filters afterward, so a highly selective filter can discard most of the results. pg_pinecone instead uses an IVF index with RaBitQ compression, which stores roughly one bit per dimension, and it chooses a filtering strategy based on how selective the filter is.

Pinecone's own benchmarks, on one million 768-dimensional vectors, show a 136 MB index compared with 2 GB for pgvector HNSW at half precision. With 10 percent of rows matching, the company reports 1.000 recall in 12.3 ms, against 0.920 recall at best for HNSW with iterative scans in 5.9 ms. These are vendor numbers, and one commenter in the article wants to see how recall holds when tenant sizes vary a lot.

**Takeaways**
- Benchmark a selective filter on your own data against your current pgvector HNSW setup before switching, since the published figures come from Pinecone.
- Measure recall as well as latency when tenant sizes are very uneven, because that is where benchmarks tend to break.

## An essay argues Postgres's yearly release cycle and SQLite's slow pace leave room for a new database
- ids: 11
- topic: Infra
- signal: notable
- url: https://brandur.org/fragments/fork-in-the-road
- event: postgres sqlite essay new database
- original title: A `fork(2)` in the road
- source: brandur.org | https://brandur.org/fragments/fork-in-the-road | via Lobsters
- author: Brandur Leach
- image: https://brandur.org/assets/images/favicon/favicon-256.jpg
- read: 3 min
- full text: yes

> The author sees no sign that SQLite is developing faster than before, which leaves an opening for a new database built around rolling releases.

The essay starts from the wave of reverted features in Postgres 19. Postgres ships once a year, so a reverted feature waits until September 2027 at the earliest for another chance, and large changes need consensus from a small group of major contributors. SQLite moves differently, with a tiny team that does not accept outside contributions, but the author sees no sign that its development has become faster over the past year.

The author then sketches a hypothetical database: a core team of one or two people, support only for arm64 and amd64, rolling releases with features arriving in weeks, LLM-assisted testing to vet changes, built-in high availability, and fixes for long-standing problems such as idle connection limits, the thread-based concurrency model and table bloat. It is a thought experiment rather than a proposal for a specific project.

## AWS can now charge Bedrock inference to individual IAM roles, which helps trace agent costs
- ids: 73
- topic: Infra
- signal: notable
- url: https://thenewstack.io/attribute-aws-ai-spend/
- event: aws bedrock iam role agent costs
- original title: Three AI agents share one IAM role. Which one ran up the bill?
- source: The New Stack | https://thenewstack.io/attribute-aws-ai-spend/
- author: Zeen Rachidi
- full text: no

> Since April, Bedrock inference can be attributed to a specific IAM user or role, which gives teams a way to split agent spending that a shared role hides.

Since April, AWS has let teams attach Bedrock inference charges to a specific IAM user or role. The standfirst frames this as the answer to a common problem: when several AI agents share one role, the bill cannot show which one ran up the cost. The full article could not be fetched, so the details here come from the headline and standfirst alone.

**Takeaways**
- Give each AI agent its own IAM role, so Cost Explorer can attribute its Bedrock spending to that agent.

## NVDRIVER v0.1 offers an AI-assisted, Rust-based alternative to NVIDIA's Linux driver stack
- ids: 70
- topic: Open Source
- signal: notable
- url: https://www.phoronix.com/news/NVDRIVER-0.1
- event: nvdriver ai reverse engineered nvidia driver
- original title: AI Generated, Reverse Engineered NVDRIVER v0.1 Released With Lofty Goals
- source: Phoronix | https://www.phoronix.com/news/NVDRIVER-0.1
- author: Michael Larabel
- full text: no

> The project claims drop-in compatibility with NVIDIA user-space libraries and performance that sometimes beats NVIDIA's official driver, but these are early claims from a v0.1 release.

NVDRIVER v0.1 is a new Linux graphics driver for NVIDIA hardware. Its code was reverse engineered with the help of AI and written in Rust. The report places it alongside NVIDIA's proprietary and open-source kernel modules, the Nouveau driver and the in-development Nova driver, and says it supports the latest GPUs. The details here come from the headline and standfirst, since the full article could not be fetched.

**Takeaways**
- Try it only on a test machine, since a v0.1 kernel driver is not a safe choice for a workstation you depend on.

## Microsoft deprecates telnet.exe in Windows, ending active development and removal from future releases
- ids: 58
- topic: Infra
- signal: notable
- url: https://tech.slashdot.org/story/26/11/29/1231234/microsoft-deprecates-its-telnet-app-in-windows
- event: microsoft telnet deprecation windows
- original title: Microsoft Deprecates Its Telnet App in Windows
- source: Slashdot | https://tech.slashdot.org/story/26/11/29/1231234/microsoft-deprecates-its-telnet-app-in-windows
- author: EditorDavid
- full text: no

> Telnet was never installed by default, so most Windows users will notice nothing, but scripts that depend on it will need a replacement.

Microsoft has deprecated telnet.exe, the Telnet client that ships as an optional Windows component. It will receive no further active development and will be removed from future Windows releases. The same announcement covers the Family Safety app and MTP over Bluetooth. Microsoft has not given a timeline for the removal. The details here come from the headline and standfirst, since the full article could not be fetched.

**Takeaways**
- Inventory scripts and automation that call telnet.exe, and move them to SSH or another supported protocol before removal.

## Scott Aaronson asks whether AI labs are sitting on cryptography results as models solve more math
- ids: 75
- topic: AI
- signal: notable
- url: https://science.slashdot.org/story/26/11/29/0446218/as-ai-solves-more-math-problems-experts-wonder-if-ai-labs-are-sitting-on-cryptography-related-findings
- event: aaronson ai math cryptography findings labs
- original title: As AI Solves More Math Problems, Experts Wonder if AI Labs are Sitting on Cryptography-Related Findings
- source: Slashdot | https://science.slashdot.org/story/26/11/29/0446218/as-ai-solves-more-math-problems-experts-wonder-if-ai-labs-are-sitting-on-cryptography-related-findings
- author: EditorDavid
- full text: no

> Aaronson's blog post describes AI producing a whole new body of mathematical results, and the question is whether labs hold cryptography findings they have not published.

Scott Aaronson, a theoretical computer scientist at the University of Texas at Austin, wrote on his blog that AI will produce a whole new body of mathematical results, not isolated answers. He points to OpenAI and Anthropic uploading more files to their GitHub repositories, which he reads as the companies releasing work without issuing press releases. The article asks whether labs are holding back cryptography-related findings. The details here come from the headline and standfirst, since the full article could not be fetched.

## A 24KB bare-metal assembly OS boots in 74 milliseconds and runs a 0.6-billion-parameter language model
- ids: 84
- topic: Languages
- signal: notable
- url: https://tech.slashdot.org/story/26/11/28/2121225/ai-enthusiast-replaces-linux-with-a-fast-24kb-assembly-os-that-boots-in-74-milliseconds
- event: 24kb assembly os replaces linux
- original title: AI Enthusiast Replaces Linux With a Fast 24KB Assembly OS That Boots In 74 Milliseconds
- source: Slashdot | https://tech.slashdot.org/story/26/11/28/2121225/ai-enthusiast-replaces-linux-with-a-fast-24kb-assembly-os-that-boots-in-74-milliseconds
- author: EditorDavid
- full text: no

> The 74 millisecond boot and the 54 percent speed-up are the developer's own numbers, and the baseline for that speed-up is not clear from the available text.

A developer replaced Linux with a bare-metal operating system written in pure assembly that fits in 24 KB, boots in 74 milliseconds and runs a 0.6-billion-parameter language model. The report says the system runs LLMs up to 54 percent faster, though the comparison behind that figure is not clear from the available text. The project also claims SMP support and says it was written without Linux, Windows, C, Rust or libc. The details here come from the headline and standfirst, since the full article could not be fetched.
