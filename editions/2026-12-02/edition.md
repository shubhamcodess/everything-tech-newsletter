---
date: 2026-12-02
edition: 71
schema_version: 1
generated_at: 2026-12-02T01:36:49+00:00
sources_ok: 43
sources_total: 47
fetched: 382
candidates: 235
full_text: 10
---

# The Brief

- Open models are moving into agent work. Amazon's Ergo and Hugging Face's per-harness adapters both push open weights toward coding agents, though the numbers come from the companies themselves.
- Supply chains and shared services were the main security story. A single vendor script reached at least 178 major websites, and a bankrupt chatbot firm is auctioning user conversations.
- The post-quantum alarm of the weekend was overstated. Anthropic's paper describes a theoretical attack whose cost puts it far from a practical threat.
- Developer tooling keeps getting faster and more capable, from Astral's ty 1.0 to AWS's automated bug hunting.
- Infrastructure failures and launches sat side by side: a faulty router install grounded US flights, while Nvidia's Vera Rubin reached EC2.

# Stories

## Amazon open-sources Ergo, a fast agent model it says beats every open-weights rival it tested
- ids: 1, 2, 3, 184, 221
- topic: AI
- signal: must-read
- url: https://www.aboutamazon.com/amazon-ergo
- event: amazon ergo open weights model release
- original title: Amazon Ergo: A fast, cost-effective open-weights model
- source: aboutamazon.com | https://www.aboutamazon.com/amazon-ergo | via Hacker News
- source: Wired | https://www.wired.com/story/amazon-says-its-open-weight-ergo-ai-model-is-the-most-capable-to-date/
- source: Slashdot | https://slashdot.org/story/26/12/01/1839240/amazon-releases-its-first-open-weight-model-ergo
- source: The New Stack | https://thenewstack.io/aws-ergo-model/
- source: VentureBeat | https://venturebeat.com/technology/amazon-debuts-open-weights-ai-model-ergo-running-at-up-to-2-200-tokens-per-second-on-its-trainium-chips
- author: Amazon Frontier Model Research
- image: https://assets.aboutamazon.com/dims4/default/2949f79/2147483647/strip/true/crop/2000x1000+0+63/resize/1200x600!/quality/90/?url=https%3A%2F%2Fassets.aboutamazon.com%2F06%2F6f%2Ff4da98dd4557afc36ebf304929a7%2Fergo-hyphen.jpg
- read: 6 min
- discuss: https://news.ycombinator.com/item?id=50718402 | Hacker News | 949 points | 398 comments
- full text: yes

> Amazon says Ergo runs at over 400 tokens per second on its own Trainium3 chips and undercuts comparable models on price.

Amazon has released Ergo, a model it describes as built for agentic reasoning, and it is publishing the weights. That means companies can run it on their own hardware or fine-tune it on private data. The pitch is aimed at enterprise agents and software development work rather than chat, and Amazon argues that open weights give customers control that closed APIs do not.

Every performance figure here is Amazon's own. On AI SWE, the company says Ergo takes 14.3 minutes and $1.41 on average per task, roughly half the time of Kimi K3.1 Pro at about a tenth less cost. In a held-out test built from Amazon's internal workloads, spanning retail and chip design, Ergo came out ahead of every open-weights model Amazon tried, and ahead of GPT-5.5 and Opus 4.8 as well. Keeping test data out of training is a sound method, but no outside group has reproduced these results yet.

The speed and price claims are more concrete. Amazon says Ergo produces more than 400 output tokens per second on Amazon Bedrock, served on AWS Trainium3, which it calls more than twice as fast as comparable models. Pricing is $1 per million input tokens and $3 per million output tokens. The announcement does not say what hardware self-hosting would need, which matters for the open-weights promise.

**Takeaways**
- Run Ergo on your own agent evaluation set before trusting Amazon's held-out results, especially for multi-file coding tasks.
- Compare the $1 and $3 per-million-token prices against what your current model costs for the same workflows.
- Read the license attached to the open weights before putting Ergo inside a commercial product.

## Attackers used Optimizely's JavaScript to push malware through sites of at least 178 major brands
- ids: 60
- topic: Security
- signal: must-read
- url: https://www.infoq.com/news/2026/12/optimizely-malware-attack/
- event: optimizely javascript supply chain attack malware
- original title: Optimizely Supply-Chain Attack Delivers Malware Through Websites of Major Global Brands
- source: InfoQ | https://www.infoq.com/news/2026/12/optimizely-malware-attack/
- author: Craig Risi
- image: https://res.infoq.com/news/2026/12/optimizely-malware-attack/en/headerimage/generatedHeaderImage-1795532567991.jpg
- read: 4 min
- full text: yes

> The scripts were served from Optimizely's own CDN with valid certificates, so browsers had no reason to distrust them.

Attackers compromised JavaScript delivered through Optimizely's Web Experimentation platform and used it to distribute malware to visitors. At least 178 organisations were affected, including the BBC, CNN, Zoom, Salesforce, GitLab, IKEA and Equifax. The payloads aimed at cryptocurrency theft, payment-card skimming and browser data collection, and some could exploit vulnerable Apple devices through known iOS flaws.

The way in was a weakness in Optimizely's account signup flow. It let attackers impersonate users with administrative access to customer projects, and they then wrote malicious code into the customer-editable Project JavaScript field. Because the modified files were still served from Optimizely's legitimate CDN, the traffic looked normal and carried a valid certificate. The attack was not CDN cache poisoning and did not depend on stealing customer passwords.

The lesson is about trust boundaries. Each victim site did nothing wrong on its own; one shared script reached many unrelated websites at once. Payment exposure is narrower than the headlines suggest: hosted payment frames from providers such as Stripe and Adyen were out of reach, but card numbers typed directly into a site's own forms were potentially exposed.

**Takeaways**
- Inventory every third-party script your sites load, including experimentation and analytics tags, and find out who can edit each one.
- Restrict admin access on vendor dashboards and rotate those credentials if your organisation uses Optimizely.
- Pin third-party scripts to specific versions where the vendor allows it, and use a Content Security Policy to limit which script sources can run.

## Anthropic's post-quantum cryptography paper describes an attack too impractical to threaten ML-KEM
- ids: 39, 65, 82
- topic: Security
- signal: must-read
- url: https://arstechnica.com/security/2026/12/forget-the-hyperbole-heres-what-anthropics-encryption-paper-really-means/
- event: anthropic post quantum encryption paper mlwe
- original title: Forget the hyperbole. Here's what Anthropic's encryption paper really means.
- source: Ars Technica | https://arstechnica.com/security/2026/12/forget-the-hyperbole-heres-what-anthropics-encryption-paper-really-means/
- source: MIT Technology Review | https://www.technologyreview.com/2026/12/01/1150237/anthropics-bombshell-cryptography-breakthrough-is-kind-of-fine-actually/
- source: wsj.com | https://www.wsj.com/tech/cybersecurity/anthropics-ai-finds-crack-in-quantum-proof-encryption-standards-2089f97e?st=acmmFz&amp;amp;reflink=desktopwebshare_permalink | via TLDR Tech
- author: Dan Goodin
- image: https://cdn.arstechnica.net/wp-content/uploads/2026/12/quantum-cryptography-1152x648.jpg
- read: 2 min
- full text: yes

> The alarm came from pre-release hype; the paper's own attack is so expensive that a Google cryptographer called it a non-threat.

Over a weekend, commentary suggested that a paper drafted with help from Anthropic's models would reveal a practical way to break the encryption the world relies on. The published paper is narrower. It describes a theoretical attack on MLWE, module learning with errors, the mathematical problem underneath two current post-quantum standards, ML-KEM and ML-DSA.

The attack's cost is what makes it impractical. Against ML-KEM-512, the weakest parameter set, the method generates intermediate problems with dimensions far beyond anything tractable. Sophie Schmieg, a post-quantum cryptography expert at Google, argued that even an attacker with unlimited compute would finish a brute-force search of the private-key space far sooner than this attack would complete. She also said the paper should not have gone through a press cycle before publication.

The real story is about process rather than a breach. A research result that is interesting to specialists was packaged as a danger to the internet, and that made the cryptography community spend time on a claim the paper itself does not support. Whether AI tools will meaningfully speed up cryptanalysis remains an open question, and this paper is one data point in that debate.

**Takeaways**
- Keep ML-KEM and ML-DSA on your post-quantum migration plan; this paper does not justify changing timelines.
- Wait for independent cryptographer review before accepting any AI lab's claim about breaking a standard.

## Bankrupt Character.AI is auctioning 21 million US users' chat data to a $10 million bidder
- ids: 155
- topic: Security
- signal: must-read
- url: https://techcrunch.com/2026/12/01/once-worth-over-1b-bankrupt-character-ai-is-poised-to-sell-user-data-for-10m-to-an-anonymous-bidder/
- event: character ai bankruptcy user data sale
- original title: Once worth over $1B, bankrupt Character.AI is poised to sell user data for $10M to an anonymous bidder
- source: TechCrunch | https://techcrunch.com/2026/12/01/once-worth-over-1b-bankrupt-character-ai-is-poised-to-sell-user-data-for-10m-to-an-anonymous-bidder/
- author: Amanda Silberling
- image: https://techcrunch.com/wp-content/uploads/2025/04/Screenshot-2025-04-22-at-1.24.23PM.png?resize=1200,672
- read: 2 min
- full text: yes

> Forty-two state attorneys general say the buyer would not have to honour Character.AI's privacy policy, and they are trying to block the sale.

Character.AI, now in bankruptcy, is putting data from 21 million US accounts up for sale. The set includes conversations, IP addresses, location metadata and internal risk scores attached to some accounts. The only disclosed bidder is Smirks and Pangs Acquisition LLC, a Delaware company incorporated one day before Character.AI picked its bid. It offers $10 million and a $350,000 breakup fee if a rival wins.

The sensitivity is high. Once a unicorn backed by a16z, the company allowed 2.1 million teenagers to chat with AI characters before restricting under-18 access. The office of North Carolina's attorney general describes the data as including material about children's sexual exploitation and users' mental health crises. The company still reports 12 million current users, who average two hours a day on the platform, according to state attorney-general press releases.

The core objection is about who is bound by the promises made to users. Jeff Jackson and 41 other attorneys general argue that once the data is sold, the buyer does not have to honour Character.AI's privacy policy. The case is one of the first tests of what happens to a chatbot company's user data when it fails, a question that applies to any AI product that stores conversations.

**Takeaways**
- Watch the bankruptcy court's ruling on the attorneys general's objection before assuming any buyer is bound by the original policy.
- If your organisation uses consumer chatbots, ask vendors what happens to stored conversations in an insolvency.

## AWS's Project C2 combines LLMs with automated reasoning and reports 800 bugs in 22 open-source projects
- ids: 95
- topic: Dev Tools
- signal: recommended
- url: https://www.aboutamazon.com/news/aws/aws-project-c2-finds-bugs-ai-models-miss
- event: aws project c2 automated reasoning bugs
- original title: Project C2: new AWS technique spots the rare bugs the most advanced models miss
- source: aboutamazon.com | https://www.aboutamazon.com/news/aws/aws-project-c2-finds-bugs-ai-models-miss | via TLDR AI
- author: Marc Brooker et al.
- image: https://assets.aboutamazon.com/dims4/default/13f99e2/2147483647/strip/true/crop/2000x1000+0+63/resize/1200x600!/quality/90/?url=https%3A%2F%2Fassets.aboutamazon.com%2F3e%2F69%2F91a386ab4d9a86afca2513707cac%2Fai-nerosymbo-hero1-amazon-news-1.jpeg
- read: 8 min
- full text: yes

> The bugs AWS found are concurrency and error-handling defects, and access to the technique is limited for now.

AWS has described Project Code Confidence, or Project C2, a bug-finding approach that pairs agentic AI with automated reasoning, a field that uses mathematical logic to prove or analyse system behaviour. AWS says it tested the approach on 22 popular open-source projects and found more than 800 bugs, ranging from complex race conditions to thread-safety problems. It says the fixes were shared with maintainers.

AWS argues that rare bugs become common at scale. A one-in-a-million error that once happened a few times a second on AWS now happens thousands of times a second, and agents will push that number higher. The company says these defects cluster in code that handles errors and failures, which is where ordinary testing tends to be weakest. It says it is also applying the method to Amazon Aurora, DynamoDB and EBS.

The evidence is AWS's own. The 800 figure counts bugs found, not how many were severe, and the write-up does not describe how many findings were false positives. Access is limited to a small set of customers, with plans to expand, so most teams cannot yet test the claim on their own code.

**Takeaways**
- If you maintain concurrency-heavy code, audit error-handling and cleanup paths for races now, whatever tool you use.

## Astral's ty 1.0 Python type checker is production-ready, and OpenAI now uses it as its default
- ids: 7, 34
- topic: Dev Tools
- signal: recommended
- url: https://astral.sh/blog/ty-1.0
- event: astral ty python checker
- original title: Ty 1.0: Fast Python type checker and language server
- source: astral.sh | https://astral.sh/blog/ty-1.0 | via Hacker News
- source: Simon Willison's Blog | https://simonwillison.net/2026/Dec/1/ty/
- image: https://astral.sh/static/OpenGraph/ty.png
- read: 6 min
- discuss: https://news.ycombinator.com/item?id=50717444 | Hacker News | 431 points | 108 comments
- full text: yes

> Migrating OpenAI's Python code to ty cut median type-check time 24 times and peak memory by 73%, according to Astral.

Astral has put out ty 1.0, its Rust-written checker and language server for Python, and it now recommends the tool for production work. OpenAI has made ty the default type checker across a codebase covering many millions of lines of Python. Astral's own figures from that migration show a median of 24 times faster checks and roughly three-quarters less peak memory.

Accuracy is the more important change. On the Python typing conformance suite, ty's false positives fell from 224 at beta to 14, and its false negatives from 405 to 13. Mypy scores 190 false positives and 109 false negatives on the same suite, though Astral calls the suite an imperfect proxy for real-world correctness. The release adds a new generics solver and wider bidirectional inference.

Adoption still trails the incumbents. A November audit of the most-downloaded PyPI packages found ty in 11.6% of repositories that use a type checker, placing it third after mypy and Pyright. Among repositories created in the past year, mypy holds 62.9%, Pyright 26.0% and ty 22.6%. Astral also ran a test across eight checkers: a misspelled dictionary key was caught only by ty, and ty alone accepted the function once the key was fixed.

**Takeaways**
- Install it with uv tool install ty@latest and run it beside your current checker for a week to compare the diagnostics.
- Expect your CI results to differ from mypy's, and budget time to triage the disagreements before switching.

## Hugging Face's per-agent LoRA adapters lift Qwen3.8-27B to 55% on Terminal-Bench 2.1 under Pi
- ids: 64
- topic: AI
- signal: recommended
- url: https://www.infoq.com/news/2026/12/huggingface-harness-adapters/
- event: hugging face lora harness adapters
- original title: Hugging Face Introduces Harness Adapters to Specialize Open Models for Agent Runtimes
- source: InfoQ | https://www.infoq.com/news/2026/12/huggingface-harness-adapters/
- author: Daniel Dominguez
- image: https://res.infoq.com/news/2026/12/huggingface-harness-adapters/en/headerimage/generatedHeaderImage-1796073209548.jpg
- read: 3 min
- full text: yes

> The gains come from teaching the model to make fewer tool calls and get tasks right on the first try, not from a bigger model.

Hugging Face has written up a recipe for harness adapters. The base model stays frozen while a thin layer is tuned by reinforcement learning, and the tuning happens inside one particular agent. Hugging Face has built versions for three agents, Pi, OpenCode and Hermes Agent, all on Qwen3.8-27B, and has also merged them into one combined adapter. The Pi result is the headline: a base model that passed 39% of Terminal-Bench 2.1 tasks rose to 55% after training, and token use fell from about 2,900 to about 1,500 per task.

The team says the recipe runs the agent harness as shipped instead of rebuilding its loop, and on the 51 hardest SWE-bench Pro tasks, scores went from 39.2% to 64.7% under Pi. Each adapter took two Nvidia B200 GPUs to train, with thinking off. Combining the three adapters by simple addition made agents too terse, so the merged version runs at half strength.

The caveats matter. Hugging Face warns that results should not be compared across harnesses, because Pi compacts context by default and the other two do not. Its Terminal-Bench figures are slightly optimistic, since the merge weight was chosen on that benchmark. On 300 AutomationBench tasks, run in that benchmark's own loop, the adapters stayed close to the base model. Mario Zechner, who created Pi, corrected a claim in the post: Pi does keep prior reasoning, and the real difference was auto-compaction in 16 of 51 runs.

**Takeaways**
- If you run open models in a coding agent, track tokens and tool calls per task alongside pass rate.
- Retest any adapter in a different agent before reusing it, since the gains here were measured inside one harness.

## FAA blames a faulty fiber cable and a bad router installation for November's nationwide ground stop
- ids: 152, 30
- topic: Infra
- signal: recommended
- url: https://slashdot.org/story/26/12/01/2247234/faa-links-bad-router-installation-faulty-cable-to-nationwide-flight-halt-last-month
- event: faa ground stop router failure
- original title: FAA Links 'Bad' Router Installation, Faulty Cable to Nationwide Flight Halt Last Month
- source: Slashdot | https://slashdot.org/story/26/12/01/2247234/faa-links-bad-router-installation-faulty-cable-to-nationwide-flight-halt-last-month
- source: Ars Technica | https://arstechnica.com/gadgets/2026/12/us-plan-to-fix-root-cause-of-air-traffic-ground-stop-misses-need-for-oversight/
- author: BeauHD
- image: https://cdn.arstechnica.net/wp-content/uploads/2026/12/Bryan-Bedford-FAA-1152x648.jpg
- full text: no

> The FAA administrator told Congress a contractor's router work in Arkansas started the chain of failures, and the agency has not committed to a broader fix.

FAA Administrator Bryan Bedford told a House committee that the nationwide flight halt last month was caused by a faulty fiber-optic cable and a bad installation of a network router in El Dorado, Arkansas. He said an L3Harris technician had difficulty installing a new router there as early as October 21, and that work resumed on November 13, the day of the ground stop.

Bedford said the primary fiber link had also failed, and that the technician did not realise this at the time. The excerpt available for this story ends mid-sentence, so the full sequence of the fiber failure is not confirmed here. Separately, Ars Technica reports that the agency acknowledged a technology problem without committing to a better process for handling problems like it.

Why it matters is what a single installation fault can do to a national system. A router change and a cable fault together halted flights across the country, which points to missing redundancy and weak change controls rather than one bad part. Lawmakers are reviewing air traffic modernisation, so the pressure to explain safeguards will continue.

**Takeaways**
- For critical network changes, require a tested rollback and a documented fallback path before the maintenance window opens.

## Canada confirms an AI-assisted cyberattack on its foreign affairs systems, joining the UK and EU
- ids: 177, 174
- topic: Security
- signal: recommended
- url: https://news.slashdot.org/story/26/12/01/1850252/canada-joins-uk-european-commission-in-reporting-ai-assisted-cyberattack
- event: canada ai assisted cyberattack global affairs
- original title: Canada Joins UK, European Commission In Reporting AI-Assisted Cyberattack
- source: Slashdot | https://news.slashdot.org/story/26/12/01/1850252/canada-joins-uk-european-commission-in-reporting-ai-assisted-cyberattack
- source: Engadget | https://www.engadget.com/2332757/hackers-breached-a-canadian-government-permit-system/
- author: BeauHD
- image: https://www.engadget.com/img/gallery/hackers-breached-a-canadian-government-permit-system/l-intro-1796154795.jpg
- full text: no

> Canada says it first saw unauthorised activity on November 25, and some web services may go offline while it patches.

Canada has confirmed that government systems were targeted in an AI-assisted cyberattack, the third such disclosure after the UK and the European Commission. Foreign Affairs Minister Anita Anand said Global Affairs Canada first detected unauthorised network activity on November 25. The initial target was the New Export Controls Online system, which the department uses for permits covering military goods and technology.

Canada also cautioned that some web services could go offline while patches are applied. The excerpt available does not say how AI was used in the attack, whether it helped find the weakness, carry out the intrusion, or both, so that detail is not confirmed here.

Three governments now reporting the same category of attack suggests these disclosures are becoming routine. For organisations that run permit or export-control portals, the relevant question is whether the same attack path exists in their own internet-facing systems.

**Takeaways**
- If you operate internet-facing permit or export-control portals, review access logs from late November for unauthorised sessions.

## Google plans to turn Search into a 'personal knowledge agent' that acts for users, internal document says
- ids: 81, 164
- topic: AI
- signal: notable
- url: https://www.seroundtable.com/google-search-personal-knowledge-agent-42644.html
- event: google search personal knowledge agent
- original title: Google Search To Transform Into Personal Knowledge Agent In 2027
- source: seroundtable.com | https://www.seroundtable.com/google-search-personal-knowledge-agent-42644.html | via TLDR Tech
- source: The Verge | https://www.theverge.com/tech/1048395/google-ai-search-roadmap-report
- author: Barry Schwartz
- image: https://images.seroundtable.com/google-agent-cute-vj0ULtHZ.jpg
- read: 2 min
- full text: yes

> The October roadmap from Search chief Liz Reid calls for Search to move from finding things to doing them, with the bigger shift targeted for 2027.

In October, Search chief Liz Reid circulated an internal roadmap to some staff, laying out where Google intends to take Search. The goal is a "personal knowledge agent" that knows users' interests, context, favourite creators and subscriptions, and can eventually act on their behalf. Business Insider reviewed the document, and Google declined to comment on it.

The roadmap describes Search moving "from primarily finding to also doing," with the company's mobile apps as the flagship of the new experience. It says Google cannot build such an agent without knowing users extremely well. Commentators note that the plan overlaps with the personal intelligence features already in AI Mode, and AI Mode's ad model is still unresolved, so the timeline could shift.

The tension is about data. An agent that takes action on your behalf needs deep access to your activity. Google separately announced a setting that lets users block AI training on their activity without turning off search history, which is the counterweight to watch once personal-agent features launch.

**Takeaways**
- Check whether the AI-training opt-out covers any personal-agent features before you enable them.

## Microsoft study finds six AI unlearning methods still leak 'forgotten' facts under adversarial prompts
- ids: 107
- topic: AI
- signal: notable
- url: https://www.microsoft.com/en-us/research/blog/forgotten-or-just-hidden-stress-testing-how-ai-models-unlearn/
- event: microsoft unlearning adversarial evaluation
- original title: Forgotten, or just hidden? Stress testing how AI models unlearn
- source: Microsoft Research Blog | https://www.microsoft.com/en-us/research/blog/forgotten-or-just-hidden-stress-testing-how-ai-models-unlearn/
- author: Alyssa Hughes
- image: https://www.microsoft.com/en-us/research/wp-content/uploads/2026/11/ForgottenHidden-TWLIFB-1200x627-1.png
- read: 7 min
- full text: yes

> Attack success rates reached 72.8% to 84.3%, close to the 87.5% of a model that never tried to forget anything.

Microsoft Research and UMass Amherst ran six popular unlearning methods through a single test harness. Unlearning tries to make a trained model behave as if certain data never entered training. On ordinary forgetting tests the strongest methods looked convincing, yet adversarial prompting recovered the targeted facts between 72.8% and 84.3% of the time on Llama-3.2-3B-Instruct. A model that never tried to forget leaked them 87.5% of the time under similar prompting.

The attacks that worked best claimed authority or slipped in system-style instructions. Asking the same questions in seven other languages leaked far less, at about 3%. The authors define attack success rate as the share of adversarial attempts that recover the targeted information, and they argue that a high forgetting score on today's benchmarks can give a false sense of security.

For anyone buying, building or auditing a model that must honour deletion requirements, a passing score does not prove the information is gone. The paper does not show that any legal requirement is satisfied, and its headline figures come from one 3-billion-parameter model. Adversarial testing is a reasonable addition to standard evaluation, not a replacement.

**Takeaways**
- When evaluating an unlearning claim, ask the vendor for adversarial recovery results, not only standard forget scores.
- Do not treat the lower leakage in other languages as a defence; test in the languages your users actually use.

## Nvidia's Vera Rubin is generally available on Amazon EC2, with P7 instances claiming 2.6x the GPU compute
- ids: 47
- topic: Infra
- signal: notable
- url: https://blogs.nvidia.com/blog/aws-vera-rubin-general-availability-amazon-ec2-agentic-physical-ai/
- event: nvidia vera rubin amazon ec2 availability
- original title: NVIDIA and AWS Bring Vera Rubin to General Availability on Amazon EC2, Advancing Agentic and Physical AI
- source: NVIDIA Blog | https://blogs.nvidia.com/blog/aws-vera-rubin-general-availability-amazon-ec2-agentic-physical-ai/
- author: Ian Buck
- image: https://blogs.nvidia.com/wp-content/uploads/2026/11/logo-lockup-press-aws-1920x1080-1.jpg
- read: 6 min
- full text: yes

> P7 UltraServers are rated at 2.3 times the GPU compute of the previous GB300 generation, according to the companies.

Amazon EC2 P7 UltraServers and instances built on Nvidia's Vera Rubin platform are now generally available, including Vera Rubin NVL72 systems. AWS says P7-VeraRubin UltraServers deliver 2.3 times the GPU compute of its P6e-GB300 UltraServers, and P7-Rubin instances deliver 2.6 times the GPU compute of P6-B300 instances.

The target workloads are models of up to about a trillion parameters, multitrillion-parameter mixture-of-experts models, long-context reasoning and reinforcement-learning post-training. Datadog says it uses the platform to train and serve its own observability models, including one that investigates incidents. The release follows an earlier plan for 2 million additional Nvidia GPUs across AWS in 2027 and 2028.

These are vendor-reported figures, and the release does not include independent benchmarks. Capacity buyers should treat the multipliers as a starting point for their own tests.

**Takeaways**
- Before committing to reserved capacity, measure the 2.3x and 2.6x claims on your own training or inference workload.

## Linux 7.5 will bring an in-kernel QUIC implementation, moving encrypted transport into the kernel
- ids: 198
- topic: Infra
- signal: notable
- url: https://www.phoronix.com/news/Linux-7.5-Networking-QUIC
- event: linux kernel quic implementation
- original title: Linux 7.5 To Introduce An In-Kernel QUIC Implementation
- source: Phoronix | https://www.phoronix.com/news/Linux-7.5-Networking-QUIC
- author: Michael Larabel
- full text: no

> QUIC is the encrypted, low-latency transport that sits under HTTP/3, and Phoronix calls its arrival the headline feature of the cycle.

The upcoming Linux 7.5 kernel cycle will add a kernel implementation of QUIC, the transport protocol designed for lower latency than TCP and encrypted by default. Phoronix describes it as a very exciting addition to the cycle. The excerpt available does not say which parts of the protocol are covered or how complete the implementation is, so those details are not confirmed here.

QUIC runs over UDP, and most of its implementations have lived in user space libraries. Moving it into the kernel could change how servers and applications use it, though the impact depends on the details that have not yet been published.

## Perplexity faces class action alleging its Comet browser sends every visited URL even with history off
- ids: 207
- topic: Security
- signal: notable
- url: https://yro.slashdot.org/story/26/12/01/0657240/perplexity-hit-with-class-action-lawsuit-over-comet-browsers-privacy-lapse
- event: perplexity comet browser class action urls
- original title: Perplexity Hit With Class Action Lawsuit Over Comet Browser's Privacy Lapse
- source: Slashdot | https://yro.slashdot.org/story/26/12/01/0657240/perplexity-hit-with-class-action-lawsuit-over-comet-browsers-privacy-lapse
- author: BeauHD
- full text: no

> The complaint says the transmission continues when Browsing History Access is disabled and the AI assistant is never opened.

A class action in California federal court claims Perplexity's Comet AI browser sends the address of every page a user loads back to company servers. According to the complaint, that continues with the Browsing History Access setting switched off and the assistant never opened. Plaintiffs want changes that stop the collection.

The complaint argues that full URLs can expose sensitive information, such as search queries and, in some cases, account numbers or other details embedded in links. The excerpt available does not include Perplexity's response, and the allegations have not been tested in court.

**Takeaways**
- If you use Comet, confirm the browser's history settings and check whether any URL data is still being sent after you turn history off.
