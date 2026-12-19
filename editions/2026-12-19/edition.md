---
date: 2026-12-19
edition: 88
schema_version: 1
generated_at: 2026-12-19T01:37:04+00:00
sources_ok: 43
sources_total: 47
fetched: 399
candidates: 244
full_text: 24
---

# The Brief

- Security dominates today: a State Department shutdown that may be tied to an unpatched IIS flaw, a tax agency that sat on a known bug, and a health software outage that has left clinics without prescriptions.
- Card skimmers are back in volume, and this wave moves stolen numbers over WebRTC, a channel monitoring tools inspect less closely.
- Real-time AI is the product push of the week: GPT-Live-1.2 adds live video to voice, Meta ships a local 30B model and a developer voice model, and Google cuts the price of its mid-tier Gemini.
- Money and power: Nvidia wants a revenue share on its newest chips, server revenue hit a record on price increases, and US regulators say reverse acquihires must be reviewed.
- Infrastructure work worth reading in full: LinkedIn's careful database migration, Kafka disaster recovery with a human in the failover loop, and Kubernetes finally fixing file ownership.

# Stories

## State Department takes systems offline during probe of a critical IIS flaw
- ids: 12, 13
- topic: Security
- signal: must-read
- url: https://arstechnica.com/gadgets/2026/12/state-department-takes-systems-offline-amid-cybersecurity-investigation/
- event: state department offline nemesiis iis flaw
- original title: State Department takes systems offline amid cybersecurity investigation
- source: Ars Technica | https://arstechnica.com/gadgets/2026/12/state-department-takes-systems-offline-amid-cybersecurity-investigation/
- source: Slashdot | https://yro.slashdot.org/story/26/12/18/2133208/state-department-takes-systems-offline-amid-cybersecurity-investigation
- author: Nick Indge
- image: https://cdn.arstechnica.net/wp-content/uploads/2026/12/Exterior_of_the_United_States_Department_of_State_Harry_S_Truman_Building-2560x1440.jpg
- read: 2 min
- full text: yes

> The department says no data appears to have been improperly accessed, but it has not said whether the shutdown is connected to the flaw.

The US State Department has pulled some systems offline following what a Reuters-obtained internal memo describes as a possible security incident. A cyber response team is running the investigation, and the affected machines are expected to remain down while it proceeds. Officials have not disclosed which systems are involved or when service might resume.

The timing points toward a likely cause, though the department has not confirmed one. The incident follows the NemesIIS disclosure, a flaw tracked as CVE-2026-142748 that affects Windows web servers running ASP.NET on .NET Framework under IIS. It scores 9.8 out of 10 on CVSS, needs no authentication and can be triggered remotely. Microsoft shipped a patch on December 8, CISA added the flaw to its Known Exploited Vulnerabilities catalog the next day, and researchers soon reported attacks against government infrastructure. A patch released on December 8 does not reach every server immediately, and servers that missed it stay exposed.

An official familiar with the matter says the shutdown caused no major operational impact and that no data appears to have been improperly accessed. Those claims are unverified, and an intrusion could still surface as the investigation goes on.

**Takeaways**
- Confirm that every IIS server running ASP.NET on .NET Framework has the December 8 Microsoft patch for CVE-2026-142748 installed.
- Treat the CISA catalog listing as a deadline for any internet-facing Windows web server, not a suggestion.

## HMRC left a six-year-old WebLogic flaw unpatched, and 8.5 million people were never told
- ids: 7
- topic: Security
- signal: must-read
- url: https://therecord.media/british-tax-agency-hacked-and-never-told-victims
- event: hmrc weblogic breach million ico reprimand
- original title: British tax agency was hacked and never told 8.5M people their data was stolen
- source: therecord.media | https://therecord.media/british-tax-agency-hacked-and-never-told-victims | via Hacker News
- author: Alexander Martin
- image: https://cms.therecord.media/uploads/hm_treasury_uk_8ea4a50221.jpg
- read: 5 min
- discuss: https://news.ycombinator.com/item?id=50955223 | Hacker News | 356 points | 71 comments
- full text: yes

> The UK data watchdog has reprimanded the tax agency, which still has not told the 8.5 million people whose names and addresses were stolen.

HM Revenue and Customs knew about a flaw in one of its Oracle WebLogic servers for years before attackers exploited it. The bug, CVE-2017-10271, was first disclosed in 2017. HMRC learned of it in March 2023 and judged the risk acceptable because it planned to leave the data center where the server sat. That migration slipped, and later in 2023 attackers used the flaw to get in without being detected. They took the names and addresses of 8.5 million people.

HMRC only learned of the intrusion when Britain's National Cyber Security Centre alerted it in January 2024, roughly three months after the attackers' last recorded activity. The Information Commissioner's Office has now reprimanded the agency. Its own patch policy, set two months before it learned of the flaw, required high-risk fixes within 30 days, and the regulator measured the lapse against the government's Cyber Essentials standard, which calls for 14 days.

HMRC says it accepts the findings in full, that no customer accounts were accessed and that it has found no evidence of financial loss to taxpayers. Its own breach report warned that the people affected could be targeted by phishing or have their details sold. The open question is whether HMRC will write to those 8.5 million people. Its statement that customers do not need to contact it does not answer that.

**Takeaways**
- If a planned migration is the reason a known flaw stays unpatched, set a hard patch date anyway and track it separately from the move.

## AdvancedMD outage halts health records and e-prescribing for about 65,000 providers
- ids: 175
- topic: Security
- signal: must-read
- url: https://techcrunch.com/2026/12/18/advancedmd-takes-healthcare-software-used-by-65000-providers-offline-over-a-security-concern/
- event: advancedmd outage security concern ehr offline
- original title: AdvancedMD takes healthcare software used by 65,000 providers offline over a ‘security concern’
- source: TechCrunch | https://techcrunch.com/2026/12/18/advancedmd-takes-healthcare-software-used-by-65000-providers-offline-over-a-security-concern/
- author: Sarah Perez
- image: https://techcrunch.com/wp-content/uploads/2024/01/GettyImages-1424868032.jpg?resize=1200,800
- read: 3 min
- full text: yes

> The company has already pushed back its restoration estimate once, and it has not said when sign-ins will return.

AdvancedMD, a cloud healthcare software company, has taken its systems offline over what it calls a "security concern." Its electronic health records software serves about 65,000 practitioners at more than 14,000 US medical practices. E-prescribing, telehealth, patient portals and scheduling are all down with it, which means doctors cannot send prescriptions or reach patient records through the platform.

The trouble started on December 16, when users began seeing errors while running reports. The next day the company said its systems were temporarily offline while it investigated the concern, and it paused sign-ins as a precaution. On Thursday it expected service to return by midday Friday. On Friday morning it moved that estimate to the end of the business day on December 18. The company says protecting its systems and customers' information is a top priority, but it has not described the cause.

The outage fits a wider pattern. TechCrunch reports that other organizations, including Allstate, have taken systems offline after cyberattacks, and that many recent attacks have been linked to AI hacking tools. AdvancedMD has not said that an attacker is involved here, so the cause is still unknown. For clinics, the immediate problem is continuity of care rather than the diagnosis.

**Takeaways**
- If your practice depends on a hosted EHR for prescribing, confirm you have a downtime process for sending prescriptions by phone or fax.
- Watch AdvancedMD's status page for a root cause before deciding whether patient data needs an exposure review.

## Card skimmers hit more than 100 e-commerce sites and hide stolen numbers in WebRTC
- ids: 33
- topic: Security
- signal: must-read
- url: https://arstechnica.com/security/2026/12/credit-card-skimmer-attacks-on-e-commerce-sites-are-back-in-a-big-way/
- event: card skimmer webrtc lowes vevor spectrum
- original title: A new era of meaner, stealthier payment card skimming attacks is dawning
- source: Ars Technica | https://arstechnica.com/security/2026/12/credit-card-skimmer-attacks-on-e-commerce-sites-are-back-in-a-big-way/
- author: Dan Goodin
- image: https://cdn.arstechnica.net/wp-content/uploads/2026/12/data-theft-online-1152x648.jpg
- read: 2 min
- full text: yes

> Lowe's, Spectrum and Vevor are among the victims, and the code sends stolen card numbers over a channel that monitoring tools watch less closely.

Card-skimming code is back on e-commerce sites in volume. Security firm InfoHawk reports card-stealing infections on more than 100 popular properties since September, including Lowe's, Spectrum and Vevor. Those three sites alone had 77 million visitors in November. The malicious code alters the payment card processing files so that it captures card details as shoppers type them in.

Two features set this wave apart. First, the skimmers behave differently depending on the visitor, their location, the time and their consent choices, which makes a single test unlikely to catch them. Second, they move data using WebRTC, the protocol browsers use for video calls, instead of ordinary HTTP requests. Ars reports that the traffic appeared to run through a Cloudflare relay, which helps it blend into legitimate WebRTC traffic. Security tools often inspect HTTP requests more closely than this channel.

The entry points varied. The Lowe's and Vevor files were altered through compromises of the sites themselves, while the Spectrum change came through a compromised outside supplier. Report-URI confirmed that the Lowe's skimmer exfiltrated data by making a test card transaction. What remains unknown is how many shoppers' card numbers were captured and how long the code ran undetected on each site.

**Takeaways**
- Audit the third-party scripts and supplier-hosted files your checkout pages load, since the Spectrum case came through a supplier.
- Flag outbound WebRTC connections from checkout pages in your monitoring, because HTTP-only filters will miss them.

## Google launches Gemini Helium, a cheaper mid-tier model that matches Hydrogen's top score
- ids: 5, 185, 229
- topic: AI
- signal: must-read
- url: https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/
- event: gemini helium google model launch
- original title: Gemini Helium
- source: blog.google | https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/ | via Hacker News
- source: The New Stack | https://thenewstack.io/google-gemini-helium-model/
- source: VentureBeat | https://venturebeat.com/technology/google-launches-new-faster-more-capable-low-end-ai-model-gemini-helium-at-1-50-7-50-and-251-tokens-per-second
- author: Koray Kavukcuoglu
- image: https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-helium__blog-cover.width-1300.png
- read: 7 min
- discuss: https://news.ycombinator.com/item?id=50953587 | Hacker News | 609 points | 484 comments
- full text: yes

> It lands five weeks after Hydrogen at $1.50 in and $7.50 out per million tokens, with a 1 million-token context window.

Google has released Gemini Helium, a mid-tier model aimed at high-volume work, parallel subagents and coding agents. At its default thinking setting, Google says, Helium matches Hydrogen's top intelligence score while using over 40% fewer output tokens. In internal live coding tests, it cuts estimated costs by 20 to 30 percent at medium thinking and finishes coding turns up to twice as fast at the highest setting.

The benchmark claims cover several areas. On Artificial Analysis's Intelligence Index v5.1, Helium scores 55 at its highest thinking level, up from 50 for Hydrogen. On Arena's WebDev leaderboard it gains 56 points over Hydrogen, reaching 1,755. Google also reports 40% fewer developer cancellations or reverts in its live internal coding tests. Those are mostly Google's own measurements, so independent evaluations will matter more than the headline figures.

Helium has a 1 million-token context window and rolls out in the Gemini API, Google AI Studio, Antigravity, the Gemini app and to AI Pro and Ultra subscribers in AI Mode. Google positions it as the fast worker beside a larger model: Gemini Neon plans and coordinates harder work while Helium handles research, file lookups and scoped edits. The design claim is that Helium makes targeted changes instead of rewriting code around them.

**Takeaways**
- Run Helium against your current coding model on your own tasks, and count reverts as well as passing tests.
- Compare cost per completed task, not per token, since Helium's lower output counts drive most of the savings.

## OpenAI's GPT-Live-1.2 lets ChatGPT listen, speak and watch a live video feed at once
- ids: 8, 167
- topic: AI
- signal: must-read
- url: https://openai.com/index/introducing-gpt-live-1-2/
- event: gpt live full duplex video voice
- original title: GPT‑Live‑1.2 with full-duplex video
- source: openai.com | https://openai.com/index/introducing-gpt-live-1-2/ | via Hacker News
- source: Slashdot | https://slashdot.org/story/26/12/18/1945244/openais-new-gpt-live-12-model-listens-speaks-and-sees-all-at-once
- image: https://images.ctfassets.net/kftzwdyauwt9/6ovMGFKAgBbIuf1Mm3ScD0/1df26d1f3c8dad304b3451ec3dee6e3f/chatgpt-voice-cup-social.png?w=1600&h=900&fit=fill
- read: 7 min
- discuss: https://news.ycombinator.com/item?id=50953208 | Hacker News | 397 points | 171 comments
- full text: yes

> GPT-Live-1.2 is now the default voice model for paid ChatGPT plans and is available in the API with full-duplex video.

OpenAI has released GPT-Live-1.2, a voice model that can listen, speak and see at the same time. It extends the full-duplex audio design of GPT-Live-1 to live video, so the model keeps processing speech and camera or shared-screen frames while it talks. It decides when to respond and when to hand harder reasoning to OpenAI's frontier models.

The practical uses are straightforward. A user can point the camera at furniture during assembly for step-by-step guidance, translate street signs while traveling, or talk through a form on the phone's screen. OpenAI says the camera is active only when a user turns on live video, and that screen sharing starts only when the user shares it. Paid tiers including Plus, Pro, Business and Enterprise now default to it, and live video and screen sharing work on iOS and Android. Free and Go users get a lighter variant called GPT-Live-1.2 Quip.

Developers can use GPT-Live-1.2 in the API, including full-duplex video. OpenAI also added 15 voices in ChatGPT and 10 in the API, bringing the totals to 41 across 11 languages in ChatGPT and 40 in the API. The unresolved questions are how well continuous video holds up outside demos and how much a camera that stays live for a whole session changes the privacy picture.

**Takeaways**
- If you are building on the API, test full-duplex video with real camera latency before committing it to a product.
- Review your organization's ChatGPT settings for live video and screen sharing before staff enable them.

## Anthropic releases Claude Conjectures: several hundred biology leads and $100 million to test them
- ids: 76, 146
- topic: AI
- signal: recommended
- url: https://www.anthropic.com/conjectures
- event: claude conjectures anthropic biology catalog grants
- original title: Claude Conjectures
- source: anthropic.com | https://www.anthropic.com/conjectures | via TLDR Tech
- source: TechRadar | https://www.techradar.com/ai-platforms-assistants/claude/this-is-one-of-the-defining-moments-in-human-history-anthropic-cofounder-on-how-whats-coming-in-ai-might-feel-like-10-times-this-year
- image: https://assets.claude.com/cf14c0d1a64956bd9e98ebce5e1789946ed4b72b.jpg
- read: 10 min
- full text: yes

> Each entry is a claim backed by evidence but not yet confirmed by experiment, and Anthropic is funding researchers to run the tests.

Anthropic has published Claude Conjectures, an open catalog of several hundred candidate discoveries in biology. Teams of Claude agents searched publicly available genomics data over two months and produced tens of thousands of candidates, which Anthropic's scientists then curated down to the list now published. Each conjecture makes one specific claim, describes the evidence for it, explains why it could matter and suggests follow-up research.

The catalog spans the tree of life. It includes a claim that some genetic codes are read eight letters at a time instead of three, a previously overlooked gene active in the human brain, naturally occurring gene editors that might become medical tools, a form of RNA splicing in human cells that could bear on some post-viral autoimmune diseases, and a new family of olfactory receptors that might explain sharks' keen sense of smell. Anthropic uses "conjecture" for claims that are more developed than a hypothesis but not yet confirmed by experiment, and it says its own lab has begun testing some of them.

Up to $100 million in grants is available for scientists who want to pursue the conjectures, with applications submitted through a form on each catalog entry. The open question is how many of these survive experiments. Anthropic chose the several hundred from tens of thousands of candidates itself, so its selection process will matter as much as the eventual results.

**Takeaways**
- Read the evidence behind a conjecture in the catalog before applying for a grant on it.

## 1Password drops corporate Linux devices after a fake recruiter's coding test led to a breach
- ids: 163
- topic: Security
- signal: recommended
- url: https://linux.slashdot.org/story/26/12/18/2045233/1password-to-ditch-corporate-linux-devices-after-fake-bogus-job-interview-led-to-breach
- event: 1password fake recruiter linux breach
- original title: 1Password To Ditch Corporate Linux Devices After Fake Bogus Job Interview Led To Breach
- source: Slashdot | https://linux.slashdot.org/story/26/12/18/2045233/1password-to-ditch-corporate-linux-devices-after-fake-bogus-job-interview-led-to-breach
- author: BeauHD
- full text: no

> A developer ran a malicious coding exercise on a personal computer, and the attackers stole private source code and customer data.

1Password is phasing out corporate Linux devices after a breach that began with a fake job interview. A LinkedIn message from a recruiter posing as a hiring manager at a large European fintech led a developer to a backend engineering exercise. On November 14 the developer ran the coding exercise the recruiter supplied, on a personal computer. The company disclosed the breach last month and this week published its root-cause analysis and a technical breakdown of the intrusion.

This story was available only as a short excerpt, so the account here comes from its opening section. It does not cover how the exercise's code ran or how far the intruders moved once inside. The company's decision to retire corporate Linux machines is the concrete response, and the root-cause report is where the mechanics would be checked.

**Takeaways**
- Treat coding exercises from unfamiliar recruiters as untrusted code, and run them in an isolated, disposable environment rather than on a personal machine.

## EFF launches a free extension that strips AI overviews from Google and Bing, and asks Google for a switch
- ids: 131, 132
- topic: Security
- signal: recommended
- url: https://techcrunch.com/2026/12/18/eff-calls-on-google-to-let-everyone-turn-off-ai-in-search-launches-an-ai-removing-extension/
- event: eff just links ai overviews google
- original title: EFF calls on Google to let everyone turn off AI in Search, launches an AI-removing extension
- source: TechCrunch | https://techcrunch.com/2026/12/18/eff-calls-on-google-to-let-everyone-turn-off-ai-in-search-launches-an-ai-removing-extension/
- source: Slashdot | https://yro.slashdot.org/story/26/12/17/2357239/eff-to-google-give-everyone-a-choice-over-ai-in-search
- author: Sarah Perez
- image: https://techcrunch.com/wp-content/uploads/2019/10/google-search-app-ios.jpg?resize=1200,644
- read: 2 min
- full text: yes

> Google has agreed to let schools turn off AI in Search as part of a $1 billion FTC settlement, and the EFF wants everyone to get that option.

The Electronic Frontier Foundation is pressing Google to let every user turn off AI in Search, and in the meantime it has released a browser extension that does it. Just the Links removes AI overviews from Google and Bing and works across Chrome, Safari, Firefox, Edge, Brave and Vivaldi, and on mobile in Firefox and Safari. The EFF says it blocks the overviews entirely and does not collect or share user data.

The argument leans on Google's own position. Google had said AI and Search were too deeply integrated to disable one while keeping the other, but the FTC settlement now requires a setting that does exactly that for schools. The EFF also calls Google's AI answers "self-preferencing from a monopolist," since answers delivered on the results page keep users from visiting the sites they draw on. Alternatives such as DuckDuckGo and Brave Search already let users disable AI features.

The EFF concedes its extension is a stopgap, because only users annoyed enough to look for it will install it. Its proposal asks for granular control that needs no extra installs and works without logging in. The article does not report a Google response to that request.

**Takeaways**
- Check the permissions of any AI-blocking browser extension before installing it, even one that says it collects no data.

## Apple delays Live Rewind and Siri Recap, two always-listening Apple Watch features, after privacy backlash
- ids: 155
- topic: Security
- signal: recommended
- url: https://apple.slashdot.org/story/26/12/18/218249/apple-delays-ai-always-listening-features
- event: apple live rewind siri recap delay
- original title: Apple Delays AI Always Listening Features
- source: Slashdot | https://apple.slashdot.org/story/26/12/18/218249/apple-delays-ai-always-listening-features
- author: BeauHD
- full text: no

> Both features listen continuously to the wearer's surroundings to produce transcripts or AI summaries, and Apple says they are opt-in.

Apple is holding back the general release of Live Rewind and Siri Recap, a pair of Apple Watch features that listen in on a wearer's environment to produce transcripts or AI summaries. The delay follows a privacy backlash. This story was available only as a short excerpt, so these details come from its opening section, and the full reporting was not retrievable.

Apple describes the features as part of Audio Intelligence and says they are opt-in for Apple Watch Series 12 and Apple Watch Ultra 4 owners. 404 Media's Joseph Cox argues the episode is a privacy misstep for a company that has long positioned itself as privacy-first while entering AI wearables. Whether Apple changes the design or only the timing is the open question.

## Etched and OpenAI's models produce a kernel at 97% of hardware roofline in 28 hours
- ids: 72
- topic: AI
- signal: recommended
- url: https://openai.com/index/faster-inference-with-etched
- event: openai etched kimi kernel inference
- original title: From better models to faster inference with Etched
- source: OpenAI Blog | https://openai.com/index/faster-inference-with-etched
- image: https://images.ctfassets.net/kftzwdyauwt9/1ENI32BV0qrNfiSrp86w5o/74562cc0a8457d110162782679d30b6d/from-better-models-to-faster-inference-with-etched-social.png?w=1600&h=900&fit=fill
- read: 2 min
- full text: yes

> The models had never seen Etched's architecture in training, and they learned to write for it from documentation alone.

OpenAI and Etched report that OpenAI's models wrote a numerically accurate kernel for the Gated MLA layer of Kimi-K3 on Etched hardware, then tuned it to 97% of the chip's estimated roofline in 28 hours. Roofline is the performance ceiling set by a workload and the hardware's compute and memory bandwidth, so 97% leaves little room to improve. The models received documentation for Etched's programming model and architecture, neither of which was in their training data.

The other results are more specific. On an already optimized Kimi-K3 implementation, the models raised prefill throughput per chip by 14.2% in 30 hours, with outputs above 0.999 cosine similarity to the original. For DeepSeek-V3.1 671B, decode performance improved 27% at concurrency 1, 49% at concurrency 16 and 116% at concurrency 256. A Kimi KDA decode kernel at concurrency 8 gained 21.25% over the baseline that engineers had tuned by hand.

The evidence comes from one vendor's demonstration on one new chip. The broader claim, that new accelerators can be brought up in days rather than the weeks or months teams usually need, is a hypothesis until other hardware shows the same result.

## FTC and DOJ say reverse acquihires must be reported under antitrust law
- ids: 149
- topic: Startups
- signal: recommended
- url: https://www.theverge.com/policy/1059671/ftc-doj-reverse-acquihires-antitrust
- event: ftc doj reverse acquihire antitrust policy
- original title: FTC and DOJ say that reverse acquihires need to go through antitrust review
- source: The Verge | https://www.theverge.com/policy/1059671/ftc-doj-reverse-acquihires-antitrust
- author: Jay Peters
- image: https://platform.theverge.com/wp-content/uploads/sites/2/2025/03/STKS500_FTC_B.jpg?quality=90&strip=all&crop=0%2C10.732984293194%2C100%2C78.534031413613&w=1200
- read: 1 min
- full text: yes

> The agencies say deals that take a startup's talent and license its technology still count as acquisitions that must be reported.

The FTC and the Justice Department have issued a policy statement saying that reverse acquihires, in which one company hires a startup's staff and licenses its technology, must be reported under antitrust law. The agencies say it is against the law for merging parties not to report transactions that involve both people and technology under the Hart-Scott-Rodino Act, and that failing to report could lead to legal action.

The statement targets a structure that has spread through AI. The article cites Microsoft's 2024 arrangement with Inflection AI, which brought in co-founder Mustafa Suleyman and most of the staff and came with a $650 million fee to license the technology. The agencies' position is that hiring a competitor's team and paying to license its technology does not avoid review.

A policy statement sets out the agencies' position rather than changing the statute, so enforcement against a specific deal is what will show how far it reaches.

## Nvidia offers cloud providers a revenue split on Vera Rubin 200 chips, taking about the first $5 an hour
- ids: 74
- topic: Infra
- signal: recommended
- url: https://www.bloomberg.com/news/articles/2026-12-17/nvidia-proposes-new-revenue-sharing-terms-to-cloud-providers?accessToken=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzb3VyY2UiOiJTdWJzY3JpYmVyR2lmdGVkQXJ0aWNsZSIsImlhdCI6MTc5NzU3Mjg5NCwiZXhwIjoxNzk4MTc3Njk0LCJhcnRpY2xlSWQiOiJUUTZERzNUOTZPU0cwMCIsImJjb25uZWN0SWQiOiJBOEExRDhFQTI5OTc0OTRGQTQ1QUE2REJBMjAwNTM3MSJ9.EoVuE0FYQAZC7QTsXMiIVWk6J5hF_PQnAvrEow0iWCQ&amp;amp;utm_source=tldrnewsletter
- event: nvidia vera rubin revenue sharing cloud
- original title: Nvidia Proposes New Revenue-Sharing Terms to Cloud Providers
- source: bloomberg.com | https://www.bloomberg.com/news/articles/2026-12-17/nvidia-proposes-new-revenue-sharing-terms-to-cloud-providers?accessToken=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzb3VyY2UiOiJTdWJzY3JpYmVyR2lmdGVkQXJ0aWNsZSIsImlhdCI6MTc5NzU3Mjg5NCwiZXhwIjoxNzk4MTc3Njk0LCJhcnRpY2xlSWQiOiJUUTZERzNUOTZPU0cwMCIsImJjb25uZWN0SWQiOiJBOEExRDhFQTI5OTc0OTRGQTQ1QUE2REJBMjAwNTM3MSJ9.EoVuE0FYQAZC7QTsXMiIVWk6J5hF_PQnAvrEow0iWCQ&amp;amp;utm_source=tldrnewsletter | via TLDR Tech
- full text: no

> Nvidia wants multi-year commitments under a model where its share depends on what cloud providers charge customers.

Nvidia is seeking multi-year commitments from cloud providers to use its Vera Rubin 200 chips under a new business model. Under the proposal, Nvidia would split revenue according to the price the cloud provider charges customers, and it has proposed taking roughly the first $5 per hour. This story was available only as a short excerpt, so these terms come from its opening section, and the full article was not retrievable.

The arrangement applies only to non-US shipments of Vera Rubin chips for now, though Nvidia is considering the same approach for some US deployments. That makes it a change in how Nvidia gets paid for capacity. It would share in what a cloud provider earns per hour rather than only selling the hardware.

## Server revenue hit a record $227.6 billion in Q3 2026, and rising prices did most of the work
- ids: 156
- topic: Infra
- signal: recommended
- url: https://www.techradar.com/pro/ai-demand-sends-global-server-revenues-booming-with-gpu-accelerated-systems-accounting-for-over-half
- event: idc server revenue record gpu prices
- original title: AI demand sends global server revenues booming — with GPU-accelerated systems accounting for over half
- source: TechRadar | https://www.techradar.com/pro/ai-demand-sends-global-server-revenues-booming-with-gpu-accelerated-systems-accounting-for-over-half
- author: Rahim Amir
- image: https://cdn.mos.cms.futurecdn.net/EXMLBYo5k7EwcuyYg9vmmM-2560-80.jpg
- read: 6 min
- full text: yes

> Unit shipments grew 30.7% to 5.52 million, but average selling prices climbed 51% as memory costs rose.

Server makers booked a record $227.6 billion in Q3 2026 according to IDC, nearly double the year-earlier figure and 36.8% above the prior quarter's record. Accelerator-equipped machines did most of the work: GPU systems brought in $130.4 billion, or 57.3% of the total, and custom ASIC and FPGA systems added $27.3 billion more.

Price is doing most of the work here. Shipments rose 30.7% to 5.52 million, while average selling prices climbed 51%. A typical GPU server now lists near $213,900, compared with about $138,800 a year ago, and a plain server without accelerators went from roughly $10,100 to $15,500. Suppliers point to memory and flash cost increases and scarce components, and IDC's analyst credits price rises in every server class for most of the revenue gain.

For buyers, server budgets are rising faster than the number of machines being purchased. Capacity plans built on last year's per-server prices will undershoot if memory costs stay high. The IDC data does not say whether prices will fall once supply catches up.

## OpenAI's Intelligent UI lets ChatGPT answer with purpose-built interfaces instead of Markdown
- ids: 14, 15
- topic: AI
- signal: recommended
- url: https://openai.com/index/how-we-built-intelligent-ui
- event: openai intelligent ui chatgpt response format
- original title: How we built Intelligent UI in ChatGPT
- source: OpenAI Blog | https://openai.com/index/how-we-built-intelligent-ui
- source: The New Stack | https://thenewstack.io/chatgpt-intelligent-ui-compiler/
- image: https://images.ctfassets.net/kftzwdyauwt9/6bhvTXKW1JPm2mO2KzI88c/44a3409e56c69f6f31ed69781b376c3c/how-we-built-intelligent-ui-social.png?w=1600&h=900&fit=fill
- read: 12 min
- full text: yes

> The change replaces text-only answers with a format that specifies layout and interaction, backed by a server-side compiler and a client runtime.

OpenAI has published a technical account of Intelligent UI, the system that lets ChatGPT answer some questions with an interface built for that answer rather than plain text. The core change is a richer response format that specifies layout and interactivity together. Supporting it required a server-side compiler, a client runtime and platform-native renderers in ChatGPT's response stack, which OpenAI describes as some of the largest changes to that system since launch.

The post explains why Markdown ran out of room. It was compact, easy to stream and well represented in training data, but it can express only text, tables and headings. The first alternative OpenAI tried was letting the model write inline HTML, the obvious next step because the models already knew it and it displayed easily in browsers and mobile WebViews. The move past HTML is where the compiler and renderers come in, and the post's technical sections are the place to read the details, since this story was available only in part.

## Meta's Muse Realtime Voice opens a speech model to developers with background delegation
- ids: 88
- topic: AI
- signal: recommended
- url: https://research.meta.ai/blog/muse-realtime-voice
- event: meta muse realtime voice delegation
- original title: Meta's Muse Realtime Voice
- source: research.meta.ai | https://research.meta.ai/blog/muse-realtime-voice | via TLDR AI
- author: Meta Superintelligence Labs
- image: https://research.meta.ai/articles/muse-realtime-voice/social/muse-realtime-voice-social-v2.webp
- read: 3 min
- full text: yes

> The voice model keeps talking while a Muse text model or the developer's own agent works on the task in the background.

Meta has launched Muse Realtime Voice, a model that converts speech to speech for voice agents, and developers can call it through the Meta Model API. The model keeps the call moving itself and passes heavier jobs to a Muse text model or to the developer's own agent. Returned results are slotted into the next turn, which keeps the voice model from interrupting the caller.

Developers can tune which questions stay with the voice model and which get delegated, the response delay after a caller stops talking, and the persona, delivery and voice it uses. The voice catalog exceeds 200 presets. The model does a small amount of reasoning before it speaks to keep responses fast, and Meta reports gains in reasoning, long-context instruction following and multilingual reasoning from research experiments. In an airline support demo, the model handled rebooking, fare questions and flight searches while the conversation continued.

Meta says the model is strong on agentic voice tasks at lower cost, but the benchmarks cited are ones Meta selected. Teams weighing it against other voice APIs should test on their own calls.

**Takeaways**
- Test the delegation path end to end, because a slow background result can produce an awkward pause or a late answer in a live call.

## Meta's Muse Glimmer 1.5 is a 30-billion-parameter open model for local agents and coding
- ids: 1, 2
- topic: AI
- signal: notable
- url: https://dev.meta.ai/models/muse-glimmer
- event: muse glimmer meta open model local
- original title: Muse Glimmer 1.5
- source: dev.meta.ai | https://dev.meta.ai/models/muse-glimmer | via Hacker News
- source: The New Stack | https://thenewstack.io/meta-muse-glimmer-1-5-local/
- image: https://dev.meta.ai/social/og-build-with-muse.png
- read: 2 min
- discuss: https://news.ycombinator.com/item?id=50957517 | Hacker News | 289 points | 94 comments
- full text: yes

> The weights ship under Apache 2.0, so developers can fine-tune, quantize and deploy them anywhere from a supported GPU to a compatible Mac.

Meta has built a 30-billion-parameter dense multimodal model that fits on a single consumer GPU or a compatible Mac or PC. Meta says it delivers the best agentic and coding performance in its size class. It supports reliable tool calling, keeps state across restarts, and can analyze what is on screen and act through connected tools, all on the user's own machine.

Meta documents deployment through vLLM, llama.cpp and ExecuTorch for phones and edge devices, and it recommends speculative decoding with a smaller draft model. The benchmark results are Meta's own. For a local model aimed at agents, the practical test is whether its behavior holds up through long sessions on the hardware you actually have.

**Takeaways**
- Benchmark Glimmer 1.5 on your own agent workload, since its headline coding and agentic scores come from Meta.

## Agent pull requests get repaired about twice as often as human ones, and PR size explains most of the gap
- ids: 86
- topic: Dev Tools
- signal: recommended
- url: https://siddhantkhare.com/writing/what-happens-after-an-agent-pull-request-merges
- event: agent pull requests bad merges study
- original title: What happens after an agent pull request merges
- source: siddhantkhare.com | https://siddhantkhare.com/writing/what-happens-after-an-agent-pull-request-merges | via TLDR AI
- author: Siddhant Khare
- image: https://siddhantkhare.com/api/og?title=What+happens+after+an+agent+pull+request+merges&description=In+200+popular+repositories%2C+13.7%25+of+agent+pull+requests+were+reverted+or+fixed+within+28+days%2C+against+7.0%25+of+human+ones.+Most+of+the+gap+was+size.+Human+review+did+not+predict+which+agent+pull+requests+went+bad.+Passing+CI+did%2C+a+little.&tags=ai%2Cagents%2Ccode-review%2Cresearch%2Cengineering&date=2026-12-17T22%3A00%3A00%2B05%3A30&readingTime=17
- read: 15 min
- full text: yes

> A study of 84,589 merged pull requests across 200 repositories found agent-written changes were reverted or fixed more often within 28 days, but the cause is not established.

The author traced every line added by 84,589 pull requests merged between September 1 and October 26, 2026, into 200 popular public repositories, then checked for 28 days whether a later change reverted those lines or fixed them. Of the 66,767 pull requests carrying an agent's marker, 13.7% were bad merges, against 7% for human pull requests, per the summary. A merge counts as bad when it was reverted, or when a later fix changed at least two of its lines and those lines made up at least half of the fix in tracked pull requests.

The author says size explains most of the gap, since agent pull requests tend to be larger. Every number is an association in public repositories, and the study does not show that agents, reviews or tests cause the difference. The classification was checked on a sample of 200 flagged and unflagged pull requests, but the checking was done by two AI models rather than people, which the author flags as a limit.

**Takeaways**
- When reviewing agent pull requests, check diff size first, since the study ties most of the extra repair work to size.

## TypeScript 7.1 adds import attributes to ambient modules and an experimental WebAssembly build
- ids: 94
- topic: Languages
- signal: recommended
- url: https://devblogs.microsoft.com/typescript/announcing-typescript-7-1/
- event: typescript 7.1 import attributes ambient modules
- original title: Announcing TypeScript 7.1
- source: devblogs.microsoft.com | https://devblogs.microsoft.com/typescript/announcing-typescript-7-1/ | via TLDR Dev (Web Dev)
- author: Daniel Rosenwasser
- image: https://devblogs.microsoft.com/typescript/wp-content/uploads/sites/11/2026/12/ts7-1-stable-1.png
- read: 20 min
- full text: yes

> The release also adds a new compiler API and an experimental WebAssembly package for running the compiler in browsers and WASI runtimes.

TypeScript 7.1 lets ambient module declarations specify import attributes. That matters for tools that handle non-JavaScript imports. A declaration can now say whether a CSS import returns plain text or a CSSStyleSheet, so the type checker knows which one a bundler will supply. Import attributes such as type: "json" tell a runtime how to interpret an import, and browsers cannot reliably infer that from a file extension.

Beyond that change, 7.1 brings speed and memory improvements since the beta and release candidate, a broader API and new defaults for content mapper packages. It adds a --disableDynamicImportExtensionRewriting option. The experimental WebAssembly package makes it easier to run the compiler in browsers and WASI runtimes, and the package is marked experimental, so it should be treated as a prototype for now.

**Takeaways**
- If you use custom type declarations for CSS or JSON imports, add import attributes to those ambient declarations and rerun the build.

## LinkedIn's Database Pin keeps reads consistent while it moves financial systems from Oracle to MySQL
- ids: 39
- topic: Infra
- signal: recommended
- url: https://www.infoq.com/news/2026/12/linkedin-database-pin-migration/
- event: linkedin database pin oracle mysql migration
- original title: LinkedIn Uses Database PIN to Preserve Consistency During Live Database Migrations
- source: InfoQ | https://www.infoq.com/news/2026/12/linkedin-database-pin-migration/
- author: Leela Kumili
- image: https://res.infoq.com/news/2026/12/linkedin-database-pin-migration/en/card_header_image/generatedCard-1797117605177.jpg
- read: 3 min
- full text: yes

> Short-lived routing records send each entity's traffic to the database holding its latest write until replication catches up.

LinkedIn's Business Platform moved payments, billing, quoting, contracts and ordering from Oracle to MySQL without interrupting customer traffic. The hard problem was asynchronous replication: a write can succeed on one database while a read, arriving at another, sees stale data. That could show stale financial data or inconsistent order states. LinkedIn evaluated five migration approaches, including dual writes and distributed locking, and found a trade-off in each.

The chosen mechanism, Database Pin, stores a short-lived record for each entity. Each read or write first consults the pin store through a routing library, and an active pin takes priority over the migration flag. Writes refresh the pin, and its time-to-live is set to cover replication lag. It builds on LinkedIn's Entity Routing Service, which has kept an entity's traffic in one data center for more than a decade, though single-data-center deployments do not need that service.

The design offers a strict mode, which rejects a write unless its pin is persisted first, and a lenient mode that favors availability. By default, if the pin store is unavailable, routing falls back to the feature flag. LinkedIn acknowledges that this can expose recently migrated entities to stale reads, so the design trades guaranteed consistency for availability during a store outage.

## Managed Kafka disaster recovery across two regions: one address, a human-approved failover, no lost confirmed messages
- ids: 134
- topic: Infra
- signal: recommended
- url: https://dev.to/gde/managed-kafka-disaster-recovery-across-regions-one-address-one-approval-every-confirmed-message-14bb
- event: managed kafka disaster recovery mirrormaker
- original title: Managed Kafka disaster recovery across regions: one address, one approval, every confirmed message delivered
- source: Dev.to | https://dev.to/gde/managed-kafka-disaster-recovery-across-regions-one-address-one-approval-every-confirmed-message-14bb
- author: Miguel Moreno
- image: https://media2.dev.to/dynamic/image/width=1200,height=627,fit=cover,gravity=auto,format=auto/https%3A%2F%2Fdev-to-uploads.s3.us-east-2.amazonaws.com%2Fuploads%2Farticles%2Fe3ir6x42g5zvnrgu27sp.png
- read: 16 min
- full text: yes

> The design is active-passive, replicates with MirrorMaker 2 and keeps client configuration unchanged so applications never need to know which cluster they are on.

A team running Java microservices on Google Cloud describes disaster recovery for its messaging layer: a Managed Service for Apache Kafka cluster in europe-west1, a second cluster in europe-west4, and a Schema Registry. Managed Kafka clusters are regional, so surviving a region loss requires a second cluster, continuous replication and a way for clients to move without being reconfigured.

The team rejected several shortcuts. Writing to both clusters at once creates replication loops and conflicting order. A DNS alias works only if clients accept both clusters' certificates, which means touching every client. Listing both clusters in one bootstrap list fails because Kafka treats every address as the same cluster, and offsets do not carry across. The design they chose is active-passive: MirrorMaker 2 runs on Managed Kafka Connect in the second region, topics keep identical names, and a person approves any failover, since failing over pauses writes, forces a rebuild and redelivers messages.

The post also reports measurements from a synthetic producer and consumer. Those results are the evidence to check before copying the design.

## Kubernetes volumes can now set file owners without a root init container
- ids: 30
- topic: Infra
- signal: notable
- url: https://kubernetes.io/blog/2026/12/18/kubernetes-v1-38-atomic-write-volume-user-fields-beta/
- event: kubernetes volume file owner uid beta
- original title: Kubernetes v1.38: A Better Way to Configure File Owner of Volume Files
- source: Kubernetes Blog | https://kubernetes.io/blog/2026/12/18/kubernetes-v1-38-atomic-write-volume-user-fields-beta/
- author: Gavin Lam
- read: 2 min
- full text: yes

> User ownership fields for configMap, secret, downwardAPI and projected volumes reached beta in Kubernetes 1.38, enabled by default.

Kubernetes 1.38 promotes the file user ownership fields for configMap, secret, downwardAPI and projected volumes to beta, and the AtomicWriteVolumeUserFields feature gate is on by default. Volumes previously created files owned by root, which breaks software such as MongoDB replica set key files and SSH host keys that demand specific owners. The old workaround was an init container running chown as root, and the restricted Pod Security Standard forbids that.

The new fields work at two levels. A defaultUser on a volume sets the owner UID for all of its data files when they are created, and an item-level user field overrides it for a single file. In a projected volume, files without a user field stay owned by root, so each source needs the field set explicitly where ownership matters. The Volumes documentation covers the User ownership section in full.

**Takeaways**
- If MongoDB or sshd runs in pods under the restricted Pod Security Standard, replace the root chown init container with defaultUser on the volume once the cluster is on 1.38.

## Linux's next kernel brings Rust SR-IOV and VFIO groundwork for future drivers
- ids: 199
- topic: Languages
- signal: notable
- url: https://www.phoronix.com/news/Linux-7.5-Rust-SR-IOV-VFIO
- event: linux rust sr iov vfio kernel
- original title: Rust SR-IOV & VFIO Infrastructure Coming For Linux 7.5
- source: Phoronix | https://www.phoronix.com/news/Linux-7.5-Rust-SR-IOV-VFIO
- author: Michael Larabel
- image: https://www.phoronix.net/image.php?id=2026&image=rust_sriov
- read: 1 min
- full text: yes

> The new infrastructure adds Rust PCI SR-IOV support and a sample driver, with more than a thousand lines of new code from this work alone.

Danilo Krummrich has queued Rust PCI SR-IOV support and the prerequisites for Rust VFIO in the driver-core-next branch ahead of the Linux 7.5 merge window. SR-IOV lets one physical device expose virtual functions that can be handed to virtual machines, and the patches bring that support into the Rust PCI core along with a new sample driver. The work continues a year in which Linux 7.4 added more than 17,000 lines of Rust kernel code, and it prepares the ground for Rust drivers that need VFIO. Linux 7.5 stable is expected around the end of February.

## Ubuntu 27.04 will ship GCC 16 as its default C and C++ compiler
- ids: 174
- topic: Languages
- signal: notable
- url: https://www.phoronix.com/news/Ubuntu-27.04-Default-GCC-16
- event: ubuntu gcc default compiler release pocket
- original title: GCC 16 To Serve As The Default Compiler In Ubuntu 27.04
- source: Phoronix | https://www.phoronix.com/news/Ubuntu-27.04-Default-GCC-16
- author: Michael Larabel
- image: https://www.phoronix.net/image.php?id=2026&image=ubuntu_2610_gcc_2
- read: 2 min
- full text: yes

> Ubuntu 26.10 kept GCC 15 as its default even though GCC 16.1 had been out since April, so the switch arrives a release late.

The gcc-defaults package that selects Ubuntu's default compiler now points to GCC 16 in the 27.04 release pocket, with a version bump to 16.2. Ubuntu 27.04 releases at the end of April. GCC 16.1 brought znver6 targeting for AMD Zen 6, better error messages, Arm AGI CPU support and wider coverage of recent C and C++ features, and Ubuntu's 26.10 release did not use it by default.

The next question is GCC 17, which is due upstream around April. Ubuntu has usually made the new GCC the default for its xx.10 release, and the 26.10 decision broke that habit. Whether GCC 17 lands in 27.10 or waits for 28.04 is still open. Anyone packaging software for Ubuntu should expect default-compiler builds to move to GCC 16 in the spring.

## Git 2.98.0 release candidate previews Git 3.0, which will make SHA-256 the default
- ids: 35
- topic: Open Source
- signal: notable
- url: https://lwn.net/SubscriberLink/1113183/274435b7696666a2/
- event: git sha256 default hash release
- original title: Git prepares for its 3.0 release
- source: lwn.net | https://lwn.net/SubscriberLink/1113183/274435b7696666a2/ | via Lobsters
- author: Daroc Alden December
- read: 7 min
- full text: yes

> Git 2.99 will be the final 2.x release and a long-term-support line for projects that cannot take breaking changes, due in April 2027.

Junio Hamano announced the second release candidate for Git 2.98.0 on December 15. It adds features and a substantial amount of preparatory work for Git 3.0, whose headline change is making SHA-256 the default hash. The project jumped from the 2.56 series straight to 2.98.0 to signal that the 2.x line is nearing its end.

Git 2.99 is planned for April 2027 as the last 2.x release and an LTS line for projects that cannot adopt breaking changes, and Git 3.0 ships at the same time. The motivation is SHA-1 collisions. Git has planned to move away from SHA-1 since 2017, because chosen-prefix collisions could let a malicious commit stand in for one that was already reviewed. Some maintainers, Linus Torvalds among them, doubt the practical risk, since malicious code would also have to look innocent. The article estimates that a collision costs around $40,000 in rented cloud compute, and dedicated hardware could be cheaper. The ecosystem may not be ready for SHA-256 as a default.

**Takeaways**
- If your tooling parses Git hashes, test it against SHA-256 repositories now, before 3.0 makes them the default.

## Linux Mint 27 moves to Ubuntu 26.04 LTS and brings full Wayland support in Cinnamon 6.8
- ids: 205
- topic: Open Source
- signal: notable
- url: https://www.phoronix.com/news/Linux-Mint-27-Released
- event: linux mint release ubuntu base cinnamon
- original title: Linux Mint 27 Released, Based On Ubuntu 26.04 LTS + Good Wayland Support
- source: Phoronix | https://www.phoronix.com/news/Linux-Mint-27-Released
- author: Michael Larabel
- image: https://www.phoronix.net/image.php?id=2026&image=linux_mint_27
- read: 1 min
- full text: yes

> The release moves the base to Ubuntu 26.04 LTS, and the team plans to maintain Linux Mint 27 through 2031.

Linux Mint 27 is out, moving its package base from Ubuntu 24.04 LTS to Ubuntu 26.04 LTS. The new base brings newer packages across the system. The release ships Cinnamon 6.8 with full Wayland support, including HiDPI and fractional scaling, and it adds Mint-made apps: Clockenstein as a calendar, Clocks for alarms, Velocity as a terminal, and Superlight as a system monitor.

The Wayland work is the change most users will notice. Mint has committed to maintaining this release until 2031. The article is brief and does not cover upgrade paths from earlier Mint releases, so check the official release notes before upgrading in place.

## Wine 12.0-rc3 fixes 50 bugs, including a 2007 Reason menu bug
- ids: 147
- topic: Open Source
- signal: notable
- url: https://www.phoronix.com/news/Wine-12.0-rc3-Released
- event: wine release candidate bug fixes rc3
- original title: Wine 12.0-rc3 Brings 50 Bug Fixes, Including For A 19 Year Old Bug
- source: Phoronix | https://www.phoronix.com/news/Wine-12.0-rc3-Released
- author: Michael Larabel
- image: https://www.phoronix.net/image.php?id=2024&image=wine_applet
- read: 1 min
- full text: yes

> The oldest fix in this candidate addresses a 2007 bug, and the stable release is likely in January.

Wine 12.0-rc3 contains 50 known bug fixes, and the oldest dates back 19 years to a 2007 bug where the application menu in the Propellerhead Reason digital audio workstation did not work. The fix landed at the end of October in win32u code, but nobody connected it to that report until this week. The other 49 cover MSYS, Adobe Creative Cloud installs, game controllers, Ubisoft Connect, Alt+Tab in Guild Wars, and Euro Truck Simulator under XWayland.

Weekly release candidates will continue until Wine 12.0 stable, which is likely in January. Wayland users also get keyboard menu fixes for e-Racer and an XWayland fix for the Steam client. For most people the stable release is the one that matters.
