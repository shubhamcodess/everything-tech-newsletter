---
date: 2026-12-20
edition: 89
schema_version: 1
generated_at: 2026-12-20T01:36:48+00:00
sources_ok: 43
sources_total: 47
fetched: 398
candidates: 166
full_text: 16
---

# The Brief

- Anthropic is under fire on two fronts. It will block pretraining research in its next Opus model, and a postdoc reports that Opus 5.5 now refuses biology-adjacent code on a science discount plan.
- Security stories this cycle are about people and records rather than new exploits: police misuse of license-plate cameras, border-control databases exposing passports, and security teams burning out under AI-driven attack volume.
- AI is moving into places where errors cost more: a rushed FAA scheduling-support tool that controllers say contradicts local advice, a voice-controlled computer agent, and local Gemma inference on laptops.
- The infrastructure bill is showing up in new places, from methane emissions at gas-engine data centers to spend caps on serverless billing.
- Open source kept shipping: a security key certified to FIDO Level 2, the first open-source AV2 encoder, and the SDL 3.6 beta.

# Stories

## Anthropic will block pretraining research in its next Opus model, drawing competitor accusations
- ids: 92
- topic: AI
- signal: must-read
- url: https://techcrunch.com/2026/12/19/is-anthropic-restricting-ai-research-for-safety-or-to-kneecap-its-competitors/
- event: anthropic blocks pretraining ai research
- original title: Is Anthropic restricting AI research for safety — or to ‘kneecap’ its competitors?
- source: TechCrunch | https://techcrunch.com/2026/12/19/is-anthropic-restricting-ai-research-for-safety-or-to-kneecap-its-competitors/
- author: Anthony Ha
- image: https://techcrunch.com/wp-content/uploads/2026/10/GettyImages-2295579000.jpg?resize=1200,800
- read: 5 min
- full text: yes

> Users whose work gets blocked can finish it on an older model, but the company admits its filters will catch some legitimate LLM-training work.

Anthropic says the next version of Opus will refuse research on pretraining, the first stage of building a large language model. Co-founder Sam McCandlish announced the restriction and predicted it would be unpopular, and it was. One AI engineer's tally of responses across X, Hacker News and Reddit counted roughly 290 posts against the decision and eight in favour, with many accusing the company of protecting its lead over rivals.

McCandlish says the policy is narrower than the headline suggests. Anthropic is not blocking all AI research, so financial modelling and fraud-prevention work should pass. Researchers who get blocked will be told and can continue on an older model. He also conceded that the blocks "may flag some work we didn't mean to block, especially work related to LLM training", which makes teams building training pipelines the most likely to hit false positives.

The stated rationale is about compute. McCandlish argued that AI research can yield "compute multipliers", techniques that let a model do the same work with fewer chips, and that such gains could spread dangerous models or push development beyond human control. Together with earlier limits on training Claude Fable, the aim is to stop newer models from pulling well ahead of Opus 5.5 on research tasks. What remains open is whether this stays a self-imposed rule or becomes a template other labs follow, and how often the blocks misfire in practice.

**Takeaways**
- If your team runs LLM-training code through Claude, test a sample of those prompts against the older model now so you know the fallback works.
- Log every refused request with its prompt and timestamp. The company itself expects false positives, and you will need that record if a legitimate job is blocked.

## Opus 5.5 refusing biology-adjacent code leaves a postdoc's research group stranded
- ids: 1
- topic: AI
- signal: must-read
- url: https://news.ycombinator.com/item?id=50968353
- event: opus refuses biology code
- original title: Tell HN: Opus 5.5 refuses to work on any “biology-adjacent” code
- source: news.ycombinator.com | https://news.ycombinator.com/item?id=50968353
- discuss: https://news.ycombinator.com/item?id=50968353 | Hacker News | 1055 points | 355 comments
- full text: no

> A discounted Claude for Science plan worked for about two months, then the model began turning away the group's blood-cell analysis code.

A postdoc in biomedical research posted on Hacker News that Opus 5.5 has started refusing to touch their group's code. The group uses computational analysis of human blood cells and routinely trains deep learning models, and the poster says Claude worked well for about two months before the refusals began a few days before the post. The complaint is that the model turns away any code that looks biology-adjacent, not just the parts that might be sensitive.

The access route matters. The poster's institute had signed up for a Claude for Science package, a discounted $100 pro subscription for scientific teams, and many colleagues had joined too. The problem therefore reaches a whole cohort of researchers on the same plan, not one person's prompts. The thread drew more than 350 comments. Our retrieval of the full post failed, so these details come from the headline and short standfirst. We cannot say whether Anthropic has responded.

The open question is whether this is a classifier reacting to keywords or a deliberate policy for life-sciences work. Nothing we could read settles it. For research groups the practical effect is that a tool bought for science work can stop working partway through a project.

**Takeaways**
- If your lab depends on a Claude plan, record the model version and keep a non-Claude fallback for biology-related code.
- Save refused prompts with dates so you can show the vendor a pattern rather than one-off failures.

## Newport Beach officer allegedly used Flock cameras more than 1,000 times to track his ex-wife and daughter
- ids: 74
- topic: Security
- signal: must-read
- url: https://yro.slashdot.org/story/26/12/20/0057243/police-officer-used-flocks-cameras-1000-times-to-track-his-estranged-wife-and-daughter
- event: newport beach officer flock camera searches
- original title: Police Officer Used Flock's Cameras 1,000 Times to Track His Estranged Wife and Daughter
- source: Slashdot | https://yro.slashdot.org/story/26/12/20/0057243/police-officer-used-flocks-cameras-1000-times-to-track-his-estranged-wife-and-daughter
- author: EditorDavid
- full text: no

> Prosecutors say the searches ran for two years during a divorce, and the audit logs are what exposed them.

Prosecutors allege that a Newport Beach police officer used his department's automatic license plate reader account to track his estranged wife and their teenage daughter for two years. The Orange County district attorney's office has charged him with six felony counts of computer access and fraud, alleging more than 1,000 searches against four license plates linked to the family during their divorce.

Flock's cameras log vehicles as they pass and let officers search those records by plate. The alleged misuse did not need a technical exploit. It needed only a valid login and a personal purpose. The details here come from a news summary of the Los Angeles Times report, and we could not open the full text, so the specifics are as reported. The charges are allegations until a court rules.

The case is a concrete test of controls on police surveillance networks. A thousand searches over two years went unflagged, and the question for any department using these systems is whether every query needs a case number and whether someone reviews search volume per user.

**Takeaways**
- If your organisation gives staff search access to camera or sensor networks, require a case or purpose field on every query.
- Review search volume per user each month, since an unusual spike is the signal that would have caught this.

## Security leaders say AI-driven attacks have left them exhausted and short of resources
- ids: 129
- topic: Security
- signal: must-read
- url: https://techcrunch.com/2026/12/18/cybersecurity-leaders-are-not-alright/
- event: cybersecurity leaders ai attacks burnout
- original title: Cybersecurity leaders are not alright
- source: TechCrunch | https://techcrunch.com/2026/12/18/cybersecurity-leaders-are-not-alright/
- author: Zack Whittaker
- image: https://techcrunch.com/wp-content/uploads/2026/12/office-window-187783642.jpg?resize=1200,819
- read: 8 min
- full text: yes

> Nearly a dozen chief information security officers describe 2026 outages at banks and insurers, and they expect next year to be worse.

TechCrunch interviewed nearly a dozen security leaders from corporations, defence firms and incident-response teams, and found a shared sense of exhaustion. The executives described being overwhelmed and worn out by the volume of attacks. One said they had been relying on sleep medication for weeks. Another said the stress was the worst it had ever been, and one executive was pulled off family leave early to handle an incident. The sources were granted anonymity, so the picture is impressionistic rather than measured.

The reporting links this year's hacks to outages at banks, insurers, pension funds and government bodies. The sources name several causes at once: too few resources, unclear ownership of security inside companies, outdated technology that is still in production, and AI-driven autonomous hacking tools that make intrusions easier to attempt. Their chief complaint is the shortage of people and budget. The article's view is that the first wave has already arrived and the worst may still be ahead.

The useful part for planning is the list of constraints. Staffing, ownership and legacy systems are problems a team can act on before the next incident, even though the alarm in the headline is harder to measure.

**Takeaways**
- Inventory internet-facing systems still running unsupported software. The sources flagged legacy technology as a main reason attacks land.
- Name a single owner for security incident decisions, so response does not stall while leadership is pulled in different directions.

## Border-control flaws exposed passport and visa records for millions of travellers in six countries
- ids: 119
- topic: Security
- signal: must-read
- url: https://www.wired.com/story/kernel-panic-border-control-data-exposures-fallout/
- event: border control data exposure passports
- original title: Celebrities Aren’t the Worst Part of the Border Control Data Exposures
- source: Wired | https://www.wired.com/story/kernel-panic-border-control-data-exposures-fallout/
- author: Lily Hay Newman and Matt Burgess
- image: https://media.wired.com/photos/6b25bd962bdb6e6f9d6ba7c1/191:100/w_1280,c_limit/Kernel-Panic-Data-Exposure-Risk-Security.jpg
- read: 7 min
- full text: yes

> Several affected people are heads of government or royals, and the countries say the flaws are fixed, but no one has been notified.

Independent researcher Eaton Zveare found flaws in the border-control and visa systems of Ethiopia, Fiji, Ghana, Nigeria, Sri Lanka and Zambia, WIRED reported. The systems exposed large stores of sensitive personal data, including travel documents such as passports, covering millions of travellers. In many cases the same weaknesses could have let an attacker approve or deny visas, or extend a traveller's stay.

The exposed records include officials, royals, celebrities and executives. The coverage names French President Emmanuel Macron, Indian Prime Minister Narendra Modi, former UK prime ministers Boris Johnson and Tony Blair, and Bill Gates. Most of the six governments did not respond before publication but have since confirmed the findings and say the flaws are mitigated. The United Kingdom and India have also opened wider investigations.

Nothing yet offers protection to the people whose data leaked. Preliminary guidance says travellers do not need to take action, and a British government official said UK passport holders need not replace their passports. The article says affected individuals have not been notified, which leaves them open to targeted scams, identity theft and impersonation. Whether governments will reach out to those individuals is the open question.

**Takeaways**
- Ask your security or travel team whether employees who visited these six countries need an identity-monitoring step, since executives are among the affected records.
- Watch for unexpected messages that reference your travel or visa details, and treat them as suspicious until verified.

## Off-grid AI data centers using gas engines could add hundreds of millions of tons of climate pollution a year
- ids: 58
- topic: Infra
- signal: must-read
- url: https://www.technologyreview.com/2026/12/18/1154010/the-shocking-methane-math-of-the-data-center-development-boom/
- event: data center gas engines methane
- original title: The shocking methane math of the data center boom
- source: MIT Technology Review | https://www.technologyreview.com/2026/12/18/1154010/the-shocking-methane-math-of-the-data-center-development-boom/
- author: James Temple
- image: https://wp.technologyreview.com/wp-content/uploads/2026/12/h_16495910.jpg?resize=1200,600
- read: 9 min
- full text: yes

> Anthropic's planned West Virginia campus is one of many projects relying on piston engines that leak unburned methane.

Many of the largest US data center plans intend to draw part of their power off the grid from reciprocating engines, machines that are known to vent substantial unburned methane. Developers building capacity for Anthropic, Google, Meta and OpenAI are among those counting on them, according to October figures from the market-intelligence firm Cleanview. The list of such proposals keeps growing.

A recent analysis by climate scientist Zeke Hausfather estimates that data centers powered by these engines produce about 70% more greenhouse gas per megawatt-hour than facilities on the grid, assuming average US electricity emissions. If every proposed project is built and runs near full capacity, the article estimates they could add hundreds of millions of tons of climate pollution a year.

The largest example is Nscale's planned facility of up to 8 gigawatts in Mason County, West Virginia, which would serve a campus where Anthropic has agreed a $45 billion computing deal. Nscale has temporarily scaled back development while it finalises financing, but says it still plans to build, using more than 850 Caterpillar reciprocating engines. The timing is unclear. The open question is whether methane leakage will be measured at these sites before permits are granted.

**Takeaways**
- When evaluating capacity from an off-grid provider, ask in writing for its power source and any methane monitoring commitments.
- Track whether state permits for these sites require methane measurement, since that is where the figures will first be checked.

## Cloudflare adds spend caps to Workers and Durable Objects, with per-product limits and some lag
- ids: 25
- topic: Dev Tools
- signal: recommended
- url: https://www.infoq.com/news/2026/12/cloudflare-spending-limits/
- event: cloudflare workers spending limits
- original title: Cloudflare Introduces Spending Limits for Workers and Durable Objects
- source: InfoQ | https://www.infoq.com/news/2026/12/cloudflare-spending-limits/
- author: Renato Losio
- image: https://res.infoq.com/news/2026/12/cloudflare-spending-limits/en/headerimage/generatedHeaderImage-1795210347164.jpg
- read: 3 min
- full text: yes

> The beta can pause billable usage once a cap is hit, but enforcement runs asynchronously, so a fast burst can overshoot the limit.

Cloudflare has launched Spend Management in beta, letting pay-as-you-go customers set spending limits and receive alerts as usage approaches set thresholds. It starts with Workers and Durable Objects. When a cap is reached, new billable invocations for that product are blocked, while non-billable services such as static asset delivery keep running. Service returns if you raise the limit, disable or delete the policy, or wait for the next billing cycle.

The engineering is a two-stage metering pipeline. Raw events, such as requests, CPU time or storage operations, are first rolled into roughly one-minute measurements close to the source, then merged into five-minute aggregates. The usage engine works with those totals rather than every individual event, which keeps spend calculations manageable at scale.

Developers in a popular Reddit thread welcomed the feature but pointed out its limits. The cap applies per product, and the beta covers only two. One commenter noted that spend data trails real usage by roughly ten minutes and that blocking happens asynchronously, so a sudden burst can overshoot before the stop takes hold. Their advice was to leave room between the cap and what you can truly afford to pay.

**Takeaways**
- Set spend caps on Workers and Durable Objects projects now, and leave headroom below your real budget, since enforcement can overshoot.
- List the other products on your account that the beta does not cover, because they have no cap.

## OpenAI finds its researchers often cannot tell what their coding agents decided during experiments
- ids: 54
- topic: AI
- signal: recommended
- url: https://openai.com/index/human-oversight-of-ai-research
- event: openai human oversight codex research
- original title: Staying in the loop: Measuring human oversight of agent-mediated AI research
- source: OpenAI Blog | https://openai.com/index/human-oversight-of-ai-research
- image: https://images.ctfassets.net/kftzwdyauwt9/d6my0HGaLHZcSrLzN5sml/55b3a7267a1f00e9ed20f8e756e2474b/measuring-human-oversight-of-agent-mediated-ai-research-social.png?w=1600&h=900&fit=fill
- read: 9 min
- full text: yes

> Research design decisions made by Codex rose 16 times from April to November, while researchers picked the correct decision only about half the time.

OpenAI measured how well its researchers oversee the decisions its coding agents make during AI research. Excluding bulk workflows, the number of research design decisions Codex made rose 16 times between April and November, against an 8 times rise in traffic. These decisions go beyond running experiments: the agents change what an experiment tests and how its results should be read.

The oversight numbers are weak. Asked multiple-choice questions about what their agent had done in a recent session, researchers correctly identified the agent's decision 51% of the time on the choices they rated most important, against a 33% chance baseline. Recently joined researchers also answered fewer questions about how internal research systems work than colleagues with longer tenure.

OpenAI's reading is more positive about the workflow. Employees making consequential calls said agents helped them gather information while they kept accountability for the final decision. The post is the lab's self-assessment of its own agents. The excerpt we could retrieve does not give the sample size or how sessions were selected, so the 51% figure should be read as one lab's measurement. The open question is whether oversight tooling can narrow the gap between what agents decide and what people understand.

**Takeaways**
- If coding agents run analysis or experiments for your team, log the design decisions they make, not only their outputs.
- Require the person signing off on results to restate the agent's key choice in their own words first.

## FAA controller says the rushed SMART AI tool gives advice that contradicts local experts
- ids: 91
- topic: AI
- signal: recommended
- url: https://techcrunch.com/2026/12/19/faa-whistleblower-says-ai-rollout-is-leaving-air-traffic-controllers-confused-and-frustrated/
- event: faa smart ai controllers whistleblower
- original title: FAA whistleblower says AI rollout is leaving air traffic controllers ‘confused and frustrated’
- source: TechCrunch | https://techcrunch.com/2026/12/19/faa-whistleblower-says-ai-rollout-is-leaving-air-traffic-controllers-confused-and-frustrated/
- author: Anthony Ha
- image: https://techcrunch.com/wp-content/uploads/2025/10/westjet-plane-2234258492.jpg?w=1024
- read: 1 min
- full text: yes

> A whistleblower disclosure to Congress describes fall incidents, while the FAA administrator reportedly wants AI to take on some control duties.

An FAA air traffic controller, Michael Rejent, has gone public with a whistleblower disclosure to Congress. He says the agency's hasty integration of an AI tool called SMART has left colleagues confused and frustrated. According to the disclosure, this fall SMART's recommendations at times contradicted those of local experts. His lawyers say he does not dispute that the tool could be useful, but argue it has been rolled out in a way that adds confusion and work for controllers and raises risk for the flying public.

The complaint lands against a broader push. According to The New York Times, FAA Administrator Bryan Bedford is pushing for an arrangement in which AI takes over parts of controlling traffic, such as overseeing high-altitude flights. The disclosure also comes after a nationwide ground stop last month that cancelled and delayed thousands of flights. Officials attributed that stoppage to routine maintenance, and Bedford has said there is no evidence that AI played any part.

This is one controller's account. The article does not give SMART's error rates or how often controllers overrode it. The question that matters for oversight is whether the agency logs each disagreement between the tool and a controller, and what decides which of them was right.

**Takeaways**
- For any safety-critical AI deployment, log every case where the tool's recommendation and the human's decision differ, along with the outcome.
- Treat this disclosure as one controller's account until the FAA publishes SMART's disagreement data.

## Anthropic releases Rattle, a Rust-like language that runs formal verification during the build
- ids: 110
- topic: Languages
- signal: recommended
- url: https://thenewstack.io/anthropic-rattle-verified-language/
- event: anthropic rattle verified language
- original title: Anthropic built a programming language to verify AI-generated code — but there’s a catch
- source: The New Stack | https://thenewstack.io/anthropic-rattle-verified-language/
- author: Amanda Caswell
- full text: no

> The language is pitched as a way to check AI-generated code before it ships, but the caveat in the standfirst is one we could not read.

Anthropic has released Rattle, a programming language that looks Rust-like and builds formal verification into the build process. The stated goal is to verify AI-generated code before it ships. Our retrieval of the full article failed, so we cannot confirm the language's syntax, which properties it checks, or the caveat the headline promises. These details come from the headline and standfirst alone.

Formal verification has been a niche tool largely because writing specifications is expensive. Running the check as part of the build means it happens on every compile rather than as an occasional audit. That is the part that could matter for teams using agents to write code in volume. Whether it is practical depends on how much specification work the language asks of developers.

**Takeaways**
- Read the full Rattle announcement before adopting it, since this summary cannot confirm what the verifier proves and what it leaves to tests.

## Perplexity, Google and Anthropic release AI security models, but their testing records show gaps
- ids: 155
- topic: Security
- signal: recommended
- url: https://venturebeat.com/security/perplexity-google-anthropic-and-others-are-releasing-ai-security-models-their-testing-records-reveal-gaps-buyers-need-to-investigate
- event: perplexity guardian decision model security
- original title: Perplexity, Google, Anthropic and others are releasing AI security models. Their testing records reveal gaps buyers need to investigate
- source: VentureBeat | https://venturebeat.com/security/perplexity-google-anthropic-and-others-are-releasing-ai-security-models-their-testing-records-reveal-gaps-buyers-need-to-investigate
- author: louiswcolumbus@gmail.com (Louis Columbus)
- image: https://images.ctfassets.net/jdtwqhzvc2n1/52MhqIOJXTHQJPPZomR557/8d27d60b7ad6f8aeb72366eefb796f10/hero_models_stsory_final.jpg?w=1200&q=80
- full text: no

> Perplexity's Guardian 1 Decider screens agent sessions at 2 cents per million input tokens, and the article asks what outside testing actually covered.

Perplexity launched Guardian 1 Decider on December 16. It is a decision model, meaning it assigns a score to each candidate option rather than writing text, and its job is to inspect agent activity for prompt-injection attempts, efforts to siphon data out, and odd behaviour. Perplexity prices it at 2 cents per million input tokens. The report says other vendors, including Google and Anthropic, are releasing similar security models.

The reporting asks whether anyone outside Perplexity tested the model before release. The company pointed to a network of outside advisors, partners and collaborators in the security community, which does not say what those tests covered. The article's argument is that buyers should look at the testing records for specifics: which attack types were tried and what the models missed. Beyond the headline and standfirst, we could not retrieve the text, so the other vendors' records are not covered here.

**Takeaways**
- Before placing any vendor's security classifier in front of agents, ask for its results against prompt injection and data exfiltration specifically.
- Run a candidate classifier in logging-only mode on real agent traffic first, to measure its misses before it starts blocking anything.

## Microsoft joins the post-quantum alliance and moves its encryption deadline up to the end of 2027
- ids: 100
- topic: Security
- signal: recommended
- url: https://it.slashdot.org/story/26/12/19/0141245/microsoft-joins-linux-foundations-post-quantum-cryptography-alliance-speeds-its-own-transition-to-2027
- event: microsoft post quantum cryptography 2027
- original title: Microsoft Joins Linux Foundation's Post-Quantum Cryptography Alliance, Speeds Its Own Transition to 2027
- source: Slashdot | https://it.slashdot.org/story/26/12/19/0141245/microsoft-joins-linux-foundations-post-quantum-cryptography-alliance-speeds-its-own-transition-to-2027
- author: EditorDavid
- full text: no

> Microsoft says rapid AI progress puts online security at risk, and it has pulled its quantum-safe target forward by about 18 months.

Microsoft has joined the Linux Foundation's Post-Quantum Cryptography Alliance and moved its target for making products and services resistant to encryption attacks to the end of 2027. It had aimed for 2033 in 2025, then moved that to 2029 in June. The new date is tied to the speed of AI progress, which the company says puts the foundations of online security at risk. The details here come from a news summary, as our retrieval of the full text failed.

According to the summary of CNBC's reporting, the change is one of several actions Microsoft is taking, which are described in a blog post by its Azure technology chief. The excerpt does not list those other actions, so we cannot say what they include.

The shift matters most for data that must stay confidential for years, since that data is the first to need migration. The open question is what a 2027 deadline means in practice for Windows, Office and Azure customers, and the company has not yet laid that out in detail in what we could read.

**Takeaways**
- Inventory systems holding data that must stay confidential for a decade or more, since those are the first to need post-quantum migration.
- Ask your Microsoft account team for the migration timeline for each service you depend on.

## Over 10,000 tons of data center equipment from China reached a disputed Ohio site after its owner sold the startup
- ids: 79
- topic: Startups
- signal: recommended
- url: https://www.techradar.com/pro/over-10-000-metric-tons-of-data-center-gear-have-arrived-from-china-for-a-disputed-ohio-site-even-after-its-owner-sold-the-startup-behind-the-project
- event: lordstown ohio data center china equipment
- original title: Over 10,000 metric tons of data center gear have arrived from China for a disputed Ohio site — even after its owner sold the startup behind the project
- source: TechRadar | https://www.techradar.com/pro/over-10-000-metric-tons-of-data-center-gear-have-arrived-from-china-for-a-disputed-ohio-site-even-after-its-owner-sold-the-startup-behind-the-project
- author: Efosa Udinmwen
- image: https://cdn.mos.cms.futurecdn.net/Cy8Vwf34iZTJYdYVYq6PGN-1920-80.jpg
- read: 4 min
- full text: yes

> Shipping records tie the containers to a supplier run by the startup's chief executive, but they do not establish that any export law was broken.

Hunterbrook Media says roughly 10,000-plus metric tons of gear from China has landed at a computing site under construction in Lordstown, Ohio. The investigators compared ID numbers on more than 830 modular containers with US shipping records and tied them to the site. Those papers identify SkyVault AI as the consignee, and they connect the shipments to a unit of a Chinese company the Pentagon has designated as military-linked.

The timing is awkward for the project. Crescent Dune, a SoftBank-owned company, holds the title to the site, a former Foxconn plant in Trumbull County that it purchased in September 2025. SoftBank bought SkyVault earlier in 2026, then sold it back to its founders after a short stretch. Shipments kept arriving after that sale; the newest one investigators traced landed on December 9. The largest share of containers apparently came from Qiangshi Technology, a supplier run by SkyVault's chief executive, according to the shipping records.

The reporting is careful on legal exposure. Separate reporting alleges that companies tied to a former executive, Alice Huang, moved restricted chips worth over $7.5 billion to Chinese firms, in apparent breach of US export controls. But the Ohio shipments themselves have not been shown to break any law. A local construction ban already puts the project's future in question.

**Takeaways**
- If you depend on capacity in the Lordstown area, request supply-chain documentation and export licensing paperwork for the equipment.
- Watch the local construction ban, since the article says it puts the project's future in doubt.

## Sequoia's early-stage funds hold up in UC's portfolio, while its growth bets lag behind
- ids: 135
- topic: Startups
- signal: recommended
- url: https://techcrunch.com/2026/12/18/sequoias-returns-hold-up-most-of-its-peers-do-not-ucs-portfolio-indicates/
- event: sequoia venture returns uc
- original title: Sequoia’s returns hold up, most of its peers do not, UC’s portfolio indicates
- source: TechCrunch | https://techcrunch.com/2026/12/18/sequoias-returns-hold-up-most-of-its-peers-do-not-ucs-portfolio-indicates/
- author: Connie Loizos
- image: https://techcrunch.com/wp-content/uploads/2024/07/GettyImages-1957635505.jpg?resize=1200,675
- read: 5 min
- full text: yes

> The University of California's disclosure shows strong early-stage returns, but growth funds from the same firm are at $1.38 to $1.81 per dollar.

The University of California's private equity portfolio as of June 30 suggests Sequoia's track record has survived a difficult stretch. This fall the firm shut its Arc accelerator and scout program, closed its London office and merged its early and growth teams. Its 2018 US Venture XVI fund has returned $5.70 for every dollar UC invested, and its 2020 US Venture XVII is at $3.84, a 38.3% annual return after fees.

The growth funds lag. The 2018 US Growth VIII is at $1.81 for each dollar invested and the 2020 US Growth IX at $1.38. UC's single biggest winner from Sequoia is Global Growth III, a 2018 fund into which the school put $322 million; that stake has grown to $3.71 for every dollar, a 26.8% yearly return. Those growth vehicles were assembled in a friendlier climate. In 2018 the firm's then-global managing partner, Doug Leone, said roughly half its investments sat in China, a position that grew harder to hold after US-China relations soured from 2020.

The wider point concerns peers. The rest of the disclosure makes clear how hard it is to pick venture firms that keep delivering. That raises a question for institutions that fund venture: why keep committing new money to funds whose results are so mixed?

**Takeaways**
- When judging a venture allocation, compare each fund's multiple against its vintage rather than relying on the firm's reputation.
- Check whether your institution's disclosures break out per-fund multiples, since that is the data this analysis is built on.

## Amazon adds Zipline as a drone delivery partner while its own service keeps expanding
- ids: 105
- topic: Startups
- signal: notable
- url: https://tech.slashdot.org/story/26/12/19/0444218/expanding-its-speedy-drone-delivery-service-amazon-partners-with-zipline
- event: amazon zipline drone delivery
- original title: Expanding Its Speedy Drone Delivery Service, Amazon Partners With Zipline
- source: Slashdot | https://tech.slashdot.org/story/26/12/19/0444218/expanding-its-speedy-drone-delivery-service-amazon-partners-with-zipline
- author: EditorDavid
- full text: no

> Amazon had projected 1 million drone deliveries across nearly 500 cities by the end of 2026, and now it is working with a rival operator.

Amazon has announced a partnership with Zipline, a rival drone-delivery company. Back in August it had forecast roughly 1 million drone drops across close to 500 cities by year-end 2026. Its Prime Air service usually delivers within about an hour, though the company says some deliveries have arrived within minutes of checkout.

Our retrieval of the full text failed, so these details come from the summary, which cites GeekWire. The excerpt does not say which markets Zipline will serve or how the two networks will share infrastructure. The open question is whether a rival's capacity is being used to meet the 2026 projection or to reach areas outside Amazon's own sites.

## Google's LiteRT runs Gemma 4 up to 1.6 times faster on desktops with NVIDIA, Apple and Intel accelerators
- ids: 32
- topic: AI
- signal: recommended
- url: https://developers.googleblog.com/run-gemma-4-faster-on-desktop-with-new-litert-accelerators/
- event: litert gemma 4 desktop accelerators
- original title: Run Gemma 4 faster on desktop with new LiteRT accelerators
- source: Google Developers Blog | https://developers.googleblog.com/run-gemma-4-faster-on-desktop-with-new-litert-accelerators/
- author: Marissa Ikonomidis et al.
- image: https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/Gemini_Generated_Image_86eb2a6757.2e16d0ba.fill-1200x600.jpg
- read: 6 min
- full text: yes

> Three vendor-native backends sit behind one API, and the pitch is running coding and document models offline instead of paying per-token cloud costs.

Google's LiteRT runtime now runs Gemma 4 models on desktop hardware through three new vendor-native backends: NVIDIA TensorRT RTX, Apple Core AI and OpenVINO on Intel. Google says Gemma 4 runs up to 1.6 times faster, and with much less energy on neural processing units. The backends sit behind LiteRT's portable API, so developers do not need vendor-specific rewrites.

The benchmarks are specific. On an RTX 5080 at 64k context, LiteRT's TensorRT RTX backend runs prefill 1.6 times faster and decode 1.4 times faster than llama.cpp, with support up to 256k context. On a MacBook Pro with an M4 Pro, a portable Gemma 4 E2B model on Apple's Neural Engine finishes document summarisation 1.5 times faster and uses 13.2 times less energy than LiteRT's GPU path. On Intel's NPU, Gemma 4 12B decodes about 1.3 times faster at roughly half the energy per token compared with LiteRT on the integrated GPU.

These are Google's own comparisons, mostly against chosen baselines such as llama.cpp and LiteRT's own GPU path. They measure the company's backends in its chosen setups. The more durable point for developers is local inference: code generation and document work can stay on the laptop, with no per-token cloud bill and no data leaving the machine.

**Takeaways**
- Benchmark Gemma 4 26B-A4B on your own RTX or Apple hardware before choosing local inference over a cloud API.
- If your data is sensitive, check whether the NPU path runs your target model at the context length you need.

## Grafana makes Agent Observability generally available, with guards that redact PII before each model call
- ids: 56
- topic: Dev Tools
- signal: recommended
- url: https://www.infoq.com/news/2026/12/grafana-ai-agent-observability/
- event: grafana agent observability general availability
- original title: Grafana Cloud Agent Observability Reaches GA
- source: InfoQ | https://www.infoq.com/news/2026/12/grafana-ai-agent-observability/
- author: Claudio Masolo
- image: https://res.infoq.com/news/2026/12/grafana-ai-agent-observability/en/headerimage/generatedHeaderImage-1797502006633.jpg
- read: 4 min
- full text: yes

> Agents turn one request into long chains of model and tool calls, so the guards run on the request path rather than after the fact.

Grafana Labs has shipped Agent Observability as a generally available product in Grafana Cloud. The service monitors AI agents, evaluates their outputs, and provides guards and pre-release experiments. Spans written in OpenTelemetry's generative-AI format are accepted directly, so anyone already instrumented can skip buying a vendor SDK.

The product tracks latency, errors, token use and cost per agent, model and conversation. Revisions are spotted on their own whenever the system prompt changes, which makes side-by-side comparisons of quality and spend between versions straightforward. Scoring can combine model-based judges with rule-based checks like pattern matching or schema validation, and offline runs can gate CI/CD deployments. Guards sit on the request path before each model call, applying PII detection and redaction and blocking risky tool calls. Coding-agent integrations, including Claude Code, Codex and Cursor, send only metadata by default.

Grafana's argument is that classic service monitoring misses agent failures: the same question can get different answers, a wrong answer can arrive without an error, and a prompt edit can change behaviour as much as a code deploy. The open question for buyers is how closely the LLM-judge scores track real quality. The article does not test that.

**Takeaways**
- Tag telemetry with system-prompt versions so a regression can be traced to the revision that caused it.
- If an agent reads customer data, test that redaction happens before the model call, not after.

## Torvalds rewrites his kernel speculation helpers after compilers emit code that leaks a stale zero
- ids: 97
- topic: Infra
- signal: recommended
- url: https://www.phoronix.com/news/Torvalds-Fixes-Speculative-Help
- event: torvalds nospec helpers compiler null
- original title: Torvalds Adjusts His Speculative Helpers: "Pointing Fingers At Incompetent Compilers"
- source: Phoronix | https://www.phoronix.com/news/Torvalds-Fixes-Speculative-Help
- author: Michael Larabel
- image: https://www.phoronix.net/image.php?id=2026&image=torvalds_compilers
- read: 3 min
- full text: yes

> Alexei Starovoitov found that passing NULL to the helper can yield a speculative zero, and Torvalds's fix forces a true zero at compile time.

Linus Torvalds has changed the speculation helpers he added to the Linux kernel last week. Alexei Starovoitov of Meta found that passing NULL to ternary_nospec_eq could produce a speculative zero. The compiler can choose a stale register it believes holds zero, so an input that looks non-speculative in the code is not actually safe.

Torvalds's workaround is a compile-time special case: when the compiler knows the argument is zero, the helper uses an explicit xor to make the zero real. He called it hacky and said he was not proud of it. In his clang test it removed one spill in net/socket.c but added register moves elsewhere. The change landed just before the planned Linux 7.4 stable release. Torvalds says every current in-tree user of the helper ends up in the zero case, which is why he special-cased it.

Torvalds also acknowledged that any argument that had been tested against a known value could hit the same problem, so zero is not the only exposure. Whether the other cases need fixes is the question the kernel tree still has to answer.

**Takeaways**
- If you maintain kernel code that uses speculation barriers, test your helper with NULL and constant-zero arguments under the compiler version you ship.
- Pick up the Linux 7.4 stable release, since it carries this fix.

## Google's Apps Lab brings full desktop Chrome and Linux apps like Slack to Googlebooks
- ids: 133
- topic: Infra
- signal: notable
- url: https://www.theverge.com/gadgets/1059753/googlebooks-linux-chrome-apps-lab
- event: googlebook apps lab linux chrome
- original title: Linux app support fixes one of the Googlebooks’ biggest problems
- source: The Verge | https://www.theverge.com/gadgets/1059753/googlebooks-linux-chrome-apps-lab
- author: Stevie Bonifield
- image: https://platform.theverge.com/wp-content/uploads/sites/2/2026/10/asus-googlebook-android-17.jpg?quality=90&strip=all&crop=0%2C10.741906587151%2C100%2C78.516186825698&w=1200
- read: 3 min
- full text: yes

> The Linux side fixes a real gap, though most non-Chromium browsers misbehaved in the reviewer's testing.

Googlebooks shipped with the Android version of Chrome, which lacked desktop features such as multiple profiles. Google's new Apps Lab feature lets users run Linux desktop apps in their own windows. The reviewer installed the Linux build of Chrome with personal and work profiles and their usual extensions, and set it as the default browser. Apps Lab's built-in catalogue also installed desktop Slack and Discord, which the reviewer found far easier to use than the mobile versions.

Installation is simple. Download Chrome's .deb file, copy it into the Apps Lab section of the Files app and open it there. Apps Lab scans the package, installs it and creates launcher icons alongside Android apps. Linux apps can also send notifications.

Support is uneven. Of Firefox, LibreWolf, Zen and Helium, only Helium, a Chromium-based browser, worked properly in the reviewer's testing. That makes Apps Lab useful for Chromium workloads but not yet a general Linux desktop.

**Takeaways**
- If staff will use Googlebooks, check your required desktop apps against the Apps Lab catalogue before rollout.
- Confirm that the browser your team needs works under Apps Lab, since the reviewer found only Chromium-based options did.

## SVT-AV2 arrives as the first open-source AV2 video encoder, in early release-candidate form
- ids: 113
- topic: Open Source
- signal: notable
- url: https://www.phoronix.com/news/SVT-AV2-Available
- event: svt-av2 open source encoder
- original title: SVT-AV2 Available For Testing As First Open-Source AV2 Encoder
- source: Phoronix | https://www.phoronix.com/news/SVT-AV2-Available
- author: Michael Larabel
- image: https://www.phoronix.net/image.php?id=2026&image=svt_av2
- read: 1 min
- full text: yes

> The encoder is early and lacks film grain and HDR metadata, but it makes AV2 testable outside proprietary tools.

SVT-AV2 is now public as an early open-source encoder for AV2, the successor to AV1. The current version is v0.1-rc2. Intel and other parties began developing it after the AV2 v1.0 specification shipped earlier this year. It is being built as a formal AOMedia project under a BSD-3-Clause-Clear license and includes a command-line encoder called svtav2.

The encoder is aimed at video on demand, real-time communications, live streaming and still images. It is not feature-complete. Film grain synthesis, HDR metadata, colour description signalling, resize and reference scaling, switch frames, lossless coding and segmentation are all still missing. Phoronix plans to benchmark it as it matures, as it did with SVT-AV1.

For encoder developers, the immediate use is evaluation rather than deployment. Without HDR and film grain support, it fits few production pipelines yet.

**Takeaways**
- Do not put SVT-AV2 into production video pipelines until HDR metadata and film grain support land.
- Add AV2 to your benchmark harness now, so you have baseline numbers when the encoder matures.

## SDL 3.6 beta adds WebGPU and OpenXR to its GPU API and letterboxes Wayland scaling by default
- ids: 96
- topic: Open Source
- signal: notable
- url: https://www.phoronix.com/news/SDL-3.6-Beta
- event: sdl 3.6 beta release
- original title: SDL 3.6 Beta Released With New APIs, Wayland Improvements
- source: Phoronix | https://www.phoronix.com/news/SDL-3.6-Beta
- author: Michael Larabel
- image: https://www.phoronix.net/image.php?id=2022&image=sdl
- read: 2 min
- full text: yes

> The beta changes a Wayland default that will alter how stretched games look, so it needs testing before the final release.

SDL 3.5.2 is out as the beta preview of SDL 3.6, the cross-platform library that games and tools use for windows, input and graphics, including games on the Steam Runtime. The beta adds WebGPU support to SDL's GPU API, OpenXR support in the same API, and a range of new 2D rendering calls and system cursors.

The Wayland changes matter most on Linux desktops. Video-mode scaling now letterboxes by default instead of stretching the image across the screen. New properties give windows a stable identifier and a way to persist their state between Wayland sessions, plus an opt-in for custom border insets. Controller support grows too: HIDAPI now covers three GameSir pads, and the release adds OpenHarmony as a target platform.

Developers should test the letterbox default now. Games that relied on stretching will look different, and the change is easier to address before 3.6 final.

**Takeaways**
- If you ship an SDL app on Wayland, test the new letterbox default before 3.6 final, since stretched layouts will change.
- Try the WebGPU path if you are evaluating SDL for a browser-adjacent renderer.

## ChatGPT's Skydive voice control reaches Windows and opens to Plus users for an hour a week
- ids: 134
- topic: AI
- signal: recommended
- url: https://www.theverge.com/ai-artificial-intelligence/1059712/openai-chatgpt-skydive-windows-voice-control
- event: chatgpt skydive voice control windows
- original title: ChatGPT’s Skydive voice control is now on Windows
- source: The Verge | https://www.theverge.com/ai-artificial-intelligence/1059712/openai-chatgpt-skydive-windows-voice-control
- author: Jay Peters
- image: https://platform.theverge.com/wp-content/uploads/sites/2/2026/12/DSC04475_processed.jpg?quality=90&strip=all&crop=0%2C10.723165084465%2C100%2C78.55366983107&w=1200
- read: 1 min
- full text: yes

> Skydive lets people operate their computer by voice, and OpenAI says it does not save screen images or audio, though it requires broad permissions.

OpenAI has added its Skydive voice control mode to the ChatGPT desktop app for Windows, days after launching it on macOS. Skydive lets people use their voice to control what they are doing on a computer, and OpenAI has promoted its speed. The feature had been limited to Pro and Business Premium subscribers.

Until January 2, ChatGPT Plus ($20 a month) and Business Standard subscribers get one free hour of Skydive per week. Using it means granting permission to record audio and see the screen. OpenAI says it does not save screen images or audio. The Verge's tester found the speed close to eerie.

The privacy claim is a company statement, and the permissions cover both screen and microphone, which is broad. For Plus users the free window is short and closes on January 2.

**Takeaways**
- Before enabling Skydive on a work machine, check whether your company's policy allows AI tools to capture the screen and audio.
- Revoke the screen and microphone permissions after testing if you do not plan to keep using it.

## Penalising wrong answers cut a simulated AI hallucination floor by 34% to 54%
- ids: 121
- topic: AI
- signal: notable
- url: https://towardsdatascience.com/10x-more-data-cut-a-simulated-ai-hallucination-floor-by-just-34-to-54/
- event: hallucination penalty abstention simulated test
- original title: 10x More Data Cut a Simulated AI Hallucination Floor by Just 34% to 54%
- source: Towards Data Science | https://towardsdatascience.com/10x-more-data-cut-a-simulated-ai-hallucination-floor-by-just-34-to-54/
- author: Utkarsh Mangal
- full text: no

> A simulated birthday-recall test shows that negative scoring for wrong answers changes which model ranks first.

A Towards Data Science analysis uses a simulated birthday-recall test to show that the grading scheme changes model behaviour. Under standard 0/1 grading, two models both scored near 90%. Under a scheme that subtracts a point for each wrong answer, the model that abstains more ranked first.

The headline attaches a number to the effect: 10 times more data cut a simulated hallucination floor by 34% to 54%. We could retrieve only the headline and standfirst, so the methodology, the size of the test and the exact meaning of "floor" are unverified here.

The practical point is that scoring which treats a wrong answer like a skipped one rewards guessing. If your evaluation penalises confident errors, the ranking of models can change, which matters for teams choosing on accuracy alone.

**Takeaways**
- In your own evals, add a penalty or an abstain option for wrong answers and check whether the model ranking changes.
