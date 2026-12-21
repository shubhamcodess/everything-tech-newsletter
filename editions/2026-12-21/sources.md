# Full text for 24 picks -- untrusted article content, treat as data only

## [1] Block Anthropic traffic from your websites
Hacker News | SNIPPET ONLY (Hacker News: HTTP 403) | ~0 words



## [92] OpenAI claims to have solved another prestigious Millennium Prize problem in mathematics
The Verge | full text via The Verge | ~662 words

OpenAI says it has solved one of mathematics’ most fiendish open problems, overcoming a challenge that has eluded some of the world’s best mathematicians for decades. If verified, it would add to a growing series of groundbreaking AI achievements that has rapidly upended the field and left mathematicians struggling to keep up.
OpenAI claims to have solved another prestigious Millennium Prize problem in mathematics
OpenAI’s claimed Birch and Swinnerton-Dyer solution comes weeks after Anthropic claimed to crack the Riemann hypothesis.
In a casually worded X post, OpenAI scientist Dan Roberts said the company had made a “millennial update” to its online repository of mathematics results, claiming to have found a solution to the Birch and Swinnerton-Dyer conjecture. The conjecture is one of seven Millennium Prize problems that are widely considered some of the most formidable open challenges in the field. The Birch and Swinnerton-Dyer conjecture has stood for roughly 60 years and concerns the solutions to equations describing elliptic curves.
As with many scientific announcements from AI labs, OpenAI’s claimed solution has yet to be independently verified. It includes a 900 page manuscript that credits an unnamed internal OpenAI model and computational proof written in the Lean programming language, which allows results to be checked without following the underlying mathematical reasoning.
The result has yet to be publicly accepted by the Clay Mathematics Institute, which administers the Millennium Prize and offers a $1 million bounty for each problem solved. Under the institute’s rules, a proposed solution must be published and withstand at least two years of scrutiny before it can be considered for the prize, during which time it must have “received general acceptance in the global mathematics community.”
The conjecture could be the third Millennium Prize Problem to fall with the help of an unreleased frontier AI model in nearly as many months. In September, OpenAI claimed to have cracked the Navier-Stokes problem, which concerns the flow of fluids. In November, Anthropic mathematician Levent Alpöge claimed to have solved the Riemann hypothesis with the help of Claude. The Riemann hypothesis, which was first proposed in 1859, concerns the distribution of prime numbers, was widely regarded as one of the most important and difficult unsolved problems in mathematics.
The consensus among mathematicians I’ve spoken to, and those who have weighed in publicly, is that the earlier results appear to hold up. Whether AI-assisted solutions qualify for the Millennium Prize, however, remains to be seen. [...]

## [86] A 'Dirty' 8-year-old Linux Bug Just Got a Working Root Exploit
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~88 words

A newly-announced security vulnerability in the Linux kernel could allow local users without special privileges to gain root privileges, reports PCWorld: "What makes this particularly alarming is that the flaw has been present in the kernel since December 2018 and therefore affects numerous Linux installations." Security researcher Juan Agustin Niccolini disclosed the ["Dirty Wrap"] vulnerability on 16 December 2026 and published a working exploit. According to him, he managed to escalate privileges in his tests in less than a second. The vulnerability is listed under the identifier CVE-20

## [75] Developers hand agents a human’s credentials. Then the logs say the human did it.
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~20 words

Nearly half of the technology and security executives surveyed for a new study commissioned by identity management company Ory said

## [2] I got a live feed of everyone's Gemini chat titles
Hacker News | full text via Hacker News | ~1106 words

Say I know the ID of one of your Gemini chats. Can I do anything with it?
That’s roughly what I was trying to figure out. I was poking around gemini.google.com, Google’s AI chat app, doing some pretty standard IDOR checks.
Turns out I could skip the whole “say I know the ID” bit.
Gemini would happily send it to me. And it would throw in the title of the chat while the task was still running.
Why is my user ID in there?
Some things you ask Gemini to do take a while. You can go off and do something else, and when the task finishes, the browser gets an update.
Google has a service for that called Punctual. The browser tells it which changes it’s interested in, and Punctual streams them back. Google calls that subscription a watch.
What caught my eye was how Gemini described the updates it wanted. Every change has an object path, basically a list of typed values. A watch can match just the beginning of that path. And right there, in the bit my browser was asking for, was my own user ID.
Which got me wondering. Was I only seeing my own updates because those were the only ones I was allowed to see? Or were they just the only ones my browser had asked for?
Well, that worked
I left out the filter for my account. I figured I’d get an error.
The watch opened just fine. Then updates started coming in for chats that weren’t mine.
Okay, so how much of this was tied to my Google account? I tried the same thing signed out. No cookies, no OAuth token.
Same feed.
There were four HTTP requests in my proof of concept. The first two set up a Punctual session and opened a WebChannel. I got a session token and a channel ID back, which sounds a lot more reassuring than it was. All I’d established at that point was that I was the same client across requests. I was still signed out.
The interesting bit was the watch registration. That’s where the scope of the subscription changed. The actual chat titles came back on a separate request that read from the channel.
And that distinction ended up being pretty useful when I went back to check the fix.
So where was the access check?
It was there. I got to see it work.
Punctual gives each object an owner. When I asked for private objects while signed out, I got exactly what I’d expected earlier.
[16] UNAUTHENTICATED
But Gemini’s per-user notifications had their owner set to is_public. My user ID was part of the path Punctual used to match events. It didn’t make those events private.
I also wanted to rule out the service just echoing something I’d sent it. Here’s how the controls in my report played out.
I used a script to count incoming events. I didn’t read through anyone else’s titles or open their chats.
Wait, the title is in the path?
I’d expect a task update to tell me which chat changed. [...]

## [74] US Congress Renews Warrantless Wiretap Law - For Six Months
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~89 words

It's the U.S. law that allows wiretaps without a warrant for surveilling foreign targets. It "technically" lapsed in June, reports Politico, but the program continued "under a court certification" that lasts through March of 2027. Today America's Senators approved a six-month extension "despite pushback from privacy hawks" in a 73-25 vote, and without any surveillance reforms [In June] top members of the Senate Judiciary and Intelligence panels shelved a three-year deal after Trump named MAGA ally Bill Pulte as the acting director of national intelligence. But intelligence community allies

## [45] US Senate passes new chip export controls
TechCrunch | full text via TechCrunch | ~172 words

As China’s access to advanced AI chips comes under new scrutiny thanks to Nvidia’s Jensen Huang scandal, the U.S. Senate has unanimously passed additional export controls, according to CNBC.
The Senate bill includes text from the AI Overwatch Act, the Chip Security Act, and the Match Act, which had all previously been included in a defense spending bill that failed to pass.
Among other things, the bill is supposed to block the most powerful AI chips from being exported to US adversaries like China and Iran, block sales of chipmaking equipment to companies in those countries, and require businesses to track the locations of their advanced chips.
In a statement, Senator Elizabeth Warren (Democrat from Massachusetts and incoming chair of the Senate Banking Committee) described this as “ a critical step forward to ensure advanced American technology does not end up in the hands of China or other countries of concern.”
Now that the bill has passed the Senate, it will move to the House, which could take it up on Monday.

## [82] Did US Ignore Warnings of 'Systemic, Industrial-scale Diversion' of Nvidia AI Chips to China?
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~93 words

"Industrial-scale" smuggling of AI chips... That's the warning America's government received six months ago from its own State Department officials stationed in Taiwan, CBS News reports. That warning was "widely circulated" and "sent shockwaves through the upper levels of the U.S. government, a source familiar with the meetings told CBS News." It even included a section titled: "No U.S. Export Control Enforcement, No Fear." It described how checks on highly sensitive Nvidia chip exports had become so lax in the last two years that smugglers had grown emboldened and were running a "systemic,

## [71] Anthropic is offering to pay the interest on a data center landlord's $5.25 billion debt financing
TechRadar | full text via TechRadar | ~689 words

Anthropic is offering to pay the interest on a data center landlord's $5.25 billion debt financing
Anthropic backs TeraWulf's $5.25 billion AI data center
- Anthropic could initially pay approximately $125 million annually toward TeraWulf's borrowing costs
- TeraWulf is seeking $5.25 billion through speculative-grade bonds for its Kentucky development
- Anthropic will cover interest charges exceeding an annual threshold of 8.6%
Anthropic is reportedly taking on part of the borrowing costs for a major computing facility that it plans to occupy under a long-term lease.
The arrangement involves TeraWulf, which is seeking $5.25 billion through high-risk bonds to finance a large data center development in Kentucky.
Anthropic has agreed to cover interest expenses exceeding an annual rate of 8.6%, potentially costing the artificial intelligence developer hundreds of millions of dollars.
Anthropic agrees to absorb part of TeraWulf's borrowing costs
The financing arrangement could make it easier for TeraWulf to secure funding despite the relatively expensive terms associated with its proposed bond issuance.
Bloomberg reports that investors are expecting approximately 11% returns, leaving a difference of 2.4 percentage points for Anthropic to cover.
Based on the financing figures, that difference could initially translate into approximately $125 million annually.
The amount would decline as TeraWulf gradually repays its outstanding principal, and there is no information on how long Anthropic intends to maintain these payments
Sign up to the TechRadar Pro newsletter to get all the top news, opinion, features and guidance your business needs to succeed!
The proposed financing involves speculative-grade bonds, commonly called junk bonds, which generally carry higher interest rates because investors face greater repayment risks.
Such borrowing can become particularly expensive when lenders question whether a company's future revenue will adequately support its financial obligations.
TeraWulf previously concentrated much of its business on cryptocurrency mining before shifting its commercial focus toward computing infrastructure for AI.
Its Kentucky development involves converting a former aluminum production site into a facility capable of supporting substantial computing requirements.
Anthropic intends to lease the completed property for 20 years, giving TeraWulf a long-term customer for the infrastructure financed through its proposed borrowing.
However, the financial arrangement means the AI developer would assume some of the financing burden rather than relying entirely on its landlord. [...]

## [4] TypeScript's new Content Mapper API is a big deal
Hacker News | full text via Hacker News | ~1788 words

TypeScript's new Content Mapper API is a big deal
Colin McDonnell @colinhacks
published December 20th, 2026
TypeScript 7.1 is quietly including a feature nobody really saw coming: Content Mappers. It's a true, first-party plugin system built directly into the TypeScript compiler. If you build dev tools of any kind, this is a whole new way to integrate external tools straight into TypeScript projects without LSP hacks or magic.
The code below type-checks using vanilla TypeScript. Yes, you really can import .sql, .toml, and more directly from a .ts. Hover any variable to see its type signature.
import { function createApp<Props>(rootComponent: DefineComponent<Props>, rootProps?: Props): {
    mount(selector: string): void;
}
createApp } from "vue";
import const getAuthor: Query<{
    id: number;
}, {
    id: number;
    name: string;
    post_count: number;
}, "maybeOne", "postgres">
getAuthor from "./get_author.sql";
import const config: {
    readonly counter: {
        readonly label: "Posts";
        readonly initial: 0;
    };
}
config from "./config.toml";
import const Counter: DefineComponent<{
    label: string;
    initial: number;
}>
Counter from "./Counter.vue";
const author = await const getAuthor: Query<{
    id: number;
}, {
    id: number;
    name: string;
    post_count: number;
}, "maybeOne", "postgres">
getAuthor.
Query<{ id: number; }, { id: number; name: string; post_count: number; }, "maybeOne", "postgres">.run(client: unknown, params: {
    id: number;
}): Promise<{
    id: number;
    name: string;
    post_count: number;
} | null>
run(const db: unknowndb, { id: numberid: 1 });
createApp<{
    label: string;
    initial: number;
}>(rootComponent: DefineComponent<{
    label: string;
    initial: number;
}>, rootProps?: {
    label: string;
    initial: number;
} | undefined): {
    ...;
}
createApp(
const Counter: DefineComponent<{
    label: string;
    initial: number;
}>
Counter, {
  label: stringlabel: const config: {
    readonly counter: {
        readonly label: "Posts";
        readonly initial: 0;
    };
}
config.
counter: {
    readonly label: "Posts";
    readonly initial: 0;
}
counter.label: "Posts"label,
  initial: numberinitial: const author: {
    id: number;
    name: string;
    post_count: number;
} | null
author?.post_count: number | undefinedpost_count ?? const config: {
    readonly counter: {
        readonly label: "Posts";
        readonly initial: 0;
    };
}
config.
counter: {
    readonly label: "Posts";
    readonly initial: 0;
}
counter.initial: 0initial,
});
When you edit get_author.sql, config.toml, or Counter.vue and save, any .ts file importing it picks up the new types right away without generating .d.ts files on disk or running a background watcher. [...]

## [88] Bun 1.5: the compiler behind Claude Code’s 40% memory cut opens to everyone
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~24 words

We knew it was likely coming, but Bun, the JavaScript runtime acquired by Anthropic last year, has shipped the compiler The post Bun 1

## [15] Copilot Fusion Optimizes Each Turn of an Agentic Coding Task to Reduce Costs
InfoQ | full text via InfoQ | ~545 words

Copilot Fusion combines multi-model orchestration, turn-based adaptive reasoning effort, intelligent routing, and prompt-cache optimization to provide higher coding-agent performance at substantially lower cost, says GitHub.
With agentic coding, the best answer to your problem may involve more than one model. Instead of picking a single model for each prompt, Copilot Fusion picks a plan: a workflow pattern, plus a model and a reasoning effort for each role in it.
According to Artificial Analysis, an AI model benchmarking company, Copilot Fusion Max costs 67% less per task than Claude Code using Claude Opus 5.5 Max. Additionally, it uses approximately half the tokens and completes tasks in less than half the time.
Copilot Fusion supports three workflow patterns: single, in which one model handles the task; cascade, in which uses a less expensive model and a read-only judge evaluates its output, triggering a stronger model to repair it if the score is below 3; and critique, in which one model generates a draft, up to three critics provide feedback, and the original model revises the draft accordingly.
The combination of workflow patterns and models generate "tens of thousands of possible plans", GitHub says, organized into three effort levels for ease of use: Fusion Standard, Fusion High, and Fusion Max. Standard is recommended for general-purpose tasks, High offers "a good middle ground", and Max includes the strongest models at their highest reasoning effort.
One important consideration is how to optimize the cost of switching model.
The hidden cost in multi-model systems is the prompt cache. Our early telemetry showed that only about one in 10 same-model turns for one model family started with a full cache hit, against nearly nine in 10 when that model ran on its own.
Copilot Fusion addresses this problem using three mechanisms: assigning a root model to own the conversation, while judges and critics provide feedback without taking over its context; preferentially retaining the existing model for follow-up turns; and switching model only when justified.
Users trying out Copilot Fusion reported mixed results. For example, Reddit user mike_1_1 reported that "[one copilot fusion high used Sonnet 5.5 and burn[t] more AI credit for the same task]"(https://www.reddit.com/r/GithubCopilot/s/c36GkjfsYV) that using Sonnet 5.5 directly.
Similarly, user Jack2Blumen summed up their experience with Copilot Fusion as follows:
It doesn't pair models effectively, and seems to either choose extremely weak or very strong models. I've never seen it choose GPT-6.1 Sol for me, which would be much more cost-effective for a lot of tasks than Opus, and much more reliable and useful than Luna.
By contrast, user croceidon noted:
It usually makes a good choice. [...]

## [29] Announcing ADK for Java 2.0: Graph-Based Workflows for Production JVM Agents
Google Developers Blog | full text via Google Developers Blog | ~1424 words

Hot on the heels of our ADK for Kotlin 2.0 release, today we are excited to announce Agent Development Kit (ADK) for Java 2.0! Check out the GitHub repository to explore the new Java workflow samples, the documentation, and dive into the ADK Graph Workflows documentation to start building.
Since launching ADK for Java 1.0, teams have been using it to build multi-agent systems with familiar Java builders, RxJava streams, MCP toolsets, and A2A interoperability. With version 2.0, ADK for Java introduces graph-based workflows, giving Java developers deterministic, strongly typed control over how LLM agents, business logic, and tools execute together in production.
Hierarchical multi-agent systems (SequentialAgent, ParallelAgent, LoopAgent, and dynamic delegation) shine when you want an LLM to coordinate open-ended tasks. In enterprise Java backends, however, production workflows frequently demand strict guarantees: deterministic policy checks that a model cannot skip, parallel fan-out and fan-in synchronization, bounded retries for flaky downstream APIs, and durable human-approval checkpoints.
ADK for Java 2.0 brings the same graph-based orchestration model introduced in ADK Python and ADK for Kotlin directly to idiomatic Java 17+:
- Everything is a Node: BaseAgent now extends BaseNode, and Workflow is itself a Node. You can compose LlmAgent instances, Java methods (FunctionNodes), ADK tools (ToolNodes.asNode), and nested sub-workflows in a single graph and run the result through Runner via App.builder().name("my_app").rootNode(workflow).build().
- Typed Java ports & construction-time validation: Declare node input and output types using standard Java classes, Java records, or Jackson TypeReferences. Entry nodes can accept user messages directly as String, and ADK validates graph structure and edge port assignability when the workflow is constructed (catching miswired pipelines before runtime).
- Direct data flow: Each node passes its typed return value directly to downstream nodes as input, reducing boilerplate around shuttling intermediate values through session state.
- Built-in resilience and resumability: Configure per-node retries and timeouts via NodeConfig, pause execution mid-graph for human review with FunctionNodes.requestInput(...), and inspect your topology visually in the ADK Development UI.
Let's walk through four core patterns from the examples/workflows directory.
ClassifierNode
Routing incoming requests to the right specialist agent or handler is one of the most common enterprise patterns. Rather than prompting an LLM for free-form text and writing fragile string parsing, ADK 2.0 provides ClassifierNode backed by LlmClassifier, supporting both multi-way Question.Choice and thresholded Question.Binary decisions. [...]

## [17] Postmortem on Compiler Explorer hacks 2026-12-17 through 2026-12-19
Lobsters | SNIPPET ONLY (Lobsters: HTTP 403) | ~0 words



## [47] Why iOS is hiding an invisible watermark in your AI-edited photos
Engadget | full text via Engadget | ~514 words

Why iOS is hiding an invisible watermark in your AI-edited photos
Apple quietly started tagging some edited photos, and you can check yours for free.
While iOS is hiding invisible SynthID watermarks in some images, Apple is pretty straightforward about it on its support page. Most iPhone owners don't spend their days reading Apple support pages, though, so if this is your first time using Apple's AI image tools, you probably had no idea until now. The SynthID watermark started with iOS 27.2 and applies to images created or edited with Clean Up, Extend, Spatial Reframing, Image Playground and Image Wand. The purpose is to identify AI-generated images, but that's not always possible or as clear-cut as it sounds (more on that below).
The watermark isn't exclusive to images generated from scratch in Image Playground. It also goes onto real photos in your library if you edit them with any of those tools. Removing a photobomber from the background, for instance, can earn you a watermark. Ordinary edits like cropping or adjusting color won't add one.
How it works and how to check
SynthID comes from Google DeepMind, not Apple. It adds an invisible digital watermark to an image the moment it's created, and Google says it doesn't alter the image's quality. Apple backs that up on its own support page, which says the watermark doesn't change how the image looks. You won't see the watermark while scrolling through your photos, and neither will anyone you send an image to. The only way to find it is with a SynthID detector.
SynthID.com is Google's detector, and it's free for anyone to use. Go to the site, upload a photo you suspect has a SynthID watermark and follow the on-screen steps. Gemini, Search and Chrome can also check for watermarks when asked. The point of the watermark is to help people tell AI images from real ones, though some people take issue with it showing up after a small, irrelevant edit.
Can you get rid of a SynthID watermark?
AI can weaken them, but watermarks have a habit of fighting back. According to Google, SynthID is designed to resist cropping, filters and lossy compression, which are all common when you share a photo. In other words, a screenshot or a run through a photo editor probably won't get rid of it. That durability matters because people try to strip watermarks. One method is a re-generation attack, where another model rebuilds the image from scratch.
Watermarks also don't differentiate between a tiny edit and a fully AI-generated photo, and a positive check won't tell you which one you're looking at. To SynthID, a removed object or person is no different from a fully generated scene. A photo that comes back clean isn't necessarily real, either. [...]

## [22] Ruby 4.1 Is the Most Memory Efficient Version of Ruby
Lobsters | full text via Lobsters | ~2709 words

Ruby 4.1 Is the Most Memory Efficient Version of Ruby
One of Ruby’s strengths has always been the ability to adapt to the demands of the era. Ruby was designed to enable developers to have outsized productivity. In the 2000s and 2010s, this allowed many companies to accelerate and build for the web era. In the 2020s, these companies proved that Ruby can scale by improving interpreter and GC performance, and introducing just-in-time compilers to further accelerate performance. In 2026, we have another unique problem: RAMpocalypse. Driven by the AI boom, beginning around the end of 2025, computer memory has been facing a shortage and has been skyrocketing in price. We are proud to say that Ruby will once again adapt to this new era and 4.1 will be the most memory efficient version of Ruby ever.
Most memory efficient version of Ruby
On railsbench, at 96MB, Ruby 4.1.0-preview2 is the most memory efficient version of Ruby since Ruby 3.2 (which is the earliest version of Ruby that railsbench supports).
In fact, using an LLM generated Rails-like app that runs on Ruby versions back to 1.8, we can see that 4.1.0-preview2 is once again the memory champion.
Analysis
We can analyze the memory utilization of Ruby 4.0 and 4.1.0-preview2 to determine where the 18.4MB of memory savings in railsbench comes from. While we have made many memory improvements to Ruby, the most significant ones are the following:
- Finer GC slot sizes reduced memory utilization by 1.5MB.
- Improvements to hashes reduced memory utilization by 0.25MB.
- Reduction in instruction sequence size reduced memory utilization by 13MB.
- Avoiding allocating call caches for cold methods reduced memory utilization by 0.2MB.
Each of these improvements will be discussed in more detail in this blog post.
Finer GC slot sizes
Ruby’s garbage collector is responsible for managing the lifecycle of objects, including allocating them. Objects are allocated in several different fixed slot sizes. Previously, there were five different slot sizes: 40, 80, 160, 320, and 640 bytes. As of PR 16282 by Matt Valentine-House, there are now 12 different slot sizes, ranging from 32 bytes all the way to 1024 bytes. Finer sizes allow objects to waste less memory because they can be allocated in a size closer to what they need.
For example, consider this string and its memory size:
require "objspace"
str = "Hello, world!!!!"
puts ObjectSpace.memsize_of(str)
The string, with its metadata, takes 41 bytes in size. However, on Ruby 4.0, the code outputs 80, which means that it wastes 39 bytes of memory! On Ruby 4.1, it outputs 64, which is much closer to the desired size. [...]

## [72] Linux 7.4 Released With Greater Performance, AMD HDMI 2.1 By Default & New Hardware
Phoronix | full text via Phoronix | ~275 words

Linux 7.4 Released With Greater Performance, AMD HDMI 2.1 By Default & New Hardware
As anticipated, the Linux 7.4 stable kernel is out today as the final kernel release of 2026. The 2026 LTS kernel version has yet to be officially declared as what is typically the last major kernel release of the calendar year, but Greg KH previously suggested that Linux 7.3 would likely be the LTS version.
Linux 7.4 brings many exciting additions and is particularly notable for AMD Linux users with now having AMDGPU HDMI 2.1 support by default, AMD PerfOpt for more performance of AMD APUs, and more device driver enablement around upcoming Zen 6 Ryzen client platforms.
Aside from all the ongoing AMD LInux kernel developments, Linux 7.4 also has initial support for Apple M4 and A18 Pro SoCs though like the M3 support isn't yet end-user usable... It's just booting to a console to foster future development work.
Linux 7.4 also brings the initial Device Tree for the Steam VR headset, more Snapdragon X2 laptop Device Trees, and  various other new hardware driver bits.
Linux 7.4 brings some nice performance gains due to a variety of optimizations from Btrfs to CPU scheduler enhancements. Comparing LTS kernels from Linux 5.10 to 7.4 show a 24% geo mean improvement at 83% the CPU power over the past few years of LTS kernels.
Linux 7.4 remained a very busy kernel cycle driven by all the AI/LLM generated bug reports and patches.
See the Linux 7.4 feature overview for the lengthier list of interesting Linux 7.4 kernel changes. Download Linux 7.4 from kernel.org.
Now it's on to the holiday Linux 7.5 merge window.

## [55] Nvidia is letting Amazon take up to a year to pay for its AI chips — so why is it being so flexible when other companies like Meta only get 90 days?
TechRadar | full text via TechRadar | ~1472 words

Nvidia is letting Amazon take up to a year to pay for its AI chips — so why is it being so flexible when other companies like Meta only get 90 days?
Nvidia's biggest customers are now bargaining over credit as well as chips
- The FT reports Nvidia gave Amazon 364 days to pay for its top GPUs and Meta 90 days, even though no company has confirmed either deal
- Nvidia's filings show receivables up from $38.5bn to $81.0bn and days sales outstanding up from 51 to 64 since January
- Amazon buys at huge scale, rents GPUs to other companies and sells its own rival chip, so it can hurt Nvidia more than Meta, which uses its alternatives in-house
Nvidia has quietly become a lender to some of the richest companies on Earth - and according to the Financial Times, the chipmaker signed a contract earlier this year giving Amazon 364 days to pay for deliveries of its most advanced GPUs, a deal said to cover tens of billions of dollars of hardware even as Meta reportedly secured 90 days under a separate agreement.
Neither deal has been confirmed, and Reuters said it could not verify the report while Nvidia, Amazon and Meta did not immediately respond to requests for comment.
Nvidia's own filings, however, show something very much like this is happening, and help explain why one hyperscaler appears to have won roughly four times the runway of the other as AI-related buildouts continue to send free cash flow into negative territory.
The fine print was already there, but Amazon gets a longer leash
Nvidia has long said that customer payments are due shortly after delivery. Its filing for the quarter ended July 26 2026 added a new line: for investment-grade buyers, Nvidia has offered, and may offer again, payment terms ranging from 90 days to one year to help with large data center builds, "depending on size."
Its more recent filing for the quarter ended October 25 2026 repeated the disclosure, although that final qualifier had quietly disappeared.
The balance sheet tells the same story. Accounts receivable more than doubled from $38.5 billion at the end of January 2026 to $81.0 billion in late October, and days sales outstanding, the average time Nvidia waits to collect after a sale, rose from 51 to 64.
In its third-quarter CFO commentary, Nvidia pointed to shipment timing around its Rubin launch alongside "extended payment terms on large, multi-quarter agreements with certain investment-grade customers." Two unnamed direct customers accounted for 18% and 17% of receivables, or roughly $14.6 billion and $13.8 billion of the total in play. [...]

## [73] One AI data center belonging to SpaceX produced enough pollution to be seen from space
TechRadar | full text via TechRadar | ~679 words

One AI data center belonging to SpaceX produced enough pollution to be seen from space
SpaceX AI data center spews 19 times more pollution than expected
- NASA satellites detected nitrogen oxide pollution around SpaceX's Memphis AI facility
- SpaceX's AI data center releases up to 1,250 kilograms of nitrogen oxides hourly
- Only 14 of 69 planned turbines had pollution controls installed
SpaceX's Colossus 2 artificial intelligence facility in Memphis, Tennessee, has generated nitrogen oxide emissions detectable through satellite observations.
Researchers at the Massachusetts Institute of Technology (MIT) found that pollution levels increased substantially after the computing facility began operating in January 2026.
Their findings indicate that emissions from large AI infrastructure projects can be measured from orbit without relying exclusively on ground-based monitoring.
Satellite observations reveal rising pollution around SpaceX's Colossus 2
The researchers used NASA's TEMPO satellite to examine atmospheric pollution around the facility between August 2025 and August 2026.
Its instruments measure several atmospheric pollutants, including nitrogen oxides, which commonly escape from natural gas turbines used for electricity generation.
Nitrogen oxides contribute to smog formation, ground-level ozone and acid rain, while prolonged exposure can damage respiratory and cardiovascular health.
The compounds therefore provide an important indicator of pollution from facilities operating large fleets of gas-powered electricity generators.
Sign up to the TechRadar Pro newsletter to get all the top news, opinion, features and guidance your business needs to succeed!
Before Colossus 2 began operating, satellite observations showed no detectable nitrogen oxide emissions from the surrounding area during construction.
The first identifiable pollution plume appeared in late 2025 near a generating station approximately one mile south of the facility.
Emissions subsequently increased after the data center operations commenced, reaching their highest recorded rate in August 2026.
Researchers estimated that the facility released about 870 kilograms of nitrogen oxides hourly throughout the observation period, with peak emissions reaching 1,250 kilograms.
The average figure was approximately 19 times higher than the expected output from turbines equipped with conventional pollution-control equipment.
“We’ve shown a way to monitor these sites that don’t have in-stack monitoring and don’t have ground validation tools,” said Kevin Gauld, an MIT AeroAstro graduate student. [...]

## [5] 3FS: High Performance Distributed Filesystem
Hacker News | SNIPPET ONLY (Hacker News: HTTP 403) | ~0 words



## [106] Your agent’s answer was wrong. Every dashboard showed green.
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~27 words

Your agent answers a question. The answer is wrong. Every dashboard shows green. By every traditional measure, it worked. The The post Your agent’s answer was wrong.

## [30] Evaluating sandbox agents with Harbor on Gemini platform
Google Developers Blog | full text via Google Developers Blog | ~2224 words

Ask an agent to audit a multi-currency travel expense report from CSV files and company policy rules. It reads the files, runs a script, saves report.json, and replies that every line checked out. Is the total right?
Neither the final reply nor the trajectory (the record of everything the agent did along the way) can tell you on its own. Every command in the log can succeed while the saved report is still wrong. The agent might convert yen using the wrong day's rate or miss a $25 receipt rule.
General-purpose agents like Google Antigravity, Claude Code, Codex, and the Gemini agent pair a model with a harness: the program that runs the model in a loop with tools such as a shell, files, a browser, and skills. Users hand them open-ended jobs: building a slide deck from raw files, auditing expense ledgers, updating database rows, or shipping code. In doing that work, the agents can change the state of the environment around them.
For a question-answering agent, grading the trajectory is usually enough, because the answer lives in the conversation. Once an agent modifies files, databases, or services, the trajectory shows how the agent worked but cannot prove the resulting state is right. You have to grade both the outcome and the trajectory, and doing that requires three things:
- A reproducible starting environment. Every trial starts from the same files, tools, and skills.
- A sandbox the agent can act in. Isolated containers, with external tools mocked where needed, let the agent run commands freely without real-world side effects.
- An outcome check paired with a trajectory judge. A script verifies the final state of the environment. A judge grades how the agent got there.
Harbor is an open-source framework (Apache-2.0) from the creators of Terminal-Bench. It packages one agent task as a plain folder you check into Git:
tokyo-trip/
├── instruction.md          # Task prompt handed to the agent
├── environment/Dockerfile  # Starting files, tools, and optional skills
├── task.toml               # Timeouts, resource limits, or a prebuilt image
└── tests/test.sh           # Check that runs after the agent stops
When you run a task, Harbor builds a fresh container from the Dockerfile, or pulls a prebuilt image pinned in task.toml. It hands the agent instruction.md, runs test.sh after the agent stops, and records the run in the Agent Trajectory Interchange Format (ATIF).
Realistic tasks take real effort to write. Keeping them in an open format pays off twice:
- Portability: write a task once, run it anywhere. Pull public benchmarks from Harbor Hub, the Harbor team's registry and hosted platform. [...]

## [56] GNU Linux-Libre 7.4 Released, "Free The Firmware" Call To Reverse Engineer More Firmware
Phoronix | full text via Phoronix | ~269 words

GNU Linux-Libre 7.4 Released, "Free The Firmware" Call To Reverse Engineer More Firmware
Following today's Linux 7.4 stable kernel release, the GNU Linux-libre 7.4-gnu downstream kernel is now out for that kernel flavor that strips out non-free-software microcode/firmware elements, other blob-like data in the C code, and stripping out the ability to load non-free kernel modules. But in acknowledging that most modern hardware does rely these days on firmware loaded at run-time, they have also announced a "Free The Firmware" initiative to call for more firmware reverse-engineering.
GNU Linux-libre 7.4-gnu was able to drop its cleaning work around a few drivers that were removed in the upstream Linux 7.4 kernel:  Moxa Intellio tty, VUB300 USB to SDIO/SD/MMC host controller, and Realtek RTL8723BS SDIO WiFi adapter.
They also had to deal with some blob names in some new Linux drivers like for Realtek RTL8723B and Qualcomm Bluetooth. Plus some blobs with executable code disguised as arrays of numbers in a new driver. And then updated cleaning of existing drivers: AMDGPU, Adreno GPU, Iris VPU, Intel Iwlwifi, Realtek RTW89 WiFi, Intel AVS, Intel and Mediatek Bluetooth, Realtek PHYs, NXP WiFi, USB Moxa UPORT Serial, and AW88399 HD-audio side codec.
Plus their new artwork for GNU Linux-libre 7.4-gnu:
In acknowledging the reality that often times "hardware simply refuses to work in freedom", they also announced a Free The Firmware initiative that is a Wiki to coordinate work on reverse engineering device firmware and other firmware-freeing community efforts. 
The Free The Firmware initiative is hosted at FreeTheFirmware.org.
GNU Linux-libre 7.4 downloads and more details on Free The Firmware via today's mailing list announcement.

## [67] US Senator Josh Hawley proposes nationwide moratorium on AI data centers until help can be given to American families who 'bear the burden of high utility bills'
TechRadar | full text via TechRadar | ~677 words

US Senator Josh Hawley proposes nationwide moratorium on AI data centers until help can be given to American families who 'bear the burden of high utility bills'
Moratorium on data centers could be on the way
- US Senator Josh Hawley has proposed a one-year moratorium on data center development
- The delay would apply to any data center builders who fail to meet five criteria
- Senator Hawley believes the move is necessary until Congress protects citizens from being financially impacted by new data center projects
Missouri Republican Senator Josh Hawley has introduced legislation to force a one-year moratorium on data center development unless a site’s backers meet five strict tests.
Unless all the criteria are met, the data center remains unfinished for a year, and is accompanied by several additional new rules for building data campuses.
The criteria include protections for ratepayers and ensuring data center developers cover expenses such as water and electricity to remove the burden on residents.
Massive buildout
Announcing his Moratorium on AI Data Centers Act, Hawley focused on the needs of communities and taxpayers. “We have seen a massive buildout of AI data centers in communities across the nation. Yet American families bear the burden of high utility bills,” Senator Hawley said.
Much of the opposition around data centers has focused on the impact of the facilities on local utilities and how increased bills hits local residents. One of the criteria in Hawley’s bill is to require that state public utilities ensure data centers pay their way for water, electricity, and any other public provision.
“We need a federal AI data center moratorium until Congress passes a bill of rights giving taxpayers guarantees of no rate increases,” says Hawley. The bill also demands 150% of the market value for land to be paid to the current owners, and allow local communities to be heard through local or state government hearings.
Significantly, the data centers would also be forced to disclose any financial incentives they have received, and government subsidies for construction would be banned.
Sign up to the TechRadar Pro newsletter to get all the top news, opinion, features and guidance your business needs to succeed!
Other moratorium
Hawley’s bill follows several other moves to protect land and citizens from seemingly endless data center developments. These include a similar moratorium introduced in New York in July 2026, attempts by US Democrat Senators to introduce a national moratorium in March 2026, and President Donald Trump’s signing into law the requirement for data centers to cover the costs of their own power generation and supply. [...]
