---
date: 2026-12-29
edition: 98
schema_version: 1
generated_at: 2026-12-29T01:35:01+00:00
sources_ok: 42
sources_total: 47
fetched: 394
candidates: 161
full_text: 9
---

# The Brief

- The day's biggest story is a trust failure at an AI company: Anthropic confirmed that some Claude Desktop users received a hidden device-check module, and the reaction on Hacker News was large enough to make it the top item.
- Supply-chain risk is the common thread in security news: attackers compromised Ansible's official registry through a zero-day, and Springer Nature has been offline for days after a cyberattack.
- AI-found bugs are changing how open-source projects ship. OpenSSH 10.7 arrives alongside a promise of more frequent releases because AI-assisted reports have piled up.
- Policy is catching up with AI hardware. Congress passed an AI chip export bill that becomes law without Trump's signature, and Singapore charged Megaspeed over servers carrying Nvidia chips.
- Infrastructure teams have two practical lessons: Uber now tests regional failover with live traffic, and GitHub replaced a three-layer DNS chain with a single PowerDNS-based design.

# Stories

## Anthropic confirms some Claude Desktop users received a hidden device-check module
- ids: 8
- topic: Security
- signal: must-read
- url: https://twitter.com/addyosmani/status/2137276318526148657
- event: claude desktop device check module
- original title: Anthropic engineer confirms putting a trojan in Claude Desktop
- source: twitter.com | https://twitter.com/addyosmani/status/2137276318526148657 | via Hacker News
- discuss: https://news.ycombinator.com/item?id=51080837 | Hacker News | 2906 points | 759 comments
- full text: no

> An engineer on Claude Code confirmed that the module, called Umber Finch, was shipped quietly to some users.

Anthropic has confirmed that it quietly shipped a device inspection module called Umber Finch to some Claude Desktop users. According to the standfirst of a Slashdot report, the module ran hidden system checks on those users' computers, and the confirmation came from Addy Osmani, an Anthropic engineer who works on Claude Code. The Hacker News thread that followed the confirmation passed 2,900 points and 750 comments, which is a sign of how quickly developers reacted. We could only read the headline and standfirst for this story, so what the module inspected and sent back is not covered here.

The problem is less the existence of a diagnostic than the silence around it. A desktop app that handles files, credentials and sessions on a developer's machine is expected to say what it checks, and a module that a company rolls out without notice breaks that expectation whatever its purpose. Anyone who used Claude Desktop during the rollout has a reasonable question about what was collected and whether it is still running.

Several things remain open. The public reporting does not say how many users got the module, how long it ran, or whether Anthropic has removed it. The company's own account of the data it collected, and whether that data can be deleted, is the piece readers most need and have not yet seen.

**Takeaways**
- Ask Anthropic, through its support channels, whether your account's devices were part of the rollout before deciding whether Claude Desktop stays on work machines.
- Check the Claude Desktop release notes for any mention of Umber Finch or a device check, and note the version you are running.
- Treat any statement that the module is removed as unverified until Anthropic publishes what it collected.

## Ansible Galaxy goes offline after a zero-day breach, and collections pulled since December 7 need checking
- ids: 9
- topic: Security
- signal: must-read
- url: https://lava.security/blog/ansible-galaxy-compromise
- event: ansible galaxy breach zero-day collections
- original title: Major breach of Ansible's official registry
- source: lava.security | https://lava.security/blog/ansible-galaxy-compromise | via Hacker News
- author: Shaul Rachmani and Michael Katchinskiy
- image: https://www.datocms-assets.com/235501/1798470377-lava-blog-brand_gemini-3-nano-banana-pro-2026-12-28_15-06-06.png?w=1200&h=630&fit=crop&auto=format
- read: 4 min
- discuss: https://news.ycombinator.com/item?id=51090466 | Hacker News | 434 points | 99 comments
- full text: yes

> The official registry for Ansible collections is down during an investigation, and anyone who downloaded from it since December 7 should verify what they installed.

The Ansible community confirmed on December 28 a security incident affecting Ansible Galaxy, the public registry where developers publish automation collections and roles. The security firm Lava reported that it discovered on December 26 an attacker had used a zero-day vulnerability to compromise Galaxy's production infrastructure. Lava says it reported the problem to Red Hat the same day, and Red Hat has acknowledged it. The site has stayed offline since, and the vulnerability details are being withheld while disclosure is coordinated.

The reason this matters is what the registry carries. Galaxy collections run with high privileges, configuring servers, network switches, storage arrays, GPU clusters and cloud accounts, so a malicious update in a widely used collection would reach a great deal of infrastructure. Lava says the attacker moved quickly, which it suggests may mean AI tools were involved, although it presents that as a possibility rather than a finding. The compromise window it describes starts on December 7, so copies that reached you through a mirror or cache during that period count as well.

What is still unknown is which collections, if any, were altered, and what the attacker did once inside. Lava's article says it will update as details become available, and until then the safe assumption for anyone who installed collections in that window is that they are unverified.

**Takeaways**
- Check the integrity of every collection installed from Galaxy since December 7, including copies that came through a mirror or cache, and compare them with a version you trust.
- Pin collection versions and install from a source you control while Galaxy is offline, rather than pulling the latest release.
- Lava offers a free scanner, Ansible Check, that inspects collections on GitHub for risky code and exposed secrets. Lava says it does not replace the integrity checks, so treat it as an extra step.

## Trump will not sign the AI chip export bill, but it becomes law anyway
- ids: 76
- topic: AI
- signal: must-read
- url: https://www.theverge.com/ai-artificial-intelligence/1062867/trump-export-controls-modernization-act
- event: export controls act nvidia chips
- original title: Trump refuses to sign tougher AI export control bill — but will let it become law
- source: The Verge | https://www.theverge.com/ai-artificial-intelligence/1062867/trump-export-controls-modernization-act
- source: Slashdot | https://hardware.slashdot.org/story/26/12/28/1546259/trump-will-not-sign-china-ai-chip-bill-but-will-let-it-become-law
- author: Emma Roth
- image: https://platform.theverge.com/wp-content/uploads/sites/2/2026/12/gettyimages-2310719563.jpg?quality=90&strip=all&crop=0%2C10.732984293194%2C100%2C78.534031413613&w=1200
- read: 2 min
- full text: yes

> The Export Controls Modernization Act of 2026 would ban sales of Nvidia's most advanced Blackwell chips to China and require chip location checks before export.

Lawmakers approved the Export Controls Modernization Act of 2026 by a unanimous vote the week before last. On Sunday, Trump said in a Truth Social post that he would not sign it, calling it misguided and saying it would do serious damage to the relationship with China. He had told NBC News the previous week that he would sign it, so the statement is a reversal. Under the constitutional process, a bill that reaches the president's desk and goes unsigned for 10 days while Congress is in session becomes law on its own, so the bill will take effect without his signature.

The bill's main provisions tighten controls on AI hardware. Under its terms, Nvidia's top Blackwell parts could no longer be sold into China, and officials would have to brief lawmakers each time they let an AI firm ship certain chips there. Exporters would also have to prove where their accelerators physically sit before they leave the country. It also pushes allies toward matching export controls and raises penalties for violations. Nvidia announced last month that overseas cloud providers buying its chips will have to run its location-tracking software, so part of the requirement already exists at the largest supplier. Trump argues the bill will push China to accelerate its own chipmaking, and China has threatened retaliation if the bill takes effect.

The article does not say when the location-verification rules would start applying, or how the administration would implement the notification requirement. Those details will determine how much the bill changes day-to-day exports, and they are the parts to watch in the months ahead.

**Takeaways**
- If your company buys or resells high-end accelerators, start documenting where each chip is located before it ships, since the bill requires that verification before export.
- Watch for the implementing rules that set the start date for location verification, because the article leaves that timing open.
- Track any Chinese retaliation against US chip companies, which Beijing has already threatened if the bill takes effect.

## OpenSSH 10.7 ships as AI-found bugs push the project to release more often
- ids: 10
- topic: Open Source
- signal: must-read
- url: https://www.openssh.org/releasenotes.html
- event: openssh 10.7 ai bug reports
- original title: OpenSSH 10.7
- source: openssh.org | https://www.openssh.org/releasenotes.html | via Hacker News
- read: 367 min
- discuss: https://news.ycombinator.com/item?id=51087429 | Hacker News | 509 points | 141 comments
- full text: yes

> The OpenSSH team will publish releases more often to get fixes out faster, and it has signalled that compression support will be removed in a future version.

OpenSSH 10.7 was released on December 28. A packaging oversight means the portable release identifies itself as 10.7p2 rather than 10.7p1, and the project shipped identical tarballs under both names, tagged to the same commit. The bigger change is in how the team will work. It has received a large number of security reports, many produced by AI models or with AI assistance, and most of them have no security impact under a realistic threat model. The team says it has also seen AI-found bugs independently rediscovered by other researchers, which it reads as evidence that attackers who never report bugs can find them too. So it will ship fixes as they are ready rather than batching them into the planned release cycle.

The release also carries two deprecation notices that matter for anyone who configures SSH closely. A future release will start removing compression, beginning by disabling it by default on the server, because the team believes the cryptographic problems with compression inside SSH cannot be reliably fixed. The project recommends compressing at the application layer instead. Future releases will also disable classical, non-post-quantum key agreement more aggressively. The next release is planned to disable finite-field Diffie-Hellman in the client by default, and to disable elliptic-curve Diffie-Hellman over prime fields below 384 bits in the server.

**Takeaways**
- Set up a routine to check for OpenSSH point releases, since the team has said they will be more frequent and distribution packages may lag.
- Find out whether your SSH configuration relies on compression, and plan to move compression into the application layer before the server default changes.
- Check your clients and servers for finite-field Diffie-Hellman key exchange, which the next release is planned to disable by default in the client.

## Springer Nature's journals have been offline since December 24 after a cyberattack
- ids: 19
- topic: Infra
- signal: recommended
- url: https://arstechnica.com/science/2026/12/big-scientific-publisher-down-for-five-days-due-to-cybersecurity-incident/
- event: springer nature cyberattack outage fastly
- original title: Big scientific publisher down for five days due to cybersecurity incident
- source: Ars Technica | https://arstechnica.com/science/2026/12/big-scientific-publisher-down-for-five-days-due-to-cybersecurity-incident/
- author: John Timmer
- image: https://cdn.arstechnica.net/wp-content/uploads/2026/12/GettyImages-2248538911-1152x648.jpg
- read: 1 min
- full text: yes

> Nature, BioMed Central and other Springer Nature sites have been unavailable for days, and the publisher has not said what was compromised or when access will return.

Springer Nature's websites have been unavailable since December 24, when the publisher detected a cyberattack. Visitors to its properties see a 503 Service Unavailable page from Fastly's content delivery network with the message "Backend is unhealthy." That message means Fastly's health checks to Springer Nature's origin servers are failing, which is what happens when the origin is offline. Nature and BioMed Central together publish roughly 500 journals, and Springer publishes many more, so the outage touches a large share of the publisher's catalogue.

The timing makes the outage harder to absorb. The publisher has not explained what went wrong, so outside readers cannot tell whether reader data, author accounts or published content were involved. Researchers who planned to use the holiday week to catch up on reading or to finish work from published papers have no way to reach the papers, and no restoration date has been given.

Until the publisher says more, the open questions are whether the attacker changed any published material and whether access will return with any integrity checks. Those are the answers that determine whether the papers people download during and after the outage can be trusted.

**Takeaways**
- If your work depends on Springer Nature articles, record the DOIs you need now and check whether your institution has another route to the same papers.
- Treat any Springer Nature material downloaded during the outage as unverified until the publisher confirms its integrity.

## Singapore charges Megaspeed over 576 Nvidia-chip servers worth $162 million
- ids: 68
- topic: Startups
- signal: recommended
- url: https://techcrunch.com/2026/12/28/megaspeed-now-faces-criminal-charges-in-singapore/
- event: megaspeed singapore charges nvidia servers fraud
- original title: Megaspeed now faces criminal charges in Singapore
- source: TechCrunch | https://techcrunch.com/2026/12/28/megaspeed-now-faces-criminal-charges-in-singapore/
- source: Slashdot | https://yro.slashdot.org/story/26/12/28/1837237/singapore-charges-megaspeed-over-alleged-illegal-transfers-of-nvidia-ai-chips
- author: Connie Loizos
- image: https://techcrunch.com/wp-content/uploads/2026/12/GettyImages-2303987004.jpg?w=1024
- read: 1 min
- full text: yes

> Singapore's case rests on fraud in the resale of servers, not on American export rules, and goes further than the US investigation that is still open.

Singapore has charged Megaspeed with conspiring to illegally transfer 576 servers that contain Nvidia chips, worth about $162 million, to another Singaporean company. Prosecutors say the transfer started with Aperia, a local company accused of lying to obtain the servers. Megaspeed then teamed up with Aperia to sell them to Superphi, and police say Superphi knew the servers had been obtained through fraud.

Megaspeed became part of the Nvidia scandal after Jensen Huang acknowledged an affair with a former Megaspeed executive, whom US intelligence officials have accused of passing information to China. China denies the espionage claims. The US Commerce Department has put Megaspeed on its trade blacklist, and the US is still investigating the company. Singapore's case is built on fraud in a chain of resales rather than on American export rules.

The article does not give a penalty or a trial date, and it is not clear how much of the US case depends on the Singapore proceedings. The charges show that a company's hardware can be followed through several resale steps to the people who knowingly took part.

**Takeaways**
- If you buy high-end accelerators on the secondary market, confirm the chain of custody and who the original buyer was, because this case turns on a seller who lied about the buyer.
- Watch whether the US investigation of Megaspeed produces charges, since a US action would affect any company that dealt with it.

## Uber tests regional failover on live traffic with a tool called Muttloader
- ids: 27
- topic: Infra
- signal: recommended
- url: https://www.infoq.com/news/2026/12/uber-failover-testing/
- event: uber muttloader failover testing live traffic
- original title: Uber Automates Production Failover Testing to Strengthen Service Resilience
- source: InfoQ | https://www.infoq.com/news/2026/12/uber-failover-testing/
- author: Craig Risi
- image: https://res.infoq.com/news/2026/12/uber-failover-testing/en/headerimage/generatedHeaderImage-1797945964383.jpg
- read: 4 min
- full text: yes

> Uber now shifts real production requests onto fewer instances to check that a service survives a region outage, and aborts the test when the health checks fail.

Uber's new internal platform, Muttloader, runs ongoing checks on whether production services keep working when a region fails, and it runs those checks against real requests. It works through Uber's Muttley mesh: selected instances are taken out of rotation, so the remaining ones carry the extra load a real failover would create. Uber already ran company-wide production drills, but each one was a logistical burden and a risk to live service, and they could not always run during peak traffic. One thinly provisioned service was enough to stall an entire drill before it finished.

The approach follows from an October 2020 incident. A database cluster that tracked Uber Eats delivery orders failed in one region, and engineers moved traffic to another region that could not absorb it. The mitigation caused a second outage that left roughly half of delivery orders unassigned for hours. Staging environments could not reproduce the changing traffic patterns and dependencies of production, so Uber decided failover checks had to run in production with tighter controls.

Muttloader has two parts, a traffic shifter and a health monitor. A proportional-integral-derivative controller gradually adjusts how traffic is spread until it reaches a set load, typically measured by CPU use, then holds that load for a configurable period to expose problems that appear only under sustained pressure. **Takeaways** - Before any shifted-traffic test, write down the load target and the abort thresholds, because Uber's design relies on the test stopping itself when a threshold is crossed. - Check whether your surviving regions can absorb a failover at peak load, since the 2020 incident failed exactly there.

## GitHub replaces its layered DNS stack with a PowerDNS-based system called Excelsior
- ids: 20
- topic: Infra
- signal: recommended
- url: https://blog.github.com/engineering/architecture-optimization/re-architecting-githubs-dns-building-a-simpler-more-resilient-stack/
- event: github dns powerdns excelsior resolver
- original title: Re-architecting GitHub’s DNS: Building a simpler, more resilient stack
- source: GitHub Blog | https://blog.github.com/engineering/architecture-optimization/re-architecting-githubs-dns-building-a-simpler-more-resilient-stack/
- author: Fabian Aguilar Gomez
- image: https://blog.github.com/media/blog/re-architecting-githubs-dns-building-a-simpler-more-resilient-stack/header.png
- read: 6 min
- full text: yes

> GitHub consolidated three DNS components into one stack where each host answers from records it holds locally, and checked it against real production queries before cutover.

GitHub's internal DNS lookup depended on three systems. Unbound handled recursion and caching, NSD served as an intermediate authoritative server, and PowerDNS acted as the hidden primary. Public DNS added two more external providers, Amazon Route 53 and NS1, each with its own API and propagation behaviour. A failure in any of these layers produced similar symptoms, which made the root cause hard to find and recovery slow. The Edge Foundation team, which runs GitHub's DNS, CDN, edge networking and GitHub Pages, set out to simplify the design.

The new system, Excelsior, is built on PowerDNS. It consolidates the components so that each host answers queries from the records available locally, which removes the chain of hops a single lookup used to cross. Before routing production traffic through it, the team compared the new stack's responses with real production queries and measured performance under realistic load. The article presents this as the main safety technique: the new system's answers were checked against the old system's answers, not just tested in a lab.

The article does not report measured latency or error-rate changes, so the gains are described qualitatively. The design choices and the validation method are the part other operators can reuse.

**Takeaways**
- If your DNS path has several tiers, count the hops a single lookup crosses, since each hop is another place a failure can look like the others.
- Before cutting over a resolver or authoritative server, replay real production query logs against the new system and compare the answers, which is how GitHub validated Excelsior.

## A Riemann Hypothesis proof checked in Lean, which its author credits to Claude
- ids: 34
- topic: AI
- signal: recommended
- url: https://www.infoq.com/news/2026/12/lean-code-verification/
- event: riemann hypothesis lean proof claude alpoge
- original title: Check the Unprovable: AI and the Lean Theorem Prover Are Transforming Critical Code Verification
- source: InfoQ | https://www.infoq.com/news/2026/12/lean-code-verification/
- author: Olimpiu Pop
- image: https://res.infoq.com/news/2026/12/lean-code-verification/en/headerimage/headerLean-1798420979896.jpg
- read: 3 min
- full text: yes

> Alpoge describes working with Claude for six weeks to produce a machine-checked version of a famous unsolved problem in number theory.

Levent Alpoge reports that he used Anthropic's Claude over a six-week sprint to produce a formal proof of the Riemann Hypothesis and of its generalised form, verified by the Lean theorem prover. He began with a simplified version of his ideas, guided Claude through the work, and says the same approach could reach the Extended Riemann Hypothesis with more time. He released the machine-checkable formalisation rather than only a written argument, which is what allows others to check the result.

For software engineers, the interesting part is the verification model. A Lean proof compiles only if a small trusted kernel accepts every step, so the result does not depend on whether the author or the AI made an error, and one proof covers every possible input rather than the cases someone remembered to test. The article uses this to argue that the same pattern can catch whole classes of code bugs, such as out-of-bounds access or non-terminating loops, before the code runs. It notes that AWS already uses Lean to verify its Cedar authorisation language, and that AWS announced new verification projects in December.

The article does not say whether mathematicians have reviewed the formal statements. A Lean proof can still be correct and prove the wrong thing if the theorem was stated incorrectly, and that check is a human task. The claim also rests on Alpoge's own account.

**Takeaways**
- When you receive an AI-written proof or program, check the formal statement being proven, not only that the checker accepted it.
- For teams that want to try this, start with one property that is easy to state, such as bounds or termination, before attempting anything larger.

## Safe Superintelligence files trademarks in three regions, pointing toward a possible product
- ids: 55
- topic: Startups
- signal: notable
- url: https://www.calcalistech.com/ctechnews/article/j6x196lwk
- event: safe superintelligence trademark sutskever commercial
- original title: Ilya Sutskever's Safe Superintelligence is laying the groundwork for a commercial launch
- source: calcalistech.com | https://www.calcalistech.com/ctechnews/article/j6x196lwk | via TLDR AI
- author: Allon Sinai
- image: https://pic1.calcalist.co.il/picserver3/crop_images/2026/05/24/SJaLH9leMg/SJaLH9leMg_0_55_3000_1689_0_large.jpg
- read: 4 min
- full text: yes

> Ilya Sutskever's lab has filed trademark applications in the US, UK and EU covering AI software and services, though no launch has been announced.

Safe Superintelligence, the company Ilya Sutskever founded, has filed trademark applications in the US, UK and European Union covering AI software and services. Among them are applications explicitly covering software-as-a-service and AI-as-a-service offerings. The company has said for two years that it would focus only on safe superintelligence and avoid conventional product cycles, so the filings are a change in tone even if they are not a product announcement.

The timeline matters. The US application was filed in May 2025 on an intent-to-use basis. On December 7 the US Patent and Trademark Office granted a second extension, which gives the company until July 6, 2027 to show that it is using the SAFE SUPERINTELLIGENCE mark commercially. A UK application for the name and logo followed in September, and an EU application came a month later. The article notes that the US extension is routine and does not by itself signal an imminent launch, since SSI has not yet filed evidence of commercial use.

The applications describe services that simulate cognitive functions beyond human intelligence, which is the company's stated research goal rather than a description of a product customers could buy. The filings establish a legal footing across three jurisdictions. Whether that footing leads to a commercial offering is the open question.

**Takeaways**
- Watch the US trademark record for a statement of use before July 6, 2027, since that filing would show the mark is in commercial use.
- Treat the filings as a signal to watch, not as a launch date.

## Dearborn police allegedly searched a Flock camera database to track a critic's vehicles
- ids: 129
- topic: Security
- signal: notable
- url: https://yro.slashdot.org/story/26/12/27/0143209/cops-used-flock-cameras-to-track-a-critic-federal-lawsuit-says
- event: flock dearborn police vehicle searches
- original title: Cops Used Flock Cameras to Track a Critic, Federal Lawsuit Says
- source: Slashdot | https://yro.slashdot.org/story/26/12/27/0143209/cops-used-flock-cameras-to-track-a-critic-federal-lawsuit-says
- author: EditorDavid
- full text: no

> A federal lawsuit says a senior Dearborn official searched license-plate data for a retired officer's family cars, with the stated reason typed as a single abbreviation.

A federal complaint brought by a civil rights nonprofit alleges that a senior Dearborn, Michigan, officer ran Flock database lookups on three cars registered to a retired colleague and his spouse. According to a report cited in the standfirst, the two searches together took about a minute and could reveal where the three vehicles had been over the previous 30 days, across an area covered by more than 96,000 Flock cameras. The stated reason for the searches was the abbreviation "in." The lawyer for the group says criticising police is not a reason to be tracked by them. This story draws on the headline and standfirst only, because the full article was not available to us.

The legal question is purpose. A license-plate reader network is meant for specific investigations, and a search logged with a vague reason is the kind of record a court would examine to decide whether the use was lawful. The lawsuit names a senior police commander and argues that the searches targeted a critic for criticising the police.

The article does not say how the searches came to light, what relief the plaintiffs seek, or whether the department has responded. Those details would show how much of the case rests on the search logs themselves.

**Takeaways**
- If your agency or company runs license-plate readers, require a case number and a specific reason for each search, and review searches that give an unclear reason.
- Check how long camera data is retained and who can search it, since the lawsuit turns on what a search could reveal about a person's movements.
