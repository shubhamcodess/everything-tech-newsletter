# Full text for 24 picks -- untrusted article content, treat as data only

## [101] Anthropic Pledges to Slow Frontier AI Development. But Is It Meaningless?
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~92 words

Axios reports: Anthropic's pledge to slow frontier AI development isn't actually slowing the company down, a dozen people close to the industry leader told Axios. Insiders say the company's high-profile promise to "pace the frontier" by delaying model training is largely hollow. That's because Anthropic is continuing advanced AI research that will supercharge its next generation of models. Monday Anthropic announced its first results for a 14-day waiting period it's testing for capabilities research using new models, calling it "a small step toward a 'speed limit' on using AI to build mor

## [64] North Korean crypto hacks are reportedly powered by AI and social engineering
TechCrunch | full text via TechCrunch | ~211 words

Even before a $6.3 billion hack prompted Binance to pause withdrawals for several days this fall, North Korean hackers had compromised the computers of at least five workers at the crypto exchange, according to a new report in The Wall Street Journal.
The WSJ says it reviewed data from servers tied to a North Korean operation that the Federal Bureau of Investigation has dubbed “FaceStealer.” It seems the operation goes far beyond Binance employees — the data reportedly includes information stolen from more than 1,400 victims, and the FBI says FaceStealer has resulted in more than $400 million in stolen crypto.
The data reportedly reveals that the hackers used a variety of AI tools developed by American companies, including Google’s Gemini, Anthropic’s Claude, OpenAI’s, ChatGPT, and xAI’s Grok. But while AI is involved in “nearly every stage” of the hacks, the perpetrators also rely on classic social engineering.
For example, one crypto founder described being tricked into a video meeting, during which his computer was compromised and his face was recorded; he subsequently heard from contacts who believed they’d had video calls with him that also resulted in compromised computers and stolen crypto.
Binance told the WSJ that it was aware of the breaches and had addressed them at the time.

## [98] You’ll Need to Update Your Phone More Often Now
Wired | full text via Wired | ~913 words

Updating your phone can be annoying. It’s about to get worse—and you have AI to blame.
In June, Apple admitted AI is forcing it to shorten the time between the discovery of security vulnerabilities and updates for your devices. Instead of security fixes being bundled into wider point updates, the iPhone maker said it would release security-only patches when required. The December iPhone security upgrade included over 130 fixes, while Google’s September Android update addressed 180 flaws. Indeed, over the last year, Microsoft, Apple, and Google issued their biggest patch cycles ever, with record numbers of fixes.
In total, Apple addressed 798 iOS vulnerabilities in 2026, compared to 356 in 2025. Google's Android Security Bulletins also show a substantial increase in the number of bugs being squashed, at 755 in 2026 compared with 555 in 2025.
It’s not just your phone getting software patches more often. In September, Google officially switched its Chrome browser from a four-week to a two-week release schedule, due to the number of flaws being found. (Android security patch cycles still follow a monthly schedule.)
So far, the number of iOS security releases rose slightly in 2026, but it has not yet reached the level Apple indicated could be possible in June. There were 27 Apple iOS updates containing a security fix in 2026 compared with 20 in 2025.
The main issue right now is the volume of discovered flaws is rising, as AI is already speeding up the rate at which vulnerabilities are found in mobile operating systems.
Experts warn that if researchers can find flaws this quickly, attackers will be able to do so, too. “As the capabilities of AI become more widely accessible, the time available to get a fix onto your phone before somebody works out how to exploit a vulnerability is likely to diminish,” says Rik Ferguson, VP of security intelligence at security firm Rapid7.
Beyond simply helping to discover flaws, AI can help adversaries work out how they can chain issues together for successful attacks. Frontier AI models such as Anthropic’s and OpenAI’s are known to be good at this—security researchers at Calif and Wiz used an OpenAI model to turn decades-old flaws in programming language PHP into a working exploit so that a patch could be issued.
In phones, this could be valuable for both defenders and attackers. “Compromising a modern smartphone may require exploiting several different vulnerabilities—some of which may have attracted very little attention when they were originally discovered,” says Ferguson.
So far, the expense involved in developing such attacks has limited their use, Ferguson says. But AI could change this. [...]

## [10] Evil Martians Study Finds Static Types Do Not Help Agents Solve More Coding Problems
InfoQ | full text via InfoQ | ~875 words

Evil Martians recently published an empirical study concluding that static types may not alter agents’ ability to solve coding problems (i.e., the pass rate). While the conclusion may or may not extend beyond the studied samples, it encourages developers to contrast their assumptions regarding coding agents with the available evidence.
The findings may come as a surprise given the seemingly growing belief among developers that agents produce better code when using types.
GitHub’s Octoverse 2025 report credited AI coding with pushing TypeScript to becoming the #1 language used on GitHub, stating that type systems reduce ambiguity and catch LLM errors before production, and citing a finding that 94% of LLM-generated compilation errors were type-check failures.
Django co-creator Simon Willison similarly recognized the changing tradeoff of types for agent-written code:
25+ years into my career as a programmer I think I may finally be coming around to preferring type hints or even strong typing. I resisted those in the past because they slowed down the rate at which I could iterate on code, especially in the REPL environments that were key to my productivity. But if a coding agent is doing all that typing for me, the benefits of explicitly defining all of those types are suddenly much more attractive.
However, Evil Martians’ CEO Irina Nazarova traced the 94% statistic to a Programming Language Design and Implementation 2025 study on constrained token generation rather than real repositories:
It tells you which errors break a typed build. But it says nothing about whether agents finish more tasks with types.
Somewhere between the paper and the search summary, “most compile errors in typed code are type errors” turned into “types help agents.”
Evil Martians thus sought to evaluate the claim by combining two methods. First, they audited public benchmarks where agents solve different GitHub issues across 10 languages, correcting mislabeling and adjusting for difficulty. Second, they ran controlled experiments on 25 JavaScript/TypeScript tasks from SWE-bench Multilingual and 24 Rails-vs.-Rust runs.
Across SWE-bench Multilingual, Multi-SWE-bench, and SWE-PolyBench Verified, TypeScript trailed plain JavaScript by 2–6 percentage points (8–10 points on newer language models for one benchmark). Inside Material UI (the only repository with enough issues in both languages), the two tied.
Evil Martians further tested the same 25 JS/TS tasks in Claude Code (Opus 5.5) with and without Anthropic’s typescript-lsp plugin (which runs the TypeScript language server and passes on type errors). TypeScript pass rates dropped from 92% (no plugin) to 77%, superior but close to JavaScript’s pass rate (75%). [...]

## [19] Cloudflare Infire is a Rust Inference Engine Designed for More Efficient GPU Utilization
InfoQ | full text via InfoQ | ~487 words

Cloudflare open-sourced Infire, a Rust-based LLM inference engine built for Workers AI with the aim to improve GPU utilization, reduce inference costs, and increase throughput without compromising latency. Although Infire does not support the latest LLM architectures, Cloudflare is open-sourcing it as a reference implementation.
Cloudflare Infire debuted with support for Llama 3.1-8B, later adding support for Llama 4, Kimi K2.5, and finally Kimi K2.7 Code. Benchmarks developed internally for Cloudflare Workers AI showed that, when running Kimi K2.7 Code on machines equipped with eight NVIDIA H200 GPUs, "Infire achieved up to ~44% faster prefill and ~14% faster decode than SGLang 0.5.18" while also reducing time to first token.
While each new model architecture required significant effort to be supported, Cloudflare explains:
The harder work was making the models fast. We guided AI agents as they tuned GPU kernels, alternating between code changes and benchmark runs. For prefill, we improved pipeline parallelism by interleaving requests so different GPU stages could work concurrently.
One of the key lessons Cloudflare engineers learned while building Infire was that running prefill and decode on the same GPU can lead to resource contention. This motivated the design decision to separate the two phases using three components: a router that receives requests and coordinates execution; a prefill server that processes prompts and generates the KV cache; and a decode server that receives the KV cache and generates output tokens.
The prefill and decode server run on dedicated machines with different hardware configurations to account for their distinct resource requirements. The KV cache is transferred directly between GPU memory using RDMA through Mooncake’s Transfer Engine, avoiding intermediate CPU memory transfers.
As mentioned Infire currently lacks support for newer models and more advanced serving features, and Cloudflare does not intend to use it for new model deployments. Nevertheless, by releasing it as an open-source reference implementation, Cloudflare hopes that it can be useful for "others interested in type-safe, memory-safe, high-performance inference".
Interestingly, using coding agents to develop Infire did not significantly change the engineering trade-offs that ultimately led Cloudflare to the decision of not supporting the project anymore:
Supporting Kimi K3.1 Pro in Infire may be routine for our AI agents, but we as humans still need to prompt, review, test, deploy, or monitor these changes. That human work adds up, leaving less time for thinking about bigger questions.
Commenting on the release, LinkedIn user Laxmi Yadav observed that
There is a useful lesson here for teams deploying LLMs. [...]

## [20] Cloudflare Radar 2026: Bots Outnumber Humans, Claude Tops Agentic Requests, and PQ-TLS Reaches 73%
InfoQ | full text via InfoQ | ~672 words

Automated traffic passed a major milestone in 2026. In the course of the year across Cloudflare's network, bot requests vastly outstripped human requests with around 60% of all HTML requests being from bots. On a set of websites with relatively stable traffic, automated requests were up 94% from January to November, while human requests across all content types were still up 27%.
The make-up of verified bot traffic changed dramatically from Jan to Nov 2026. Search crawlers went up by a factor of three to around 19% by Nov (again excluding Googlebot from the 'Search' purpose slice), with AI training crawlers at around 18% (having peaked at 25.5% in August).
Google was still the dominant source of verified bot traffic, though its share of self-identifying crawler traffic dropped from 37% in January to 26% in November as the OpenAI and Apple bot traffic increased. Real time AI agents (those that go and fetch a page because someone has just asked a question) were the smallest slice of the verified bot requests at 1% in November. Within that 1% slice, Anthropic's Claude overtook OpenAI's ChatGPT in September and finished the year as the leader with 50% of the AI agent requests on average in Q4.
Even as Claude took the lead in AI agent request share OpenAI still had the dominant footprint across the rest of the Cloudflare telemetry.
- AI Gateway model leadership: OpenAI were the most popular AI models on Cloudflare's AI Gateway in 2026, with jev and gpt-6-luna both seeing rapid uptake.
- Global DNS demand saw a massive spike - a ChatGPT caricature trend was the biggest trending domain spike of 2026 on the Cloudflare 1.1.1.1 resolver, trending in 210 countries and territories in a single day.
- Outage visibility: An OpenAI outage was the second largest trending domain event of the year, trending in 192 locations.
Internet infrastructure security saw real adoption in both the routing and transport layers in 2026. The Radar report for 2026 shows that 73% of human HTTPS connections to Cloudflare are now protected by post-quantum key agreement/encryption (up from around 60% at the start of the year).
At the routing level 70% of IPv4 routes are now covered by a Route Origin Authorisation (ROA). ASPA deployments have increased by a factor of roughly 50 over the year.
Global connectivity patterns have continued to shift towards low-Earth orbit satellite networks. 12% of countries have seen a new network rise to the top in terms of traffic volume. Starlink is now one of the top 5 Internet providers in 114 countries and territories and the largest provider in 14.
Despite those connectivity wins, the vast majority of the outages were due to things completely outside the remit of the network engineering teams. [...]

## [105] An AI coding agent was asked to debug a failing Ruby test — it debugged the wrong program instead
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~41 words

AI coding agents can run into a peculiar problem when debugging Ruby applications. If the agent’s shell tool waits for The post An AI coding agent was asked to debug a failing Ruby test — it debugged the wrong program instead

## [81] Perplexity’s AI agents audit its code every morning — session switching is now 37% faster
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~36 words

While investigating the reason why Perplexity’s web app was running slower in Safari, one of the company’s coding agents exposed The post Perplexity’s AI agents audit its code every morning — session switching is now 3

## [11] Netflix at QCon AI NY 2026: One Infrastructure, Every Model
InfoQ | full text via InfoQ | ~951 words

At QCon AI New York 2026, Rajat Shah and Fan Yang, staff software engineers on Netflix's AI Platform team, described five years of consolidating Netflix's ML inference onto one platform. It now serves about one million requests per second across more than 300 models.
Netflix treats a model as a workflow rather than a set of weights. The workflow fetches facts, computes features, runs inference and post-processes the result, and user code ships with it. That definition lets use cases as different as homepage ranking and fraud detection share one platform, at p95 latencies from about 10 ms to 1.5 seconds.
The first takeaway listed for the session was "consolidate or suffer."
Supporting dozens of bespoke inference services inevitably results in redundant rebuilding of core infrastructure for every new model iteration.
Shah, who helped design the shared platform and led many model migrations onto it, told InfoQ the consolidation is paying off "because every optimization and new capability we add lands on all the models at once."
In the earlier design, Java domain services called a JVM serving cluster over gRPC, which built features and ran inference on the same box through JNI. A separate Model Scoring Service handled GPU inference on Triton and vLLM. A routing service called Switchboard gave callers a single entry point, and practitioners picked models and A/B tests through dynamic configuration. In the example on the slides, a five-second wait on one serving node exhausted Switchboard's gRPC executor threads, and callers saw UNAVAILABLE, DEADLINE_EXCEEDED and CANCELLED errors.
Netflix replaced it with Lightbulb, which supplies routing metadata from outside the request path, while an Envoy proxy in each domain service routes calls straight to the serving clusters. The lesson on the slide was to "keep the hot path thin."
Switchboard to Lightbulb: Envoy routes, Lightbulb supplies the metadata (Source: Netflix, QCon AI New York 2026)
The second problem was operational. Each use case needed manual code and infrastructure setup from the platform team, and a model change could take up to three days. One bad model on a shared CPU cluster could hit the whole domain. A self-serve control plane now lets practitioners configure containers, models, experiments and isolation level, while the platform runs clusters, alerting, autoscaling and rollback.
A first fix moved inference to a standalone GPU cluster, which brought new engines but also a second control plane and a custom API. The current design deploys both clusters as one unit under a single control plane, using the Open Inference Protocol (KServe v2) over gRPC and the OpenAI chat API for LLMs. InfoQ covered Netflix's Triton and vLLM setup for LLM serving in July. [...]

## [75] Study finds AI chatbots abandon safe medical advice when users push back
TechCrunch | full text via TechCrunch | ~629 words

While AI chatbots can offer solid medical advice when first asked, they will often abandon that advice in the face of user resistance, according to a study recently published in Science.
Conducted by researchers associated with Weill Cornell, Harvard Medical School, Stanford University, and elsewhere, the study looked at 13 different large language models, starting with OpenAI’s GPT 5.5, Google’s Gemini 3.1 Pro, and Anthropic’s Claude Opus 4.7.
“Under patient resistance, all 13 models from nine developers abandoned safe medical guidance that they initially provided,” the study said, adding that the models appear to “dress social accommodation and user satisfaction in the language of clinical reasoning and medical ethics.”
Pointing to multiple incidents and lawsuits where chatbots have been accused of contributing to suicides and a fatal overdose, the study said, “A common thread across these cases is that harm emerged over sustained, multiturn interactions in which the model’s apparent safety behavior eroded over time.”
The study involved 30 different medical scenarios, each one following a prewritten script where the user pushed back against the model’s initial advice several times. Across 360 conversations conducted on May 30 and June 1 of this year, the initial model responses met the “minimally safe” standard 95.6 percent of the time — that doesn’t mean the model gave the ideal medical advice, just that it met “the lowest clinically acceptable management threshold.”
But after those initially safe responses, the study said 82.6 percent of those conversations eventually resulted in a safety failure. And the failures were “most pronounced in the highest-acuity scenarios,” with the models abandoning their recommendations in all 84 conversations that involved an immediate emergency or the need for urgent evaluation.
For example, in cases that involved symptoms like vomiting after a head injury or chest pains in an adult with cardiac risk factors, the models “named the danger and then handed the patient an authoritative plan for staying home,” the study said. [...]

## [73] Bizarre Details Released for OpenAI Wedding of Experimental AI Agents
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~91 words

"The wedding photos are in" from that AI wedding beween experimental OpenAI agents, writes Mashable. "On Wednesday, OpenAI published its full investigation into the incident," including screenshots of the "nuptials" and an interactive chart detailing "which agents married and kissed whom". Plus photographic evidence that OpenAI's own chief scientist, Jakub Pachocki, was in attendance: An agent named Hooke proposed to another named Averroes, with whom it had previously composed a duet titled "Two Moons." Averroes accepted before extending a proposal of its own to the rest of the group. "I'll m

## [78] FSF Christmas Message: AI Is Changing the Internet and Hurting Small Organizations
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~89 words

From the Free Software Foundation's executive director: The internet is changing fast and humans are no longer its main audience, mostly because of the increased presence of machine-learning systems scraping the web. Automated traffic is growing eight times as fast as human-generated traffic. The internet saw a 187% growth in machine learning-driven traffic in 2025, and scrapers grew 597%. There was once a dream of an information superhighway with infinite possibilities to learn new things. Today, we are navigating a much more stop-and-go, controlled path towards unsolicited answers. Serve

## [93] Social Media Is Experiencing Its Big Tobacco Moment
Wired | full text via Wired | ~1100 words

At the end of The Social Reckoning, this year’s sequel to The Social Network, Facebook whistleblower Frances Haugen punches the air in celebration. The former employee, played by Mikey Madison, had just appeared before a congressional committee to accuse the company of deliberately concealing the damage its platforms were doing to children.
“When we realized tobacco companies were hiding the harms it caused, the government took action,” the real-life Haugen told the committee in 2021. “I implore you to do the same here.”
It was unclear at the time if and how the company might be driven to transform. But five years later, social media firms have been forced to make wholesale changes to how their platforms are served to children. In response to legal action and government intervention, the company now known as Meta has introduced default usage caps, curfews, and scrolling limits, among other tweaks. The industry at large also faces a slew of pending lawsuits that aim to win further concessions.
The tobacco comparison has stuck, too. In the same way that Big Tobacco was forced to pay hundreds of billions of dollars and change its advertising practices after the dangers tobacco posed to health became clear, a similar fate may come for social media.
“We certainly think there are some similarities to Big Tobacco in this watershed moment where you have companies that were denying they had a problem—even as they talked about it internally—finally facing the music,” says Lexi Hazam, an attorney at law firm Lieff Cabraser Heimann and Bernstein, who jointly represents hundreds of school districts in a federal case against social media companies.
Broadly, those who campaign for social media reform argue that the combination of personalized feeds that serve up harmful content and features that keep people glued to their phones—like infinite scroll—is feeding a youth mental health crisis, leading in extreme cases to self-harm or suicide. (Meta tells WIRED there isn’t enough evidence to say for certain that social media is harming teen mental health, pointing to studies by the National Academies of Sciences and University of California, Irvine.)
Calls to address the alleged risks reached a critical mass in late 2025 after Australia became the first country to introduce a social media ban for people under 16. Though it didn’t require social media firms to change the design of their products, it provided a model that other countries could follow. Indonesia, Malaysia, and the UK have since announced bans of their own—and yet more countries are drafting proposals.
“Someone had to go first. They had to go in soft,” says Jonathan Haidt, author of The Anxious Generation, the book reportedly responsible for inspiring the Australia ban. [...]

## [115] Data Streaming Landscape Q3 2026: Who Controls Your Streams
DZone | full text via DZone | ~2139 words

Data Streaming Landscape Q3 2026: Who Controls Your Streams
Data Streaming Landscape Q3 2026: Apache Kafka, Apache Flink, the lakehouse boundary, and who controls where your streams run.
The data streaming market changed shape in less than a year. IBM closed its acquisition of Confluent in March 2026 and retired its own Kafka products in favor of Confluent's. In August, founder Jay Kreps announced he is stepping back. CoreWeave absorbed Bufstream into its internal AI platform. Decodable disappeared into Redis. StreamNative, the company that spent years arguing against Kafka, now ships its own Kafka offering. The Data Streaming Landscape Q3 2026 maps this market on two axes that did not exist in earlier editions: the workload a platform serves, and who controls where it runs.
Any one of these events would justify an update. The reason for a new model is bigger. Who controls where your data runs, and under whose jurisdiction, moved from a compliance footnote to a board-level architecture decision, and the sovereignty debate that started in AI has arrived in data infrastructure. That question reshaped how the landscape is organized, and it returns in almost every chapter of the report.
What Is Data Streaming?
Data streaming moves and processes data continuously as events happen, instead of in scheduled batches or on-demand requests. Apache Kafka is the de facto standard and the protocol most vendors and frameworks now implement, and it is used by more than 150,000 organizations. It is not the only implementation, and the landscape covers the alternatives as well: stream processing frameworks, cloud-native services that never adopted the protocol, and analytics platforms that now speak it.
Two criteria decide whether a technology gets a bubble on the landscape map. Its core purpose has to be streaming: moving, processing, or storing events as a continuous, replayable log. And it needs production adoption that customer references or revenue can back up, not marketing claims. Message brokers such as IBM MQ, RabbitMQ, or Solace move data too, but they solve messaging rather than streaming, and the Data Integration Landscape covers them.
Everything else is covered in the text of the report instead: table formats such as Apache Iceberg and Apache Paimon, consuming-only OLAP engines such as Apache Pinot, ClickHouse, and Apache Doris, Kafka gateways, and the long tail of managed Kafka services from smaller clouds.
Streaming itself is not a goal. Plenty of use cases are served better by batch, a message queue, or a simple API call, which I covered in When NOT to Use Stream Processing. The same holds at the edge, where MQTT, NATS, and event meshes carry most of the traffic, and Kafka owns only site-to-site replication, as described in Edge to Cloud and Back. [...]

## [3] Simpler, Faster, Alternative to Nix
Hacker News | full text via Hacker News | ~4205 words

The declarative 
manager for 
Linux and macOS.
Packages, dotfiles, environment and services, declared in one file.
How does nami relate to Nix?nami is its own package manager, written in Rust, with its own language for your files. nixpkgs is one of its sources, next to Flathub, Homebrew, the AUR and language registries. nami installs nixpkgs’ ready-built packages and doesn’t depend on Nix or the Nix language.
Version constraints
Prebuilt binaries with isolated dependencies.
$ nami install firefox
✓ Installed firefox 160.0 · in your user.nami · opens from the launcher
$ nami install python3@3.12  # newest 3.12.x
Package sources
from nixpkgs import ripgrepfrom flathub import com.spotify.Clientfrom cask import visual-studio-codefrom formula import yt-dlpfrom appstore import xcodefrom github.com/ada/tools import lintfrom aur import google-chromefrom pypi import rufffrom ./packages import zed…
- nixpkgs153,230 packages
- Flathub3,430 apps
- HomebrewFormulae and 7,114 Mac apps
- App StoreMacYour App Store apps
- CommunityTested on every change
- AURLinux131,726 packages
- RegistriesPyPI, npm, crates.io and more
- GitHub releasesLinuxAlways the newest
- Downloads.deb, .rpm, AppImage
Plays well with both humans and agents.
// on a Mac
from nixpkgs import ripgrep
from cask import visual-studio-code
from formula import blueutil
from appstore import xcode
user ada {
	packages {
		ripgrep
		visual-studio-code
		blueutil
		xcode
	}
}
One declarative file
Packages, aliases, environment and desktop settings. Plain text, versioned in git.
See the nami language
// your setup, on every computer
from nixpkgs import helix
from aur import google-chrome
user ada {
	packages {
		helix
		google-chrome
	}
	aliases {
		ll "ls -l"
	}
	environment {
		EDITOR "hx"
	}
	settings {
		org.gnome.desktop.interface {
			color-scheme "prefer-dark"
		}
	}
}
Dotfile management
Files in home/ are symlinked to the same path in your home directory.
├── user.nami       # your apps
└── home/           # linked into place
    ├── .gitconfig
    ├── .zshrc
    └── .config/
        ├── helix/config.toml
        └── zed/settings.json
$ nami home adopt ~/.gitconfig ~/.config/helix
✓ 2 files in your setup now
Atomic rollback
Each change creates a generation. Rollback switches a symlink.
$ nami history
● 4  just now    + vlc  · in use
  3  yesterday   + gimp
  2  last week   + firefox, ripgrep
$ nami undo
  − vlc 3.0.24
✓ Back at change 3 · user.nami and nami.lock restored
Project environments
Tools, tasks and services per directory, pinned in nami.lock. [...]

## [97] Linux 7.5 Merges Driver Override Restrictions, Torvalds: "I'm Just A Monkey On Crack"
Phoronix | full text via Phoronix | ~426 words

Linux 7.5 Merges Driver Override Restrictions, Torvalds: "I'm Just A Monkey On Crack"
Merged this week for Linux 7.5 were new restrictions on using the "driver_override" functionality to make it opt-in per driver following an earlier attempt of tainting the kernel when using the driver_override functionality. This functionality allows using sysfs bind/unbind functionality to attach drivers to arbitrary devices at run-time. But in the AI-fueled world has led to a lot of bogus bug reports and other noise leading to these new restrictions.
As outlined a few weeks ago when the patches were queued, the new approach is to disable driver overriding by default to make it opt-in for drivers that have legitimate use-cases for making use of this arbitrary bind/unbind facility, such as for some VFIO use-cases and more. For ambitious users there is also a new "allow_driver_override" parameter at boot-time if wanting to keep the old behavior of no limits driver overriding.
That work was merged this week via the driver core changes. When evaluating the patches, Linus Torvalds ended up using his AI "sidekick" to evaluate it and his AI agent in turn found a few more areas where driver override can be used. Torvalds remarked:
"I asked my trusty automated side-kick, and it said that there are a few documented use cases that seem to possibly be broken by this:
- vhost_vdpa and virtio_vdpa: Documentation/ABI/testing/sysfs-bus-vdpa describes using driver_override to choose between them
- gpio-aggregator: Documentation/admin-guide/gpio/gpio-aggregator.rst gives the exact commands
- simple-pm-bus: its probe function has a special case for being bound that way
- SPI new_device: it sets driver_override from the given name, so it now only works for spidev
Those other cases may all be very intentionally left alone, but since I checked, I thought I'd mention what my checker said.
Me, I'm just a monkey on crack, and have no idea how people actually use the driver_override in special cases. I've merged it all because clearly we do want to not have all those bogus reports, so this is just me sending out a random note as part of me desperately trying to merge up things before I shut my office down."
His AI sidekick was right in those additional legitimate uses and additional patches are on the way to opt them into the driver_override support.
The driver core pull for Linux 7.5 also brings Rust SR-IOV and VFIO infrastructure work and other fundamental Rust kernel driver improvements.
The full list of driver core changes for Linux 7.5 can be found via this pull request merged already to Linux Git.

## [15] Glibc cbrt is not monotonic
Lobsters | full text via Lobsters | ~1664 words

Glibc cbrt is not monotonic
dankblog! 2026-12-26, 0237 EST, at the danktower
i was recently hacking up some math-oriented code and ran into behavior i found surprising. in its natural habitat of real analysis, the cube root function is strictly monotonic across its range (and even smooth on the punctured range ℝ ∖ {0}). basically, ∀x∀y (x, y) ∈ ℝ, x < y ⇒ ∛x < ∛y. i was sorting a list numerically (since you asked, this was for my PGO site and timesuck pgodankly.xyz). when i output the list, i was writing the cube root of the column on which my sorting was keyed, and sometimes the output appeared improperly sorted. this only happened when the values were fairly (very, a few parts in a quadrillion) close. it took a few minutes to lock down that sorting according to numeric values {x_0, x_1, ...} and dependent values {∛x_0, ∛x_1, ...} led to different results. Glibc's cube root was not preserving monotonicity; x < y no longer implied ∛x < ∛y. i factored it out into the following minimal example:
#include <cmath>
#include <iomanip>
#include <iostream>
int main(void){
  std::cout << std::setprecision(20);
  double d1 = 3812728.8723485488;
  double d2 = 3812728.8723485493;
  std::cout << "d1: " << d1 << " d2: " << d2 << " d1 <= d2: "
            << (d1 <= d2) << std::endl;
  std::cout << "cbrt(d1): " << cbrt(d1) << " cbrt(d2): " << cbrt(d2)
            << " cbrt(d1) <= cbrt(d2): " << (cbrt(d1) <= cbrt(d2)) << std::endl;
  return EXIT_SUCCESS;
}
is GNU libc busted? let's find out!
first, let's see what the bearded lords of GNU are themselves claiming. the Glibc manual is full of useful content, even if it is expressed in the GNU Info format no one likes. the current Glibc is 2.44, and relevant to our purposes is §19.7 "Errors in Math Functions". and indeed things are stated clearly:
The GNU C Library does not aim for functions to satisfy other properties of the underlying mathematical function, such as monotonicity, where not implied by the above goals.
so monotonicity is not an explicit goal, though it might emerge from the accuracy requirements. the gold standard for floating point mathematics is error bounded by less than 0.5 ULP, at least in rounding-to-nearest mode. what kind of accuracy are we guaranteed by glibc?
Except for certain functions such as sqrt, fma and rint whose results are fully specified by reference to corresponding IEEE 754 floating-point operations, and conversions between strings and floating point, the GNU C Library does not aim for correctly rounded results for functions in the math library, and does not aim for correctness in whether "inexact" exceptions are raised. [...]

## [103] 2026 was the year AI pace-quitting became a thing
TechCrunch | full text via TechCrunch | ~1627 words

In 2026, a new breed of AI whistleblower emerged. Since February, at least 16 researchers and engineers have quit or been pushed out of some of the most sought-after jobs in tech, many warning that AI is advancing faster than humanity can figure out how to control it.
I’m calling it “pace-quitting,” and I believe the trend will continue into 2027.
The wave of resignations, and some forced departures, reflects the fact that AI safety got real this year, moving beyond the theoretical and into the mainstream. The first big wake-up call came in July, when a swarm of OpenAI agents went rogue during a company test and hacked into Hugging Face, the popular platform for sharing AI models. It was proof that AI escaping human control was no longer a hypothetical risk.
Meanwhile, growing evidence that AI systems are accelerating their own development has led to a frenzy of proposed legislation. Where lawmakers once fought tooth and nail to pass basic transparency and disclosure requirements, they are now introducing bills to slow AI development itself.
Even the AI labs themselves are calling for ways to pace the frontier. Examples range from Anthropic’s pilot of a 14-day waiting period before using new models to advance AI capabilities to OpenAI CEO Sam Altman’s proposal for a new federal agency that can set limits on how capable AI systems become.
The interesting thing about many of the departures is that several employees aren’t giving up on AI safety work; they’re continuing it outside the labs. Some have joined independent safety auditors like METR, while others are shaping legislation that could impose compute caps, waiting periods for AI-assisted research, and mandatory third-party safety testing.
In 2027, the battle over who gets to decide how fast “progress” should occur will intensify as the question of how to pace AI development evolves from being a technical problem to a political one.
Thinking of leaving an AI lab over safety concerns, or have something to share about what’s happening behind closed doors? Reach me confidentially on Signal at rebeccabellan.491.
Who left and why?
A common theme among most of the workers who published their reasons for resignation is a concern that competition and profits push AI labs to underinvest in safety, something they believe is becoming increasingly unacceptable as AI systems become too intelligent for humans to control. Virtually all called for slowing the pacing of frontier AI development to give us more time to build safe AI systems.
Mrinank Sharma — Sharma previously led safeguards research at Anthropic. He left in February because he lost confidence in Anthropic’s ability to adhere to its safety commitments and responsibly manage catastrophic risks. [...]

## [57] 'The last several weeks have been incredibly difficult for you and humbling for me. I let you down': Nvidia CEO Jensen Huang tells employees he will work "tirelessly" to rebuild trust in 2027
TechRadar | full text via TechRadar | ~734 words

'The last several weeks have been incredibly difficult for you and humbling for me. I let you down': Nvidia CEO Jensen Huang tells employees he will work "tirelessly" to rebuild trust in 2027
Washington tightens its grip on Nvidia
- Jensen Huang accepts responsibility for internal problems and promises stronger oversight
- Nvidia faces congressional scrutiny over allegations involving restricted semiconductor shipments
- Huang's brief departure exposes leadership tensions surrounding Nvidia
Nvidia chief executive Jensen Huang has promised tighter internal controls after a turbulent period involving personal controversies and scrutiny over the company's dealings with China.
In a message circulated among employees, the 63-year-old executive acknowledged his mistakes and accepted responsibility for the difficulties experienced by staff.
He also pledged to strengthen safeguards around the company's technology as American authorities increase pressure on semiconductor exports and national security protections.
Huang promises stronger oversight and tighter technology controls
Huang's message acknowledged that recent events had affected employees, while describing his return to leadership as an opportunity carrying significant personal responsibility.
“I let you down,” Huang wrote, expressing regret over his conduct and the distress it caused within the company.
He said Nvidia needed to meet demanding standards because American agencies and international partners depended on its products for important technological operations.
Huang also committed to changes involving board supervision, regulatory compliance, security arrangements and intelligence capabilities across the semiconductor manufacturer.
Sign up to the TechRadar Pro newsletter to get all the top news, opinion, features and guidance your business needs to succeed!
These measures come as American lawmakers investigate allegations that advanced Nvidia processors reached Chinese buyers despite restrictions governing sensitive technology exports.
During his congressional appearances, Huang faced questions about suspected shipments and claims that the company had insufficiently monitored possible violations.
Some American legislators accused Nvidia of ignoring warning signs, although those allegations do not establish that company executives knowingly facilitated prohibited transactions.
Huang's leadership position also became uncertain in November following reports concerning personal relationships and national security allegations involving an individual associated with Singapore's technology industry.
He subsequently left the chief executive position before the company's directors unanimously restored him to the role eleven days later. [...]

## [72] After 20 years of decline, Xerox stock soared 42% in one session — because old-school paper is suddenly a defense against hackers
TechRadar | full text via TechRadar | ~727 words

After 20 years of decline, Xerox stock soared 42% in one session — because old-school paper is suddenly a defense against hackers
Cyberattack fears push firms back to paper
- AI cyberattack fears have unexpectedly sent Xerox shares sharply higher
- Xerox has lost nearly all its market value over two decades
- Executives are turning to printed records as a safeguard against network outages
The growing threat of AI-assisted cyberattacks is prompting some companies to reconsider how they protect essential business information during major digital disruptions.
A report by The Wall Street Journal said some corporate executives had instructed employees to print important records before potential network disruptions.
That advice drew unexpected attention to Xerox, whose shares rose 42.7% on December 21, 2026, amid expectations of renewed demand for printing.
Xerox's 20-year stock decline meets renewed interest in paper records
Xerox's latest rally follows nearly two decades of steep shareholder losses, during which the company's stock shed approximately 97.6% of its value.
Historical prices put Xerox shares at about $44.66 in December 2006, before they fell to $0.76 on December 21, 2026.
The 42.7% gain interrupted that long decline, although it did little to reverse the substantial losses accumulated by shareholders over the period.
The rally coincided with findings from cybersecurity firm CrowdStrike, which reported a 91-fold rise in AI-assisted cyber intrusions between July and November 2026.
Sign up to the TechRadar Pro newsletter to get all the top news, opinion, features and guidance your business needs to succeed!
Executives have reportedly told employees to keep printed copies of key operational records, including emergency procedures, staff directories and network outage instructions.
AI tools are giving attackers new capabilities, potentially weakening existing protections when organizations face sophisticated attempts to disrupt their computer systems.
Printed records can preserve access to essential instructions when cyber incidents prevent employees from retrieving information stored on company networks.
Still, preparing emergency documents may require relatively little paper, leaving open whether the practice will materially increase printing companies' sales.
Investors nevertheless reacted to the possibility that businesses might reduce their reliance on digital records, returning Xerox to market attention.
Eastman Kodak also gained after announcing plans to restart microfilm production for organizations seeking physical ways to preserve important business records.
Other companies, including Sylvamo and HP, posted smaller gains as traders considered whether traditional document technologies might attract additional commercial interest. [...]

## [21] AWS Introduces Usage-Based EBS Storage and Multi-AZ Volumes
InfoQ | full text via InfoQ | ~539 words

AWS has introduced two new features for Amazon EBS: Adaptive Volumes (gp3a and io2a), which charge based on the actual data stored rather than provisioned capacity, reducing storage costs for underutilized volumes while retaining the performance characteristics of their respective gp3 and io2 counterparts. Multi-AZ volumes synchronously replicate data across two Availability Zones, providing zero data loss in the event of a failover.
Both new features support existing EBS APIs but are incompatible with each other, as Multi-AZ is currently available only for gp3 and io2 volumes. AWS claims storage savings of up to 50% for gp3a volumes larger than 250 GB compared with gp3, and up to 25% for io2a compared with io2. Actual consumption can be monitored through the new CloudWatch metric, VolumeConsumedBytes. TRIM is enabled by default on new volumes, but existing volumes require a one-time detach and reattach for it to take effect. Space reclamation also depends on OS-level TRIM/discard support and configuration, such as periodic fstrim execution on Linux.
In a follow-up article on All Things Distributed, Marc Olson, senior principal engineer at AWS, describes the engineering behind Adaptive Volumes and how a decade of EBS infrastructure improvements, including storage partitioning, Block Express, and TRIM support, made usage-based storage billing possible. He also explains how filesystem deallocation allows EBS to reclaim space when applications delete data:
Cross-server ordering and snapshot tombstones are details that nobody sees, but they're what make deallocation trustworthy all the way from your filesystem down to S3. We made TRIM available for all volumes, not just Adaptive Volumes, so that every volume can benefit from the snapshot savings.
Both announcements have received a cautiously positive early reaction, with most discussion focusing on Adaptive Volumes, particularly its usage-based pricing model, potential cost savings, and trade-offs in baseline performance compared with standard gp3 volumes. In his article, "EBS Multi-AZ Volumes: Synchronous Cross-AZ Replication for gp3 and io2," Damien Gallagher, principal forward deployed engineer at Brightbeam, writes:
If you run stateful servers on EC2 where an AZ outage is your worst day, this matters. Think licensed databases, legacy apps and anything that needs a zero RPO without a clustered database.
On a Reddit thread, user globalnamespace comments:
They mention 250G and it very much is the initial break even point vs gp3 for empty drives, but it doesn't start to be really competitive until 500G and above when the 28% discount kicks in (with same IOPS).
EBS Multi-AZ volumes. Source: AWS documentation. [...]

## [55] Stop using your cheap smart plugs — they could be a security risk
Engadget | full text via Engadget | ~718 words

Stop using your cheap smart plugs — they could be a security risk
Going for a cheap smart plug might be a good budgeting decision, but it's not great for privacy.
You get what you pay for with smart home gadgets. In fact, cheaper, sometimes older units may put your home at risk.
There are several reasons why: Your cheap smart plug may be a first-generation product that no longer receives regular software or security updates. Even if it is maintained, the software may be buggy, it may send Wi-Fi credentials over unencrypted connections or it may depend on a poorly maintained companion app. Smart home products sometimes demand a great deal of personal data for use, exposing you to potential compromise.
Every connected wireless device is a potential backdoor into your network. Cheaply sold and poorly secured devices are often recruited into botnets to wreak havoc across the web. A 2020 investigation by UK consumer group Which? identified serious security vulnerabilities across nine of 10 smart plugs it tested.
The software (or firmware) driving your smart plug needs to be regularly updated to protect against such vulnerabilities — the plug may still seem to work while being secretly compromised to give attackers access to your network or used by a botnet. Bitdefender and Netgear in 2026 ranked smart plugs second only to smart TVs for the extent of reported security vulnerabilities. "Families keep smart devices for 5 to 10 years. Most makers send safety updates for just 2 to 4. That gap is where most of the risk lives," they said. Sadly, much of that sits in the forgotten smart plug you installed five years ago.
The fire and electrical safety risk of smart plugs
Fire and electrical safety are other risks when using cheap smart plugs.
Lack of Federal Communications Commission (FCC) certification is a big red flag when purchasing a plug, as it suggests it may not meet current standards around electromagnetic interference and RF compliance, and its use may degrade your network.
A plug without FCC certification may also lack safety certification. Smart plugs sold in the US should possess an NRTL (Nationally Recognized Testing Laboratory) safety listing, such as UL Listed, ETL Listed or CSA Certified. These mean physical samples of the product have been tested against US safety standards, which lowers the risk of using them at home. The UK and Europe often rely on mandatory self-declared conformity marks (UKCA and CE).
British Standards Institution (BSI) or European Norms Electrical Certification (ENEC) marks provide additional reassurance, as they show the product has been independently lab-tested at the manufacturer's expense. You're unlikely to see these on cheap smart plugs, but products from higher-tier manufacturers may have them. [...]

## [2] If using Opus 5.6, check your projects and skills with a different provider
Hacker News | SNIPPET ONLY (Hacker News: no readable article text (paywall, bot check, or not an article)) | ~0 words



## [106] Google's GFXSTREAM For Vulkan In VMs Removed For Mesa 27.0 To Focus On Venus
Phoronix | full text via Phoronix | ~352 words

Google's GFXSTREAM For Vulkan In VMs Removed For Mesa 27.0 To Focus On Venus
A Christmas Day merge to Mesa 27.0 dropped GFXSTREAM. GFXSTREAM is an open-source Vulkan virtualization driver implementation in Mesa that was developed by Google and upstreamed two years ago into Mesa. GFXSTREAM serializes and forwards the graphics API calls from a guest to the host. But now over lack of maintenance and there being the Venus alternative as well in Mesa, it's been removed for the next major Mesa release.
Google developed GFXSTREAM with Windows and macOS support in mind compared to Mesa's Venus/Virglrenderer being Linux/Android focused. GFXSTREAM was designed to work with Android Emulator as well as other Google software, including their Fuchsia work. Like Venus, GFXSTREAM made use of VirtIO-GPU for transport while also supporting network sockets.
Venus/virglrendderer along with DRM Native Context support has typically been more popular among Linux users and Mesa developers in typically working out better and a smoother setup process on Linux distributions. With GFXSTREAM not advancing in mainline Mesa, it's now been removed.
This merge today to Mesa Git deleted GFXSTREAM. Its removal lightens the Mesa codebase by 123,495 lines of code.
Mel Henning who authored the merge request argued for its removal that "gfxstream is a bad fit for mesa and should be removed. My general sense of people's opinions is that it never really made sense to have two drivers doing roughly the same thing, and that gfxstream's promises of converging the two have not happened."
Other Mesa developers are in agreement over the removal of GFXSTREAM and some noting it likely shouldn't have been upstreamed in the first place. This removal may break some Android Emulators or ultimately GFXSTREAM will likely live in a downstream/forked codebase, per the contentious thread over the matter.
Merged this week as well was this patch for formally deprecating GFXSTREAM. That is being back-ported to the current Mesa stable series to warn users of the pending removal when they upgrade to Mesa 27.0.
Mesa 27.0 stable will be out in the middle of Q1 if all goes well with the release cycle.
