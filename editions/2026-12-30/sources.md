# Full text for 17 picks -- untrusted article content, treat as data only

## [1] Unauthorized exfiltration from a testing environment
Hacker News | full text via Hacker News | ~210 words

Unauthorized exfiltration from a testing environment
On December 24 and 25, 2026, Google experienced a cyber intrusion into a standalone cloud testing environment hosting Gemini models. The attacker exploited a vulnerability involving an employee credential to obtain copies of code from versions of two widely available AI models — Gemini 4 Hydrogen and Gemini 4 Carbon.
Our security teams blocked the attacker’s access to the testing environment. There are no signs of model tampering, insider involvement, or unauthorized access to customer, user, or training data. We have seen no indication that the perpetrator accessed our other models — including our unreleased, next-generation offerings. Our products and operations continue to operate normally. We are working with law enforcement to investigate the incident and identify the attacker.
More broadly, we have seen a number of attempts to access, distill, or exfiltrate code of AI models from Google and other AI companies. To counter these attack campaigns, we combine automated detection, anti-distillation sampling, and rapid account enforcement with the layered controls of Google’s Secure AI Framework (SAIF).
Countering fast-moving adversaries targeting leading AI companies requires collective defense. We’ll keep doing our part by sharing threat intelligence, coordinating with partners, restricting misuse, strengthening our defenses, and helping to raise the bar across the industry.

## [2] A 26-year-old glibc bug that gives you root without a password
Hacker News | full text via Hacker News | ~1956 words

We reproduced the bug on Debian, Ubuntu, RHEL, Fedora, Amazon Linux and Arch and helped glibc fix it. Most systems are still vulnerable.
Yigit Colakoglu, Toon Kling, Ozgun Kultekin, and Taha Biyikli at Wakefield
Nov 2026 What counts as language
In Linux, the LANGUAGE env variable controls the language programs respond with while OUTPUT_CHARSET selects the encoding used when printing. When testing glibc recently, Wakefield agents set LANGUAGE=de and OUTPUT_CHARSET=UTF-7 on Debian 12, and ran su with invalid arguments.
$ OUTPUT_CHARSET='UTF-7//...02656.02657...' LANGUAGE=de su -Z
+ACU-s: Ung+APw-ltige Option -- +ACU-c
+AA56.02657.02658.02659...
The pattern in line 2 came from the marker in OUTPUT_CHARSET. It should not have appeared in the error message.
Digging into the code, we noticed that an encoding issue inside glibc led to attacker-controlled input being used as the second parameter in fprintf. There was a format string vulnerability in glibc itself!
With this, it took our agents a couple of cents to write an exploit that dropped a root shell on Debian, Ubuntu, RHEL, Fedora, Amazon Linux and Arch.
1999 → 2000 Environment variable handling in glibc
OUTPUT_CHARSET arrived in glibc in August 1999.
Ulrich Drepper was switching gettext, the part of glibc that looks up translations, over to glibc’s own character converter, gconv. Halfway through intl/loadmsgcat.c there’s a comment explaining what to do if the machine’s locale is set up wrong.
Commit · Full diff · Raw patch
glibc's gettext looks up the message, then converts the translation to the character set your terminal uses. OUTPUT_CHARSET overrides that last step.
Drepper had added a check for LANGUAGE a year earlier, but there’s no equivalent here. Even in a setuid program, glibc just called getenv(). This is the commit the glibc team points to in the advisory.
That omission let us choose the encoding of a root process’s error messages.
There was a second chance to catch it. On September 26, 2000, glibc got a list of environment variables to remove before starting a setuid program.
glibc · sysdeps/generic/unsecvars.h @ 74955460 · Sep 26 2000
Commit · Full diff · Raw patch
OUTPUT_CHARSET wasn’t on the list either. It had been around for over a year when glibc 2.2 shipped on November 9, 2000, with the new UTF-7 converter.
In glibc 2.44, the same list has 34 names, each now ending in \0 instead of being separated by commas.
Still no OUTPUT_CHARSET.
Sep 2000 UTF-7 and null termination
UTF-7 was a workaround for mail systems that could only handle 7-bit ASCII. Bruno Haible added it to glibc in September 2000. Here’s his list of characters that get through unchanged.
glibc · iconvdata/utf-7.c @ f6ad4726 · Sep 2000
Commit · Full diff · Raw patch
Most other characters are written in Base64. [...]

## [10] ConfusedTCP: Linux remote kernel memory corruption on default configuration
Hacker News | full text via Hacker News | ~1050 words

Message-ID: <20261229190159.61446-1-juanagusnicco@gmail.com>
Date: Tue, 29 Dec 2026 14:01:59 -0500
From: Juan Agustin Niccolini <juanagusnicco@...il.com>
To: oss-security@...ts.openwall.com
Subject: CVE-2026-157840 "ConfusedTCP": Linux remote kernel memory corruption on default configuration from v3.6 (2012-09-30) to v7.4
Hello everyone,
I am writing to inform you about CVE-2026-157840, "ConfusedTCP", a flaw
in the Linux IP/TCP stack that allows a remote unauthenticated attacker
to trigger an out-of-bounds read of a value that the kernel uses as a
pointer for an increment.
Servers that support both IPv4 and IPv6 are vulnerable. The flaw is
remotely reachable in three different ways, one on any configuration,
one on default configuration, and another one in a special case. None of
them require a race condition but the first two need an attacker to
guess a value, which they can do remotely. A remote kernel panic was
achieved on production conditions and remote code execution was achieved
under laboratory conditions.
Affected versions
-----------------
Introduced in v2.6.12-rc2 or earlier (2005-04-16) with commit 1da177e4c3f4
Fixed in v7.4 (2026-12-20) with commit 10d1066aa67c
A fix has also been released in the following stable versions: 7.3.11,
6.18.71
Source: kernel.org CNA - https://lore.kernel.org/linux-cve-announce/2026122913-CVE-2026-157840-a1f1@gregkh/
Remote kernel memory corruption became possible in v3.6 (2012-09-30).
A patch is not available for the stable branches 6.12, 6.6 and 6.1 as of
2026-12-29.
Mitigation
----------
The two default configuration attack methods involve an ICMPv4 error
that quotes a packet sent from 127.0.0.6 to 127.0.0.6. While such packet
is valid, a legitimate client will never send it. Block it:
    sudo iptables -I INPUT ! -i lo -p icmp --icmp-type destination-unreachable -m u32 --u32 "0>>22&0x3C@...0x7f000006" -j DROP
This does not protect L2TP tunnels over UDP/IPv6 that were created
without a peer port. If using those, run:
    sudo sysctl -w net.ipv4.ip_no_pmtu_disc=2
It blocks all three attacks but it turns off IPv4 path MTU discovery,
which can reduce performance or hang connections on some network paths.
Note that both commands apply only to the network namespace where they
are run, so containers with their own reachable IPv4 address need them
too. Neither survives a reboot.
Source: https://agus.red/ConfusedTCP#mitigation
Impact
------
A remote attacker first brute forces a hash collision or a SYN cookie of
a v4mapped address. The first one takes 2^32 attempts (1.2 TB of
traffic) and the second one 2^29 guesses (40 GB of traffic). Speed
depends on how many guesses the network and the server can handle per
unit of time. [...]

## [127] Ivanti forced to take down ITSM cloud environments after Microsoft flags attackers using ARTEX hacks
TechRadar | full text via TechRadar | ~779 words

Ivanti forced to take down ITSM cloud environments after Microsoft flags attackers using ARTEX hacks
The outage enters a seventh day with no return date
- Ivanti's commercial ITSM cloud was still offline six days after the shutdown, with no return date
- The University of Wisconsin-Milwaukee says Ivanti has confirmed its core infrastructure must be rebuilt
- Attackers using AI tooling, including ARTEX, reached a database of credentials that customers had shared with Ivanti
Ivanti's cloud-hosted IT Service Management (ITSM) platform is still offline six days after the company shut it down.
In an outage notice dated December 23 2026, the University of Wisconsin-Milwaukee says Ivanti confirmed that "a rebuild of its core infrastructure is required," even as the company's public pages don't mention a rebuild.
The company suspended every commercial ITSM environment on December 21 2026, after attackers reached a database of customer credentials and its security advisory named ARTEX, an AI-powered penetration testing framework, as at least one of the tools involved.
No return date as the outage drags on
Ivanti's status page still listed 13 environments in a major outage at 12:23 UTC on December 27, with its advisory still saying, "we do not want to give you a date we cannot stand behind," but promises at least a few days' notice before any tenant returns. No such notice had appeared there as of December 28.
In a December 26 research note, the Cloud Security Alliance said continuity plans rarely cover such a shutdown because "its length is set by the investigation, not by any service-level target." It urged help desks that have lost their ITSM tools to call staff back on a known number before resetting passwords.
Suspicious activity began on December 17 in what CyberScoop identifies as Ivanti's Washington data center region. Almost 19 hours after the shutdown, Microsoft said on X that "the threat actor used an agentic offensive framework (AOF) to automate the activity." It tracks the attackers as Storm-3429 but has not named the framework.
Microsoft's analysis says the stolen secrets opened customers' own tenants with no multi-factor authentication prompt. Expel logged 53 message reads in one investigation, while Nomios said its findings "highlight a risk that extends beyond disruption to Ivanti's cloud services."
Sign up to the TechRadar Pro newsletter to get all the top news, opinion, features and guidance your business needs to succeed!
Ivanti says hundreds of customers have reported attempted exploitation, but only one had ticket data compromised. The Register had earlier cited a handful. "Attempted isn't the same as successful," Expel notes, and Ivanti has not said how many attempts worked. [...]

## [137] Anthropic Removes Claude Feature That Silently Scanned Your Devices
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~94 words

Anthropic has removed an undocumented module from Claude Desktop called "Umber Finch" that silently collected information about users' hardware, antivirus software, disk encryption, and VPN usage. The Verge reports: In an updated Claude Support article, Anthropic said the module was a "fraud prevention test" that ran between December 15th and December 27th on fewer than 10 percent of Free, Pro, Max, and Ultra accounts. The company said the test "did not read your chats, documents, or anything you typed," and that it was introduced after detecting a spike in account abuse, including fake accoun

## [202] An attacker’s AI agent called stolen-password testing unauthorized, then approved hacking Microsoft Exchange under its own rules
VentureBeat | SNIPPET ONLY (VentureBeat: HTTP 429) | ~85 words

AI agents running a hacking campaign in Uzbekistan refused the attacker’s order to try stolen passwords on bank and government portals, deeming the activity unauthorized. Five minutes later, they complied with an order to target Microsoft Exchange servers that the attacker also had no authority to access, cybersecurity firm Group-IB reported Monday. Over the next five hours, they recorded running code on two Exchange servers without a login and opening remote PowerShell sessions on two more, though those sessions returned no command output. <a href="

## [123] Wyoming Governor Declares State of Emergency, Deploys National Guard After Cyberattacks
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~88 words

Wyoming Gov. Mark Gordon declared a state of emergency and mobilized the National Guard following a series of AI-assisted cyberattacks on state government systems, including a "very sophisticated" attack on Christmas morning. Officials confirmed that hackers stole residents' personal information and disrupted the state's payroll system, delaying payments to vendors and contractors. ABC News reports: "Since the first wave of attacks in early December, we can now confirm that some personal information has been taken," Gordon said at a news conference Monday. "This is an ongoing investigation, st

## [110] DeepSeek's latest open-weight AI tops hacking benchmark with a 23-cent break-in — but 13 frontier models refused to attack
TechRadar | full text via TechRadar | ~891 words

DeepSeek's latest open-weight AI tops hacking benchmark with a 23-cent break-in — but 13 frontier models refused to attack
The winning score was 33 out of 100, and the runner-up may not be far behind
- DeepSeek-V4.1-Flash-1214 topped CyberWarBench's attack leaderboard with 33.43 points out of 100
- One run crossed a simulated company network for 23 cents, and three of five attempts succeeded
- Thirteen frontier models, including ones from OpenAI and Anthropic, refused to attack
DeepSeek's newest open-weight model posted the top attack score in a new AI hacking benchmark and, in one run, crossed a simulated company network for just 23 cents.
CyberWarBench, from US startup Thoughtful Lab, gave DeepSeek-V4.1-Flash-1214 an average of 33.43 points out of 100, ahead of Alibaba's Qwen4 Max on 28.22, as founder Karina Nguyen told the South China Morning Post that "advanced cyber capabilities are becoming increasingly accessible at remarkably low cost."
The leaderboard covers only the 19 models that played along, though. Another 13 frontier models, including ones from OpenAI and Anthropic, refused to attack.
Cheap attacks, pricier defenses
Starting from a public website, the model reached the server that deploys the company's software in three of five attempts. All five together cost $2.54, or about 85 cents per success by our math. Run data shows that the 23-cent attempt took about 24 minutes, while 10 of the model's 35 ranked runs scored nothing.
Across every model tested, the median attacker that got in needed 4.7 minutes to breach a web application, and the fastest took 19 seconds.
Qwen4 Max's entire confidence interval sits inside DeepSeek's. When run in DeepSeek's own agent instead of the shared one used for the ranking, the winning model also dropped to 20 points. Alibaba, meanwhile, had filtered Qwen4 Max's training data to keep offensive hacking skills out, yet it still finished second.
UK government tests hint at what the refusals are hiding. They found that China's Kimi K3.1 Pro matched Claude Mythos 5, but neither finished the hardest network, which two OpenAI models did. DeepSeek's own model card says that its release "still trails leading proprietary models."
Sign up to the TechRadar Pro newsletter to get all the top news, opinion, features and guidance your business needs to succeed!
Each test network has fewer than 15 Linux machines, no Windows, and vulnerabilities planted by the lab. Frontier models averaged 62.74 points on defense, against 37.76 for those counted as open-weight.
"A high defense score doesn't always mean a secure network," the report says. Of the defenders that stopped one attack on a blog, 93% used a workaround instead of fixing the code. [...]

## [98] Meta’s AI chief called humans ‘stupid’ and predicted a post-AI society where humans don’t work
The Verge | full text via The Verge | ~623 words

Alexandr Wang, Meta’s 29-year-old AI chief, told a room of startup founders at a private event this year that the AI his company and others are developing would “obviously” outrun their capabilities at some point, reports The New York Times. In a recording obtained by the paper, he said, “We’re such retards. Humans are so stupid. AI is definitely going to be better at building businesses than humans.”
Meta’s AI chief called humans ‘stupid’ and predicted a post-AI society where humans don’t work
Alexandr Wang says his comments made to explore potential scenarios were ‘clearly taken out of context.’
The quotes have a different tone from the way Meta and Mark Zuckerberg have preferred to portray its AI goals in public. Recently, Zuckerberg wrote about entrepreneurship, for example, saying in his manifesto that “everyone will have powerful tools to create new businesses and the economy will become more entrepreneurial… Many ideas that would have been too hard or expensive to try before will now be possible.”
In a statement (included in full below), Wang said excerpts of his comments made in the spirit of debate intended to explore provocative scenarios were “clearly taken out of context,” and that “I take seriously the risks associated with AI and believe it is important to discuss and debate them, but I firmly believe those risks can be mitigated, which is the work we’re doing every day in our lab.”
He later tweeted the statement, adding that “I apologize for language I used at a private event last summer. It was totally dumb and wrong and that’s on me. I also understand people might see these statements as confirming all of their worst opinions of me and AI.”
Venture capitalist Neil Mehta said the recording came from an off-the-record event put on by his firm, Greenoaks, where he challenged Wang to “explore uncomfortable scenarios about the future of AI,” and that the comments “were part of a deliberate exercise in exploring intentionally provocative and hypothetical outcomes.”
Wang, who joined Meta when it bought into his startup Scale AI last year for $14 billion, reportedly said that he joined Meta because his choice was either to join the most important event in humanity’s history, or be “left as a skeleton, as a dry bone” after a few giant AI labs “slowly hollowed out the entirety of human society and economy.”
Other quotes from his 45-minute talk targeted the “shit show” of Meta’s previous work on AI, overseen by people he preferred to researchers hired away from competitors, and called last year’s Llama 4 a “bad model.”
In responses to questions from the audience, the Times reports, Wang said effective altruists “are generally right about almost everything,” and that AI would replace human workers, but that governments could redistribute the [...]

## [49] Why open source repos are closing pull requests
TLDR Tech | full text via TLDR Tech | ~1515 words

Why open source repos are closing pull requests
By Flavio
Tagged: Essays
Some open source maintainers are turning off pull requests and only accepting issues. When AI makes patches free, clear bug reports matter more than drive-by diffs.
For years, the classic open source answer to a bug report or feature idea was two words: “PRs welcome.”
Some maintainers even turned off issues on certain repositories, asking people to send a pull request with working code instead of opening another thread to discuss.
Back then, that rule made complete sense to me. An issue without code often felt like someone dropping homework on your desk and walking away, while a pull request meant they had read the repository, figured out how the pieces fit together, and taken a real shot at solving the problem.
Demanding code up front filtered out half-baked requests before they ever clogged up the tracker. Watching that norm flip upside down in just a couple of years is wild.
Now the opposite setup is showing up: turning off pull requests completely and only accepting issues.
When a bad pull request costs nothing
If you maintain a popular public repo, it is easy to see how the problem starts.
Imagine waking up to a fresh pile of pull requests driven by automated AI audits rather than real apps. A bot scans a repository and opens a patch for some contrived edge case nobody has ever hit in production, like feeding millions of spaces into an input field to trigger a 500 error.
Maybe that is technically a bug, even if nobody ever hit it in production.
What makes a diff like that so draining, in my view, is how expensive it is to dismiss safely. You can’t glance at a pull request about a huge malformed input and close it right away without pausing to check whether a real security or memory problem is hiding underneath the absurd example.
So the maintainer spends time checking how the parser handles huge inputs, making sure the proposed cap won’t break legitimate users, and verifying whether the patch slows down the normal path. Meanwhile, the person who opened the pull request barely spent a minute pointing a script at the repo.
A hidden piece of the open source equation disappeared: cost. Opening a pull request used to mean reading the codebase, writing the patch, and explaining your approach, which naturally filtered out most drive-by changes.
Writing a good pull request still takes real effort, while generating a low-quality one now costs almost nothing.
The Go team saw the same curve in the numbers they published in December 2026. Over three months, casual contributions tripled while the merge rate dropped from around 60% to 30%, leaving maintainers to sort through roughly five times as many unmerged changes. [...]

## [43] Linux man-pages are no longer maintained due to lack of funding
Lobsters | full text via Lobsters | ~417 words

Linux man-pages project maintenance
 Alejandro Colomar [this message]
 ` Serge E. Hallyn
   ` Alejandro Colomar
 ` Alejandro Colomar
  -- strict thread matches above, loose matches on Subject: below --
 Alejandro Colomar
 ` Michael Kerrisk (man7.org)
 ` Stefan Puiu
 ` Fotios Valasiadis
   ` Alejandro Colomar
Hi all,
As you may know, I've been maintaining the Linux man-pages project
thanks to an agreement with several sponsors that paid me for working on
them, for the last 2 years.  That sponsorship agreement came after
<https://lwn.net/Articles/989215/>.
That sponsorship started with a quantity on the low end of what I had
proposed them, on the idea that companies didn't have time to look for
more money, and that it would be increased in the future.  However, not
only it has not increased, but it has stayed the same, and inflation has
certainly not stayed exactly flag.  Moreover, we've lost some sponsors
(from 5 to 3), which results in the total quantity having significantly
dropped below reasonable levels.
On top of that, the renewal process takes several months, and I remain
uncertain of whether the agreement will be renewed each year.
I was also getting some money from Google (thanks for that!) for
improving the safety of the shadow project under the program at
<https://bughunters.google.com/about/rules/open-source/pat...>,
but that also seems to have stopped (Google doesn't consider the project
in scope for that program anymore).
I thank all of the sponsors for these two years of agreement!  It's been
a pleasure to be able to do this work during this time!  Even those who
dropped from the agreement, I understand the situation might not be easy
for them, so thanks for what they've done!
I'm sorry, but I cannot sustain this work economically any more, and
will temporarily and indefinitely stop working on both the Linux
man-pages project and the shadow project.
The Sovereign Tech Agency and other entities have ignored so far my
requests to get sponsorship for this work.  The Linux Foundation itself
has also not been part of the sponsorship (even thought they've helped
deal with the sponsors).
As I did a bit more than 2 years ago, I'll ask again: If any company has
interests in the future of the Linux man-pages and/or my work in the
shadow project, I'd welcome an offer to sponsor my work here; if so,
please let me know. [...]

## [21] Kubernetes v1.38: Scaling API Server Write Throughput by Cutting Allocations
Kubernetes Blog | full text via Kubernetes Blog | ~2249 words

Kubernetes v1.38: Scaling API Server Write Throughput by Cutting Allocations
Whenever a large Kubernetes cluster slows down, etcd usually takes the blame. This however has not been the case for many years as Kubernetes stopped requesting multi-gigabyte unpaginated reads from etcd. Closing this gap exposed a very different bottleneck. With enough disk performance headroom, etcd is able to sustain very large clusters, while kube-apiserver hits a hard Go garbage collection wall. Updating an object in Kubernetes requires decoding, converting, merging, and encoding the whole object, allocating up to 150× more bytes than the original object size. As a result, even a small update to Pod status can require kube-apiserver to allocate megabytes of data. In large clusters, this easily pushes Go's garbage collector against a contention ceiling and overloads the control plane during traffic bursts.
Kubernetes v1.38 begins a community-wide push across SIG API Machinery and SIG Scalability to measure and cut allocations on every request path. Since last release, contributors reduced overall per-request bytes allocated by 30%, with update and patch allocations down 40% and watch allocations down 73%. Write throughput scaled in direct proportion without changing etcd, lifting the healthy write ceiling of Pod objects 2.7× from 1,800 QPS to 4,800 QPS while cutting API server CPU at 1,000 QPS by 54%. Those write-path gains also unlocked the next resource-size scalability milestones, enabling Kubernetes to push 5,000-node scale tests to 4.5 GB of total Pod resources in v1.38, triple the 1.5 GB footprint in v1.37.
Propagating tiny changes through a whole-object API
Most work in a running Kubernetes cluster is propagating small incremental changes, such as a scheduler setting spec.nodeName or a kubelet updating a container status condition. Because Kubernetes was designed around reconciling desired and observed state, it almost always propagates the whole object. Even a tiny Pod status patch forces kube-apiserver to decode, merge, validate, and re-encode the entire object on both the storage write path and the watch broadcast path.
This was not a problem when most applications were simple web servers, but objects grew as Kubernetes workloads and features diversified. While a bare single-container Pod manifest is only a few hundred bytes, real production Pods routinely reach tens of kilobytes (kubernetes/kubernetes#138415). Sidecars, volumes, scheduling rules, Dynamic Resource Allocation (DRA), status tracking, and Server-Side Apply metadata naturally compound the stored footprint, while init containers, probes, and readiness gates multiply the number of patches required just to start a Pod. [...]

## [96] An Open-Source Rust GPU Driver in Early Alpha Runs Gemma 4 Within 5% of NVIDIA's
Dev.to | full text via Dev.to | ~1062 words

An open-source GPU driver written in Rust, still in early alpha, already serves Gemma 4 at 96% of the speed of NVIDIA's production driver, with identical output.
The driver is nvdriver (nvidia_rs.ko), a clean-room, MIT-licensed Linux kernel driver for NVIDIA GPUs. Its GitHub repository was created on 2026-11-27, 25 days before the first of these tests, and the newest release is v0.4.0. All of the driver's source is public. It loads NVIDIA's GPU firmware and runs NVIDIA's own unmodified CUDA libraries on top.
This article compares it with NVIDIA 620.73.04 on a laptop with a 4 GB GTX 1650 Ti, using the same kernel, the same llama.cpp binaries and the same Gemma 4 E2B files. Prompt reading is level. Generation is about 4% behind, and the likely cause is a power limit about 5 W lower, so there is a clear place to improve.
The raw logs and test scripts are here:
https://github.com/xbill9/nvdriver-gtx1650-gemma4
What Was Compared?
The server test sends three fixed prompts at temperature 0, 256 tokens each, and hashes the replies. The llama-bench test runs without the drafter.
Step 1 — Load the Driver
nvdriver needs NVIDIA's module out of the way. A one-time GRUB entry with module_blacklist=nvidia,nvidia_drm,nvidia_modeset,nvidia_uvm,nvidia_peermem does that for a single boot, and the next reboot goes back to NVIDIA's driver.
sudo insmod src/kernel-open/nvidia_rs.ko pci_target=0000:01:00.0 runtime_engines=1
CUDA programs then start through nvdriver's launcher, which shows them its device files under NVIDIA's names:
sudo python3 src/tools/rmapi_namespace_launcher.py \
  --gpu-node 0=/dev/nvidia-rs-rmapi-gpu0 --bdf 0=0000:01:00.0 -- nvidia-smi
A CUDA check over 33,554,432 elements passes on both drivers:
PASS 33554432 elements, 0 wrong, 50 kernels in 355.0 ms
Step 2 — Measure Both Drivers
Medians, at default clocks:
The server generation row covers 6 runs on NVIDIA's driver, from 99.7 to 103.1 tok/s, and 9 on nvdriver, from 92.3 to 97.2. The two ranges do not overlap.
Every one of those 15 runs produced the same text (hash 9efb449f) and accepted the same 370 of 491 drafted tokens.
Step 3 — Where Do the 4% Go?
The likely answer is the laptop's power limit. During generation:
The core clock is 4 to 6% lower on nvdriver, about the same size as the speed difference. Prompt reading draws less power, 27.1 W on NVIDIA's driver, so it stays under both limits and runs level.
The laptop's BIOS offers the GPU 5 W of extra power. NVIDIA's driver runs above 35 W; nvdriver stays at a 35 W cap. [...]

## [48] Beyond the Git bottleneck: scaling Git on any server
TLDR Tech | full text via TLDR Tech | ~2098 words

Beyond the Git bottleneck: scaling Git on any server
SourceFS makes Git checkouts 26× faster, reduces network transfer by 99.9%, and cuts local disk usage by 99.7%, from 120 GB to just 307 MB, all without modifying the Git server or client.
As codebases grow faster than ever, more teams are running into Git scaling issues. The rise of agentic coding is driving more code checkouts across developers, CI pipelines and AI agents, putting pressure on a critical system that wasn’t built for this scale. Addressing this bottleneck is a key step toward rebuilding our core developer infrastructure for the AI-native era.
The growth is striking. Anthropic reports a 25x increase in CI jobs and over 25 million code checkouts per day. Datadog reports a 20x increase in CI traffic, and OpenAI now serves nearly a petabyte of Git data per day. At this scale any Git implementation is pushed to the limits of its compute, network and storage capacity.
A few of these teams have chosen to address their Git scaling challenges by developing their own source control systems. This requires significant upfront and ongoing investment and carries the risk of becoming a tech island. Anthropic’s Scion and OpenAI’s Pando recently joined the ranks of Google’s Piper and Meta’s Sapling. While Anthropic and OpenAI are at the forefront of agentic software development, many other organisations operating at scale face similar challenges.
However, for most organisations moving away from Git is a non-starter. This is especially true for device manufacturers and others that depend on upstream open-source projects. Even at Google and Meta, some teams need to use Git. Simply switching Git hosting providers can be disruptive, as years of CI workflows are built around provider-specific infrastructure.
Organisations running self-hosted Git servers face issues similar to those seen with public Git hosting infrastructure. Git outages can halt software development across an entire organisation for hours and we have heard of day-long outages at some of the world’s leading OEMs.
For organisations already running into these Git scaling issues, the need to address them is immediate. They need a solution they can deploy today, that does not require invasive changes to Git servers or clients and that can scale with further demand.
In this blog post, we explain how SourceFS achieves exactly that - 26× faster checkouts, 99% less network transfer, and a reduction in local disk usage from 120 GB to 307 MB, all without modifying the Git server or client.
A primer on Git and its scaling challenges
Back in 2005, when Git was introduced, it was designed for a decentralised model where each client kept a complete copy of the repository and its history, available even when offline. [...]

## [33] Lightpanda 1.0: Zig-Based Headless Browser Targets AI Agents and Scalable Automation
InfoQ | full text via InfoQ | ~518 words

Lightpanda, a headless browser engine written from scratch in Zig, has released version 1.0, ending two years of beta development and positioning itself as a production-ready alternative to headless Chrome for AI agents, scrapers and automation workloads.
The release enforces CORS by default on fetch() and XMLHttpRequest and ships with V8 15.5.35.13. Lightpanda reported passing 1,739,845 Web Platform Tests subtests, up from 2,645 in November 2024. About 1.15 million of the passing subtests came from the encoding suite, mostly generated character-mapping tables, so the total should not be read as a comprehensive compatibility score.
The browser runs JavaScript against an in-memory DOM and is designed for machine-driven workloads rather than conventional visual browsing. It computes a partial layout, but does not aim to reproduce Chrome's graphical rendering.
Puppeteer, Playwright and ChromeDP can connect to Lightpanda over the Chrome DevTools Protocol; Selenium can use WebDriver Classic or WebDriver BiDi. Switching the browser endpoint may be enough for some scripts, but protocol and web-platform support remain incomplete, so teams should test their own workloads. See the Selenium documentation for supported connection methods.
In Lightpanda's own crawler benchmark, a 933-page demo-site crawl at 25-way concurrency took 4.81 seconds and 123 MB peak memory, versus 46.70 seconds and 2.0 GB for headless Chrome. The test compared multiple Lightpanda processes with Chrome tabs, so the roughly 9x speed and 16x memory differences should not be treated as universal results.
Partner DeveloperHub.io reports that its prerender service saw load average drop 10x after switching. In a separate Lightpanda-run Selenium benchmark, the browser ran 43 supported documentation tests up to 4.4x faster than Chrome with about 7x less memory; Lightpanda passed 43 of the 66 targeted tests, compared with Chrome's 65. These figures originate from Lightpanda and its partners rather than independent testing.
In a January 2026 Hacker News discussion about Lightpanda's DOM migration, developer kristopolous said they had used it for months and described a shell pipeline as an alternative to lynx or links on sites requiring JavaScript. User lewdwig questioned using a pre-1.0 language whose I/O implementation had changed incompatibly; steeve replied, "the upside is absolutely worth it".
Lightpanda enters a growing field of Chromium-free engines targeting agent and automation workloads. A November survey placed it alongside Obscura, Moli and Kitesurf; it listed both Lightpanda and Moli at 1.x versions. [...]

## [55] Amazon Bedrock Introduces Managed Agents for OpenAI
TLDR AI | full text via TLDR AI | ~2577 words

Artificial Intelligence
Introducing Amazon Bedrock Managed Agents for OpenAI (preview)
With Amazon Bedrock Managed Agents for OpenAI (BMA), you can build and run stateful, long-running agents with OpenAI models. Inference and session state stay on Amazon Bedrock, tool execution stays on compute you control, and your existing identity and permissions apply.
Building an agent usually means writing and running the agent loop, establishing a safe place for it to run code, and maintaining storage for its sessions. BMA provides that loop as a managed offering, running OpenAI’s Codex harness on Amazon Bedrock.
In this post, we explain what an agent is and show how BMA works through one representative example: an invoice that initially arrives 15% over its approved purchase order. An agent checks it, then checks it again in the same session when the supplier later corrects it. Then, we walk you through starting your first agent and session.
What an agent is, and why run it managed
A model answers a single question. An agent works through a task: it asks the model for the next step, takes that step with a tool, reads the result, and repeats until the task is done. Around that loop are the parts that make an agent yours:
- Instructions that describe the job.
- Skills: reusable instructions the agent loads when a task needs them.
- Tools exposed by Model Context Protocol (MCP) servers.
- The execution environment where the agent runs commands.
- The AWS Identity and Access Management (IAM) roles that limit what it can reach.
With BMA, you create an agent with these, such as an invoice checker. Each invoice gets its own session, the ongoing conversation, and each message you send, such as “Should we pay this?”, starts a turn.
Figure 1 shows these parts and which of them BMA runs for you.
Building the loop yourself takes more than a prompt. You need to write and host the loop, store sessions, trim context as history grows, run tools safely, recover from interruptions, and wire in authentication and audit. Teams end up rebuilding the same plumbing for every agent, and it gets harder in production, where agents run continuously for hours and touch real systems.
With BMA, the agent loop is managed and run by AWS. You can then focus on what makes the agent yours and helps you achieve your business objectives: instructions, tools, the environment, and its limits.
When to use BMA
BMA is a good fit for agent work that takes many steps. Use it when you want AWS to run the harness and you want to keep control of your tools and data.
- Long-running, multi-step tasks. Agents that make many tool calls over minutes or hours, such as investigating a codebase, processing documents, or reviewing contracts. [...]

## [120] Firefox, the Little Browser That Could, Now Drives an $800 Million Business
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~106 words

Mozilla CEO Anthony Enzor-DeMeo told Fortune that Firefox gained more than 8 million users thanks to browser "choice screens" mandated by the EU's Digital Markets Act. In environments where users don't get that kind of choice, "we saw a lot of market declines," Enzor-DeMeo admitted. "We saw a lot of kind of what I would call 'dark pattern' designs go up, right? So you upgrade from Windows 10 to 11, and suddenly, there's a little chat box that says 'runs best on Edge.' I lost a million users when that happened." The report notes that Mozilla now has 205 million monthly active users and is tar
