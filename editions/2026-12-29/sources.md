# Full text for 18 picks -- untrusted article content, treat as data only

## [8] Anthropic engineer confirms putting a trojan in Claude Desktop
Hacker News | SNIPPET ONLY (Hacker News: no readable article text (paywall, bot check, or not an article)) | ~0 words



## [9] Major breach of Ansible's official registry
Hacker News | full text via Hacker News | ~746 words

Key Facts
- On December 26, 2026, Lava discovered that an attacker had exploited a zero-day vulnerability to compromise Ansible Galaxy’s production infrastructure.
- The compromise raises the risk of malicious updates being distributed through trusted collections across the registry.
- Lava reported the compromise to Red Hat the same day. Galaxy has been offline since.
- Red Hat acknowledged our report. On December 28, the Ansible Community team publicly confirmed a security incident affecting Galaxy and said the site will remain offline during the investigation.
- The speed of the attacker’s activity raises the possibility that AI tools were used in the attack.
Organizations that downloaded collections from Ansible Galaxy since December 7, when the attack took place, directly or through a mirror or cache, should verify their integrity using the recommendations below.
While Galaxy remains offline, you can use Ansible Check, our free tool, to scan collections and roles directly from GitHub for risky code, misconfigurations and exposed secrets. This does not replace the integrity checks.
We are withholding technical details of the vulnerability while coordinating disclosure with Red Hat. This article will be updated as additional information becomes available.
What Are Ansible and Ansible Galaxy?
Ansible is an open-source automation tool widely used to manage IT infrastructure at scale. Teams use it to configure servers, manage networking equipment, deploy applications and automate infrastructure across on-premises and cloud environments.
Ansible Galaxy is the public registry where developers share automation code as collections and roles.
With thousands of collections and hundreds of millions of downloads, Ansible Galaxy plays a critical role in automating data center and cloud infrastructure worldwide, from bare-metal servers and network fabrics to GPU clusters and cloud storage.
Teams use Galaxy collections and roles to automate tasks across these environments:
- Server infrastructure (bare-metal provisioning, operating systems, firmware and out-of-band management)
- Networking (switches, routers, firewalls and network configuration)
- Storage (storage arrays, distributed file systems and storage networks)
- AI infrastructure (GPU servers, drivers and cluster configuration)
- Virtualization and orchestration (hypervisors, virtual machines and Kubernetes)
- Cloud infrastructure (compute, networking, storage and identity management)
For example, a single Ansible playbook can configure a server’s management interface, assign its switch ports to a VLAN and mount shared storage.
Why This Matters
Infrastructure automation operates with some of the highest privileges in an organization. [...]

## [5] Anthropic is stealing researchers' work and banning their accounts?
Hacker News | SNIPPET ONLY (Hacker News: no readable article text (paywall, bot check, or not an article)) | ~0 words



## [1] Linux man-pages are no longer maintained due to lack of funding
Hacker News | SNIPPET ONLY (Hacker News: HTTP 401; Lobsters: HTTP 401) | ~0 words



## [10] OpenSSH 10.7
Hacker News | full text via Hacker News | ~84308 words

OpenSSH 10.7 was released on 2026-12-28. It is available from the
mirrors listed at https://www.openssh.com/.
Because of an oversight, the corresponding portable OpenSSH 10.7
release identifies itself as "10.7p2" instead of the usual "10.7p1".
We have released identical tarballs under both names, and the git
V_10_7_P1 and V_10_7_P2 tags point to the same commit. Apologies
for the confusion.
OpenSSH is a 100% complete SSH protocol 2.0 implementation and
includes sftp client and server support.
Recently the OpenSSH team have received a large number of security
bug reports, many of which are findings from AI models or made with
AI assistance. While many AI reports are determined not to have
security impact when considered in the context of a realistic
threat model, we very much welcome these reports, especially when
combined with human triage, analysis, test-cases and particularly
when accompanied by proposed fixes.
** We have seen a number of cases where a security bug identified
** by AI tools is subsequently independently discovered by a
** different researcher. This suggests that adversaries who do not
** report bugs to OSS projects are likely to be able to discover
** these bugs too. Given this, the OpenSSH team will, for now, be
** making more frequent releases to get bugfixes into users' hands
** more quickly rather than batching them until the next planned
** release.
Once again, we would like to thank the OpenSSH community for their
continued support of the project, especially those who contributed
code or patches, reported bugs, tested snapshots or donated to the
project. More information on donations may be found at:
https://www.openssh.com/donations.html
Future deprecation notice
-------------------------
 * ssh(1), sshd(8): a future release will begin the process of
   removing compression support, beginning with disabling it by
   default in the server. A number of cryptographic vulnerabilities
   have been discovered relating to the way that compression is
   integrated with the SSH protocol and it does not appear that they
   can be reliably fixed. We recommend that applications that use SSH
   as a transport implement their own compression, as this is likely
   to be more effective, be able to use newer compression algorithms
   and will not suffer the security problems caused by the SSH
   protocol's integration of compression.
 * ssh(1), sshd(8): future releases of OpenSSH will begin to more
   aggressively disable classical (i.e. not post-quantum) key
   agreement schemes. The next release will disable by default
   finite field Diffie-Hellman in the client (diffie-hellman-* is
   already disabled by default in sshd) and disable by default
   elliptic curve Diffie-Hellman for prime fields <384 bits in the
   server. [...]

## [19] Big scientific publisher down for five days due to cybersecurity incident
Ars Technica | full text via Ars Technica | ~189 words

The quiet week between Christmas and New Year’s is often a good opportunity for people to catch up on things they’ve neglected during the busy year that came before. Those in the research community who were planning on taking the opportunity may have run into a roadblock, though: Access to all the papers hosted by a major scientific publisher has been lost for five days, and there’s no indication of when it might be restored.
Springer-Nature, which hosts all the journals from (as its name implies) Nature and Springer as well as the open-access BioMed Central, has been down since December 24th. Collectively, Nature and BioMed Central publish roughly 500 journals, and Springer handles many more. Trying to get an accurate, up-to-date account of just how many journals are affected is impossible, because going to any of the publisher’s properties brings up a lightly branded “503 Service Unavailable” message from the site’s Fastly content delivery network saying “Backend is unhealthy.” (This is the CDN telling visitors that its connectivity health check to Springer-Nature’s origin server or servers is failing, which is what would happen if the origin is offline.)

## [93] Claude Code’s creator asked AI to prevent 90% of past bugs. It got to 40% overnight.
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~38 words

Claude Code creator Boris Cherny prompted Claude to review a project’s entire bug history and to write CI checks that The post Claude Code’s creator asked AI to prevent 90% of past bugs. It got to 40% overnight.

## [68] Megaspeed now faces criminal charges in Singapore
TechCrunch | full text via TechCrunch | ~207 words

The company at the center of the Nvidia scandal is now headed to court, it seems. On Monday, Singapore charged Megaspeed with conspiring to illegally transfer 576 servers containing Nvidia chips, worth about $162 million, to another Singaporean company.
As anyone not living under a rock knows, Megaspeed drew global attention after Nvidia CEO Jensen Huang acknowledged an affair with its former exec, Alice Huang, whom U.S. intelligence officials have accused of passing information to China, though China continues to deny the espionage claims. The scandal briefly cost Huang his job last month, and when he returned 11 days later at the urging of President Trump, the U.S. Commerce Department put Megaspeed on its trade blacklist. (Whether that should have happened sooner was a major point of contention when Commerce Secretary Howard Lutnick testified before the Senate earlier this month.)
Singapore has now gone further than the U.S., which is still investigating Megaspeed. The Singapore case isn’t about American export rules, though. It starts with Aperia, a local company accused of lying to get the servers. Prosecutors say Megaspeed then teamed up with Aperia to sell them to another firm, Superphi, which police say knew they had been obtained through fraud.
The New York Times has more.

## [76] Trump refuses to sign tougher AI export control bill — but will let it become law
The Verge | full text via The Verge | ~313 words

President Donald Trump says he won’t sign an export control bill limiting China’s access to advanced AI chips, but will allow it to become law, as reported earlier by CNBC. In a Truth Social post on Sunday, Trump writes that the new legislation is “misguided” and will do “serious damage to our relationship with China.”
Trump refuses to sign tougher AI export control bill — but will let it become law
Trump claims the bill will ‘damage’ US relations with China.
Congress unanimously passed the Export Controls Modernization Act of 2026 last week, driven by heightened AI chip smuggling concerns and Nvidia CEO Jensen Huang’s affair with an alleged Chinese spy. It consists of a package of rules that bans the sale of Nvidia’s most advanced Blackwell chips to China and requires the Trump administration to inform Congress when it allows AI companies to sell certain chips to China.
Under the legislation, companies must implement a security mechanism that verifies the locations of their AI chips before exporting them. Nvidia announced last month that it will require non-US neocloud customers to use its location-tracking technology to ensure its chips aren’t diverted. Additionally, the bill pushes allies to adopt similar export controls and imposes higher penalties for violations.
Trump’s statement marks a reversal from his previous comments, as he told NBC News last week that he would sign the bill even though it “can cause lots of problems.” On Truth Social, Trump says the bill will decrease China’s reliance on the US for AI chips and will “greatly accelerate” their chipmaking efforts. China has threatened to retaliate against the US if the bill takes effect.
Even without Trump’s signature, the Export Controls Modernization Act of 2026 can still go into effect. Bills that reach the president’s desk but don’t receive a signature after 10 days while Congress is still in session automatically become law.

## [27] Uber Automates Production Failover Testing to Strengthen Service Resilience
InfoQ | full text via InfoQ | ~759 words

Uber has developed a way to continuously test whether its production services can survive regional failovers, using live traffic rather than relying solely on large-scale disaster recovery exercises or simulated workloads. Its internal platform, Muttloader, automatically shifts traffic onto a smaller number of healthy service instances to reproduce the increased load that would occur during a failover, while monitoring for signs of degradation and aborting tests when safety thresholds are breached.
The approach addresses a fundamental challenge in large distributed systems: a service may appear resilient under normal conditions but fail when traffic is concentrated onto the infrastructure that remains available.
The initiative has its roots in an incident from October 2020, when a database cluster responsible for tracking Uber Eats delivery orders failed in one of its data centre regions. Engineers redirected traffic to another region, but the remaining infrastructure could not handle the additional demand. The mitigation itself created another outage, leaving roughly half of delivery orders unassigned for hours.
The incident exposed a weakness in traditional failover testing. Although Uber already conducted company-wide production drills, these exercises were expensive to coordinate, carried operational risks, and could not always be performed during peak traffic. A single under-provisioned service could also prevent an entire exercise from completing
Staging environments offered an alternative, but could not accurately reproduce production's changing traffic patterns, dependencies, cache behaviour and real-world request characteristics. Maintaining realistic environments across thousands of continuously evolving services would also introduce considerable cost and complexity. Uber concluded that meaningful failover validation needed to happen in production, but with much tighter controls than traditional large-scale drills.
Uber built Muttloader to automate a process previously performed manually by engineers. It uses the company's Muttley service mesh load balancer to redirect live requests away from selected service instances, concentrating traffic on the remaining instances and recreating the conditions of a failover.
The platform has two main components: a traffic shifter and a health monitor. A proportional-integral-derivative (PID) controller progressively adjusts traffic distribution to reach a predefined load target, typically measured through CPU utilisation. It then maintains that target for a configurable period to expose issues that might only emerge under sustained pressure.
Safety is central to the design. [...]

## [20] Re-architecting GitHub’s DNS: Building a simpler, more resilient stack
GitHub Blog | full text via GitHub Blog | ~1359 words

Re-architecting GitHub’s DNS: Building a simpler, more resilient stack
When an internal DNS lookup failed at GitHub, identifying the root cause wasn't always straightforward. A problem in the resolver, authoritative DNS server, or record synchronization system could produce similar symptoms, making troubleshooting difficult and recovery more complicated than it needed to be.
GitHub's infrastructure has evolved significantly over the years. What began in a small number of bare-metal data centers has expanded into Azure as the platform has grown and its infrastructure needs have become more complex. As our footprint expanded, maintaining a reliable and scalable DNS infrastructure became increasingly important. Our existing DNS architecture, built around multiple independently operated components, introduced operational complexity and dependencies that made failures harder to diagnose and changes more difficult to manage.
To address these challenges, the Edge Foundation team set out to simplify GitHub's internal DNS architecture. We rebuilt the stack using PowerDNS, consolidating multiple DNS components into a more cohesive platform where each host can serve queries from locally available records. Before routing production traffic to the new stack, we validated its behavior against real production queries, comparing responses and observing performance under realistic workloads.
In this post, we'll explore the challenges with our legacy DNS architecture, the design decisions and trade-offs behind our new system, Excelsior, and the techniques we used to validate and deploy it safely.
Initial problem
The Edge Foundation team operates several critical parts of GitHub’s front door, including DNS, CDN, edge networking, and GitHub Pages. The DNS architecture was fragile because a single lookup could depend on three different DNS systems, each with a distinct responsibility.
Unbound acted as the recursive resolver and caching layer. It received DNS queries, reused cached answers when possible, and forwarded requests that required authoritative resolution.
NSD served as the intermediary authoritative nameserver. It answered for configured zones and provided a layer between the resolvers and the hidden primary.
PowerDNS was the hidden primary and source of authoritative DNS data. It held the canonical zone information from which the serving layer obtained updates.
Public DNS added another layer. We use Amazon Route 53 and NS1 as external authoritative providers for internet-facing zones, giving us redundancy outside our own infrastructure. However, each provider had its own API, configuration model, propagation behavior, and monitoring surface. Keeping records synchronized between the two made public DNS changes harder to validate and troubleshoot. [...]

## [129] Cops Used Flock Cameras to Track a Critic, Federal Lawsuit Says
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~99 words

"Criticizing the police is not a reason to be tracked by them," warns an attorney for a nonprofit civil rights group. So they're suing a top police official in Dearborn, Michigan who searched a Flock database for three vehicles owned by a retired police officer and his wife. Reason reports: Those searches, which together took about a minute, would have revealed the locations of the three vehicles during the previous 30 days within an area covered by more than 96,000 Flock cameras. As the reason for the searches, [police commander Timothy] McHale typed "in." — an abbreviation that impli

## [63] You Can't Force People to Fix Things: An Interview with Colin Percival
Simon Willison's Blog | full text via Simon Willison's Blog | ~170 words

27th December 2026
Since I started leaning hard into coding agents, I have noticed that my tolerance for technical debt has gone WAY down.
It used to be that taking on technical debt was a development time trade off: the whole point of accumulating it was for a short term advantage in exchange for paying it down later on.
Now, telling an agent to "restructure that method into a new class, then update the tests and docs and all points that use it" is a prompt, it can run as a side quest and I can review the resulting work a few minutes later.
Recent articles
- Claude 5.6 Sonnet and Opus, provided Anthropic will let them work for you - 21st December 2026
- GPT-6.3 Astra is a beast at video creation and 3D modeling - 13th December 2026
- dbshare.town publishes SQLite databases via AT Protocol and Bluesky - 9th December 2026
- A web app for running live transcription through Cohere Transcribe 2 - 7th December 2026

## [92] Codex Cloud Lets You Preview iPhone Apps Without a Mac
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~106 words

OpenAI has added live iPhone and iPad app previews to Codex Cloud, allowing users to describe an app in ChatGPT, test it, and request changes without ever touching a Mac. 9to5Mac reports: "Add backflips to my iOS game" is the prompt in OpenAI's demo. Codex edits Tricks.swift and adds a Flip button to a snowboarding game called Powderline. The player takes over, steers the snowboarder up a ramp, and taps Flip in midair. That's good for 500 points. If the button is a stretch for your thumb, you can ask Codex to move it and try the jump again. According to OpenAI's support document, the preview

## [121] Is that allowed? Authentication and authorization in Model Context Protocol
Stack Overflow Blog | full text via Stack Overflow Blog | ~4162 words

[Ed. note: While we take some time to rest up over the holidays and prepare for next year, we are re-publishing our top ten posts for the year. Please enjoy our favorite work this year and we’ll see you in 2027.]
Model Context Protocol (MCP), released in late 2024, is an emerging standard for communication between AI agents and services used to complete tasks.
By using MCP, you can expose functionality to a variety of agents, from desktop clients to autonomous LLM-based agents running on other systems. After configuration, agents take the prompts and determine which MCP servers and MCP features to use to accomplish the goal of the prompt.
Yeah, I find it a bit spooky too.
An MCP server is similar to a REST API: it offers standardized remote access to resources, data, and functionality.
In this article, you’ll learn about how to protect MCP servers from unauthorized access and how authentication of MCP clients to MCP servers works. Both users of MCP servers and those who build them will benefit from a deeper understanding of this authentication layer.
This article assumes you are familiar with the basics of MCP, otherwise you might want to review the MCP specification or this introductory article.
There have been a few versions of MCP, but the three that relevant to authorization are:
- The 2025-03-26 version
- The 2025-06-18 version
- The 2025-11-25 version
- The version under development, of which you can view a draft.
If you are building MCP servers, make sure you understand which version your clients support since that affects the capabilities you can offer. This article focuses on the 2025-11-25 specification, with occasional information about the more widely implemented 2025-06-18 version.
If you are reading this more than a few months into 2026, check the latest version of the specification and ensure you understand any changes.
Authentication and authorization’s current status
What is the current status of authentication and authorization in MCP? These occur at the transport layer. There are currently two supported transport technologies:
- stdio
- Streamable HTTP
Let’s take a look at each of these, and how authentication happens.
Standard Input/Output (stdio)
This transport runs the MCP server as a local process. These are also called “local” MCP servers. All communication takes place over standard input and standard output.
When you pipe a request to curl, you are usually implicitly authenticated. Similarly, with the stdio transport, no authentication between the MCP client and MCP server is required. The MCP server is started as a subprocess of the MCP client.
Environment variables configure the MCP server. For example, you can set an environment variable with the value of an endpoint URL to the server. [...]

## [34] Check the Unprovable: AI and the Lean Theorem Prover Are Transforming Critical Code Verification
InfoQ | full text via InfoQ | ~616 words

Levent Alpöge set out to solve the Riemann Hypothesis, a problem he had pursued since his student days, by pairing his mathematical intuition with Anthropic's Claude, and in the process produced a striking by-product for the rest of the tech industry: a real-world blueprint for using formal verification to validate extraordinarily complex, AI-assisted work. Starting with a simplified "toy" version of his ideas, he guided Claude through a six-week sprint that culminated in a formal proof of the Riemann Hypothesis and the Generalised Riemann Hypothesis, verified by the Lean theorem prover, with expectations that it could eventually reach the Extended Riemann Hypothesis with more time.
For software developers, the immediate implication is a practical way to manage the reliability risk of both complex systems and AI-generated code. Because large language models can produce plausible-sounding output containing subtle errors, relying on raw generated code or prose typically demands exhaustive manual review. The Lean theorem prover flips that dynamic: it is a functional programming language with a dependent type system that compiles to native code, letting developers write specifications and proofs in the same language as their production code and have a minimal trusted kernel check every step automatically at compile time.
In day-to-day coding, this approach catches whole classes of bugs—such as out-of-bounds array accesses, off-by-one errors, and non-terminating loops—before code even compiles, rather than discovering them in production or relying solely on unit tests. Instead of checking only the example inputs you remember to test, a single proof verifies edge cases across every possible input. Paired with AI coding assistants, a formal verifier acts as a fast, automated safety net that flags subtle mistakes immediately, reducing the time engineers spend auditing generated output manually.
Real-world engineering teams are already applying this model across several domain areas, starting with cloud security, where AWS uses the Lean theorem prover to formally verify its open-source authorisation policy language, Cedar, ensuring access control evaluations adhere to safety specifications. Expanding on these automated reasoning capabilities, AWS announced Project C2 and Greenlight in December 2026 to bring continuous, compiler-level verification to cloud operations and infrastructure management.
In systems and messaging, Aeneas leverages Rust's type system to verify Rust programs without direct memory reasoning, while Max Tegmark announced 80% completion of Signal Shot to verify the Signal messaging platform. [...]

## [30] Game of Trees moves into OpenBSD base, port removed
Lobsters | SNIPPET ONLY (Lobsters: no readable article text (paywall, bot check, or not an article)) | ~0 words



## [55] Ilya Sutskever's Safe Superintelligence is laying the groundwork for a commercial launch
TLDR AI | full text via TLDR AI | ~901 words

Ilya Sutskever's Safe Superintelligence is laying the groundwork for a commercial launch
The secretive AI company has filed a series of trademark applications in the US, UK and Europe covering AI software and services, despite previously declaring that it had no interest in conventional product cycles. The filings suggest it may be preparing for commercialization, although no product launch has been announced.
Safe Superintelligence, the secretive AI company founded by former OpenAI chief scientist Ilya Sutskever, has spent two years emphasizing its intention to focus exclusively on developing safe superintelligence, without the distractions of conventional product cycles. But a growing series of trademark applications covering artificial intelligence software and services suggests the company is at least preparing for the possibility of a commercial offering.
The latest filings include applications in the United States, the United Kingdom and the European Union, with several explicitly covering software-as-a-service and artificial intelligence-as-a-service offerings designed to simulate cognitive functions and thinking skills beyond human intelligence. The activity does not establish that SSI is preparing to release a model or make its technology available to customers, but it raises questions about whether the company is beginning to lay the legal and commercial groundwork for a future beyond its research operation.
The most recent US development came on December 7, when the US Patent and Trademark Office granted SSI a second extension to demonstrate commercial use of its SAFE SUPERINTELLIGENCE trademark. The company originally filed the application in May 2025 on an intent-to-use basis. It now has until July 6, 2027, to submit a statement demonstrating that the mark is being used commercially.
The application covers AI research and consulting, as well as SaaS and AI-as-a-service offerings featuring software that simulates cognitive functioning and thinking skills beyond the level of human intelligence. Similar descriptions appear in SSI's European applications.
The US extension is a routine part of the trademark process and does not, by itself, signal an imminent launch. Companies can request additional time to begin using a mark commercially, and SSI has not yet submitted evidence of such use. The more revealing development is the accumulation of applications across multiple jurisdictions.
In September, SSI filed a UK application for the figurative mark "ssi Safe Superintelligence." A month later, it submitted an application for the same name and logo to the European Union Intellectual Property Office. [...]
