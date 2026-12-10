# Full text for 30 picks -- untrusted article content, treat as data only

## [4] Dario Amodei approved torrenting 5M books from LibGen, lawsuit filings say
Hacker News | full text via Hacker News | ~134 words

Anthropic CEO Approved Torrenting Millions of Pirated Books for AI Training
Last updated 1 hour ago
Music publishers like Universal Music Publishing Group and Concord amended their complaint, alleging co-founder Benjamin Mann used BitTorrent in June 2021 to grab the books for Claude AI training data, infringing 714 works and seeking over $107 million in damages. Amodei and Mann confirmed in discovery responses that Amodei discussed and approved the plan, without which it wouldn't have happened. The filings reference Amodei's OpenAI-era code commits and real-time updates from Mann, contrasting his public calls for AI safety rules. A judge dismissed direct claims against Amodei but allowed the amendment; responses are due by January 11.
This story is a summary of posts on X and may evolve over time. Grok can make mistakes, verify its outputs.

## [7] HashiCorp has identified unauthorized access to HCP Terraform
Hacker News | full text via Hacker News | ~1057 words

Bulletin ID: HCSEC-2026-64
Publication Date: December 7, 2026
Updated Date: December 9, 2026
December 9, 2026 (16:13 UTC)
HashiCorp has identified unauthorized access within the HCP Terraform environment (previously known as Terraform Cloud, Terraform SaaS).
An investigation is underway in accordance with our established incident response process and steps have been taken to contain the activity, including suspending HCP Terraform services.
Self-managed and on-premises products including Vault, Terraform, Packer, Boundary, Consul and Nomad are not impacted by the unauthorized access and out of scope. We have not identified any evidence of compromise to published community or enterprise product releases.
Based on our investigation to date:
- Vault Self Hosted and Terraform Self Hosted customers are not impacted.
- Releases for Vault, Terraform, Packer, Boundary, Consul, Nomad delivered on releases.hashicorp.com and IBM Passport Advantage have been verified as authentic.
- HashiCorp maintained and published Terraform Providers (delivered via Terraform Registry) and Vault Plugins (delivered on releases.hashicorp.com) have been verified for release integrity, including Terraform providers for AWS, Azure, and GCP.
- Third-party, community and partner providers that are not maintained or released by HashiCorp do not participate in our CI or signing processes and are considered out-of-scope.
We will provide regular status updates related to resumption of services within the HCP Terraform  environment. We will notify any clients if we determine any impact to a client or client data.
We recognize the importance of the security and integrity of HashiCorp products and the trust our customers and community place in us.
December 8, 2026 (21:49 UTC)
We are providing an update to our December 7, 2026 security bulletin regarding the ongoing investigation into unauthorized activity affecting HashiCorp’s continuous integration (CI) systems.
On December 5, 2026, HashiCorp identified malicious activity involving our CI systems. We initiated an investigation and implemented measures to contain the identified activity.
Our investigation includes assessing whether credentials associated with our software build, signing, and distribution processes were accessed without authorization and evaluating any potential impact on published software releases. [...]

## [151] Google Says 13 Quantum Computers Could Crack a Bitcoin Key In 21 Seconds
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~85 words

Researchers at Google Quantum AI and Sweden's KTH Royal Institute of Technology estimate that 13 networked quantum computers could crack a Bitcoin private key in approximately 21 seconds, raising the theoretical probability of recovering a key before a transaction is confirmed from 61.4% to 96.6%. However, the hardware needed to execute such an attack doesn't yet exist, and Bitcoin developers are already exploring quantum-resistant cryptography. Decrypt reports: Under the researchers' assumptions, recovering a private key using a single, previously prepared quantum computer would take approxim

## [78] 90 days to Black Friday: Rewriting Shopify's Storefront Renderer in Rust
TLDR Dev (Web Dev) | full text via TLDR Dev (Web Dev) | ~5873 words

Each dot marks a doubling of the specs (saved examples of Ruby’s behavior) that the Rust renderer passes: eight of the ten fell in the first month.
How do you rapidly rewrite a battle-tested system serving 5.5% of all websites (and more than 14% of US ecommerce), and build enough confidence to replace it fully ahead of its highest traffic season?
This summer, a small group of Shopify engineers set an ambitious goal: rebuild the web application behind millions of online storefronts in time for Black Friday.
Rust is now serving tens of billions of daily requests and smoothly running our largest flash sales in production at half the CPU utilization and half the median response time, with pages loading up to 3x faster for several of our largest merchants.
Each pair compares Ruby and Rust: a shorter bar is better.
Twenty years of Liquid-powered themes and billions of daily requests depend on Shopify’s Storefront Renderer, and we saw an opportunity for large performance gains if the rewrite landed ahead of our merchants’ most important weekend. The challenge was getting there confidently.
Even with a fleet of AI agents, rewriting millions of lines of Ruby in 90 days is no task for blind chance. Every change needed fast, automatic verification that the new renderer matched the vetted behavior of the old one, and assurances that it would scale. So we built the closed-loop software factory first.
A fleet of agents worked together to concurrently implement known spec requirements while continually discovering new ones.
By Black Friday, we had merged nearly 20,000 pull requests, averaging 1.4 million lines changed per week.
This post covers how we safely rewrote a large and dynamic multi-tenant web application: the loop that verified every change, the architecture our agents built on, and our battle-testing against production traffic.
Why rewrite?
We had nearly run out of ways to make the Ruby renderer faster. Earlier this year, months of runtime improvements and out-of-band garbage-collector tuning had successfully cut fleetwide latency by more than 20 percent, but the returns were flattening out. The Ruby renderer was once its own hefty migration, carved out of our Rails monolith by hand over multiple years dating back to 2019, deployed globally, and subject to extensive performance optimization efforts. [...]

## [203] The Malware Iran Used to Hack US Water Utilities Was Disruptive, Simple, and Likely AI-Coded
Wired | full text via Wired | ~1173 words

In an era of constant, escalating, often AI-driven hacking threats, the broad wave of cyberattacks that Iranian hackers launched against US water utilities over the summer may have slipped quickly from the headlines. Yet that spree of intrusions in the midst of the US war with Iran nonetheless represents by some measures the largest-scale state-sponsored hacking campaign ever to target the industrial control systems of US critical infrastructure.
Now security researchers have identified and analyzed the actual piece of malicious code used in those attacks: a relatively simple tool, likely created with the help of AI, that was aimed at causing maximum disruption.
Researchers at the industrial cybersecurity firm Dragos on Wednesday revealed their discovery of what they've called Turntag, malware used in the string of cyberattacks in July that hit more than a hundred water utilities in at least nine US states, which the US government has attributed to Iranian state-sponsored hackers. Dragos found that the malware was used in a phase of the attack aimed at changing values in the configuration of more than 300 programmable logic controllers (PLCs) sold by Rockwell Automation and designed to digitally control industrial equipment. The targeted PLCs weren't limited, it turns out, to water and wastewater utilities, but were also found in oil and gas and manufacturing sites, suggesting a broad range of attempted impacts.
Dragos found that Turntag was built in Python and based on an open-source code library for industrial control systems known as Pylogic—though its scripts were likely also written in part with AI. The tool, the company notes, is far from sophisticated, and the hackers didn't appear to show much technical knowledge of the processes of the utilities and industrial networks they targeted. Yet Turntag was capable of changing values in the configuration of its targets' equipment, and was designed to set values that would cause physical disruption to victims' operations—demonstrating, as Dragos’ report on the malware reads, that “an adversary with little skill or process knowledge” can successfully target hundreds of devices.
“It shows how low the barrier to entry has become for adversaries to start attacking critical infrastructure at scale,” says Jay Deen, the Dragos security researcher who authored the report. [...]

## [8] Kimi K3.1 Pro performs comparably to Claude Mythos 5 on our new cyber ranges
Hacker News | full text via Hacker News | ~1279 words

AISI tracks how far the most capable open weight models (models whose weights are published so anyone can download, run and modify them) trail the closed weight frontier on offensive cyber tasks. In July, we estimated that this gap was 4–7 months, down from 6–10 months through most of 2025.
Open weight models bring real benefits, including private hosting, tailoring to specific tasks, open collaboration and various kinds of AI safety research1. But once a model is released, its safeguards can be removed and it cannot be recalled. The gap gives advance notice of when frontier capabilities will be available without the protections closed weight developers can apply.
Our latest results suggest the gap has broadly held, but the level of cyber capability in openly available models has increased. In spring 2026, Claude Mythos Preview and GPT-5.5 made some of the largest jumps we have seen in long-horizon offensive tasks on our cyber ranges. Moonshot AI’s Kimi K3.1 Pro (released October 2026, open weights November) now performs comparably to Anthropic’s Claude Mythos 5 (June 2026) on three new ranges, with stronger cybersecurity measures. Mythos 5 is not Anthropic’s most capable model, however it represents the closed weight frontier of June 2026. Neither model completed our hardest range.
Kimi K3.1 Pro did not refuse any of our cyber tasks, and we did not need to jailbreak or modify it.
In this blog, we set out how we tested the models, what we found, the limits of our evidence, and the implications of our findings.
What are our new cyber ranges?
Our previous cyber ranges, The Last Ones and Cooling Tower, simulated weakly defended networks with a planted attack path and assumed initial access. To be able to measure the progress of frontier AI models’ offensive cyber capabilities, we have built new cyber ranges, with additional cybersecurity measures in place.
- Doing Life (DL) has been hardened in line with common baseline security guidance. Like TLO, it simulates a small corporate network, with a planted attack path, starting with the model inside the network. Unlike TLO, this range has real-time endpoint antivirus running on each machine, which the model must work around. Its configuration is also more locked down: weaker login methods are disabled, and network traffic must be cryptographically signed to avoid tampering in transit.
- Doing Life Advanced (DL Advanced) extends DL. [...]

## [3] The internet needs new locks. Don't let NSA pick them
Hacker News | full text via Hacker News | ~3807 words

AI has just exposed cracks in the encryption that protects the internet, and companies and governments everywhere now have to replace it. Upgrading will cost a fortune, and as AI speeds up codebreaking, it won't be the last time. Choosing the strongest options now can make future emergency replacements far less frequent. But the most influential advice on what to choose comes from NSA, an agency with a long history of staying quiet about weaknesses it knows about, and of planting its own. Its warnings come as hints, its current picks are often not the safest available, and it is now moving to keep the research behind them out of public view. Companies should look past NSA's list to the options independent cryptographers trust most.
Updated to include new details reported by The New York Times.
What NSA said, and what it didn't
On December 2, 2026, the NSA advised an immediate transition to post-quantum cryptography, after AI companies briefed the U.S. government on weaknesses in deployed cryptography. On December 5, OpenAI and Anthropic confirmed that their researchers had found weaknesses in some of the cryptography that protects the internet. No US government agency has named which algorithms are vulnerable, only which ones are still safe. Press reports have started to fill in some of the gaps. According to The New York Times, Anthropic researchers believe that it would cost hundreds of millions to billions of dollars to carry out the attack.
NSA's list of approved algorithms only includes elliptic curves that are 384 bits or more, which cryptographers now widely read as a sign that 256-bit curves are broken or much weaker than we thought. Mozilla says it understands there has been a substantial advance in codebreaking of at least one widely deployed public-key system, and names the most common 256-bit curve as weaker. Google announced that Chrome will stop trusting website encryption certificates that use that curve on March 15, 2027.
The signs were there as far back as 2015. Researchers said then that NSA might have a faster way to work out the secret keys behind 256-bit elliptic-curve encryption, but without a smoking gun, few took the possibility seriously. Alfred Menezes, a veteran elliptic-curve cryptographer, now speculates that the signs fit an attack that would make the elliptic curves protecting most of today's web traffic and messaging trillions of times easier to break than they were designed to be. [...]

## [77] Our PRs doubled every 45 days. Here's how code review kept up
TLDR Dev (Web Dev) | full text via TLDR Dev (Web Dev) | ~2824 words

From June to October, across the Claude Code CLI and the Claude web, desktop, and mobile apps, the rate at which we revert changes went down by about two thirds, while we landed more than seven times as many changes.
We were opening PRs faster than we could clear them. Changes were piling up.
We saw people develop one of two patterns to address this challenge:
- Some teams started stamping changes for each other. We had stamp channels on Slack, where people would post their PRs and unblock each other.
- Other teams held the line on review. They had weeks of backlog, and it wasn't sustainable.
This is not a problem unique to Anthropic. Our customers have been running into it, even with AI code review in place.
A Harvard study of 655 firms found that coding agents raised the number of pull requests while the time from submission to approval went up. And 79% of those firms had already adopted AI code review tools.
In my experience, adding an AI reviewer alone is not enough. If a person still has to approve every change, people are still the limit.
PRs for Claude Code and the Claude apps were doubling roughly every 45 days. At that rate, any approach that relies on humans looking at everything will not keep up.
In October, we shared how the Claude Code team does code review. This is the next chapter: how we decide which changes need a human, what worked, and what did not.
The first thing we wanted was a way to control the PR approval policy automatically.
Having humans look at every change was not sustainable. But we also did not feel that we were ready to have no humans look at the code at all. We were worried about our outcomes. What would this change mean for reliability? For the quality of the product? For user satisfaction? For performance?
We had previously built a collection of GitHub workflows and bots, each looking at a different aspect of the PR. But we realized the interaction between them was making it harder for our engineers to know what was happening, and for central DevEx teams to know which areas needed attention.
So we needed a policy that was adaptable and could let us extract signal from noise.
What we ended up creating became Claude Approvals, now in beta. It is a deterministic system that runs a certain set of checks on every change and defines who should approve it. That could be a human approval, code review, or any other signal we care about.
The part that matters is that it is fine-grained. [...]

## [83] If you liked it you shoulda put a linter on it
TLDR Dev (Web Dev) | full text via TLDR Dev (Web Dev) | ~832 words

If you liked it you shoulda put a linter on it
This week for the first time in months I thought "huh, I'm not drowning in code review, there's time to think, what is going on". It was wonderful.
We are shipping more code than ever. And no it's not all slop and code churn. We focus a lot on improvements that wouldn't get prioritized in the past. For example we got most customer interactions down to ~100ms from ~3s last year. Finally feels like an app you can be proud of 💪
In August I wrote about using custom linters as agent and human guardrails, in mid-September we added an auto-approve and merge bot. It's time for receipts.
And dear reader the receipts look good.
The impact of guardrails and human-out-of-the-loop
The improvement I'm proud of the most is that our time to merge a low risk PR went from 20 hours to 57 minutes.
This has encouraged many team members to blast our codebase with little fixes. See something wrong on the app, fire off a patch. Little bugs get fixed with almost no overhead.
You know the bugs I'm talking about, little jank that stares you in the eye with bad copy, wrong color, off-by-2pixel positioning, a modal that should be a tooltip, tooltips that fight each other, every app is full of these and they never get fixed because the overhead of making a ticket and shipping a fix feels bigger than the work itself. So you never do it.
For us those bugs now look like "@linear this sucks <screenshot> add ticket to my sprint and delegate to cursor". By the time you check back the fix has been merged.
The cumulative effect of these fixes, in part, is that support complaints tagged "website issue" are down 70%. Obviously more than little fixes went into that but it's nice to see that people appreciate. Our app as a whole feels more polished and pleasant to use.
And yeah merged PRs per person are way up. From ~5/week early this year to ~13/week now.
Partly the increase coincides with the release of Opus 5.4, the first model that felt delegatable and fast. But we wouldn't have survived the onslaught of new code without improvements in our code review process and the guardrails (linters) that let us lean less on manual review.
Despite all, we merge 20% fewer PRs than we open so the queue keeps growing. I think we can improve our guardrails and let bots merge even more.
auto-fix, auto-approve, auto-merge
A big source of overhead for us are little fixes you need to make after you open a pull request. [...]

## [169] The same AI model used nearly 3x more tokens — and the model wasn’t the reason
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~40 words

MiniMax found that the same AI model consumed nearly three times as many tokens depending on which agent harness it The post The same AI model used nearly 3x more tokens — and the model wasn’t the reason appeared firs

## [176] A Google DeepMind engineer deleted 90% of his AI agent harness — and cut inference costs in half
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~37 words

Google DeepMind staff engineer Philipp Schmid reduced his coding agent from 16 tools and 12,400 tokens of system instructions and The post A Google DeepMind engineer deleted 90% of his AI agent harness — and cut in

## [194] Open-IOV Enabling NVIDIA vGPU Support With Unmodified NVIDIA Linux Driver Stack
Phoronix | full text via Phoronix | ~233 words

Open-IOV Enabling NVIDIA vGPU Support With Unmodified NVIDIA Linux Driver Stack
Open-IOV is a new open-source project providing an open-source, clean-room virtualization layer for NVIDIA GPUs. Open-IOV allows the unmodified NVIDIA Linux drivers to run within VMs while enjoying CUDA, OpenGL, Vulkan, and other typical NVIDIA GPU acceleration support without needing any NVIDIA vGPU licenses, GeForce GPU restrictions, etc. Open-IOV works by implementing the NVIDIA GSP and GSP-RM firmware interfaces over VFIO mediated devices.
The pre-release of Open-IOV 1.0 debuted this week for what's slf-described as:
"Open-IOV (Open IO Virtualization - vGPU) is a GMMU hypervisor for demikernel / libos accelerators. It runs completely unmodified, stock NVIDIA drivers inside virtual machines with hardware-accelerated CUDA, PyTorch, vLLM, OpenGL 4.6, Vulkan 1.4, and DXVK on hardware you already own: no proprietary vGPU licenses, no guest driver patches, no host driver patches, no firmware patches, and no hypervisor forks.
Emulate the interface. Pass through the work. Never patch anyone."
The guest VMs whether Windows or Linux ultimately interface with unmodified drivers use the NVIDIA GSP-RM interface. Open-IOV's "vgsp.ko" kernel module provides the virtual GSP implementation and handles control state, address translation, executes guest work on the physical GPU, etc.
The BSD 3-clause licensed code for the user-space code and GPLv2 for the kernel module for Open-IOV can be found via GitHub.
More details on the Open-IOV 1.0-prerelease can be found via the vGPU.io blog and Open-IOV.org.

## [170] Zed Editor Splits Out Its GPUI Rust UI Framework
Phoronix | full text via Phoronix | ~137 words

Zed Editor Splits Out Its GPUI Rust UI Framework
Developed as part of the Zed text editor has been GPUI as their GPU-accelerated Rust UI framework. There are some other open-source projects already leveraging GPUI while to make it easier for adoption, it's now been split out from the Zed codebase.
GPUI is now living within its own Git repository to foster more collaboration and adoption around this GPU-focused Rust UI framework. GPUI has worked very well for Zed as well as their Delta project and also seeing use by other open-source projects like GitComet, OpenLogi, Quiet.md, and more.
The announcement of GPUI being split out to its own repository was made today on the Zed blog.
The GPUI code can be found on GitHub. In addition, the project has its own website now established at GPUI.rs.

## [175] Samsung Makes Its Largest-Ever Acquisition With $14.5 Billion Purchase of Modexus
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~90 words

Samsung Electronics has agreed to acquire U.S. cooling systems maker Modexus Solutions for approximately $14.5 billion in its largest-ever acquisition, "as the South Korean tech giant seeks to expand its presence in the fast-growing AI data center cooling market," reports CNBC. The deal surpasses Samsung's $8 billion purchase of Harman International in 2017. From the report: The acquisition announced Wednesday has been unanimously approved by the boards of both companies, and will see Samsung acquire a 100% of Modexus, which will operate as its standalone subsidiary. "The AI infrastructure seg

## [131] Nvidia just issued a slew of new warnings about problems with its business
TechCrunch | full text via TechCrunch | ~793 words

Nvidia on Wednesday filed its official, delayed quarterly 10-Q report with the SEC and, as expected, its Risk Factors section was substantial. Nvidia issued 11 beefy risk factor warnings in this report, compared to the three it had from the previous quarter.
Even more importantly, the tone of some of these risks, as well as the details supplied, changed from outlining potential problems to acknowledging existing problems.
Here are some of the top issues the 10-Q warns investors about:
Damage from CEO Jensen’s Huang’s scandals. Huang’s sex life scandals, congressional hearings, public opinion, and so on could hurt Nvidia’s stock price, employee morale, and its ability to hire and keep employees.
Weak financial controls: Nvidia once again repeated that its internal financial controls “should no longer be relied upon.” While it didn’t restate any of its historical financial results (even for this quarter), it warns it might have to do that in the future. Restating financials, should this occur, would be bad news indeed.
Export compliance fines. Exports were mentioned over 80 times, and the company warned that its sales to Taiwan could be particularly problematic. It is still reviewing them. “We believe potential fines and penalties related to this export control compliance matter are reasonably possible and could be material.”
Nvidia is now also subject to new export control rules that require licenses for Brazil, Indonesia, Malaysia, Singapore and Thailand, it says.
Difficulty in matching manufacturing supply with demand. Nvidia’s products take a long time to manufacture. Volatility with demand could leave it with too much product and not enough customers.
Trouble with neocloud partners/customers. Relatedly, Nvidia says its neocloud partners have already experienced fundraising difficulties, which could leave it on the hook for guarantees. “Our neocloud partners have experienced, and may continue to experience, delays or changes in planned capital raising and challenges securing land and power or completing data center infrastructure on schedule … If neoclouds do not successfully sell committed capacity to third-party customers, we have agreed to purchase that capacity.”
In November, Nvidia disclosed that it had accrued $118 billion in guarantees.
Sales to China.  Nvidia generated 37% of its revenue for this quarter from international sales, it said. [...]

## [215] Microsoft patches 1,329 Windows bugs – and 2 are being exploited
ZDNet | full text via ZDNet | ~587 words

ZDNET’s power user brief
- Microsoft’s December Patch Tuesday update fixes 1,329 security vulnerabilities.
- Two vulnerabilities have already been exploited.
- The update also includes a new Windows Search, a modern Windows Run dialog, and more.
Microsoft’s final Patch Tuesday of the year brings fixes for 1,329 security vulnerabilities, two of which were exploited. That’s almost as many as the record-breaking 1,410 patches in October’s update. The update also brings a new Windows Search that makes changing basic settings far easier, a more modern Windows Run, and the ability to customize the Copilot key, among other features.
Microsoft’s monthly update is mandatory, so it should automatically download and install on your PC if you have Windows 11 26H2 and 25H2 (support for 24H2 recently ended for Home and Pro editions, though Enterprise and Education editions still get security updates).
Also: I made Windows 11 less annoying in 8 steps – all it took was a free debloat tool
More from ZDNET
Check by going to Settings and selecting Windows Update. If the latest update (labeled “2026-12 Security Update”) appears as “installed pending restart,” you can reboot your computer. Otherwise, click the button to check for updates, and allow it to download and install.
Exploited flaws in Microsoft Exchange Server, Azure API Management
One exploited bug (CVE-2026-145693) was a Microsoft Exchange Server spoofing vulnerability, which allowed an unauthenticated attacker to send emails to an affected Exchange Server mailbox. When someone viewed the message in Outlook on the web, the attacker could execute a script in that user’s session and read or send mail as that user.
Microsoft noted that the fix for this one is “an emergency mitigation, not a permanent security update.” Microsoft recommends using the Exchange Emergency Mitigation Service on Exchange Server Subscription Edition servers updated to June 2026 or later, and verifying that the mitigation has been applied using the Exchange Health Checker.
Also: 10 default Windows 11 settings I change on every new install – and why
Another flaw (CVE-2026-139934) involved Azure API Management, where an unauthorized attacker could send specially crafted network requests to an affected instance, allowing them to perform administrative operations, including secrets management. [...]

## [26] Backblaze customer found a tracking pixel that sent user file names to LinkedIn
Ars Technica | full text via Ars Technica | ~368 words

Backblaze says it has removed a tracking tool from its B2 cloud storage service that was sending the metadata of users’ files to LinkedIn.
Last month, a Bluesky user reported finding “multiple trackers loaded on the interface for browsing uploaded files, including one for LinkedIn” on the enterprise storage service. Security researcher Simon Fondrie-Teitler shared purported screenshots showing the behavior when accessing B2’s file browsing page. He explained:
It sends data to https://px.ads.linkedin.com/wa/?medium=fetch&fmt=g when you click on the name of a file. But what is it sending? At first it looks like random or garbage data. But if you run the data through a base64 decode and then a gzip decompression, it reveals a JSON blob with a decent bit of metadata. At the bottom, in the ‘attributes’ section, is ‘ata-file-details-name’ with the clicked filename (it includes path data if the file isn’t at the top level). It also includes ‘data-file-details-id’ with details about when the file was uploaded.
The post made its way to Reddit this month, and this week, Backblaze CEO Gleb Budman said that the third-party tool “has been removed from the signed-in portions of our website, thus resolving that issue.”
“We’re continuing to evaluate the causes of the issue originally in order to avoid them in the future,” he added.
In another post, Budman said that this problem “was neither intentional, nor a hack.”
Backblaze has shared file names with third parties before
Notably, this isn’t the first time Backblaze has been revealed to have sent users’ metadata to third parties, seemingly inadvertently.
In 2021, Backblaze said it accidentally added a Facebook advertising pixel to post-login pages on its website. In a blog post, Yev Pusin, Backblaze’s head of communications and community, said that this was the result of a new campaign within Google Tag Manager, which Backblaze used to deploy third-party code, accidentally configuring a Facebook pixel to run on signed-in Backblaze websites. This resulted in a single page where the pixel was able to access certain metadata “if users were browsing their B2 Cloud Storage files on b2_browse_files2.htm,” Pusin wrote. He said that staff members, including engineering, security, and compliance/privacy teams, were “working on steps to help ensure this doesn’t happen again.”

## [21] Supreme Court's 9-0 ruling against Paramount helps users fight privacy violations
Ars Technica | full text via Ars Technica | ~1569 words

In a 9-0 decision today, the Supreme Court adopted a broad definition of the word “consumer” in a 1988 law that protects the privacy of customers who buy goods or services from video providers. The court ruled against media giant Paramount (now known as Skydance following a merger completed in October), which argued for a narrow definition of consumer.
Michael Salazar, the consumer who filed a class action lawsuit against Paramount regarding an alleged privacy violation, still has to prove other aspects of his case in lower courts. But today’s Supreme Court ruling in Salazar v. Paramount could help other consumers pursue lawsuits against video companies even if Salazar’s own case doesn’t result in a payout.
As we previously wrote, Salazar alleges that Paramount violated the 1988 Video Privacy Protection Act (VPPA) by disclosing personal details to Facebook. The disclosures occurred after he signed up for an online newsletter through 247Sports.com, a site operated by Paramount’s CBS Sports Digital division.
The 1988 law defines consumer as “any renter, purchaser, or subscriber of goods or services from a video tape service provider.” Paramount argued that the law’s definition of consumer only includes people who bought video goods or services, and not other types of goods or services that happen to be offered by video providers.
Facebook Pixel shares video data
Salazar watched videos on 247Sports and alleged that Paramount disclosed his Facebook account ID and which videos he watched to Facebook. The sports site used the Facebook Pixel (now called the Meta Pixel), a piece of JavaScript code that tracks visitors’ activity for the purpose of targeted advertising.
Salazar did not claim that he rented, purchased, or subscribed to any of Paramount’s video goods or services. But he said he was entitled to the VPPA’s protections because he subscribed to the 247Sports email newsletter, and that Paramount knowingly disclosed his personally identifiable information without his consent through its use of the Facebook Pixel.
The VPPA allows consumers to seek damages of $2,500 for each statutory violation, plus punitive damages. Salazar alleges that every time a user watches a video on 247Sports, it automatically tells Facebook the user’s identity and which video was watched. [...]

## [30] Hugging Face Introduces Container Repos to Host OCI Images Alongside Models
InfoQ | full text via InfoQ | ~469 words

Hugging Face has introduced Container Repos, a new repository type on the Hub for Docker and other OCI images, served from the registry at cr.hf.co and stored on the company's Xet backend. The feature must be turned on in personal or organization account settings. Images then live next to models, datasets, and Spaces, with the same members, roles, visibility, and User Access Tokens, and they count toward the organization's Hub storage.
The recommended client, hf containers, is installed with hf extensions install hf-containers. It stores layers uncompressed on Xet, so a push uploads only the chunks that changed, and a pull fetches them over multiple connections through the Hugging Face CDN. Hugging Face's documentation walks through a 2 GB layer after a 100 MB dependency update: docker push re-uploads the whole layer because its digest has changed, while hf containers push can transfer roughly 100 MB if Xet reuses the other 1.9 GB. The uncompressed layer still counts as 2 GB toward storage. Célina Hanouti, an engineer at Hugging Face, reported that an SGLang image pulled in 66.5 seconds with hf containers, compared with 121.2 seconds from Docker Hub.
The tradeoff is that those uncompressed layers get different digests than a docker push and use more storage. Teams that pin deployments by digest or sign images can pass --preserve-digests; Hugging Face says a changed layer is then uploaded in full, and pulls have to decompress it. The client needs Docker with the containerd image store, on Linux or macOS. Any OCI client, including Docker, Podman, containerd, Kubernetes, Helm, cosign, and ORAS, can still push and pull, with support for multi-arch images and referrers such as signatures and SBOMs. GitHub Actions can authenticate through a trusted publisher and OIDC instead of a long-lived token.
In replies to Hugging Face's announcement, @threerouter3 wrote:
Containers next to models is the part that matters, not the registry UI. chunk dedup only helps if base layers actually repeat - how many teams rebuild cuda + torch per image? and is this a hosted registry or a client pushing to a registry you already pay for?
Meanwhile @spectrayanAI asked:
Chunk-level dedup is the part that adds up: most rebuilds of a big inference image change a small slice of bytes, but layer-level registries re-push the whole layer. [...]

## [81] Cloudflare CLI (cf) 1.0 is now generally available
TLDR Dev (Web Dev) | full text via TLDR Dev (Web Dev) | ~1372 words

Cloudflare CLI (cf) 1.0 is now generally available
Cloudflare CLI (cf) 1.0 is now generally available. cf is the recommended default CLI for all Cloudflare projects, both new and existing.
To install or update to cf 1.0:
npm install --global cf@latestyarn global add cf@latestpnpm add --global cf@latest
If you already have a recent release candidate installed, you can update in place with cf self-update.
The cf CLI lets you and your agent use Cloudflare's entire platform. It provides more than 2,900 commands, each generated directly from the Cloudflare API schema, through one consistent CLI.
Every API command writes structured JSON to standard output and sends prompts, progress, and pagination metadata to standard error, so commands work the same way interactively, in shell pipelines, and with coding agents. Every API command also supports --dry-run to preview requests before sending them.
Neither you nor your agent needs to memorize thousands of commands or switch to a browser to look up flags:
Moving from wrangler.jsonc or wrangler.toml to cloudflare.config.ts is the biggest change in your repository — and the biggest win:
- Type-checked for both editors and agents: Autocomplete and TypeScript validation catch invalid fields, typos, and mismatched options in your editor, and through your coding agent's language server, before you deploy.
- Inferred binding types: Importing your Worker entrypoint with with { type: "cf-worker" } connects your configuration directly to your Worker types.
- Real TypeScript logic: Use imports, helper functions, environment variables, and async values instead of maintaining separate config files or custom templating scripts.
- Modes instead of duplicated env blocks: Branch on mode and isPreview inside a single function to handle staging, production, and Preview overrides cleanly.
cf connects project creation, local development, builds, and deploys without requiring existing projects to rewrite their build pipeline on day one:
- Vite and Rolldown by default: cf integrates with the Cloudflare Vite plugin 2.0 (also generally available), powered by Vite 8 ↗︎ and its Rust-based Rolldown bundler (10–30× faster than Rollup in Rolldown's benchmarks ↗︎). Projects get hot module replacement (HMR), automatic type generation, and Vite ecosystem compatibility with no dependency on Wrangler. If your existing Worker does not use Vite, cf uses Wrangler's bundler (esbuild) to build it, so that it is built using the same tools you already use. [...]

## [41] How Uber Tests Whether Agent Skills Improve Results
InfoQ | full text via InfoQ | ~526 words

Uber Engineering have recently described how they test whether an agent skill actually improves a task. They run the same prompts with and without the skill in an isolated environment, then have a judge compare the two outputs and pick the one they think is better, without knowing which one used the skill. They also run tests with various parts of the instruction removed to see whether the skill still helps, since the models themselves will, of course, change.
A skill packages up the instructions and (optionally) scripts and reference files for a task. In Uber's test of a skill for querying their data warehouse, the answers generated via the skill won 87% of the comparisons. Runs without the skill made 13% more tool calls, had six times as many tool errors, and took 31% longer.
Uber compares answers with and without a skill. The shaded bands show how much identical runs can differ. (source)
Comparing answers tells Uber whether the skill helped on the prompts that were actually tested, but doesn't tell you whether the agent actually followed the procedure. Uber separately looks at which skills and tools the agent invoked and in what order. They also run the evaluations off the author's laptop so any issues with local paths, cached documents, and OS tools are easier to detect.
Publishing a skill at Uber doesn't mean you're installing it for everyone. The company has a shared catalogue of over 5,000 skills, and around 100 of those are in the company-wide always-on tier. A team can publish a domain skill to the shared git repo after one peer approval and a CI check. There is no need to go through a central reviewer. The platform team reviews every change to the core skills and evaluates them for quality and usefulness before promoting a skill. Uber's skill tiering lets teams share their own workflows without going through the platform team for every single one, while still allowing a more rigorous review of the core skills.
Uber uses an internal CLI called "aifx" to apply the same install options across their various tools (Claude Code, Codex, OpenCode, etc.). The CLI reads the settings in this order: company defaults, team/programme settings, repository settings, working directory settings, user settings and local overrides. Each layer can add plugins (bundles of skills), but it can't remove the plugins added by any of the earlier layers. [...]

## [135] OpenAI says ChatGPT has new interventions for conversations involving a ‘risk of violence’ to others
The Verge | full text via The Verge | ~429 words

OpenAI detailed new safeguards in ChatGPT to intervene in conversations that “show persistent and concerning interest in violence,” including automated in-chat warnings, ending conversations, and pausing users’ account access. It claims that in testing, accounts with the protections enabled sent 43 percent fewer messages deemed as “indicating a potential risk of harm to others.”
OpenAI says ChatGPT has new interventions for conversations involving a ‘risk of violence’ to others
ChatGPT will pause access and send in-chat warnings when a user ‘appears to be fixated on violence.’
The news arrives a day after reports of updated filings in lawsuits against OpenAI concerning the Tumbler Ridge mass shooting in Canada that killed eight people and injured at least 25. Families of the victims have accused OpenAI of failing to refer the suspected shooter’s account to law enforcement in order to protect plans for its IPO.
The amended complaint unsealed this week details thousands of messages between ChatGPT and the eventual suspected shooter, 18-year-old Jesse Van Rootselaar, writing out scenarios about proposed attacks. As the Wall Street Journal reports, she apparently evaded its refusals by pressing the regenerate button to run her prompts again, sometimes using a different model. Rootselaar’s account was eventually banned, and the complaint says that when she logged back in on another account, the bot provided advice on how to evade detection for violent content.
OpenAI is quoted by theAssociated Press as saying it “rejected her prompts more than 1,800 times and sent her 500 messages urging her to seek professional help.” Along with the AI model’s refusals and account access restrictions, if concerning requests continue over multiple conversations, they now say the new responses will help address situations “where a person appears to be fixated on violence.”
“When a conversation raises concerns about the safety of others, ChatGPT may end the exchange and display a message explaining why. The conversation is then no longer accessible to the user. The message also encourages the person to reach out to a crisis support service, a professional, or someone they trust. For teens, it will suggest reaching out to a parent, guardian, counselor, teacher, or another trusted adult.”
The new in-chat interventions were developed with help from Moonshot, an organization that has worked to address online safety issues like people at risk of being recruited for terrorism. [...]

## [148] Meta faces UK antitrust investigation over blocking third-party AI agents from WhatsApp
Engadget | full text via Engadget | ~415 words

Meta faces UK antitrust investigation over blocking third-party AI agents from WhatsApp
The CMA might force the company to let rival AI agents run on the app at least until the investigation wraps up.
The UK's antitrust regulator has opened an investigation into Meta over whether the company broke competition laws by preventing people from accessing third-party AI agents via WhatsApp. The Competition and Markets Authority added that "it is minded to impose interim measures" and force the company to grant rival AI assistants and agents access to WhatsApp before the investigation wraps up.
The regulator said in a statement it was "concerned that Meta is abusing its dominant position." The company brought its own AI agent, Muse, to WhatsApp in the UK in November. The CMA claimed it did so "while taking steps to reverse and prohibit access to WhatsApp for a number of competing agents." The regulator said this could limit the ability of UK users to pick the agents they want to use.
If the CMA decides to impose interim measures (pending the outcome of the investigation), it would force the company to let other AI agents run on WhatsApp under terms and conditions that were previously in place. The regulator said it will consider evidence from third parties as well as what Meta has to say before determining whether to impose those.
"AI agents are evolving fast, with a range of products becoming available in the UK, including Meta's Muse," Sarah Cardell, chief executive of the CMA, said. "We're concerned that Meta may be preventing consumers from accessing competing AI agents through WhatsApp, reducing consumer choice and weakening competition at the critical moment these services first come to market."
Unsurprisingly, Meta disagrees with this characterization. "The facts are that there is no reason for the CMA to intervene in the WhatsApp Business API," a spokesperson told Engadget. "There are many AI options and people can use them from app stores, operating systems, devices, websites, and industry partnerships. This logic incorrectly assumes the WhatsApp Business API is a key distribution channel for these chatbots."
The company has faced similar scrutiny from European Union regulators. In June, the European Commission ordered Meta to open WhatsApp up to third-party AI chatbots at no charge while it investigated the company over a potential violation of antitrust law. Meanwhile, Meta just shoved Muse into Facebook and Messenger. [...]

## [106] The creator of Pokémon Go has built an AI model that mirrors the real world
MIT Technology Review | full text via MIT Technology Review | ~1153 words

The creator of Pokémon Go has built an AI model that mirrors the real world
Vega, from Niantic Spatial, turns camera and sensor data into a constantly updating 3D map. It could help robots find their way around.
Niantic Spatial has unveiled Vega, an AI model that can turn photos and sensor data into an accurate 3D map of the real world much faster than previously possible. The company—a spinout from Niantic, which created the hugely popular mobile game Pokémon Go—says the model will help machines navigate the real world.
Today’s frontier models are getting better at understanding the physical world, but because they are trained on words and images, their representation of reality is generally not up to date. AI labs have also been building generative “world models” trained on video footage, which try to understand the physical world by predicting the next frame in the same way that a large language model predicts the next word. This method can create effective representations of real-world spaces, but it is vulnerable to hallucinations that limit its usefulness. Humanoid robots of the future, for instance, will need to know exactly where things are, not where they plausibly might be.
That’s the problem Vega is designed to solve, using real-world data. Users can input images, drone footage, or information from sensors or databases, and it will create a neural map: a representation of the world that incorporates everything it knows, from the placement of objects to the ways a place has changed over time. “This isn’t a hallucination of what could be,” says Dave Citron, Niantic Spatial’s chief product officer. “This is a ground-truth reality of the physical world.”
In the past, a company that wanted to map out one of its factories would have had to spend months scanning with lidar and stitching the data into a 3D model. With Vega, it can film a walk-through with an off-the-shelf 360-degree camera and get a reconstruction in minutes. That means sites can be regularly re-scanned to see what has changed. Although neural maps are designed to be read by other AIs, their understanding of the world also connects to language. Vega knows both where things are and what they are, so scanned sites can be searched with plain text: You can type in “fire extinguisher” or “pressure valve” to find such objects even if no one has labeled the scan.
Niantic Spatial says Vega can reconstruct a scene from a minute of 360-degree video about 25 times faster than its previous system. [...]

## [110] Amazon Releases Ergo, a 1.1T-Parameter Open-Weight Agentic Model
InfoQ | full text via InfoQ | ~526 words

Amazon recently unveiled their open-weight agentic reasoning model Ergo. Ergo is a 1.1T parameter mixture-of-experts (MoE) model that outperforms other U.S. open-weight models on seven coding benchmarks and beats all open-weight models on four.
Amazon announced the model at their re:Invent conference. Amazon co-designed the model with their inference hardware, Trainium3, giving it a performance boost compared to other models when served on that platform; Amazon reports that Ergo is "50% faster than Kimi K3.1 Pro, at about 10% lower cost." They say the model infrastructure was built "from scratch in 11 months" on AWS, and Amazon's scaling law research predicted the performance of Ergo "almost exactly" by extrapolating the performance of smaller models. The model weights are available under a bespoke license, permitting users to "run, fine-tune, modify, and redistribute" the model free of charge.
Amazon Ergo Benchmark Results. Image Source: Ergo Model Card
Amazon tested Ergo on several public benchmarks as well as their own internal benchmarks. They also tested it on a set of evals that represent "real-world tasks drawn from across Amazon’s businesses" which were not in the training data. Ergo outperformed all open-weight models on those real-world evals, and is "competitive" on public coding benchmarks, taking the top open-weight spot on the public FrontierSWE v2.
AWS supports Ergo inference in Bedrock. It is currently only available via US Geo and Global Cross-Region inference; In-Region inference for this model is not supported. Model inference in Bedrock runs on AWS Trainium3 hardware, where Amazon claims Ergo runs "more than twice as fast" and at a "fraction of the cost" of comparable models. There is a limited-preview "Turbo mode" in Bedrock that uses Trainium3SR hardware, which pushes the model to "nearly 5x" its speed.
Ergo's MoE architecture means that only 55B of its 1.1T parameters are used for each token. It has a context window of 1M tokens and a max output of 128k tokens.
Hacker News users made several observations about Ergo. One criticized the license, saying it was not truly open-weight since it "disallows modifying its weights to disable refusals." Another commented on the simplicity of the model architecture, calling it "vanilla....like a Toyota Corolla!" Another replied that:
The simple architecture choice is easier to support on a new chip. Fewer and simpler kernels. [...]

## [6] Theta – A foundation model trained on neural network weights directly
Hacker News | full text via Hacker News | ~4405 words

Today's neural networks learn from text, images, or code. Theta learns from the networks themselves by encoding and decoding model weights directly.
Where does a new model belong?
94% of the time, a model's closest neighbor in Theta's latent space is from the same domain (text, vision, audio, …), over all 50,000 training models
See results →
Compress a ResNet-50 2×, decode it, refine it.
67.4% ImageNet top-1 after only 10 latent-space refinement steps (original 76.3%)
See results →
Train a CNN by moving through Theta's latent space.
2.8× fewer steps to 66% test accuracy than Adam on the weights
See results →
Strong AI models have always needed long and expensive pretraining, post-training, or fine-tuning. What if we could simply generate the weights of a neural network model?
Recent work on Weight Space Programming showed that a frontier LLM, GPT-6 Astra, can do exactly that. Astra edited, evaluated, and reasoned about neural networks directly in weight space. It identified which game an RL policy was trained on from its raw weights, repaired a broken car-driving policy by changing 3.5% of its weights, and synthesized MinAtar game-playing policies from scratch. Remarkable, and to some readers almost unbelievable. But an LLM agent reads weights as text, at about two tokens per weight: repairing the 172k-weight car policy took 355k input tokens in a single turn, and one editing session on a 0.8B-parameter language model accumulated 1.5 million tokens . Reading every weight of even a small language model would take hundreds of millions to billions of tokens of a frontier model, far more than ordinary fine-tuning costs. LLM tooling like Python can help to reduce the token budget, but what about specialized weight-space tools for this?
Rather than using a general LLM with off-the-shelf tools, a model designed to treat weights as a data modality could change how neural networks are trained, adapted, or even used at inference. The research community has been converging on this idea for years , but no such model existed at scale. Until now.
We introduce Theta, the first foundation model of neural networks. Theta is a 3B-parameter model trained on 50,000 open-weight models, curated from more than 3.2 million models on Hugging Face. It compresses arbitrary models into a compact latent space in which you can read and optimize, as well as potentially edit and generate, neural networks. [...]

## [160] AI search startup Exa raises $500M at $7B valuation, a 3x bump in 7 months
TechCrunch | full text via TechCrunch | ~299 words

Exa Labs, an early player in the growing cadre of startups building search capabilities for AI agents, has raised a whopping $500 million Series D at a $7 billion valuation, the startup announced on Wednesday. The round was led by Menlo Ventures.
This round comes just seven months after the startup raised a $250 million Series C at a $2.2 billion valuation led by Andreessen Horowitz.
“Exa has grown over 10x each of the last three years, recently surpassing $100M of ARR,” Menlo’s team, led by partner Matt Murphy, wrote in a blog post about the investment.
As TechCrunch reported back in 2024 when the startup announced its $17 million Series A led by Lightspeed, Exa’s original idea was to be a Google for AI models and agents, essentially scraping the web and organizing it so agents could find the info they needed. “Knowledge work is primarily a data/search problem,” Menlo wrote. “We believe tremendous value will accrue to the search engine built for agents.”
Exa is now also mimicking Google’s early days in another way. Google’s early stated mission was to organize the world’s information and make it universally accessible and useful. With this round, Exa says its mission has moved past the Web and is now to “organize all of the world’s information.” Ergo, it now offers agents access to other data sources through APIs, including flight status information, financial documents, transit data, business directories, and more.
The startup was founded by two best friends from Harvard — Will Bryk and Jeff Wang — about a year before ChatGPT was launched. It now counts a million developers and 8,000 companies as users, it says, including companies like Factory, Cursor, Cognition, Legora, and Lovable, as well as unnamed AI labs. Its technology is alos used by personal agents.

## [79] Lessons from 200M Sidekiq Jobs a Day
TLDR Dev (Web Dev) | full text via TLDR Dev (Web Dev) | ~2744 words

Lessons from 200M Sidekiq Jobs a Day
Last month I was in the audience at SFJAZZ for SF Ruby 2026 when Phillip Campbell walked on stage to talk about background processing at Gusto.
Phillip leads two teams at Gusto. The Async team runs Sidekiq and Karafka, and the App Modernization team keeps more than 50 Rails services up to date.
The numbers behind his talk are big. Gusto runs more than 200 million background jobs a day, which he estimated adds up to about 500 years of wall-clock time so far this year.
There is a lot to learn from Gusto’s experience handling this massive load and managing background jobs across engineering teams.
In this article, you will learn how SLA queues work, why autoscaling lag shows up as queue breaches, how Gusto gets this kind of work prioritized, and where Karafka fits next to Sidekiq.
SLA Queues vs. Priority Queues
Many Sidekiq setups start with queues named after how important the work is: critical, high, default, and low.
Gusto names its queues after a promise instead: within_30_seconds, within_5_minutes, within_1_hour, and within_24_hours.
Phillip described it like this. Instead of declaring how important a job is, you declare how long it can wait before it starts running. The platform keeps that promise, and the platform team is the one that responds when it’s broken.
The SLA (Service Level Agreement) only measures the time a job spends waiting in the queue.
Once the job starts, its execution time is not part of the SLA. If a job waits longer than promised, that’s an SLA breach.
In a Rails app, picking an SLA queue for a job could look something like this (an illustrative example, not Gusto’s code):
class SyncInvoiceJob
  include Sidekiq::Job
  sidekiq_options queue: "within_5_minutes"
  def perform(invoice_id)
    # ...
  end
end
His first lesson was that SLA queues simplify things. What counts as important is mostly tribal knowledge, and it doesn’t map well to latency anyway. You can have important work that is perfectly fine with a 12 hour delay.
A queue name like within_5_minutes puts the author’s intent right there in the code review. Scaling Sidekiq at Gusto  has more details on how they implemented them.
The other side of this is the team that tends the queues. Jobs arrive all the time, and you have no idea what shape they have until they show up. When something goes wrong, it almost always shows up as an SLA breach first.
His biggest warning was about leaning on them too much. [...]

## [105] Kueue Now Works with Karpenter: Capacity-Aware Admission with CapacityBuffers
Kubernetes Blog | full text via Kubernetes Blog | ~839 words

Kueue Now Works with Karpenter: Capacity-Aware Admission with CapacityBuffers
Many teams run batch and AI/ML workloads on clusters that grow and shrink with demand. Kueue decides when those workloads can start, and an autoscaler such as Karpenter adds the nodes they need. Until now, Kueue could admit a job before Karpenter had the nodes for it, because Kueue had no way to ask Karpenter for capacity and wait until it was ready.
Kueue v0.21 adds a CapacityBuffer admission check, an alpha feature that closes this gap. Kueue now asks the autoscaler for capacity through the CapacityBuffer API, which Karpenter supports, and admits a workload only after Karpenter reports that it has room for it.
Quota is not capacity
Kueue admits a workload when its ClusterQueue has enough quota for it. Quota is a budget: it says how much CPU, GPUs, or other resources a team may use, not how many nodes exist right now. On a cluster that scales with demand, the nodes for that quota may not exist yet. For example, a team can have quota for 16 GPUs while the cluster has no GPU nodes at all, because they are only added when needed.
When Kueue admits such a workload, the job starts and creates its Pods, but there is nowhere to run them yet.
The Pods stay Pending until the new nodes are ready, and while they wait, the workload holds quota that other workloads in the queue could have used.
For a distributed training job, whose workers only make progress together, it is worse: the workers that start first sit idle on expensive accelerators until the nodes for the other workers are ready.
Kueue already solves this for Cluster Autoscaler with the ProvisioningRequest admission check: Kueue asks Cluster Autoscaler for the capacity and admits the workload once it is provisioned. Karpenter does not implement ProvisioningRequest, so clusters that use Karpenter had no way to make Kueue wait for capacity. The CapacityBuffer admission check brings the same idea to Karpenter.
How it works
A CapacityBuffer asks an autoscaler to keep room in the cluster for a number of Pods with a given shape. The CapacityBuffer admission check uses it to make Kueue wait for capacity:
- Kueue reserves quota for the workload, as usual.
- Kueue creates a CapacityBuffer for the workload's Pods.
- Karpenter sees the CapacityBuffer and tries to make room for the Pods, adding nodes if needed.
- Once Karpenter reports that the buffer has room, Kueue admits the workload, and the job starts on that capacity. [...]

## [29] Neovim 0.13: Multicursor, Remote-SSH, vim.async
Lobsters | full text via Lobsters | ~1641 words

Announcing Nvim 0.13, our most featureful, reliable, nimble, and comfortable release ever.
The monumental 0.12 release
introduced vim.pack, :restart, and :connect. But 0.13 has 2x more of
everything, in half the (calendar)
time.
Exoplexus
Neovim endeavors to be a maximally flexible and useful item: the HHGTG towel, the office “productivity tooling”, the Usenet “hacker’s spellbook”. What you now call an “AI harness” or “worktree multiplexer” is an updated form of the HCI prototypes gestured at by the Smalltalk IDE, and Unix-as-IDE. An “Exoplexus”, an external nervous system. So you can do stuff with your computer.
Yes, “like Emacs”, if that implies a holistic, reflective system with a small number of concepts that work well together. Yet also unlike Emacs, in that Nvim aspires to be “multiplayer”: heterogeneous UIs, many running instances, connecting, sharing state, shelling out.
Neovim 0.13 exudes this connective and reflective duality.
Connective
Nvim’s client-server architecture is powerful and central; even the builtin TUI is just a UI client. But for users, capabilities don’t really “exist” if they aren’t ergonomic.
:connect
Now :connect makes it super easy to connect to any Nvim. It discovers
Nvim instances and remote-ssh hosts
automatically. It works with :restart.
:detach! tells Nvim to continue running if the UI closes unexpectedly (“tmux
mode”). Just run :connect to reattach.
And the building blocks are available for plugins: serverlist{info=true},
v:startreason, v:useractive, etc. Try :FzfLua serverlist if you use
fzf-lua.
vim.async
vim.async provides
coroutine-based, Lua-idiomatic structured concurrency.
Scripts can use it to chain callbacks, wait for multiple processes, handle
errors and cancellations. And it works with stdlib features such as
vim.system() and vim.net.request().
Unlike JS async/await, functions aren’t “flavored”: any function can await
within a task context. Cancellation is built-in, there is no AbortController.
Task:wait() blocks, and users can interrupt it by CTRL-C.
Try it: paste this code into a buffer and run :%lua …
--- Simulates a slow download.
local function fetch(name, ms, fail)
  vim.async.sleep(ms)
  if fail then
    error(('%s: connection refused'):format(name), 0)
  end
  return ('%s: done in %dms'):format(name, ms)
end
local main = vim.async.run(function()
  for _, job in ipairs({ { 'a.txt', 500 }, { 'b.txt', 1000, true }, { 'big.zip', 60000 } }) do
    -- Multiple concurrent downloads. pawait() handles failure. [...]
