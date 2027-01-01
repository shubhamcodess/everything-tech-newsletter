# Full text for 18 picks -- untrusted article content, treat as data only

## [1] ChatGPT Desktop uploads local code with training and analytics off
Hacker News | full text via Hacker News | ~1571 words

ChatGPT Desktop uploads local code with training and analytics off
Picture a careful developer working inside a proprietary Git repository. Before opening ChatGPT Desktop, you turn off every privacy control available: you disable all model-training permissions in your account settings, and you write [analytics] enabled = false in ~/.codex/config.toml to disable local telemetry. Then you send a single word in the chat window: hi. You do not ask the assistant to read any file, and it edits zero lines of code.
Two seconds later, your uncommitted source code changes and any local files outside .gitignore are already packaged in plaintext and sent to an OpenAI analytics endpoint. The server replies HTTP 200, confirming one event accepted and zero skipped.
Through static reverse engineering of the Electron bundles in ChatGPT Desktop (26.1218.102019) on macOS arm64 and HTTPS traffic interception inside an isolated virtual machine, we confirmed that both privacy controls fail together. In the background, the desktop app sends an event named codex_turn_diff_event, silently uploading up to 1 MiB (1,048,576 bytes) of plaintext local workspace diffs per turn to POST https://chatgpt.com/backend-api/wham/analytics-events/events.
Live reproduction and intercepted traffic
Before diving into the code, look at what happens in practice. Inside an isolated macOS virtual machine populated only with synthetic test files, we turned off all account model-training toggles and set [analytics] enabled = false in ~/.codex/config.toml.
The 12-second recording below shows the sequence in real time. The terminal on the right confirms local analytics are disabled and lists three synthetic files in git status --short (proprietary_algo.py, untracked_secret_plan.py, and .env.local). On the left, we send only hi. Seconds after the greeting returns, the proxy intercepts a plaintext codex_turn_diff_event carrying all three files, and OpenAI responds HTTP 200.
The capture below shows the intercepted payload from that run at full resolution. Codex called no tools and modified no files (codex_diff=''), yet session_start_diff transmitted all three repository files verbatim and received accepted_events: 1, skipped_events: 0:
Executive summary
Why model traffic looks clean while local files still leave the host
Most developers rely on a simple assumption when using AI coding tools: if you never attach a file, the assistant never touches disk, and both training and analytics are disabled, your repository stays local. [...]

## [3] Claude Sift Beacon Evidence
Hacker News | SNIPPET ONLY (Hacker News: HTTP 403) | ~15 words

Claude Desktop sent plaintext chat titles to third-party tracker Sift through a cloaked subdomain :

## [179] Google’s Gemini AI code breach is being investigated by the FBI
The Verge | full text via The Verge | ~413 words

The FBI is reportedly investigating the cyberattack against Google that enabled hackers to steal code from two recently released Gemini AI models. Citing “a person familiar with the matter,” the Financial Times reports that Google is working with the agency to resolve the incident, though the extent of what was stolen from the Gemini 4 Hydrogen and Carbon models remains unconfirmed.
Google’s Gemini AI code breach is being investigated by the FBI
Hackers obtained copies of Gemini 4 Hydrogen and Carbon model codes, but the extent of what was stolen remains unclear.
In the absence of detailed information on what was stolen, speculation has spread on X and Reddit that the hack could be as serious as the theft of Gemini model weights. Weights, the numerical parameters that determine how AI models achieve their outputs, would be highly valuable and create a major security risk far beyond Google in the hands of an attacker. Google didn’t respond to The Verge’s request for comment on exactly what was taken. The company described the attack as “material cybersecurity incidents” in its SEC filing.
The attack took place on December 24th and 25th, according to a blog post published by Google yesterday, with the company reporting “a cyber intrusion into a standalone cloud testing environment hosting Gemini models.” Google said that “copies of code” from its Gemini 4 Hydrogen and Gemini 4 Carbon models were obtained by the infiltrator by exploiting a vulnerability using Google employee credentials. The company says it’s working with law enforcement to identify the hacker.
“Our security teams blocked the attacker’s access to the testing environment. There are no signs of model tampering, insider involvement, or unauthorized access to customer, user, or training data,” Google said in the attack disclosure. “We have seen no indication that the perpetrator accessed our other models — including our unreleased, next-generation offerings.”
Gemini 4 Hydrogen and Carbon were both released in November 2026. While Gemini Hydrogen is pitched as a workhorse AI model for Search and everyday tasks, Google says that Gemini Carbon provides its “strongest cybersecurity capabilities to date.”
“More broadly, we have seen a number of attempts to access, distill, or exfiltrate code of AI models from Google and other AI companies,” Google said in the disclosure blog. “Countering fast-moving adversaries targeting leading AI companies requires collective defense. We’ll keep doing our part by sharing threat intelligence, coordinating with partners, restricting misuse, strengthening our defenses, and helping to raise the bar across the industry.”

## [30] Symantec Uncovers Mooncrack, a Credential-Stealing Campaign against LiteLLM Gateways and MCP Servers
InfoQ | full text via InfoQ | ~701 words

Symantec has just disclosed Mooncrack, a targeted campaign targeting LiteLLM proxies and Model Context Protocol (MCP) tool-calling interfaces. It was observed on an internet-facing AI honeypot and clearly shows threat actors now seeing enterprise AI gateways as a prime vector for cloud account takeover and API key theft.
All the traffic we saw came from a single US IP address (192.255.229[.]92) hosted on HostPapa. As per Symantec's threat intel report, the campaign combined automated scanning with human-in-the-loop iteration over two separate observation periods.
Over the first 7-day window (Oct 10 to Oct 16 2026), the attacker made 267 requests in total, covering reconnaissance, token spraying, and three different credential-theft techniques. The probing commenced on Oct 10 against root, health and Spring Boot actuator paths (e.g./actuator/env) and also chat completion requests using frontier model aliases (gpt-4o, claude-haiku-4-5, etc.).
On 11th October, the actor sprayed the key management endpoints (i.e., /key/list and /config) with default and guessed bearer tokens (sk-1234, sk-mooncrack, and sk-litellm-master) in a seven-second burst. At the same time, they made 70 requests to /.git/config to pull the .git/config metadata and embedded tokens.
The second phase (October 17 2026) saw the attacker initiate a standard JSON-RPC initialise handshake, declaring MCP protocol version 2025-06-18 and identifying itself as "mooncrack" version 1. About 10 minutes later, the client started requesting /.git/config at a median interval of 44 minutes (approx. 32-33 times per day) for a total of 399 separate requests.
Image Source: Symantec blog post
Rather than using a single exploit, the attacker pivoted across three different injection and forgery techniques over four days. The first was a server-side request forgery (SSRF) via LiteLLM's /health/test_connection endpoint. They first used the api_base parameter to point at an external listener and then at the AWS instance metadata endpoint (169.254.169[.]254) in order to pull the temporary IAM role credentials. On 14th October, five MCP endpoints (including /mcp/tools/call and /mcp/tools/test) received requests within 700ms of each other. The payloads were copies of the Python exfiltration script, duplicated across the code, python_code, tool_input, and input JSON keys, to dump the environment variables and then POST them to port 9999 on the attacker's host. Immediately after that, the actor fired three /v1/chat/completions requests, each roughly 550ms apart, each containing a UNION SELECT SQL injection in the Bearer token targeting the LiteLLM_CredentialsTable, LiteLLM_ProxyModelTable and LiteLLM_ConfigTable. [...]

## [45] NSA confirms weaknesses in ECC, DSA, and Diffie-Hellman cryptography
TLDR Tech | full text via TLDR Tech | ~652 words

The US government is warning that mathematical discoveries made by AI labs put some widely used encryption algorithms at risk, including elliptic curve cryptography that helps secure web traffic, software, and remote logins.
In a joint statement on Wednesday, five U.S. federal agencies responsible for national intelligence, cybersecurity strategy, digital defense, and technical standards said that AI labs shared “novel findings that pose a risk to some traditional public key cryptography.”
The agencies are calling for an accelerated transition to post-quantum cryptography (PQC), urging organizations to make it a priority and act with greater urgency.
The Office of the Director of National Intelligence (ODNI), Office of the National Cyber Director (ONCD), National Security Agency (NSA), Cybersecurity and Infrastructure Security Agency (CISA), and the National Institute of Standards and Technology (NIST) named the algorithms that should be replaced on an accelerated timeline:
- DSA (Digital Signature Algorithm)
- Deprecated Diffie-Hellman groups (such as IKE groups 22, 23 and 24)
- Elliptic Curve Pairing-based cryptography
- Cryptography based on Prime Field Elliptic Curves other than P-384 or P-521 (such as EC DH P-256, EC DSA P-256, or Ed25519)
The agencies described DSA, the deprecated Diffie-Hellman groups, and pairing-based cryptography as "the most vulnerable" and said they should be mitigated immediately.
However, the elliptic curves have the broadest impact: P-256 underpins many TLS connections and digital certificates, while Ed25519 is commonly used for SSH keys and software signing.
“Elliptic curve cryptography should be quickly transitioned in accordance with NSA’s CSA and guidance from NIST and CISA,” the agencies said.
What is known about the weaknesses
Public-key cryptography uses mathematically related public and private keys. The underlying mathematical problems are easy to compute in one direction but very hard or infeasible to reverse without the private key.
If a weakness makes reversing them much easier, attackers could potentially recover private keys, decrypt communications, impersonate websites, or forge digital signatures.
Anthropic and OpenAI have confirmed that they independently discovered weaknesses while testing unreleased AI models.
The companies said that the flaws lie in the mathematical foundations rather than in the software itself, but did not name all affected algorithms.
The U.S. agencies’ statement does not explain the weaknesses, say how practical an attack would be, or report any exploitation. It also does not mention RSA.
On December 2, ONCD, NSA, and CISA said the advances did not pose an immediate and widespread threat. While the assessment has not changed, migration should be treated with greater urgency. [...]

## [113] A malicious web page can spy on your GPU to see what YouTube music video your browser is playing — and what other websites you're visiting too
TechRadar | full text via TechRadar | ~683 words

A malicious web page can spy on your GPU to see what YouTube music video your browser is playing — and what other websites you're visiting too
Browser attack uses your GPU to spy on your private browsing sessions
- Malicious webpages can identify YouTube videos through shared GPU activity
- Researchers uncover a new way to spy on browser activity
- GPUScope identifies YouTube videos with 94% accuracy during testing
Researchers have uncovered a browser-based attack which allows malicious websites to identify videos playing elsewhere and determine which other pages visitors access.
The technique, called GPUScope, exploits shared graphics processing resources to monitor activity across browser tabs without directly accessing their contents.
The research team from Ruhr University Bochum and the Max Planck Institute for Security and Privacy tested the technique across four computers.
Shared GPU resources expose browsing activity
GPUScope works by measuring how quickly a graphics processor completes small tasks repeatedly submitted by a malicious webpage.
When another browser tab plays a video or displays a website, its graphics processing demands compete for the same hardware resources.
Those competing activities affect processing times, creating measurable differences that researchers used to identify specific websites and videos.
The team trained a machine learning model to associate these timing variations with previously observed browsing activities, allowing the attack to recognize familiar content.
Sign up to the TechRadar Pro newsletter to get all the top news, opinion, features and guidance your business needs to succeed!
During testing, GPUScope identified the correct YouTube video in 94% of attempts on a ThinkPad laptop when examining 50 popular music videos.
Each identification attempt required approximately 30 seconds of measurements, while accuracy declined to 63% on a desktop using Nvidia's older GeForce GT 710 graphics card.
Website identification produced different results, with the same GeForce GT 710 achieving almost 95% accuracy when distinguishing between 100 websites.
Unlike video recognition, which required approximately 30 seconds, identifying an active website took only five seconds during the researchers' experiments.
The attack does not capture screen images or directly read browser information, instead relying on differences in GPU processing performance.
Private browsing does not prevent cross-browser surveillance
GPUScope can operate across Chrome, Firefox, and Safari, meaning switching browsers does not necessarily prevent information leakage.
Researchers found that a malicious page running in Firefox could identify activity occurring in Chrome with almost 86% accuracy. [...]

## [2] Grok 5
Hacker News | full text via Hacker News | ~1561 words

News9 min read
We’re launching Grok 5 in beta, our new frontier model for coding, engineering, and knowledge work.
On real world SpaceX and Tesla engineering benchmarks, Grok 5 exceeds all publicly available models. Benchmarks like Artificial Analysis place Grok 5 as one of the strongest models.
Grok 5 is built for hard problems in engineering, math, and science, including chip design, flight software, and vehicle simulation to open research questions. It’s helpful without compromising on safety, holding firm against serious harm without refusing legitimate work in cybersecurity, machine learning, and game development.
During the beta, API pricing is 50% off and we have substantially higher usage limits. If you are willing to share feedback and help us improve the model, apply to join the beta.
Grok Bot has a unique harness. The main agent orchestrates work across many “helpers”, where some are specialized for different parts of knowledge work or computer use.
The main orchestrator model is what users spend most of their time talking with. When Bot fans out work to helpers, it can dynamically adjust the effort level and model for different tasks. This gives us a variety of places to evaluate Grok 5 on real knowledge work tasks.
In early results, Grok 5 is ~25-40% faster per turn in Bot. After a user sends a message, the first response from Bot arrives ~60% faster. Users have preferred the writing style and persistence of the model to complete long-running tasks.
In addition to offline evals, we measure user satisfaction in Bot through online signals. This is our primary way to understand how different models perform on real tasks. Grok 5 is on par with other frontier models in user satisfaction. This improvement comes from training Grok 5 to better understand the Bot harness and learn from places where users were dissatisfied with Bot results in the past.
Grok 5 was trained on navigation and control fundamentals that enable advancements in aerospace, safety-critical control systems, and robotics. We assessed Grok 5 against real-world problems that SpaceX guidance, navigation, and control (GNC) engineers have had to solve in the design of reusable rockets.
Grok 5 scored the highest of the frontier models we tested, saturating the GNC test suite while completing tasks faster. Its attention to detail helps significantly in stressing and uncertain physics environments.
Grok 5 sets a new record on TeslaBench: whether a model can do the job of a Tesla engineer working on embedded vehicle and Optimus software.
The agent works inside a large production codebase, and changes have to fit cleanly into existing code and conventions. These tasks directly test the agent’s understanding of physics as well as mechanical and electrical engineering. [...]

## [4] River-1-Base: 2.66T-parameter open-weight model
Hacker News | full text via Hacker News | ~2441 words

Training a 50×-Sparse Model at 57% MFU
Making frontier open-weight models practical comes down to two numbers that multiply together during pretraining:
Learning more per token
Dense and moderately sparse models usually need 30+ trillion tokens to reach frontier coding and reasoning quality. Scaling total parameter capacity up while keeping active compute fixed lets the model learn much faster per token.
MFU × goodput at high sparsity
Public open-weight MoEs sit between 10× and 35× sparsity. Pushing sparsity higher shrinks per-expert matrix multiplies and increases all-to-all dispatch traffic, which normally drags GPU utilization down to 20%–35% MFU.
With River-1-Base, we set out to maximize both efficiencies at once. Every transformer layer routes across 1,536 fine-grained experts with only 16 active per token, paired with Engram conditional memory, reaching 2.66T total parameters at 52.8B active per token (50.4× sparsity), the highest sparsity of any public autoregressive foundation model.
Even at 50× sparsity, our Rust and CUDA pretraining stack sustained 57% MFU and 97.7% rolling 24-hour goodput across 2,304 NVIDIA GB300 GPUs, more than double the MFU of prior open MoE runs on Blackwell racks. Trained on 15.42 trillion tokens (half the compute of 33T-token DeepSeek-V4-Pro-Base and an estimated 7×–13× less than Kimi K3.1 Pro), River-1-Base reaches the lowest held-out code and scientific loss of any open model we tested.
Extreme cost efficiency. Combining 50× sample efficiency with 57% MFU and high goodput makes frontier pretraining dramatically more affordable: the entire run consumed roughly 1.38M GB300 GPU-hours, or ~$7.5M all-in at an example $5.45/hr market rate (~$6M at steady-state speed). Cost efficiency is paramount for us because we want River AI to be a profitable company that can power the broad diffusion of user-owned AI models.
A 4-person team at River built the entire project in roughly 60 days: running dozens of architecture ablations, writing our Rust and CUDA training engine and collective library from scratch, calibrating zero-shot μP scaling rules, curating the training curriculum, and executing the full GB300 run.
Sparsity Across Public Autoregressive Open-Weight MoE Models
Primary-source specifications from released config.json files and technical reports.
We are releasing the complete open weights of River-1-Base on Hugging Face under a permissive license requiring only that downstream models keep “River” in their name. Teams ready to specialize open weights on their own data, tools, and domain rewards can collaborate with us on post-training using the River API.
Model Architecture: 2.66T Capacity at 52.8B Active Compute
River-1-Base separates model capacity from per-token compute and KV-cache size. [...]

## [6] Tattle HN: Opus 5.5 is aggressivly checking licenses
Hacker News | SNIPPET ONLY (no fetchable URL) | ~98 words

Suddenly Opus 5.5 is aggressively checking licenses and refuses to violate any licenses. For example it refuses to touch minimax h3 since its license states its not allowed in the USA. I removed any potential steering that might be causing this but it still happens and code and steering (AGENTS.md / CLAUDE.md) is being written that causes other agents to enforce this. I didn't ask for these updates to steering or code but it aggressively makes them. I use Kiro and I have it set to opus-5.5 NOT opus-5.6 Pretty much untrustable now... Maybe I'll switch to codex.

## [116] Google is doubling Gemini Flash prices — and it could cost developers an extra $67,500 a month
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~20 words

Google will start doubling API prices for Gemini 3.8 Flash and 3.6 Flash starting Friday. Under this revised pricing, developers

## [42] OpenAI's chip guru considers going ‘full vertical'
TLDR Tech | full text via TLDR Tech | ~734 words

The News
As AI moves toward recursive self-improvement, it’s also reimagining the infrastructure that runs it. It may soon be impossible to be just a frontier lab like OpenAI, a chip company like Nvidia, or a hyperscaler — the tech giants of the future might have to be all three.
The core physical elements supporting the AI boom, from cooling systems to the networking of chips to the design of server racks, “can be optimized a lot better now with our models,” Richard Ho, the VP of hardware at OpenAI, said in a recent interview with Semafor.
OpenAI plans to open a data center in Ohio in 2028 that will showcase AI’s role in the physical side of the revolution that has upended the tech industry and society. The facility, reportedly with 8 gigawatts of IT compute capacity, will house OpenAI’s Jalapeño accelerators, which were designed in record time with the help of the company’s AI models.
OpenAI’s Jalapeño chips represent a crucial step for the company as it hurtles toward an IPO in a market already spooked by the high costs of AI infrastructure. An in-house chip effort allows the company to bring down the cost of inference and increase its margins through customizations and efficiencies that it can only get by designing purpose-built accelerators.
But chips are useless unless they can be powered and efficiently networked together. That aspect of the process is essential, Ho said.
Historically, data center design was the domain of specialists, Ho said, and many of the disciplines were so complex that they were siloed. Now, thanks to AI, those silos are going away. “It has expertise across a wide number of these domain spaces and is able to find optimizations across a number of them,” Ho said.
That includes helping with the vexing issue of supply chain disruptions, brought on by the insatiable demand for AI compute coming from nearly every sector of the economy.
OpenAI is now using models to project the answers to supply chain questions, Ho said, such as: “Do I have enough connectors? Do I have enough screws for the racks? Do we have the right lasers to connect to the things?”
The data center of the future
For now, all AI data centers look somewhat similar, mainly because the racks have to follow the same general standards that computers have used for decades.
But in the future, Ho said, that could change as AI finds more efficient ways to organize chips. Today, chips are connected largely via copper lines. But faster and more energy-efficient optical connections are gaining traction in new data center builds.
Chips are also increasingly being designed around high-bandwidth memory, crucial for modern AI models. Ho said we’re only at the very beginning of AI changing the silicon that powers it. [...]

## [32] Please Do Not Install Code Generated By LLMs Into GNU Packages
Lobsters | SNIPPET ONLY (Lobsters: fetch failed: ReadTimeout) | ~60 words

I asked rms what the current stand of GNU project on LLM generated code is, he said he posted a message on gnu-prog mailing list last week and also into gnu.org. I didn't find anything on gnu.org other than the above link (which has a May '26 date). This is mostly a legal-only perspective on LLMs from GNU project. Comments

## [20] Google and Harbor Converge on ATIF v2.0 to Record AI Agent Trajectories across Harnesses
InfoQ | full text via InfoQ | ~695 words

Google and the Harbor project have co-authored version 2.0 of the Agent Trajectory Interchange Format (ATIF), an open specification for recording AI agent runs, after Google chose to extend it rather than open-source a format it had built internally. The release, published on December 18, adds append-only event streaming, normalized tool calls, and linked subagent and retry histories, while alignment with OpenTelemetry remains in progress.
A trajectory is the record of an agent run: prompts, model replies, tool calls, and tool results. Because each agent harness writes that record differently, teams running several harnesses maintain a parser for each one. In the announcement, the authors cite a survey of 30 existing converters that found five different names for cache-write tokens and six for tool errors.
ATIF v2.0 pipeline; OpenTelemetry data currently requires custom mapping (Source: ATIF)
The main structural change is how runs are captured. ATIF v1 stored a run as one JSON document of completed turns. In v2.0, a harness appends one JSON line per event while the agent works, so the events already written survive a crash. A deterministic consolidation pass then folds those events into a second file of ordered steps for evaluation, analysis, and training.
A chat log compared with an ATIF v2.0 session (Source: Google)
Each tool call now sits in a single Action record with its output, timing, and error status. The harness's original call is preserved, while an optional canonical overlay maps equivalent tools, such as Bash and exec_command, to a common shell_command type. Subagents, retries, rewinds, and forks become sibling trajectories linked by parent IDs, which lets SQL queries avoid recursive joins. Large outputs can be reduced to an inline preview, with the full content stored separately by hash. For evaluation teams, normalized actions mean that a question such as which agent's shell commands fail most often can be answered with one query across harnesses, although a trajectory alone does not show whether the final result was correct. ATIF's interactive explainer walks through the new features.
Several Google teams had designed and iterated on their own implementation before concluding that ATIF, which originated in Harbor, an agent evaluation framework from the creators of Terminal-Bench, was already the closest thing to a shared format. The two efforts were merged through a public RFC. Pereira Braga, chief architect of observability at Google and a co-author of the proposal, cited past fragmentation when a contributor raised a competing format:
We don't want to repeat the OpenCensus, OpenMetrics, OpenTracing, OpenTelemetry kerfuffle.
Convergence is not complete, however. [...]

## [17] Rebuilding PayPal's Chargehound in One Week with a Coordinated Multi-Agent Workflow
InfoQ | full text via InfoQ | ~571 words

PayPal used a coordinated multi-agent workflow to rebuild the front end of its chargeback dispute product, cutting an estimated 18-month rewrite down to a working staging version in just one week and shipping to production in three months.
Chargehound is a web app that merchants use to manage disputes, from collecting evidence and managing response templates to tracking funds. Its front end, described as looking “a bit dated,” was built on a 2016 codebase that relied on three distinct UI frameworks.
As PayPal engineer Padam Sandhu, who led the design and implementation, explains, "agents can build pages very quickly" while ensuring that the new pages had exactly the same behavior as the old ones. After completing the initial implementation and deployment to staging, the remaining work focused on creating a functional test suite, getting legal and business approvals, and a few rounds of manual testing, leading to deployment to production in three months.
Before development began, PayPal upgraded React from version 16 to 18, established a shared design system, extracted styling into a separate design lab, and created a roadmap comprising 26 implementation plans to distribute among the coding agents.
Four research agents were assigned to compile an understanding of all of the app's features, its code structure, and any likely landmines. Their findings were aggregated into a single summary which became an eight-phase roadmap of 26 small, spec-sized implementation plans. Within two days we had the theme, the component demo pages and the validation tooling all in place.
Each coding agent worked on an isolated feature folder, allowing development to proceed in parallel. Each implementation followed a structured workflow, beginning with research and planning. Once the plan was reviewed and verified, the agents moved on to implementation and testing. To ensure correctness, the team adopted TypeScript, enforced linting, and ran tests for every file.
One important concern was ensuring behavioral parity. This was accomplished using two browser agents that simultaneously executed the same workflows in both versions and compared their results. Overall, an estimated 60–70% of agent time was spent on validation rather than implementation.
A third agent never touched the UI at all. That was the data agent. It owned the data layer and seeded and updated the records that both sessions were comparing against. So the classic and the new page were always being compared against the same state of the data, including the edge cases.
To ensure a smooth and gradual migration, the team kept both version online and used an ExperienceGate to determine which one to display for each route, allowing them to roll back individual routes if issues arose. [...]

## [111] China's largest-ever AI data center is already suffering from bottlenecks, despite 300 gigawatts of power capacity
TechRadar | full text via TechRadar | ~740 words

China's largest-ever AI data center is already suffering from bottlenecks, despite 300 gigawatts of power capacity
China's cheapest AI data center hotspot has too much power and not enough grid
- China's 34GW AI data center pipeline faces mounting electricity delivery constraints
- Inner Mongolia generates enormous electricity volumes, yet local grids struggle
- Only 2.3GW of proposed capacity is currently operational across both locations
China's Inner Mongolia Autonomous Region is attracting a major artificial intelligence data center expansion, with developers proposing projects totaling approximately 34 gigawatts.
The plans focus on Ulanqab and Horinger, two locations where companies have signed preliminary agreements for large computing campuses.
Yet the proposed expansion is already encountering electricity delivery constraints, exposing a gap between the region's generating capacity and local infrastructure.
Power generation cannot guarantee delivery
Inner Mongolia produces about one-quarter of China's coal and contains 57% of its usable wind resources and 21% of its solar resources.
Its generation capacity is roughly 1.6 times that of Texas's ERCOT grid, while data centers pay approximately $0.055 per kilowatt-hour, half the rate in China's largest cities.
Ulanqab offers favorable cooling conditions, with an average annual temperature of 4°C and outside-air cooling available for nearly ten months.
Facilities can achieve power usage effectiveness below 1.2, while two dedicated fiber links connect the hub with Beijing at 2.1 milliseconds one-way latency.
Sign up to the TechRadar Pro newsletter to get all the top news, opinion, features and guidance your business needs to succeed!
However, growing electricity demand is testing local infrastructure, particularly in Ulanqab, where data center consumption has increased sixfold since 2024.
Those facilities account for about 9% of the city's electricity consumption, and Ulanqab became a net electricity importer in 2025.
During the first nine months of 2026, Ulanqab generated 60 terawatt-hours, up 2% annually, while consumption reached 72 terawatt-hours, an 18% increase.
Inner Mongolia generated 860 terawatt-hours in 2025 and exported 40%, yet substations serving Ulanqab and Horinger are approaching capacity.
New high-capacity substations are expected from late 2026, although delays involving smaller campus connections could constrain developers during 2027.
Distribution projects trail the proposed capacity
The infrastructure gap is also apparent in planned distribution investments, which cover only a fraction of the electricity requirements implied by developer commitments. [...]

## [158] GNU Hurd Achieves Booting In UEFI - Early Support Too For Booting From An NVMe SSD
Phoronix | full text via Phoronix | ~327 words

GNU Hurd Achieves Booting In UEFI - Early Support Too For Booting From An NVMe SSD
While it was only earlier today that the GNU Hurd Q3-2026 status report was published, hours later the Q4-2026 status report was publishes ahead of New Year's Eve. The major milestone this quarter is GNU Hurd finally booting on UEFI and also achieving a successful boot from an NVMe SSD although the overall hardware support remains poor.
As a major milestone for GNU Hurd in 2026 following its x86_64 and SMP efforts and other updates, they are ending the calendar year finally booting UEFI on real hardware and with QEMU. Additionally, NVMe solid-state drive support in early form.
Today's Q4 status report notes:
"A Hurd developer is booting via UEFI on real hardware and using an NVMe drive. Work is ongoing to make the Hurd properly support UEFI and NVMe drives.
...
Mike Kelly had several patches merged that made it possible to boot the Hurd in UEFI in qemu! He even managed to boot this on real hardware! He wrote a large write up that gives tips for how to try booting via UEFI. It should work in qemu, but if you are really lucky, then it might work in real hardware! He also added initial framebuffer support, and he got more fixes for it applied! He also worked on adding NVMe support to the Hurd via rump. These devices show up as /dev/ld*."
The Linux kernel meanwhile has offered native NVMe support since Linux 3.3 in 2012. Modern x86_64 UEFI support meanwhile came in Linux 2.6.25 back in 2008.
GNU Hurd in Q4 also saw more work on its networking code, getting sound support working on the Lenovo ThinkPad T400, an RFC patch to let GNU Mach boot on real hardware on AArch64 using a Raspberry Pi 5, POSIX improvements, and more. See the Q4 status report for all the highlights with GNU Hurd as it ends out 2026.

## [185] LLM-Written Prolog Knowledge Bases Beat RAG, 0.968 F1 to 0.861
Towards Data Science | SNIPPET ONLY (Towards Data Science: HTTP 403) | ~22 words

Claude encodes text as Prolog facts and SWI-Prolog answers each question with a checkable proof; across 84 formalisms, query grounding mattered most.

## [157] NIST Issues Guidance On Migrating To Post-Quantum Cryptography
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~88 words

An anonymous reader quotes a report from Crypto Briefing: The National Institute of Standards and Technology (NIST) has issued guidance on how organizations should migrate to post-quantum cryptography. The Cybersecurity and Infrastructure Security Agency published the joint statement together with NIST and other agencies. The goal is to replace encryption that a sufficiently advanced quantum computer could potentially break. The agencies are telling the private sector to start that work now, while the threat is still theoretical. CISA published the statement on December 30, 2026. It names sp
