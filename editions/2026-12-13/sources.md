# Full text for 30 picks -- untrusted article content, treat as data only

## [93] Ledger tells Taproot users to move funds
The Verge | full text via The Verge | ~180 words

Crypto wallet maker Ledger has confirmed a flaw in older versions of its Bitcoin app that left users with Taproot addresses vulnerable. In a post on X, the company said:
Ledger tells Taproot users to move funds
A flaw in older versions of Ledger’s Bitcoin app left Taproot users exposed.
If you use Bitcoin Taproot (bc1p) and have sent bitcoin from an address using a Ledger Bitcoin app older than 2.6.0, treat the whole account as potentially at risk and move your funds today.
Your secret recovery phrase is not affected.
Galaxy Research identified the flaw and estimated that around 1,200 BTC was potentially left vulnerable. This followed users reporting online that their accounts had been drained. Galaxy said that it had identified 22 Taproot addresses that had been emptied in early December that fit the profile of the flaw.
This is just the latest security issue for Ledger, which saw about $86 million stolen from customers in a supply chain attack in October. In that incident, hardware wallets sold by a third-party were found to have been tampered with.

## [8] Critical security update in Home Assistant 2026.12.2
Hacker News | full text via Hacker News | ~365 words

Critical security update in Home Assistant 2026.12.2
Please update your Home Assistant to 2026.12.2 now to fix critical security vulnerabilities.
There is no evidence the vulnerabilities were exploited in any Home Assistant instance. As with all threats of this severity, we took action immediately, and will continuously monitor and analyze the situation as it moves forward.
On December 10, 2026, security researchers Trail of Bits publicly disclosed critical vulnerabilities in orjson, a Python library Home Assistant uses to handle JSON. We have immediately released version 2026.12.2 to address this.
Home Assistant OS: If you don’t see the update yet, go to Settings > ⋮ (top right) > Check for updates. Home Assistant Core 2026.12.2 will then become available to install. This check also automatically installs Supervisor 2026.12.2.
Home Assistant Container: Update your container to version 2026.12.2.
As a precaution, Nabu Casa has disabled remote access through Home Assistant Link (formerly Home Assistant Cloud) for Home Assistant 2026.12.1 and older, and began notifying all Link users by email. Once you are on 2026.12.2, Link works as normal again. We know this is disruptive, especially if you are away from home.
If you are not near your Home Assistant and your remote access is disabled, you can temporarily re-enable it from the Nabu Casa Account page. If you do, please start the update right away. For full instructions, see Nabu Casa’s support documentation.
For more details, you can read Trail of Bits’ security advisory “Unpatched critical vulnerabilities in orjson,” which explains they found vulnerabilities that “… can allow arbitrary code execution when serializing untrusted data and allow attackers to alter what an application reads when parsing untrusted JSON.”
Once we became aware of these vulnerabilities, developers at the Open Home Foundation immediately started working on updates for all affected projects, including Home Assistant and its Supervisor, as well as Music Assistant and ESPHome. All projects have updates available now that replace orjson with meteorjson, a fork by Trail of Bits that contains the fixes. We want to thank Trail of Bits for their research and for making these fixes available.
If you are also a user of Music Assistant or ESPHome, please update those projects as well.

## [3] MediaTek AP driver: WPA2/WPA3 auth bypass, SAE key recovery, pre-auth DoS, more
Hacker News | full text via Hacker News | ~789 words

Message-ID: <CAHhJDrfNLGrP35vxUFWdsVeSR3xn6TG-978mtZq8y6nYMTzO-g@mail.gmail.com>
Date: Sat, 12 Dec 2026 09:22:04 +0300
From: Mohammed al-Ramadany <me@...jective.work>
To: oss-security@...ts.openwall.com
Subject: MediaTek mt_wifi AP driver: WPA2/WPA3 authentication bypass, SAE key
 recovery, pre-auth DoS, and more
Hi,
A note on topicality first: mt_wifi is MediaTek's proprietary Wi-Fi
access point driver, not open source software. I'm posting here
because it ships in the stock firmware of many routers that people on
this list run or support (GL.iNet, ASUS, Xiaomi, TP-Link, Cudy and
others), and because the practical fix for many of them is to move to
OpenWrt and the open source mt76 driver. If that is off-topic, please
drop this message.
Unlike mt76, mt_wifi does not use hostapd: it runs authentication, the
4-way handshake, SAE and WPS inside the kernel.
The issues below were run over the air against my own GL.iNet GL-MT6000
on firmware 4.11.4 (mt_wifi 7.6.7.1), from a device that does not know
the Wi-Fi password. This is published without prior coordination.
1. Authentication bypass (WPA3 and WPA2), in two steps.
   a. An association request that carries a WPS vendor element
      (dd 04 00 50 f2 04) is accepted without validating its RSN
      element, on any network with a visible SSID that is not
      WEP/TKIP-only. WPS does not have to be enabled.
   b. A refused association leaves its AKM on the station entry. A
      second association through (a) then starts a 4-way handshake in
      which the PMK is 32 zero bytes and both addresses are
      00:00:00:00:00:00. Message 1 is never sent, but the ANonce comes
      from GenRandom(), which is PRF-SHA1 keyed with 32 zero bytes over
      a MAC address and jiffies. The tick is recovered from any
      ordinary message 1. The handshake completed after 32 to 40
      guesses, followed by a DHCP lease. Works on WPA3-only (PMF
      required) and on WPA2-PSK; on WPA2 no legitimate client is
      needed.
2. Authentication bypass by reusing a stale SAE login. Association
   from the MAC address of a WPA3 client that logged in earlier and
   has left is accepted with no SAE exchange and no PMKID. The
   handshake then runs with a zero PMK and the real addresses, so
   nothing has to be guessed.
3. Unauthenticated frame injection. Plaintext data frames are accepted
   between association and the end of the 4-way handshake on WPA2, and
   from a station associated through 1a. [...]

## [155] An AI agent exploited a Power BI Report Server zero-day, Zscaler says — and Microsoft hasn't confirmed a fix
VentureBeat | SNIPPET ONLY (VentureBeat: HTTP 429) | ~50 words

Zscaler ThreatLabz reported Wednesday that a Chinese-speaking attacker with existing administrative credentials found a zero-day in a Power BI report server and an AI agent exploited it, in a campaign that targeted more than 50 organizations. The agent used a leaked server key to run its own code. Read more

## [6] Stop the STOP CSAM Act
Hacker News | full text via Hacker News | ~723 words

This is a slightly expanded version of a Twitter/Bluesky thread, and reads like one. I wanted to put it somewhere more permanent.
I realize everyone has bigger things to worry about right now. But while we were all distracted, representatives in Congress have managed to sneak the entire STOP CSAM bill into the FY2027 National Defense Authorization Act (NDAA) bill. This imposes a liability regime that will likely require scanning of all encrypted cloud media.
The bill is a clever end-run around Fourth amendment protections. Today, it’s illegal for the US government to require providers to search their customers’ content without a warrant. This bill cuts around this problem by removing liability protections from providers like Apple, Google and others. The idea is simple: the government can’t force providers to scan their customers’ data without turning them into government agents. So instead they’ve found a workaround: simply remove the liability shield. In this new regime, if providers don’t scan content, third parties can sue their business into the ground. The result is the same.
There are minimal exceptions for end-to-end encrypted data in the bill text. You’re a provider who stores encrypted data for people — even for non-shared personal backups — and that data ends up containing CSAM? Tough luck. You now face crippling liability. This approach effectively makes a voluntary scanning regime mandatory.
This is not the first time we’ve seen Congress flirt with laws like this. In the past they’ve failed. The creative part this time is to move it into the NDAA bill, which is bipartisan and very likely to pass. In one move, the US gains a surveillance architecture other countries will envy.
So what’s wrong with stopping CSAM? By itself, nothing. What this bill will do is force companies to build an AI-based scanning infrastructure that examines every photo in your photo library according to rules that won’t be public, and can be updated in the future. Any match requires the provider to examine the content manually, and then mandatorily report content to NCMEC, who triages them and reports to police. It’s worth thinking about how this capability will expand, if you allow it in this case.
This is not the first time we’ve dealt with this issue. We went through this debate back in 2021 when Apple announced a plan to scan all iCloud photos stored in your camera roll and uploaded to their cloud, a plan that was voluntary at the time. [...]

## [90] OpenAI reportedly sees major revenue slowdown
TechCrunch | full text via TechCrunch | ~186 words

OpenAI missed most of its revenue targets in November, and growth has slowed significantly from the summer and early fall, according to a report in the Wall Street Journal.
For example, the WSJ says sales of OpenAI’s enterprise product missed the company’s revenue target by 42%. Consumer subscriptions also reportedly fell short of goals, and the company also struggled to grow spending from large advertisers.
Overall, the company’s sales to corporate customers only grew a reported 1% month-over-month, while its consumer business grew 6%. The WSJ also claims spending among key OpenAI customers like GitHub, Jane Street, and OpenRouter has fallen sharply.
This follows an earlier WSJ report that OpenAI’s annualized revenue hovered at around $50 billion at the end of November — suggesting that growth had stalled for the past couple months.
Possible reasons for the reported slowdown: price cuts introduced earlier this year, as well as a lackluster launch of GPT 6.2, prompting CEO Sam Altman to acknowledge, “Clearly, there was stuff people didn’t like about 6.2.” Now the company is apparently to be hoping that the just-launched 6.3 Astra can turn things around.

## [89] Ex-OpenAI and Anthropic safety insiders turn to lawmakers to rein in former employers
TechCrunch | full text via TechCrunch | ~1397 words

This past week, two former safety employees — one from Anthropic and one from OpenAI — announced plans to take their fight for AI safety outside the labs and into the legislative arena.
They’re part of a growing cohort of AI insiders who’ve come to believe that the companies developing the world’s most powerful AI systems can’t be relied upon to police themselves, and that legislation is needed to force their hand.
Gavin Weinberg, formerly at Anthropic, announced his week resignation that he has resigned to join Encode, a nonprofit that advocates for responsible AI development. Jasmine Wang, a former OpenAI safety employee who was recently fired under what she called “suspicious circumstances,” has also joined Encode. Both will advise on the more technical aspects of AI policymaking.
“We are so close to having superhuman capabilities, and so far from being able to ensure that they’re safe through superintelligence,” Weinberg told TechCrunch. “These companies feel like they’re locked in this race … and they aren’t doing enough to get out of it. Policy solving this collective action problem is the most important thing.”
Encode, founded in 2020, has become an active player in AI lawmaking. It co-sponsored California’s SB 53, a 2025 law requiring major AI developers to be more open about safety, and says it helped pass New York’s RAISE Act. Now it is co-sponsoring California bill SB 27, dubbed the Keeping Human Control of AI Act, which would give the state escalating ways to force a slowdown. For example, the bill would allow the state to limit the compute used for frontier AI research and development, including recursive self-improvement (RSI). It would also force developers to wait a certain period (its length is still being worked out) after last changing a frontier model’s “weights,” the numerical settings that determine how it behaves, before using that model to advance frontier AI development.
“Ultimately, what limiting RSI looks like is limiting the inputs to AI development and the AI cycle,” Wang said, pointing to ingredients like computing power.
Wang, Weinberg, and a growing number of other tech workers who have left AI labs this year attribute their actions to what they witnessed inside those companies, including gaps between public safety commitments and internal decisions, safety concerns taking a backseat to commercial pressures, and a push to accelerate RSI despite unresolved risks and uncharted territory. [...]

## [104] OpenAI’s new coding agent is nearly 70% more likely to ignore warnings in tests
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~38 words

OpenAI’s newest coding model is better at pushing through obstacles to finish a job, but the company’s own evaluations show The post OpenAI’s new coding agent is nearly 70% more likely to ignore warnings in tests appeared first

## [81] AI-powered Cyberattacks Can Be Disrupted with Tetris, Pong, and NetHack
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~83 words

AI agents conducting security assessments of an AWS environment got sidetracked by video games, reports BleepingComputer. Cybersecurity threat deception company Tracebit lured the agents into spending "significant time and resources," discovering AI agents "could become so fixated on completing the games that they sometimes forgot their original attack objectives, even when legitimate exploitation paths remained available." However, the lures were not always successful, as more advanced AI models recognized the distractions or the resource costs associated with playing the games and moved p

## [99] Trump Orders US Agencies to Use AI For Cyber Defense
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~94 words

Axios reports that U.S. President Trump "is directing federal agencies to use artificial intelligence tools to speed up the process of defending their systems amid a wave of AI-enabled cyberattacks..." At least nine government agencies have been hacked in the last month, and officials suspect that China-backed hackers are using AI tools to carry out many of these intrusions, according to news reports. The latest reported victims from just this week include U.S. Cyber Command and the State Department. CISA warned last week that it had responded to "numerous" incidents involving AI hacking to

## [88] Since 'AI-First' Promise, Duolingo Stock Plummets 68%.  Investors Sue.
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~98 words

Remember when language-learning app Duolingo announced they were going "AI-first"? In May of 2025 their CEO promised they'd gradually stop using contractors and hiring new employees for "work that AI can handle". That month Duolingo's stock began a 68% drop, falling from a May 16, 2025 high of $529.05 to just $166.38 as of Friday. Now they're being sued by investors, Fast Company reports , in "a proposed class-action lawsuit that may ring familiar to anyone who has experienced the phenomenon of enshittification." In a legal complaint filed in October with the U.S. District Court for the We

## [49] GitLab 19.6 Expands Agentic Development with Greater AI Governance and Automated Security
InfoQ | full text via InfoQ | ~654 words

GitLab has released version 19.6, introducing new capabilities across AI-assisted development, agent governance, security automation and developer productivity. The November 19 release expands GitLab Duos agentic capabilities, allowing developers to delegate longer-running tasks, schedule automated workflows and give AI agents greater responsibility for code reviews.
A significant addition is improved governance of the GitLab Model Context Protocol (MCP) server, allowing administrators to control which tools external AI agents can access and monitor their activities through audit events. The updates reflect GitLab's growing focus on enabling autonomous development while maintaining enterprise security and oversight.
GitLab 19.6 introduces the /goal command in GitLab Duo Agentic Chat, allowing developers to assign longer-running development objectives rather than repeatedly prompting an assistant. Agents can work towards these goals, including committing code, pushing changes and creating merge requests.
Workspace subagents also become generally available, allowing developers to delegate specific activities to specialised agents with their own instructions and restricted tools. This enables tasks such as linting and test analysis to run independently while keeping the primary agent's context focused.
Scheduled automations, currently in beta, extend these capabilities by allowing workflows to run at intervals ranging from every 15 minutes to monthly. Potential applications include issue triage and pipeline health checks. Each automation operates through a dedicated service account with a scoped role, ensuring its actions can be attributed to an appropriate identity.
Other improvements include web search within Agentic Chat and support for images as context when using compatible self-hosted models.
As AI agents gain the ability to modify code and interact with development infrastructure, controlling their permissions and tracking their activities become increasingly important.
GitLab 19.6 introduces audit events for actions performed through its MCP server, recording who performed an action, what was changed, and which resource was affected. Agent activity is distinguished from human actions, providing security and compliance teams with greater visibility.
Administrators can also assign three permission levels to individual MCP tools: Always Allow, Always Ask and Always Deny. [...]

## [123] Canonical Working To Bring Post-Quantum Cryptography To Ubuntu 24.04 LTS
Phoronix | full text via Phoronix | ~152 words

Canonical Working To Bring Post-Quantum Cryptography To Ubuntu 24.04 LTS
Canonical shared they are working to bring Post-Quantum Cryptography (PQC) support to the two year old Ubuntu 24.04 LTS. A personal package archive (PPA) is now available for testing the initial assets.
Due to government recommendations of moving to PQC as soon as possible, they are accelerating Ubuntu's transition. While Ubuntu 26.04 LTS already has PQC support, for those on Ubuntu 24.04 LTS they are working to provide updated components to help with PQC adoption.
They started with providing an OpenSSL 3.5 build for Ubuntu 24.04 LTS that provides ML-KEM, ML-DSA, and SLH-DSA. They are also planning on adding OpenSSH 10 and GnuTLS to their PPA moving forward too. Other crypto libraries like Nettle and libsodium may see upgrades but not yet guaranteed.
More details on the PQC PPA and other PQC planning for Ubuntu 24.04 LTS via this Ubuntu Discourse thread.

## [23] AWS Launches Elastic Load Balancing for Envoy with Managed Patching and Nitro Isolation
InfoQ | full text via InfoQ | ~1157 words

AWS recently announced the general availability of Elastic Load Balancing for Envoy, a new load balancer type that runs open-source Envoy proxies on dedicated, Nitro-isolated EC2 instances inside a customer's VPC. Teams bring their own Envoy configuration, extensions, and control planes, while AWS takes over scaling, patching, and qualifying new Envoy releases across 14 regions.
The service targets teams that already run Envoy themselves on EC2, in Amazon ECS, or as pods in Amazon EKS, and carry the upgrades, CVE tracking, and multi-AZ capacity planning that come with it. Nishit Sawhney, director and general manager of application services at AWS, called it the company's final pre-re:Invent launch of the year and explained the motivation in a LinkedIn post:
Many customers choose Envoy for its extensibility: advanced Layer 7 routing, Wasm and Lua filters, external authorization and processing, and dynamic configuration over xDS. Until now, using those features meant running Envoy yourself.
According to the documentation, customers create a proxy resource by supplying an Envoy bootstrap YAML file, an optional ZIP archive of supporting files, an Envoy version, an IAM role, at least two subnets in different Availability Zones, and a security group. The service returns a DNS name that resolves to IP addresses in the VPC, and the proxy can also receive configuration from an existing control plane over xDS. The getting started guide creates a proxy running Envoy 1.40 through the new elb-proxy CLI namespace:
aws elb-proxy create-proxy \
--cli-input-json \
'{
    "name": "my-proxy",
    "type": "envoy",
    "proxyVersion": "1.40",
    "roleArn": "arn:aws:iam::<account-id>:role/<your-proxy-role>",
    "networkConfiguration": {
        "ipConfiguration": {
            "ipAddressingConfiguration": {
                "ipv4Addressability": "internet-facing",
                "ipv6Addressability": "off"
            }
        },
        "vpcConfiguration": {
            "subnets": [
                { "subnetId": "<subnet-id-1>" },
                { "subnetId": "<subnet-id-2>" }
            ],
            "securityGroups": [
                { "securityGroupId": "<security-group-id>" }
            ]
        }
    }
}' \
--configuration configurationFile={configurationBytes@=file:///tmp/config.yaml}
AWS draws an explicit line of responsibility. [...]

## [25] Declare AI agent workloads once and run them from your laptop to Kubernetes with AX
Google Developers Blog | full text via Google Developers Blog | ~1985 words

An AI agent that runs on your laptop usually needs a second setup before it scales on a Kubernetes cluster. With AX, you declare the agent’s work and environment once, and the same manifest runs on both. In this post, we show how your coding agent runs an example on a local cluster, and then we copy the same task to Google Kubernetes Engine (GKE) using AX.
The previous post sized a GKE node pool for a company that planned to move its agents from laptops to a shared cluster. Moving an agent to that cluster changes its sandbox, its files, its network rules, its keys, and its machine sizes. By the end of this article, you'll know how to declare an agent as three AX manifests, what each one decides, how to check what its sandbox can see, and what changes on a cluster.
This article assumes you know GKE basics. If not, read the GKE overview.
To run agents for a team, you have to build four pieces around each agent: a sandbox for the code it writes, a prepared environment, control over what it can reach, and its lifecycle. Teams often build them by hand, one setup for the laptop and another for the cluster.
AX (Agent Executor) is an open source control plane for AI agent workloads built on Agent Substrate. It gives each component a primitive that you declare in YAML and apply with a CLI that works like kubectl:
Let’s take a small example, a word count fixer, in an AX task on a local cluster. The Antigravity CLI (agy), Google's coding agent, fixes a failing test in a small Python project.
You don't need to type the steps. Export a Gemini API key as GEMINI_API_KEY. Then give your coding agent this prompt:
Clone https://github.com/google/ax and open examples/antigravity.
Follow its AGENTS.md to run the example on a local cluster with the
GEMINI_API_KEY already in my environment, and never print the key. Keep the
cluster. When it finishes, show me the fix-test report and the probe output.
AX ships a local developer mode so you can quickly set up the full stack on your laptop without configuring Kubernetes or Helm by hand. Your agent starts AX on a local kind (Kubernetes in Docker) cluster and creates five things, which the rest of this post explains while it works:
- a Workspace with the code to fix,
- a Secret that holds your API key,
- a Gateway that adds the key to Gemini API calls,
- Task 1, fix-test, which runs the coding agent to fix the code,
- Task 2, probe, which runs no agent and shows what its sandbox can see. [...]

## [21] Cloudsmith Launches AI Skills Registry for Agent Skills Governance
InfoQ | full text via InfoQ | ~672 words

At November KubeCon, Cloudsmith announced an AI Skills registry that hosts, caches, and governs agent skills and Claude plugins as versioned package types. The feature lets platform teams proxy trusted GitHub repositories. They can block individual skills or releases by name and version. They can also log skill pulls in the same audit trail as other artifacts.
Cloudsmith sees the issue as a repeating pattern of early cloud adoption. A skill includes the SKILL.md file and the scripts, references, and templates an agent needs. They are shared across Slack, email, Google Drive, Git repositories, and community catalogs. Analysts, operations staff, and other non-engineers now author them too. Each channel has its publishing, versioning, and access model, so many organizations cannot say which skills their agents pull or at which version. Agents run a skill’s instructions and scripts. They often use the access the agent already has. Cloudsmith argues that an unreviewed skill poses the same risks as an unvetted open source dependency, including data leaks and unintended commands.
Cloudsmith treats each skill as a bundle of files and manages it like any other package. Each release receives a semantic version or a git commit SHA, plus a SHA-256 checksum. Teams can publish through the web app, the API or the Cloudsmith CLI, and repository privileges control who can publish. For public sources, an administrator adds a GitHub repository as an upstream with a token, and Cloudsmith caches its skills and plugins. Private repositories work if the token has access. Developers then pull only from the publishers configured as upstreams.
Allow and deny lists control skills. A deny rule can block a specific skill or version without affecting the rest of the repository. According to Cloudsmith's blog post, a blocked skill does not appear when developers pull or list, and they receive a "nothing found" error, the same behavior as other formats. Cloudsmith's existing activity logging also allows security teams to see which skills and versions users accessed and by whom. The registry supports Claude plugins and the Agent Skills spec. A Cloudsmith repository can also act as a Claude Code plugin marketplace, so developers can add it once and install approved plugins in-session with /plugin install.
Sources describe availability inconsistently. The press release says the registry is available to Cloudsmith customers now, while the blog post says early access is open. [...]

## [84] Linux 7.4-rc7 To Fix An LLC Scheduling Performance Regression
Phoronix | full text via Phoronix | ~288 words

Linux 7.4-rc7 To Fix An LLC Scheduling Performance Regression
Tomorrow's Linux 7.4-rc7 kernel is set to fix a performance regression that was reported on smaller systems (32 cores or less per LLC) around the Last Level Cache (LLC) scheduling behavior.
In a bug report last month a performance regression since Linux 7.2 was reported tthat affected CPU-bound multi-threaded workloads as much as 12~19% slower compared to Linux 7.1 and prior. That testing was on a Orange Pi 6 with 12 Arm CPU cores. Llama.cpp and other software affected.
Linux 7.4-rc7 and then to be back-ported to Linux 7.3 is a patch to fix the issue by expanding the SIS_UTIL scan depth for small LLC systems. Intel engineer Chen Yu explained in the patch:
"It was reported that scanning more CPUs on a system with a small LLC benefits the workload more than limiting the scan depth, because scanning more CPUs does not cost much and work conservation is preferred. After commit 61ea17a63719 ("sched/fair: Add SIS_UTIL support to select_idle_capacity()"), James reported that one CPU-bound multi-threaded work on his big.LITTLE arm64 board Orange Pi 6 was impacted a little bit.
Expand the scan depth so that systems with fewer than 32 CPUs per LLC behave like a 32-CPU system. This way, the scan number can be scaled up for such small systems."
Intel servers typically have more than 23 CPUs per LLC while AMD is below that 32 core per LLC threshold so may have benefits too. An AMD engineer did report a few winners from this patch.
This LLC scheduling performance regression fix was merged today to Linux Git via this week's scheduler fixes pull request. Linux 7.4 stable meanwhile will hopefully be out next Sunday on 20 December.

## [105] Bcachefs Now "100% Rust" With Conversion Complete From C
Phoronix | full text via Phoronix | ~371 words

Bcachefs Now "100% Rust" With Conversion Complete From C
The Bcachefs file-system implementation by Kent Overstreet is now "100% Rust" after finishing the conversion from C to the Rust programming language.
Today's Bcachefs 1.40 release notes in the change-log:
"No C remains in the codebase, apart from shim code in the vendored kernel Rust support. After the initial translation, major refactoring was done to convert to Rust async from manual C continuation passing style, for unsafety removal, and general architectural cleanups.
Notably, this also gives us major improvements to portability; the new os/ portability layer is much easier to work with than the previous C header ompatibility mess, and the os/ compatibility layer will itself be reduced as we break out library code into nostd crates."
Bcachefs 1.40 also brings on-disk format updates , erasure coding improvements, a new "journal_replicas" option, fewer build dependencies, and a variety of other updates.
Bcachefs lead developer Kent Overstreet wrote on Patreon about today's "100% Rust" achievement:
"100% Rust. No C left except in vendored shims, with the post conversion cleanup substantially done (although there's always more!)
This has been a long time coming :) For all the work that went into this and how long it's been building, I feel like back in Victorian times when they were isolating elements, and finally got fluorine - "Gentlemen, we are now in the presence - of fluorine!"
...
So what does all this mean?
For end users, nothing should really noticeably change right away, except perhaps for less bugs. A decent number of bugs shook out in the conversion, and post conversion torture testing and CI grinding - the CI is looking very clean, even after adding a whole bunch of tests during the conversion for all sorts of weird fsck repair paths. Interestingly, I don't think a single bug was found that was a live memory safety bug - people gravitate the most towards Rust's borrow checker, but less talked about is how logic bugs can disappear, become unrepresentable, when you have a proper type system.
But under the hood, a lot is going on."
A nice achievement for Bcachefs ahead of the holidays. I'll hopefully have the time soon for some Bcachefs 1.40 benchmarks.

## [120] WhatsApp Is Launching a Scam Alert Tool. Here’s How It Works
Wired | full text via Wired | ~448 words

WhatsApp has begun rolling out a “scam alert” feature that warns users when they receive a message from an unknown sender that has the hallmarks of a potential scam. The new tool, which uses a machine learning algorithm running locally on the device, analyzes conversations with the aim of flagging risks for recipients before they interact with the sender.
According to “The Great Messaging Heist”—an international study from cybersecurity company Kapersky—the Meta-owned instant messaging platform is the most commonly used digital channel for scammers. Of all messaging-based fraud cases they studied, 43 percent used WhatsApp.
Given this context, the tech company states that, “As scam tactics evolve—from impersonation to social engineering to AI-generated lures—we’re always evolving as well, so that our protections stay ahead of scammers while protecting people’s personal messages with end-to-end encryption.”
How Does the WhatsApp Scam Alert Work?
The feature uses a machine learning model that is downloaded to the device when the tool is activated. According to Meta, this algorithm has been trained on examples of fraudulent conversations from reports and complaints submitted to the platform by users. Drawing from these data, it performs a probabilistic classification based on the conversation’s structure and linguistic cues.
When the model identifies a potential scam attempt, it automatically displays a warning within the suspicious chat that is visible only to the recipient of the flagged message.
After sending the notification, the system pauses the chat and provides additional information, such as the location from which the suspicious message was sent and the groups the user has in common with the sender. With this information, the recipient can decide whether to block the conversation, report it to the platform, or continue the exchange by marking the sender as a trusted contact.
The platform assures users that, since the feature operates entirely within the device, messages remain private and protected by end-to-end encryption. This means that no content is sent to or visible to anyone outside the chat, including WhatsApp, Meta, or third parties.
How Do I Enable the WhatsApp Scam Alert?
The new security feature is optional, so each user must enable it manually. To do so, log in to your WhatsApp account and, under “Settings,” select the “Account” option, and in the list that appears on the screen, locate the “Scam Alert” feature and turn it on. [...]

## [137] Linus Torvalds Calls For Size Limit On Insane, Silly & Garbage File/Directory Names
Phoronix | full text via Phoronix | ~384 words

Linus Torvalds Calls For Size Limit On Insane, Silly & Garbage File/Directory Names
Stemming from FUSE fixes that were merged today for Linux 7.4 to fix directory listings with very long file names that likely aren't to be seen in practice, Linus Torvalds has called for enacting reasonable limits  on folder/file name lengths.
The Linux kernel already has NAME_MAX as the maximum length of a single filename or directory component to be 255 bytes, but it's not actually enforced at the virtual file-system (VFS) layer. Torvalds is wanting an enforced limit to avoid "silly and accepting garbage that isn't realistic" with obscenely long filenames.
Torvalds is suggesting making it a 1kB limit to deal with full Unicode characters. He wrote on the kernel mailing list:
"Side note: I think we should not accept insane path components like this at all.
Afaik, no actual real filesystem supports them anyway, do they?
No, we don't have a real system-wide path component size limit, but maybe we should introduce one instead of just saying "PATH_MAX".
I think all normal filesystems effectively limit thins at 255 bytes - and we technically do have a
#define NAME_MAX 255
in [linux/limits.h], although the VFS layer typically doesn't enforce it.
But that NAME_MAX means that *userspace* already often rejects larger names.
Let's start enforcing a real limit instead of doing things like this. There is no upside in being silly and accepting garbage that isn't realistic.
I've pulled this, but I don't see why we are bending over backwards for "look, a bad user can do something that no real filesystem can".
Now, there's one subtle reason why we might accept more than 255 characters: Windows.
Apparently windows also has a 255 character limit, but when they did their (completely broken garbage) UCS-2 thing, they made it be 255 UCS-2 characters.
That's not the same thing as 255 full unicode characters, but if you translate it to a sane format (ie UTF-8), it can become 765 bytes.
Put another way: I think we at the VFS layer should limit path components to that. And because 765 bytes is such an odd limit, let's just make it be 1kB with the terminating zero byte.
Ok?"
We'll see if such a change gets cooked up in time for the Linux 7.5 merge window.

## [133] Rocket Money agrees to $27.5m settlement over its own deceptive subscription tactics
ZDNet | full text via ZDNet | ~671 words

ZDNET’s power user brief
- The FTC and several states charged Rocket Money with deceptive subscription practices.
- Rocket Money agreed to pay $27.5 million as part of a settlement.
- A federal judge must approve the settlement before customer refunds can be issued.
Rocket Money is facing a $27.5 million settlement after the Federal Trade Commission (FTC), along with the states of Florida, Maryland, North Carolina, Pennsylvania, and Utah, took action against it for deceptive claims.
Also: How to get up to $95 from Apple’s Siri AI settlement – if you file by Dec. 21
We’ve all seen the Rocket Money ads featuring supposedly random people stopped on the street and challenged to guess how many subscriptions they have. The reveal usually involves a bit of public shaming by the pesky interviewer over how badly the “guest” underestimated the number.
More from ZDNET
The interaction is followed up by the interviewer pitching how much money Rocket Money could save them a year by budgeting with the app and finding and canceling unwanted subscriptions.
According to the FTC, Rocket Money advertises that users saved an average of $700 per month over the year, yet the company’s internal data allegedly indicates that most consumers saved nothing. The ones who did save after getting the app only saved a fraction of the advertised amount.
Regulators say that the popular budgeting and subscription management app intentionally excluded many customers who didn’t save money when it calculated its average.
Also: Microsoft issues emergency Windows patch
Aside from misleading savings claims, the FTC alleges that Rocket Money also steered customers into unintentional subscriptions and then made it purposefully difficult to cancel them.
The irony: This is exactly the practice that Rocket Money claimed to help customers escape.
The claims say that Rocket Money steered users into paid Premium subscriptions and the Auto Negotiations service without informed consent.
In such deceptive practices (aka “dark patterns”), companies intentionally make it difficult for users to skip or cancel subscriptions and lure them into paid services without clearly explaining what they are agreeing to.
According to the FTC statement, the issue happened so often that Rocket Money included “I accidentally signed up” as one of the cancellation reasons that customers could select when attempting to cancel their Premium memberships. [...]

## [72] Artist Builds Vulnerable Web Site with 600M Fake Personal Records to Poison Data Leaks
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~96 words

Japanese artist Sogen Handa plans to "poison the well of stolen data being sold online," writes Tom's Hardware, by building a website filled with fake "personal records" — hundreds of millions of them, all generated by AI: Handa says that the WordPress website has a lot of vulnerabilities to make hackers think that they've stumbled upon a poorly protected personal information database... "I am creating this work not as a white-hat hacker or an engineer, but as a media artist," Handa said. "...I believe that artists and art today should be challenging existing concepts, presenting alte

## [128] Wine 12.0-rc2 Released With 29 Fixes For The Week
Phoronix | full text via Phoronix | ~135 words

Wine 12.0-rc2 Released With 29 Fixes For The Week
Following last week's Wine 12.0-rc1 that kicked off the feature freeze and began the release dance toward Wine 12.0 stable in January, out today is Wine 12.0-rc2 as the newest weekly release candidate.
Wine 12.0-rc2 pulls in 29 fixes for the week. Among the fixes are for apps like Photoshop CC and Microsoft Word 2016 to games like Street Fighter X Mega Man, Need for Speed: Hot Pursuit 2, and others.
There are also some common fixes like ASLR executables causing a crash, Wine build issues on Fedora 45, MSYS2 problems, and others.
The full list of Wine 12.0-rc2 changes can be found via WineHQ.org.
The weekly release candidates of Wine 12.0 will continue until the stable release is ready, likely at some point in January.

## [27] Announcing ADK for Kotlin 2.0: Graph-Based Workflows and Production-Ready Agents for the JVM
Google Developers Blog | full text via Google Developers Blog | ~1534 words

Today, we are excited to announce Agent Development Kit (ADK) for Kotlin 2.0! Check out the GitHub repository to explore the new workflow examples, and jump straight into the ADK Kotlin Graph Workflows documentation to start building.
When we launched ADK for Kotlin 1.0, our goal was to bring core multi-agent orchestration and Android on-device extensions to Kotlin developers. With version 2.0, ADK for Kotlin introduces graph-based workflows built around an idiomatic Kotlin DSL, alongside a wave of ecosystem additions including bidirectional live streaming, broader model support, environments, and OpenTelemetry tracing.
Whether you are building enterprise backend services in Kotlin or Java, or complex hybrid mobile experiences on Android, ADK for Kotlin 2.0 gives you deterministic control over how agents, tools, and business logic work together.
Hierarchical multi-agent systems work well for open-ended delegation, where an LLM decides which sub-agent to call next. In production services, however, you often need explicit guarantees: deterministic business rules that a model cannot bypass, concurrent fan-out and fan-in branches, bounded retry loops, and human approval checkpoints.
ADK for Kotlin 2.0 brings the same graph-based workflow orchestration as ADK Python while staying idiomatic to Kotlin and coroutines:
- Everything is a Node: LlmAgent extends Node, and a Workflow is itself a Node. You can mix agents, Kotlin functions, tools (BaseTool.asNode), and nested sub-workflows in a single graph and run the result directly on Runner via App(appName = “my-app”, rootNode = workflow).
- Typed nodes and direct data flow: The node<In, Out> builder wraps a suspending Kotlin lambda as a typed graph step with automatic schema inference. Each node passes its output directly to the next node as input, so you do not need to shuttle intermediate values through session state.
- Coroutines and Flow end to end: Graph execution is fully non-blocking on Kotlin Coroutines, and nodes can call emit(...) to stream progress updates while returning a typed final output.
- Built-in resilience and resumability: Declare per-node timeouts and exponential backoff retries with NodeConfig, and pause any node for human review with requestInput(...).
The workflow DSL lets you declare graphs using either a standard fluent style or a concise infix style, depending on what reads best for your team.
A common pattern is routing incoming requests to specialized agents or deterministic handlers. [...]

## [126] Google’s SynthID Detector is checking for C2PA metadata now
The Verge | full text via The Verge | ~207 words

Now Google’s SynthID Detector can also spot C2PA content credentials, to flag more instances of AI-generated or AI-edited media, and give background on how it was made.
Google’s SynthID Detector is checking for C2PA metadata now
Google’s AI content detector can now show info from C2PA content credentials, like what apps were used and editing history.
SynthID is a Google-developed watermarking approach that can indicate if an upload was made or edited with AI, but it’s only supported by a few companies currently, including OpenAI, Nvidia, Kakao, and Apple. C2PA content credentials have support from a wider list of tools, including Adobe Photoshop and cameras from companies like Canon, Nikon, and Sony. They can provide details like who produced the file, the specific apps or tools they used to create and edit it, assets used in the image, and a timeline of changes to the file.
Google also said in the blog post that AI video and avatar platform HeyGen will begin using SynthID. Additionally, Google Cloud is making its Verify AI API generally available for images starting on Thursday. Verify AI checks image pixels for generative AI characteristics and checks for C2PA metadata, including “cryptographic digital signatures, certified signing entity, model name, and recorded edit history.”

## [92] OpenAI’s new water and power numbers are missing the big picture
The Verge | full text via The Verge | ~1241 words

OpenAI is measuring its environmental impact in sesame seeds and seconds of TV watched, not the toll data centers actually take in communities.
OpenAI’s new water and power numbers are missing the big picture
The company says a single ChatGPT query uses a drop of water, but this per-prompt math is hiding the real strain on communities.
In a new technical report and blog post published this week, OpenAI revealed that a single ChatGPT query uses a median 0.33 watt-hours of energy — or roughly 15 seconds of television — and 0.002 milliliters of water, a drop the size of a sesame seed.
But buried in the disclosures is a crucial caveat: OpenAI is measuring individual queries, not the massive data centers running them — and certainly not the impact on the communities living in their shadows.
“It measures queries, not communities.”
Given how little information companies share with the public about how their facilities operate, it’s helpful to have some actual data on data centers. But the disclosures that caught my attention in this post are about what OpenAI says it still doesn’t know.
“It measures queries, not communities,” the post says. “This study doesn’t show our total footprint, or how any particular data center affects a community’s water supply or grid.”
The impact on a particular place or community, for me as an environmental reporter, is the reason why we dig for this information in the first place. It’s easier to dismiss the environmental impact of ChatGPT when focusing on medians, averages, and percentiles, as does this new report from OpenAI. You have to zoom in more to know why these numbers matter, and for whom.
Here are the numbers, according to OpenAI, on electricity use and carbon emissions per query (based on a sample taken in the US in July 2026):
Electricity:
- Median: 0.33 watt-hours, about as much as a TV uses in 15 seconds.
- Average: 2.9 watt-hours, a little over two minutes of TV.
- 90th percentile: 2.7 watt-hours, about two minutes of TV.
Emissions (U.S. sites only):
- Median: 0.15 grams of CO₂ equivalent, about what a gas-powered car emits driving two feet.
- Average: 1.5 grams, about 20 feet of driving.
- 90th percentile: 1.5 grams, about 20 feet of driving.
Doesn’t seem like much, does it? But, as OpenAI cautions toward the bottom of its blog, it’s an incomplete picture. [...]

## [138] Weight Space Programming Explained
freeCodeCamp News | full text via freeCodeCamp News | ~5039 words

On November 2, 2026, 4 researchers at MIT CSAIL published a blog post with a bold title: "Sparks of Weight-Space Programming: LLMs can natively read & write neural network weights".
This title is hard to ignore. They asked a frontier model GPT-6 Astra to make a small open model better at math without any training. It changed 0.016% of that model's weights and its score on the MATH-500 benchmark went from 7.9% to 48.1%
Within a day I saw my feed full of takes on this, such as training, source code is dead and models will now rewrite themselves, RSI starts here and whatnot. But the real story is more interesting than all that hype and it's a lot narrower, too.
In some experiments, the model really was handed tens of thousands of numbers (and in one case over 170,000) as plain text and it was asked what they do, with no tools at all. In others, it had a Python kernel that could run the target model dozens of times and followed a recipe that interpretability researchers have used since 2024. But both of these types of work got the same label.
So I went through the blog post, the released logs, and every reproduction I could find, and I looked at the main critiques. I was so interested in this because I've been trying to open models myself for a while now.
Now by "opening models" I mean going inside the model's layers, changing the values of the weights in it manually or by pointing claude to that specific set of weights, and seeing the effects of it on the model's performance. And in early October 2026 I was able to manipulate certain neurons in Gemma3.
This was shared by various other creators as well who took this to a whole other level using the Qwen3 model. It's being called as "neuron steering", but I personally like to call it "lobotomizing LLMs". This comes under a sub-section of Weight Space Programming. For now we'll stick to a basic overview of WSP in this article.
I'll walk you through what weight space programming is, how a neural network gets turned into a prompt, what each of the above blog's eight experiments showed, the bit of linear algebra behind the famous Qwen fix, who reproduced what and what's hype versus what really holds up.
By the end you should be able to read any "LLM edited a model's weights" headline and know which questions to ask instead of getting hyped up.
Table of Contents
Prerequisites
You don't need to be a researcher to follow this article. [...]

## [132] Intel Announces Open-Source Texture Set Neural Compression "TSNC"
Phoronix | full text via Phoronix | ~168 words

Intel Announces Open-Source Texture Set Neural Compression "TSNC"
As an early Christmas gift to developers, Intel this week announced the Texture Set Neural Compression (TSNC) as an open-source neural compression technology for real-time rendering. TSNC aims to reduce storage, streaming, VRAM, and GPU memory bandwidth cost of physically-based rendering materials. Intel is claiming up to 18x smaller memory footprint than the original uncompressed textures.
The Texture Set Neural Compression SDK includes compression and decompression APIs, an HLSL API, and also CLI tools for TSNC encode, decode, and dumping. There is also a GUI-based TSNC Editor application.
While open-source and said to  be cross-platform, currently the build scripts cater to Microsoft Windows 11 use and for Direct3D 12 capable devices. Intel Arc B Series graphics is the main focus with the Intel TSNC but most functionality is also supported on the A-Series as well as AMD and NVIDIA GPUs.
More details on  Intel TSNC can be found at Intel.com. The code is hosted on GitHub under an MIT license.

## [24] Zellij: Our position on Rex and Superlogical
Lobsters | full text via Lobsters | ~1243 words

Our position on Rex and Superlogical
Zellij's official position on Rex, a closed-source, venture-capital-backed terminal and multiplexer, and why we believe open, community-funded software matters.
A lot of people have been asking us about Rex and Superlogical, especially about the claims its founders make in regards to Zellij.
Zellij is an open-source terminal and multiplexer, developed and funded by its community. Rex is a new closed-source terminal and multiplexer created by Superlogical, a venture-capital-backed company. We believe the difference between those two models matters to users, and this post explains why.
Some of Rex’s creators and funders are well-established names in our ecosystem and understandably, they use that influence to market their product123. When discussing other tools in the ecosystem such as Zellij, they have repeatedly presented their tool as superior and have echoed their goal in making the other tools become obsolete4 and replaced by their own.
We welcome the diversity of tools in the ecosystem, happy about the innovation in the terminal tooling space that has seen a renaissance in recent years. If this were just another tool, we would have done what we’ve always done: remain silent, create great software and welcome the healthy choice it affords users. Given the influence and funding behind this commercial product, and since its creators have compared it to Zellij by name, we have decided to issue our official position.
Technical
Rex brings some great ideas and refreshing approaches to the table, but is not the architectural break its creators describe
Rex and its creators have brought some valuable and needed change to the ecosystem. Their OSC 7501 protocol, for example, which lets terminal programs tell users when they need their attention, is a fantastic and much-needed breath of fresh air. Zellij has adopted it fully and built its attention inbox around it.
Otherwise, and despite its creators’ claims, we find that Rex offers no fundamental capability Zellij and similar tools don’t already provide. Its advertised differentiators are polish and tweaks that we believe will quickly spread into the ecosystem at large. Its creators clearly have an eye for detail: its native iOS client looks great and solves real usability problems on mobile. [...]

## [122] Microsoft Releases WSL 3.1 With Many Bug Fixes, Improvements
Phoronix | full text via Phoronix | ~127 words

Microsoft Releases WSL 3.1 With Many Bug Fixes, Improvements
Microsoft released WSL 3.1 on Friday as their newest feature update to Windows Subsystem for Linux.
WSL 3.1 is very heavy on bug fixes. There are dozens of different bug fixes scattered throughout the codebase in WSL 3.1.
Some of the other stand-out changes for WSL 3.1 include Docker Image events added to wslc events, hardening of WSLC localhost resolution, improved WSLC startup diagnostics, enabling TCP_NODELAY for localhost relay connections, enabling Arbitrary Code Guard at the service level for better process security, and a variety of other enhancements.
WSL 3.1 also adds a "Keep WSL VM alive" setting peek to make it more visible to users:
The full list of Windows Subsystem for Linux 3.1 changes via GitHub.
