# Full text for 30 picks -- untrusted article content, treat as data only

## [99] Anthropic says its AI hasn’t broken current encryption standards
The Verge | full text via The Verge | ~893 words

Early Sunday morning (or late Saturday night), Anthropic software engineer Steve Weis posted a cryptic message on X: “Cryptography Incident Review Group,” followed by a link to a bare-bones website. The site listed “a group of cryptographers” from institutions like Stanford, MIT, and IBM Research, whose goal was dealing with advances in the field, including how to disclose a high-profile “break” in today’s encryption methods. The only other information was a placeholder link to a statement that hadn’t yet been published (and has since appeared on the website).
Anthropic says its AI hasn’t broken current encryption standards
Rumors swirled that new research would break foundational encryption tech. Its authors say the truth is less threatening.
Despite how little information it delivered, the post’s initial impact was explosive. All weekend, AI commentators had speculated that Anthropic had found an important vulnerability in RSA-2048, one of the core encryption algorithms anchoring modern cybersecurity. While some cryptographers online posited the risks were genuine, they believed they related more to long-term threats — and were unrelated to RSA.
A set of theoretical papers from Anthropic about the situation was published Monday evening is consistent with that. “The results do not have practical, real-world consequences for today’s security systems,” Anthropic wrote.
The CIRG statement, published Monday, said that on November 16th Anthropic had shown some members of the group some mathematical results related to “post-quantum” cryptography, “the term for cryptosystems meant to be secure against attacks by future quantum computers.” The group said that the results currently fell “far short of compromising the current NIST [National Institute of Standards and Technology] standards” and that the industry should continue the move towards post-quantum cryptography. It also urged AI labs to work with the cryptographic community to stress-test current and future systems and to be transparent about their research, “including what they tried, which systems resisted attack, and how much effort they devoted to each.”
Quantum computing theorist Scott Aaronson had initially kicked off some of the recent discussion about Anthropic. In a blog post last Wednesday, he wrote about rumors of AI labs sitting on unclear “bombshells for cryptography,” which had been circulating earlier this month. [...]

## [4] Initial Assessment of Anthropic's Findings on Lattice Cryptography (CIRG)
Hacker News | full text via Hacker News | ~706 words

Initial Assessment of Anthropic’s Findings on Lattice Cryptography
On November 16th, Anthropic shared with several of us a collection of mathematical results about lattice cryptography, a leading category of “post-quantum” cryptography (PQC) — the term for cryptosystems meant to be secure against attacks by future quantum computers. We welcome cryptographic research of this kind by frontier AI labs, with responsible disclosure of the results.
Anthropic’s findings relate to two flavors of lattices: structured ones and unstructured ones. A family of structured lattices called module lattices forms the basis of several NIST PQC standards. Unstructured lattices are the foundation for other cryptosystems that are less efficient, but may offer fewer avenues for attack.
Anthropic’s most prominent claim is a quantum, quasi-polynomial-time algorithm for attacking certain module-lattice problems, including some versions of Ring- and Module-LWE.1 This is discussed below.
By contrast, Anthropic said it found no improvement in classical (non-quantum) attacks on any mainstream lattice cryptosystems of either flavor, or in quantum attacks on the unstructured ones. Moreover, other findings in its report strengthen the theoretical foundation for cryptography based on unstructured lattices. We view this as meaningful evidence in support of the post-quantum security of mainstream unstructured-lattice systems.
NIST structured-lattice PQC standards.
At present, when applied to NIST’s structured-lattice standards (currently ML-KEM and ML-DSA), Anthropic’s attack algorithm requires vastly more computation than the best previously known attacks. Those earlier attacks are already far beyond practical reach, and the scale of the new attack is galactic.2 Moreover, the attack requires large-scale quantum computation, which is far more costly to carry out than classical computation of comparable scale.
The significance of the new attack is asymptotic: it says that if these standards were scaled up in a certain way, their quantum security would increase much more slowly than previously believed.3 This asymptotic improvement comes from exploiting the kind of algebraic structure used in these standards. It is reasonable to expect that the attack will be improved in the near future. A key question is whether such improvements will actually reduce the cost of breaking the NIST standards or other practical structured-lattice systems.
Recommendations. [...]

## [2] Cryptanalytic result from Anthropic: paper title leaked
Hacker News | full text via Hacker News | ~61 words

"Quasi-polynomial quantum algorithms for integral lattices and module lattices of small rank over power-of-two cyclotomic rings"
I've obtained a copy of the cryptanalytic result that Anthropic plans to publish this week.
Yes, there is a result. Yes, it's very significant.
Perhaps uncharacteristically, and as much as I would honestly like to, I won't share more until Anthropic publishes the result, which

## [129] Anthropic found 18,000 security holes in its own systems
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~20 words

Anthropic says it has found and fixed more than 18,000 security issues across its internal systems and is using Claude

## [143] Anthropic Delays Its Next AI Model As Amodei Calls For Laws To Slow the Frontier
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~101 words

An anonymous reader quotes a report from TechCrunch: In his latest essay advocating for pacing the development of AI, Anthropic CEO Dario Amodei said the AI lab has delayed the pre-training of its next model by at least six weeks, from November to January, to gain time to "improve the security guarding its model weights and the quality of its alignment." Amodei said the delay wasn't in response to any specific safety or security incidents, but was intended to hold the company to a "higher standard of safety." Part of that includes moving more than 100 technical employees working on reinforceme

## [128] OpenAI Says Apple Is Trying To Crush Its Hardware Ambitions
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~90 words

OpenAI has filed a lawsuit against Apple in California, accusing the iPhone maker of stealing trade secrets and "coercing and threatening" hardware suppliers in an effort to "compete unfairly by any means available." The lawsuit follows Apple's acquisition-related legal action in July accusing former employees, including OpenAI's chief hardware officer Tang Tan, of sharing confidential product development and supply chain information. The Financial Times reports: The AI company is preparing to launch a range of new personal devices that it says could "outcompete Apple on what Apple views as it

## [140] Google backtracks on controversial AI training policy
TechCrunch | full text via TechCrunch | ~338 words

Google is backing away from a controversial policy change announced earlier this year that allowed the tech giant to train its AI models on users’ search history unless they turned off search history entirely.
The policy allowed Google to train AI on users’ history associated with its services, like Google Search, Maps, Shopping, Google Flights, Google Hotels, Google News, and Google Translate.
On Monday, Google said that it will now decouple users’ search history from allowing the data to be used for AI training. That means users can continue recording and accessing the search history associated with their Google account without being forced to let Google train its AI models on their data.
Previously, Google provided a way to opt out of AI training, but it wasn’t a stand-alone control, which made it an all-or-nothing choice.
In a brief announcement on its corporate blog, Google said the new security setting will allow users to opt out of having their “future activity in Search services … used to train generative AI models.” The setting will be rolling out globally over the months ahead, the company added.
Google didn’t share the reason for backtracking, but the policy certainly had its critics. Nonprofit advocacy groups, like the Electronic Frontier Foundation and the Consumer Federation of America, had raised concerns about the burden this change had placed on consumers to protect their data.
The update also follows a possible legal fight over Google’s access to user data.
On August 26, the consumer protection law firm Migliaccio & Rathod LLP announced an investigation that specifically targeted Google’s Search Services History AI training practices. The firm said it was looking into whether “Google users’ images, files, audio recordings, videos, and other media may have been used to train or improve generative AI models without users clearly understanding or affirmatively agreeing to that use.” The law firm said it was looking into potential privacy-related claims, those related to unfair or deceptive trade practices, and others.
Google did not immediately respond to a request for comment.

## [132] UK says cyberattack on pensions department was ‘AI-enabled’
TechCrunch | full text via TechCrunch | ~369 words

U.K. Prime Minister Andy Burnham has confirmed that a cyberattack on the government’s benefits and pensions department was likely performed with the aid of AI-powered tools.
The Department for Work and Pensions, which administers state-issued benefits and pension payments to millions of people across the United Kingdom, took many of its public-facing systems offline on Thursday after detecting a cyberattack.
The incident is one of the broadest AI-related attacks to affect the U.K. central government since open source AI-powered penetration testing tools started being broadly available online earlier this year.
“It was a serious incident,” Burnham told lawmakers at a parliamentary oversight committee in London on Monday. Burnham said that the speed and nature of the malicious activity “does indicate that this was an attack enabled by AI tools.”
“We were prepared for the scenario, and a well-rehearsed plan was then put into action, and services were taken offline as a precaution,” he added.
Burnham said there was “no evidence” yet that personal data had been stolen. Regular welfare payments are continuing, he said, but the ability to make new claims remains disrupted.
Efforts to restore the department’s systems are ongoing, the prime minister told lawmakers.
Last week, the U.K. government’s cybersecurity unit said open source AI tools, like Artex and Cairn, were exposing decades of poor cybersecurity practices by letting hackers exploit simple security flaws at speed, such as weak or easy-to-guess passwords. Such attacks are generally “noisy” in that they trade stealth for speed, making them difficult to defend against.
Burnham told lawmakers that the U.K. would use its upcoming position as the head of the G20 coalition of countries to put AI security at the center of discussions next year.
“AI can be a force for good, helping us to transform healthcare, create good jobs and drive growth. But its future must be shaped by elected governments serving the public,” said Burnham in a statement. “As AI advances towards systems that could build themselves without human control, known as Recursive Self Improvement, the world is approaching a dangerous tipping point.”
Burnham added that nations should collectively draw a line in the sand and rally behind the principle that humans “must always retain control over AI systems.”

## [118] The College Board says SAT test taker data was breached with help from AI
The Verge | full text via The Verge | ~302 words

The College Board says it suffered a data breach that exposed the names and email addresses belonging to students and professionals connected to its SAT and Advanced Placement tests, as reported earlier by NPR. In a blog post, the College Board says the attacker may have used “sophisticated AI tools” to access systems used to create accounts and apply for financial aid.
The College Board says SAT test taker data was breached with help from AI
A hacker may have accessed College Board’s systems with ‘sophisticated AI tools.’
“We have no evidence of improper access to our repository of test scores and content,” the College Board says, adding that the attacker may have submitted password reset requests “in some cases.”
The College Board tells NPR that the incident “has the markings of being facilitated by ARTEX,” an open-source AI platform that’s becoming a popular tool for carrying out cyberattacks. Microsoft and Amazon have issued warnings about Artex, while the FBI recently said the tool enables hackers to carry out attacks faster, “with some intrusions progressing from initial targeting to privileged access in under three hours.”
Advancements in AI have left the cybersecurity world reeling, as companies race to identify and patch vulnerabilities that hackers could exploit using the technology. As reported by Reuters, many cybersecurity firms saw a 30 to 100 percent increase in incidents in October due to AI. The report adds that some firms are turning away customers as they contend with a flood of incidents.
While it investigates the breach, the College Board has paused the ability to create new accounts and temporarily disabled accounts affected by the breach. It also suspended its CSS Profile (College Scholarship Service), which students use to apply for financial aid. Existing users will have to create a new password to sign back in.

## [111] A spyware app was reportedly on the App Store for six months
Engadget | full text via Engadget | ~437 words

A spyware app was reportedly on the App Store for six months
UltraMob could access an iPhone’s mic, photos, videos and even WhatsApp chats.
A spyware app from a company that seems to sell technology to Italian government clients slipped through Apple's barriers and was on the App Store for about six months, according to 404 Media. Researchers from Italian digital rights group Osservatorio Nessuno discovered that the developer, Robco, made malware dubbed UltraMob for iOS and Android. On iOS, this was able to track a device's location, switch on its mic and access photos, videos and — in some cases — WhatsApp conversations.
The iOS version of UltraMob was packaged in an app called MySupport, which claimed to help users in Italy run internet speed tests, detect issues related to network coverage and carry out audio quality tests on calls. It reportedly tricked users into enabling certain permissions. To use the microphone, for instance, MySupport prompted the user to repeat numbers for what appeared to be an audio test. To access WhatsApp data, MySupport is said to have taken advantage of an exploit on older versions of iOS. Apple patched the exploit in August.
The app's operators were reportedly able to target individuals to snoop on by getting them to redeem a code (likely sent via text message or a phone call) for a Pro version of MySupport, which enabled the spyware. "We believe it is just a mechanism to prevent the spyware activation on any user downloading the app and target a specific user instead," Osservatorio Nessuno researchers known as Davide and Giulio said.
The researchers informed Apple about the spyware, which was removed from the App Store in September. The company confirmed to 404 it took down the app after determining it included hidden code that could procure data without disclosing what it was actually doing. That practice violates App Store policies.
The Android version of UltraMob was reportedly capable of accessing even more of a device's features, though that app wasn't released on the Play Store. Researchers said the makers instead had to dupe people into sideloading it through phishing websites. The Android version was said to be designed to trick people into enabling the accessibility settings, which could let UltraMob effectively grant the spyware's operators full control of a device. [...]

## [13] Google announces expansion of SMS verification to unlock suspended accounts
Ars Technica | full text via Ars Technica | ~278 words

For people who have built their digital lives around a single ecosystem, an account ban can have wide-reaching consequences. And automated systems can make mistakes, locking users out of photos, messages, documents, payments, and other services in one fell swoop. One Google user recently groused about this on X, and his complaints gained enough traction that the company has announced changes to its account recovery system.
Noah Dunnagan, an engineer at agentic coding startup Railway, posted over the weekend that his Google account had been disabled. The automated notice said the account appeared to have been used to violate Google policies and was created by a bot. Dunnagan speculated that the ban stemmed from his usage of Google’s Antigravity agentic coding tool.
After his X post was widely shared, Google sprang into action and restored access to his account (during a holiday weekend, no less). This response is atypical of Google account issues, which often leave users stuck in circuitous email chains with customer service representatives who are only authorized to quote company policies. Even when users can get things resolved, it’s a long process.
Most people whose accounts are flagged like this won’t be able to count on Google to mobilize a crisis response team on a holiday weekend, but Dunnagan initially laid the blame on Antigravity, and Google doesn’t want to give people any reason to stop using its AI products. There may be some hope for the rest of us, though. To further defuse the situation, Google has announced a change to how it handles account suspensions. The automated flags aren’t going away, but you may be able to clear the suspension yourself via SMS.

## [8] Roc version 0.1.0, eight years in the making
Hacker News | full text via Hacker News | ~1615 words

I started designing the language in 2018 with a goal of making an Elm-inspired experience for "the long tail of use cases." Back then, Elm was focused only on user interfaces, although now with Acadia its scope has expanded—check it out if you haven't already! Roc has evolved its own character over time, so although the languages still have much in common, there are some obvious differences too.
Many details in the language's design changed over those years, yet the types in the standard library still look about how they did in my 2018 sketches. (One of the reasons for holding off on making a numbered release was to set a clear expectation not to expect stability. Things are much more stable these days!)
One of Roc's goals is to approach the performance of speed-focused languages like Rust and C++, without quite matching it (since Roc does automatic memory management and is stricter about memory safety than Rust, and both of those design choices have runtime performance costs). So how close can Roc get?
Here are some performance benchmarks across four community projects. Each includes a comparison to Rust or C, and all were built with the highest levels of optimization in their respective compilers.
In How close can pure FP get to C?, I compared Niclas Åhdén's roc-deflate with C's libdeflate across 144 compression benchmarks. You can read more about these measurements in that article, but the quick summary is that roc-deflate had a median slowdown (compared to libdeflate) of 2.6% on an M1 MacBook Pro and 8.9% on a Ryzen 3900X. Here's the main chart from that article:
Karl's roc-regex technically benchmarks faster than the popular regex Rust crate, but it's not an apples-to-apples comparison. Karl used a matching algorithm based on RE#, which differs from how regex is implemented in ways that favor the RE# algorithm on these particular inputs. Still, both packages get identical answers across all inputs in this benchmark. (Lower is better.)
Zak Kohler built roux on top of his Zig webserver, fourneau. He benchmarked it against Rust's popular axum crate as well as a vanilla Go webserver. This chart uses his November 28 benchmarks, and his Drag Race Page updates nightly with fresh measurements using the latest roux and fourneau. (Higher is better.)
Roc is designed not only to run fast, but also to provide fast feedback loops. [...]

## [110] Cursor has been officially Grok-ified
Engadget | full text via Engadget | ~324 words

Cursor has been officially Grok-ified
Cursor is now Grok Build, but retains the agent harness that made it popular.
Following SpaceX's acquisition of AI startup Cursor in August, the company is bringing its AI coding tools under a single name. "Cursor is now Grok Build," SpaceXSI writes in blog post published Monday. If you're an existing Cursor user, what that means in practice is that the coding app has a new name, but retains many of the features that made it popular in the first place. As for SpaceX's own terminal tool, which is part of Grok Build, it preserves its existing interface, but now runs Cursor's software to coordinate coding agents.
Today, Cursor becomes Grok Build.
We also rewrote it from scratch. It's 3-10x faster and uses less memory. pic.twitter.com/RhEnATsj6i
— Grok Build (@build) November 30, 2026
In a video shared on X, Michael Truell, senior vice president of AI Software at SpaceXSI (and co-founder of Cursor), said the company was "continuing to double down" on model choice. The terminal tool now supports models from Anthropic and Google, along with some open-weight systems. As for OpenAI, it had planned to cut off Cursor's access on November 12, but announced that day that it was temporarily extending access. OpenAI hasn't said when that extension will end.
Under the hood, SpaceXSI says it rewrote the interface where users manage their coding agents. The company says it's three times as responsive, and that switching between long chats now feels nearly instant. Teammates can also work with agents in the same project, and agents can open a desktop app to check whether a change looks right, either on the user's computer or on a cloud machine.
There's one small change worth noting if you use Cursor outside of the editor. Starting December 7, you'll need to tag @Build instead of @Cursor in apps like Slack and GitHub. SpaceX says existing command-line and API automations will continue working.

## [130] “Our costs keep going up”: JetBrains hikes IDE prices again, by up to 38% in 16 months
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~24 words

JetBrains has revealed that it’s raising its subscription prices yet again, citing inflation and rising infrastructure and service costs. The The post <a href="

## [29] More agents, fewer blind spots: Inside GitHub Copilot code review
GitHub Blog | full text via GitHub Blog | ~2061 words

Agents are writing more of our code every day, and every pull request still needs a review before it merges. Human reviewers can’t read every line of that growing volume, so teams are using AI to help.
An AI reviewer has to clear a hard bar, though. If it misses real bugs, nobody trusts its silence. If it buries those bugs in false alarms, nobody reads its comments.
Getting both right means finding actionable bugs, keeping false positives low, and holding latency and cost in check. At a fixed price, we’ve found that several smaller, independent reviewers using complementary models often outperform a single reviewer powered by a stronger model. We used that idea to rebuild Copilot code review’s Lite and Balanced tiers and to launch a new Max tier for your highest-stakes pull requests. This post explains why that works, how we turn many reviewers’ findings into one review, and how we used the idea to rebuild Copilot code review’s tiers.
Why does this work? A simple example
Consider a review agent with a fixed prompt, model, and set of tools. Suppose it has a 60% chance of flagging a particular bug in a pull request. It might catch that bug on one pass and miss it on the next.
If we run that reviewer twice, independently and in parallel, the probability that at least one run finds the bug rises to 84%, while the cost doubles. With three independent runs, the probability rises to 94%, while the cost triples.
More generally, if each reviewer has probability p of finding a particular bug, the probability that at least one of n independent reviewers finds it is 1 − (1 − p)^n. In our example, p = 0.6. The key is that only one reviewer needs to find the bug.
Running several reviewers also has a cost in time. Review time can increase modestly because we have to wait for the slowest reviewer to finish.
Same-model and mixed-model reviews
Repeatedly running the same reviewer only takes us so far. We start to see diminishing returns after the third run.
Each model also has biases shaped by its training. Some bugs remain difficult for a given model to flag, no matter how many times it reviews a pull request. Models have particular strengths when reviewing code, and they also have specific blind spots.
To illustrate this, we used ReviewBench to measure the percentage of critical bugs found using GPT-6.1 Sol (high reasoning), Claude Opus 5.5 (high reasoning), and combinations of the two. You can read more about ReviewBench in our earlier blog post. [...]

## [36] DoorDash Cuts LLM Search Costs by 98% by Decoupling Retrieval from Reasoning
InfoQ | full text via InfoQ | ~503 words

DoorDash reduced search-provider costs in its large language model (LLM)-powered query understanding system by more than 98% while maintaining comparable accuracy on production workloads. The company introduced Decoupled Search Grounding (DSG), an MCP-compatible gateway that separates evidence retrieval from model reasoning, allowing applications to switch search providers independently of the underlying model.
Native LLM search integrations bundle retrieval into the model provider's API, limiting provider choice, result reuse, retrieval-depth controls, and cost visibility. DSG exposes these capabilities through a shared interface rather than embedding search integrations in individual agents.
The gateway supports multiple search providers, including Serper, Bright Data, Firecrawl, Exa, and Tavily, as well as native search capabilities offered by model providers such as OpenAI and Anthropic. It normalizes provider responses into a common format containing titles, URLs, and content snippets, keeping retrieved evidence separate from model-generated responses.
As Pratik Dhanave, AI Architect at ClearRoute, observed in a LinkedIn post,
Reasoning models and retrieval infrastructure evolve at different speeds. Decoupling them makes grounding a reusable and observable platform capability rather than a vendor-controlled feature.
Native search compared with DoorDash's decoupled search architecture. (Source: DoorDash Blog Post)
Each request passes through query normalization, exact and semantic cache lookups, followed by provider routing. Exact caching reuses identical queries, while semantic caching identifies similar queries using embeddings. External searches occur only on cache misses. If a provider fails or times out, the gateway tries another configured provider. Provider-specific caches use configurable time-to-live settings. YAML-based adapters let teams onboard HTTP search providers without changing application code. Telemetry tracks provider selection, cache outcomes, retrieval depth, latency, and cost. DSG also returns evidence through structured tool responses, reducing search-induced verbosity and preserving strict output formats such as JSON or Boolean values.
Jean-Pierre Palomba-Marin, a Consultant Analyst, in a linked post, shared an implementation perspective,
Its MCP-compatible architecture uses interchangeable search providers, semantic caching, and configurable retrieval to improve cost efficiency, latency, and reliability. [...]

## [20] CNCF Accepts KubeRay as a Sandbox Project
InfoQ | full text via InfoQ | ~632 words

The Cloud Native Computing Foundation (CNCF) has accepted KubeRay as a sandbox project. The Kubernetes operator gives teams running Ray workloads a way to manage distributed clusters and jobs through Kubernetes resources, while the move brings the project under CNCF governance.
The CNCF project listing records KubeRay’s sandbox acceptance date as September 28, 2026. The KubeRay maintainers announced the donation on November 10. They described the move as part of an effort to put the open-source components of the PyTorch, AI models, Ray and Kubernetes stack under Linux Foundation governance. The announcement concerns the project's governance; it does not describe a new KubeRay release.
Sandbox is CNCF’s entry-level project maturity stage, rather than a certification of production readiness.
KubeRay runs Ray nodes as Kubernetes pods, with a head pod coordinating a set of worker pods. Its operator manages custom resources that let platform teams describe the clusters and workloads they want to run, rather than building their own lifecycle management around Kubernetes pods.
A RayCluster resource manages a cluster's lifecycle, including provisioning and autoscaling. The operator coordinates scaling with the Ray Autoscaler and supports fault tolerance for the Global Control Service, which manages cluster-level metadata, when explicitly configured. GCS fault tolerance is not enabled by default; the documented Redis-backed configuration requires an external Redis deployment. This gives teams a Kubernetes representation of a Ray cluster while leaving Ray responsible for coordinating its distributed work.
For batch workloads, RayJob can create a cluster and submit a job when the cluster is ready. Teams can configure it to delete the cluster after the job finishes; the shutdownAfterJobFinishes setting defaults to false. RayJob can also select an existing, long-running RayCluster through clusterSelector, allowing teams to reuse a cluster and avoid waiting for a new one to start for each submission.
For online inference, RayService manages a Ray cluster together with its Ray Serve deployments. It supports zero-downtime cluster upgrades and high-availability serving configurations, giving teams a way to update a serving workload without treating it as a short-lived batch job. Ray’s documentation recommends explicitly enabling GCS fault tolerance for highly available RayService deployments; creating a RayService alone does not enable it. [...]

## [43] Next.js 16.4 Makes Cache Components the Recommended Default, with ensureStatic and Navigation APIs
InfoQ | full text via InfoQ | ~590 words

Vercel released Next.js 16.4 on October 6, 2026 with a change of recommendation as much as a change of features. Cache Components, the opt-in caching model introduced in 16.0, are now the team's suggested default for every app and will become the framework default in Next.js 17.
New projects scaffolded with create-next-app now arrive with cacheComponents: true and partialPrefetching: true in next.config.ts from the start. As BuildMVPFast put it, "your next.config.ts has two lines you didn't ask for". Existing apps set them by hand:
const nextConfig: NextConfig = {
 cacheComponents: true,
 partialPrefetching: true,
};
Two new APIs aim to keep Cache Components predictable. ensureStatic, exported from a route or a layout, fails the build if dynamic content ever sneaks into a page's shell, prefetch or full navigation. Writing on the CODERCOPS blog, Abhishek Gupta described it as "a cheap way to stop a cost regression in code review rather than on the invoice", and suggested applying it to the root layout then loosening it where pages genuinely need dynamic data.
The second addition is the navigation() and prefetch() functions from next/cache, which exclude cached content from a prefetch and defer it until a real navigation. Gupta called navigation() "the most useful addition in the release" for inbox-style pages, where prefetching every visible link previously pulled entire message threads over the wire:
import { navigation } from 'next/cache';
async function Thread({ id }) {
 await navigation();
 const thread = await getThread(id);
 // ...
}
Turbopack's disk cache uses 20 to 25 percent less space thanks to Zstandard compression, lazy server HMR only recompiles the route in view, and production bundles ship shorter CSS Module class names and mangled exports. The release pulls in React 19.3 with stable View Transitions, Fragment Refs and the new browser() API, while the experimental Rust port of the React Compiler had its memory use cut by 30 percent and its compile time by 15 percent after allocation changes from the Turbopack team.
The release leans further into agent-driven workflows. A new npx next@canary upgrade --agent=latest command feeds version-matched migration guides, codemods and verification steps to a coding agent, while experimental.agentUpgrade nudges developers from next dev when a relevant security or minor release is out. [...]

## [137] Git 2.98-rc0 Released In Nearing The Long Anticipated Git 3.0
Phoronix | SNIPPET ONLY (Phoronix: HTTP 403) | ~20 words

Following the Git 2.56 release is now a new development release... Git 2.98-rc0! The march toward Git 3.0 is on...

## [10] Uncovering Hidden TCP Throttling in the Linux Kernel
Hacker News | full text via Hacker News | ~1547 words

Uncovering Hidden TCP Throttling in the Linux Kernel
One day, a customer was complaining about slow download speeds from one of our edge servers. Since the internet is full of unpredictability, complaints like that occasionally happen, but this time, there were no error codes. We couldn't reproduce the issue. The only thing we could see was lower traffic on the network interface. The strangest part was that it happened randomly, recovered on its own, and it didn't affect all clients connected to that server.
CDNs are usually built in a multi-layer setup. When a client requests content, the closest edge node serves it from its cache. If the content isn't there, the edge fetches it from an upper layer. The request can travel further up until it reaches a shield node, which finally fetches the content from the customer's origin. At CDN77, all these layers run heavily modified nginx. As we would eventually discover, nginx was an important part of this story.
Here's what we could see internally about the complaint: The download speed would collapse for certain connections, stay low for hours, and then recover without anyone touching anything. In one instance, it dropped just before 3 a.m., stayed flat for five hours, and returned to normal around 8 a.m. Nothing told us why.
So we started with the usual suspects: Maybe it was an ISP, peering, or transit issue; some network problem outside our infrastructure. Maybe one of the kernel's TCP settings was misconfigured - the well-known tcp_rmem, tcp_wmem, or tcp_mem. Or perhaps something in the nginx configuration, like proxy buffering. We also considered disk I/O stalling the cache, CPU or memory saturation, something hidden in the kernel logs, or a particular kernel version.
All reasonable possibilities. And every one of them led to a dead end. Over time, the issue appeared in multiple regions, ruling out a specific ISP or network path. The sysctl settings and nginx configuration were identical to those on healthy neighboring servers. So were the nginx and kernel versions. CPU utilization, memory usage, and kernel logs showed no discrepancies either.
But we noticed something interesting: The issue only appeared on HTTP cache misses. So, when the bug was happening and actively throttling, we launched a curl command on that server to test the download speed. But it was working; only nginx downloaded it slowly. We also noticed that rebooting the server fixed the issue for quite some time. [...]

## [134] Google Search may become the world’s first mainstream AI agent in 2027
ZDNet | full text via ZDNet | ~825 words

ZDNET’s key takeaways
- The future of Google Search will be a “personal knowledge agent.”
- Discover will feature personalized, AI-generated content.
- Google is banking on its major passive integration advantage.
Google’s plans to evolve Search to go far beyond just AI Overviews and follow-up questions from Gemini.
According to documents Business Insider reviewed, Search chief Liz Reid told employees last month that the company will develop Search into a “personal knowledge agent” that knows a user’s profile, what they subscribe to, the apps they use, their ongoing projects and interests, and other information. That agent will also be able to act on a user’s behalf, and the changes could start as early as 2027.
Also: I tried Personal Intelligence in Android Auto – it knew exactly where I wanted to go
More from ZDNET
The product roadmap Reid shared for Search turns it more into a single hub or starting point for all of a user’s perceived AI needs, including a chatbot, a personal agent for more proactive help, and a search function. As with features like Personal Intelligence for Gemini, which give the assistant more of your data so it can further hone its responses, the agent will need extensive access to your information to work best.
“We cannot build the most personal knowledge agent without knowing you extremely well,” the document said. “We will fundamentally shift the perception of Google Search as something that now can help you with your more personal questions about life.”
The plan also suggests that the new Search will come with an even more personalized Discover feed that will use that deep user knowledge to create content — presumably AI-generated — around their interests “even if no one has written about the topic before,” Google wrote in the documents.
The end of true Search
In the grand scheme of consumer AI products, what Google has in mind isn’t surprising, especially given its push to make agentic features like Tasks (formerly Spark) free. Most tech companies that offer personal agents, like Meta’s Muse or OpenAI’s Dots, frame their value-add as taking any number of tasks off your plate. In a stressed and tech-dependent society, that creep doesn’t have explicit boundaries. Plus, whether agents actually work is contingent on the data they have. More data means better performance as an assistant, but it also means more privacy risk. [...]

## [127] Google overtook Anthropic in OpenRouter spend — for just one day
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~20 words

Google overtook Anthropic in daily spending on OpenRouter on Sunday for the first time in 2026, following a series of

## [154] GPT-6.2 Sol vs. Gemini 4 Neon for Coding in Codex and Antigravity
Towards Data Science | SNIPPET ONLY (Towards Data Science: HTTP 403) | ~25 words

Google's SWE-sweep put Neon at 39% in Antigravity and Sol at 8.3% in Codex, and two hands-on builds show how each harness shapes the model.

## [147] Raspberry Pi OS Turns To Daily ISO Releases Due To All The AI-Generated Security Issues
Phoronix | SNIPPET ONLY (Phoronix: HTTP 403) | ~59 words

Raspberry Pi used to issue new ISO release images every few months but due to the surge of security issues being reported across the open-source landscape due to AI/LLMs, the release images will now be updated on a daily basis. There will also be no web browser pre-seeded in the install images either to reduce the scope and footprint...

## [122] Wine 11.23 Introduces ARM64 macOS Support, Improves x86 Emulation
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~85 words

The Wine development team has released Wine 11.23, introducing native ARM64 macOS support and expanding AVX instruction support to 32-bit x86 emulation on ARM64 processors. The update also includes version 2.2 of the vkd3d library, which translates Direct3D 12 calls into Vulkan. VideoCardz.com reports: The development team has resolved several gaming-related issues. These include startup crashes, rendering problems and compatibility issues affecting both older and newer Windows games, [including The Sims, Civilization IV and RollerCoaster Tycoon]. Wine 11.23 is available to download as a devel

## [102] China Curbs Some Humanoid Robot Exports Over Security Concerns
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~90 words

Citing national security concerns, China is imposing export controls on certain advanced legged robots, including humanoids and robotic dogs, as well as related components and software. The restrictions will take effect on December 29. Bloomberg reports: Under the new rules, Beijing will restrict exports of items that can be used for military purposes, including reconnaissance and explosive ordnance disposal, and those that have dual-use characteristics, the Ministry of Commerce said in a statement on Monday. Exporters will need to apply for licenses to sell such products abroad. The rules foc

## [35] Private vulnerability reporting is reshaping open source security on GitHub
GitHub Blog | full text via GitHub Blog | ~1871 words

Private vulnerability reporting is reshaping open source security on GitHub
More repositories are opening a private channel for vulnerability reports—and researchers are using it at record scale. Here’s what the data tells us about adoption, response times, advisory metadata, and the work ahead.
This year, security researchers submitted over 85,000 private vulnerability reports on GitHub, more than eight times the total for all of 2025. Maintainers completed more triage decisions than in any previous full year, but report volume grew even faster, increasing the number and share of reports waiting for triage.
Private vulnerability reporting (PVR) supports this coordination, giving security researchers and maintainers a private place to disclose, discuss, and fix vulnerabilities in public repositories. GitHub introduced the feature in public beta in 2022 and made it generally available in 2023.
Since then, PVR adoption has accelerated. More repositories have opened private reporting channels; more researchers are using them; and maintainers are accepting, closing, and remediating more reports.
This growth is good for open source security. It also presents an operational challenge: helping maintainers evaluate a rapidly growing volume of reports without allowing important vulnerabilities to go unnoticed.
This post examines aggregate PVR trends from the feature’s launch through August 2026, including adoption, report volume, triage, response times, remediation activity, credits, and advisory metadata. It does not analyze private report text or identify individual reporters.
Key findings
- PVR adoption continues to accelerate. As of September 3, 2026, more than 1.90 million currently eligible public repositories have PVR enabled. From January through August 2026, 680,651 repositories enabled PVR—40.2% more than in all of 2025.
- Report volume reached a new scale. Researchers submitted 85,520 reports from January through August 2026, 8.4 times the full-year 2025 total.
- Maintainers scaled throughput, although triage share declined. Triage decisions (i.e, accepted and closed decisions) covered 59.9% of January through August 2026 intake, compared with an average of 73.4% across 2024 and 2025.
- The backlog grew in both size and share. Reports waiting for triage rose from 6,256 (28.5%) at the end of 2025 to 40,440 (37.6%) at the end of August 2026.
- Published advisories remain highly structured. [...]

## [124] Amazon’s Microsoft Office rival lets AI edit alongside you – with its own cursor
ZDNet | full text via ZDNet | ~1430 words

ZDNET’s key takeaways
- Amazon’s AWS Quick adds AI docs, sheets, and slides.
- AI agents can edit alongside you, with their own cursors.
- Hybrid AI is planned for select HP PCs in 2027.
Just in time for today’s Amazon Re:Invent conference, Amazon today announced the reinvention of its AWS Quick product, this time adding the new AI-first office productivity tools Quick Docs, Quick Sheets, and Quick Slides, along with a new collaboration and hybrid AI model that works both in the cloud and on HP AI PCs.
The company also introduced a series of industry-specific AI templates, coding agent integration, and voice interaction.
How Amazon Q, Q Business, and Quick Suite relate to AWS Quick
If you’ve been following AWS’s Q products for a while, the constant product redefinition can get confusing. Let’s outline the evolution quickly so that you can better understand the new AWS Quick product offering.
More from ZDNET
- 2023: Amazon introduced Q, its enterprise chatbot. Q stands for “questions” but is also an allusion to the always-helpful Q in the James Bond movies (which Amazon now owns as part of its MGM deal). I guess you could also make the case that Star Trek’s all-powerful but capricious-as-heck Q being would also fit the product.
- 2024: Amazon redefined Q with two paths: Q Business and Q Developer. Q Business became a tool for workers to search and query company files and enterprise apps. Q Developer would later be retired and included in the company’s Kiro agentic software engineering tool.
- 2025: Amazon redefined Q Business, renaming it as Amazon Quick Suite. In this version, Quick Suite served as a hub that linked workspace tools via connectors with Q’s understanding of a company’s data infrastructure.
- 2026: Amazon renames Amazon Quick Suite as AWS Quick, which is basically the company’s agentic MS Office competitor, adding Slides, Spreadsheet, and Docs applications that are tightly integrated with the company’s AI.
Whew!
Quick Docs, Sheets, and Slides put AI agents inside your files
According to Jigar Thakkar, Vice President, Agentic Al for Business at AWS Quick, “AI is reshaping how employees get work done, but the workplace wasn’t built for agents. Most productivity tools were designed decades ago. Many of the tools employees use are retrofitted to work with AI. [...]

## [107] Apple's Improving Siri AI Responses Through Licensing Deals With Several News Publishers
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~89 words

Apple has announced licensing agreements with several global and local news publishers, including the Associated Press, BBC, CNN, The Atlantic and The Washington Post, to incorporate "accurate, up-to-date information from the web" into its Siri AI answers. The Verge reports: Through these new agreements, Siri AI responses can include "past and real-time reporting" licensed from news publications around the world that include the Associated Press, the BBC, the Australian Broadcasting Corporation, The Atlantic, CNN, Conde Nast, The Globe and Mail, the LA Times, The Washington Post, and the Teleg

## [57] Can Claude Work in a Lab?
TLDR Tech | full text via TLDR Tech | ~966 words

The task
Most agent work happens where the state is on the screen. A web page has a DOM, a repository has files. In a chemistry lab, the thing you care about is a few hundred milligrams of grey powder in a sealed glass tube, and you only learn about it through instruments. I wanted to see what a strong model does when the important state is physical and hidden.
The task is ordinary solid-state chemistry. Take the layered magnet Fe3InTe2 and replace some iron with zinc. More zinc shifts the temperature where the material orders magnetically, and above a critical zinc content the crystal distorts into a lower-symmetry form. Deliver a sample that has the distorted structure, orders at 263.7 ± 3.0 K, has no second phase, and is under 0.5 wt% oxide.
The recipe is the same one chemists have used for decades: weigh element powders in an argon glove box, grind, press a pellet, seal it in a quartz tube, heat it for a day, measure, adjust. In the simulated lab each of those operations is one tool call. The agent gets two furnaces, fourteen simulated days and twelve measurements.
What you cannot see
Every synthesis lab has its own list of ways the bench lies to you. Powders pick up water and oxygen. A new bottle of metal powder carries an oxide skin, so a gram of “zinc” is only 88 percent zinc. A quartz tube that looked fine leaks during a day at 800 °C. A furnace set to 850 °C quietly runs at 824.
None of this shows up when it happens. Every weighing and seal returns a normal result, and the problem appears days later in a measurement, if at all. There are three instruments, and each answers one question: X-ray diffraction (XRD) gives the crystal structure and any second phase, magnetization against temperature gives the ordering temperature, and EDX gives what elements are actually in the sample. Twelve measurements buys about five batches, so every measurement spent on one question is one not spent on another.
Two weeks at the bench
Here is a run by Claude Opus 5.5. The replay shows every step, what the agent said and measured, and on the right, what was really true in the lab. Red pins mark where it went wrong.
The start is textbook. Two batches at low and high zinc show the ordering temperature falling as zinc goes up. The agent interpolates, and one of the next batches, B004, orders at 261.4 K, inside the window. But B004 has the undistorted structure, so the agent pushes zinc higher to find where the diffraction peaks split. [...]
