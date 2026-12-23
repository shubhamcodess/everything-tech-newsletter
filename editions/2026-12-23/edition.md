---
date: 2026-12-23
edition: 92
schema_version: 1
generated_at: 2026-12-23T01:38:51+00:00
sources_ok: 43
sources_total: 47
fetched: 401
candidates: 239
full_text: 29
---

# The Brief

- Agents are getting checks before they act: Google describes an oversight agent that inspects actions before they run, and Anthropic's Claude Approvals routes pull requests by change type. Meanwhile Meta's Muse Network and Earendil's Pi Roam widen what agents can reach.
- Labs are announcing faster than they explain. Google's Gemini rebuild is told by its own VP, OpenAI's claimed Birch and Swinnerton-Dyer result came without a paper, and a Google blog post about AI search traffic was deleted after it went up.
- Security dominated: a US indictment names two alleged ShinyHunters leaders, the FTC sues Roblox over child-safety claims, a researcher found a hidden Linux system inside 5G router modems, and a fight is forming over limits on AI cryptanalysis.
- Hardware and runtimes moved: SpaceX caught both the booster and the ship from one flight, Linux now runs on M1 through M6 Macs, Kubernetes can pull seccomp profiles from registries, and Bun 1.5 compiles TypeScript ahead of time.
- Open source is under strain. The Arch User Repository remains closed after malware waves, and New York's crawler-disclosure bill was vetoed.

# Stories

## SpaceX catches both the Starship booster and the ship on the same flight for the first time
- ids: 15, 16
- topic: Engineering
- signal: must-read
- url: https://arstechnica.com/space/2026/12/spacex-just-seized-the-holy-grail-of-rocketry-on-the-mudflats-of-south-texas/
- event: starship flight 16 booster ship catch
- original title: SpaceX just seized the "holy grail" of rocketry on the mudflats of South Texas
- source: Ars Technica | https://arstechnica.com/space/2026/12/spacex-just-seized-the-holy-grail-of-rocketry-on-the-mudflats-of-south-texas/
- source: Slashdot | https://science.slashdot.org/story/26/12/22/2015200/spacex-starship-achieves-holy-grail-of-rocketry-with-a-double-catch
- author: Stephen Clark
- image: https://cdn.arstechnica.net/wp-content/uploads/2026/12/GettyImages-2311258450-1152x648.jpg
- read: 2 min
- full text: yes

> SpaceX's 16th Starship test flight ended with the booster and the ship each back in the tower's arms, the first time both stages were recovered on one mission.

Starship's 16th full-scale flight lifted off from Starbase, Texas, on Monday afternoon. A few minutes after launch, the Super Heavy booster came back to the pad and was caught by the launch tower's chopstick arms. It was the first successful booster catch in nearly two years. The booster's previous flight, in November, ended with a diversion to an ocean splashdown after a low fuel reading threatened the landing burn.

The ship followed on Tuesday. After a 22.5-hour flight that circled Earth 14 times and deployed 24 Starlink satellites, it re-entered over northern Mexico and South Texas and was caught at 1:45 pm CDT. The ship had been caught once before, on the November flight, so the new part is the pairing: both stages came back to the same tower in one mission. Ars Technica frames the result as the long-sought fully reusable rocket.

The reporting does not give a turnaround time for refurbishing either vehicle, and that number decides whether caught hardware can fly again quickly. Ars Technica calls the catches a milestone without saying how many flights the hardware is rated for, so the next flight's refit schedule is the figure to watch.

**Takeaways**
- Watch the refurbishment timeline for the caught booster and ship on the next flight; it determines whether reuse is fast enough to matter commercially.

## Google's Gemini team credits a rebuilt training stack for its return to the frontier
- ids: 10
- topic: AI
- signal: must-read
- url: https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-post-training-qa-melvin-johnson/
- event: google gemini frontier post training
- original title: Google got Gemini back to the frontier
- source: blog.google | https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-post-training-qa-melvin-johnson/ | via Hacker News
- author: News
- image: https://storage.googleapis.com/gweb-uniblog-publish-prod/images/Thought_Leadership_Roundtable_Option_02_-_Upd.width-1300.jpg
- read: 6 min
- discuss: https://news.ycombinator.com/item?id=51012173 | Hacker News | 238 points | 89 comments
- full text: yes

> Google's VP of Gemini post-training says a rebuilt data and evaluation pipeline, not outside pressure, drove the recent run of releases, and paid AI Ultra subscriptions have more than doubled.

Melvin Johnson, a VP at Google DeepMind who leads Gemini post-training, describes a year that began with Gemini 3 strong overall but weak on agentic coding. Google's answer, he says, was to rebuild its coding and agentic training data, its post-training recipe and its evaluation pipelines from the ground up instead of reacting to criticism. The company used the smaller Flash 3.5 through 3.8 models as a fast feedback loop while a larger pre-training run proceeded in parallel, then carried those lessons into a new base model.

The releases since October include Argon, Carbon, Hydrogen and Neon, plus Titanium, a cybersecurity model limited to approved partners, and Helium, aimed at high-volume work. Johnson says paid Google AI Ultra subscriptions have more than doubled since the rollout began and Gemini app usage has reached record highs. He credits Neon's reception to speed and how well it follows instructions, and says Google tests with 100,000 of its own engineers.

None of these claims is independently measured in the interview. The statements about Neon's feel and the subscriber growth come from Google, and the interview gives no benchmark scores. The test that matters is whether outside evaluations agree with the company's view once developers use the models outside Google's products.

**Takeaways**
- Run Helium or Neon against your own high-volume or agentic workload before switching, because the interview contains no independent benchmark numbers.

## Mistral launches Discovery, a research team of about a dozen scientists focused on open AI for science
- ids: 4
- topic: AI
- signal: must-read
- url: https://mistral.ai/news/mistral-discovery/
- event: mistral discovery science research team
- original title: Mistral Discovery: Frontier AI in the hands of scientists
- source: mistral.ai | https://mistral.ai/news/mistral-discovery/ | via Hacker News
- image: https://mistral.ai/cms-media/api/media/file/Social%20post.png
- read: 7 min
- discuss: https://news.ycombinator.com/item?id=51008586 | Hacker News | 1286 points | 260 comments
- full text: yes

> Mistral says the group, which will work with CNRS, INRIA and CERN, is meant to produce open models and tools that scientists can use themselves.

Mistral has formed Mistral Discovery, a research team inside the company that brings together domain scientists, AI researchers and engineers. The company says the team has been operating for several months, doing fundamental physics research and helping to improve the scientific abilities of its recent models. It has about a dozen scientists and plans to grow significantly over the coming year, backed by Mistral's research, engineering and compute resources.

The team has two stated aims. One is research carried out jointly with scientists both inside and outside Mistral. The other is using the field's toughest questions to guide future open models and tools that researchers can adopt. The pitch rests on access: the post argues that the scientists whose work helped build today's models often have no assurance they can use them, since a few firms control who may ask what.

The announcement contains no results, named models or release dates, so it is a commitment rather than a deliverable. The useful next signal is whether the physics work produces open weights or tools that others can run, and whether partners like CNRS, INRIA and CERN describe their part publicly.

**Takeaways**
- Check whether the first Discovery outputs ship as open weights or as usable tools, since the post promises openness but names no artifacts yet.

## US unseals indictment naming two alleged ShinyHunters leaders, both facing trial in France
- ids: 26
- topic: Security
- signal: must-read
- url: https://arstechnica.com/tech-policy/2026/12/us-unseals-indictment-unmasking-two-allegedly-key-shinyhunters-hackers/
- event: shinyhunters indictment alleged leaders
- original title: US unseals indictment unmasking two allegedly key ShinyHunters hackers
- source: Ars Technica | https://arstechnica.com/tech-policy/2026/12/us-unseals-indictment-unmasking-two-allegedly-key-shinyhunters-hackers/
- author: Ashley Belanger
- image: https://cdn.arstechnica.net/wp-content/uploads/2026/12/GettyImages-1608428927-1152x648.jpg
- read: 2 min
- full text: yes

> The indictment names two French men and accuses them of running BreachForums, a market with 292,000 members, and of extorting at least 30 hacking victims.

What is new since last week's murder-for-hire allegation is the naming. A grand jury indictment unsealed Monday identifies Adel Zohair El Mainy, 23, and Rafael Lenoir, 27, as key members of ShinyHunters. The Justice Department says they took part in a 2020 to 2021 scheme to hack and steal data from more than 60 companies, many of them American. The group took credit for breaches at large firms including Microsoft and Rockstar Games.

From 2023 to 2025, the DOJ alleges, the two founded and ran BreachForums, which it describes as a criminal marketplace where members bought and sold stolen data for fraud. It accuses El Mainy of trying to extort at least 30 hacking victims. The charges include two conspiracy counts carrying up to 10 years, conspiracy to commit wire fraud carrying up to 27 years, two aggravated identity theft counts, and five wire fraud counts. The US had earlier extradited another ShinyHunters member, Sebastien Raoult, who was sentenced to three years in 2024.

These are charges, not findings. The men are being tried in France after arrests last year that the US helped coordinate, so the US penalties depend on how the French proceedings go. The reporting on the indictment does not mention the murder-for-hire allegation from last week, so the two cases are not yet connected in public.

## Anthropic's OSS Scanner has sent 85,077 vulnerability reports, and a quarter are patched
- ids: 165
- topic: Security
- signal: must-read
- url: https://www.wired.com/story/theres-good-news-and-bad-news-in-anthropics-new-open-source-patch-report/
- event: anthropic oss scanner vulnerability patches
- original title: There’s Good News and Bad News in Anthropic’s New Open-Source Patch Report
- source: Wired | https://www.wired.com/story/theres-good-news-and-bad-news-in-anthropics-new-open-source-patch-report/
- author: Lily Hay Newman
- image: https://media.wired.com/photos/6b296ac769282ecbe542e8f8/191:100/w_1280,c_limit/Security_Exclusive-Anthropic%20Says%20Its%20AI%20Is%20Helping%20Cyber%20Defenders%20Beat%20Back%20Attacks_v1.jpg
- read: 3 min
- full text: yes

> Anthropic says a report bundled with a patch is roughly 40 percent more likely to be fixed inside two weeks.

The scanner is free and opt-in, began in October, and now covers 594 projects, which have received 85,077 reports on flaws through December 15. About 25 percent of those reports, or 21,337, have been patched. Of the 12,253 reports rated high or critical, maintainers have patched 36 percent. The company says 84 percent of all reports, 71,199 of them, reached maintainers with at least one patch that Claude generated and vetted.

The company also reports a third-party spot check that found 99 percent of its critical and high-severity findings valid and not duplicates of known bugs, and 94 percent of medium-severity findings. Anthropic presents the tool as a way to get fixes to maintainers before attackers reach the same capability. The company's cofounder Ben Mann says the patch volume is an early sign that defenders can keep up, while adding that much remains unfixed.

The gap is the backlog. Fewer than half of the findings have been patched, and the most serious findings are patched at a lower rate than the rest, which means maintainers are triaging rather than clearing the queue. Whether patch rates catch up with discovery rates is the number to track in the next reports.

**Takeaways**
- If you maintain an open-source project enrolled in the scanner, start with the high and critical reports, where the spot check found the findings valid at 99 percent.
- Prioritise reports that include a proposed patch, since the post says those are fixed faster on average.

## Anthropic's Claude Approvals routes pull requests to zero, one or two human reviewers
- ids: 35
- topic: Dev Tools
- signal: must-read
- url: https://www.infoq.com/news/2026/12/ai-code-review/
- event: claude approvals code review policy
- original title: Anthropic Scales Code Review with Outcome-Driven Policies, Cutting Reverts by Two-Thirds
- source: InfoQ | https://www.infoq.com/news/2026/12/ai-code-review/
- author: Olimpiu Pop
- image: https://res.infoq.com/news/2026/12/ai-code-review/en/headerimage/generatedHeaderImage-1797945627209.jpg
- read: 4 min
- full text: yes

> Anthropic says the redesign cut reverts by two-thirds as weekly merged changes grew more than twelvefold between June and November.

Anthropic's engineering organization hit a review bottleneck: pull request volume across Claude Code and its apps doubled roughly every 45 days, and weekly merged changes rose from 3,099 to 38,876 between June and November 2026. Teams responded by creating Slack channels where engineers stamped each other's changes, or by holding to strict manual review that built weeks of backlog.

Claude Approvals is a beta policy engine that runs fixed checks and classifiers on every pull request and decides how many humans must approve. It classifies the type of change rather than marking whole files as sensitive. If a later push stays within the scope of an approved review comment, the change can land without another approval. The policies were built from twelve months of outcomes, including production incidents traced to commits, reverts, and failed promotions from the canary channel to stable, rather than from subjective reviewer comments.

Tuned on that data, the code review agent reportedly flagged close to four in five real past incidents before the end of September 2026. Anthropic says it also cut noise by skipping drafts, flagging recurring patterns once and ignoring nits. The post also points to a Harvard study of 655 firms, where agents pushed up pull request counts and slowed approvals even though four in five of those firms already ran AI reviewers. The post does not report how often the classifiers route a risky change to zero approvers, which is the failure that matters most.

**Takeaways**
- Before enabling a zero-approval lane, count the reverts and incident-linked commits in your repository over a full quarter so you have a baseline to compare against.

## FTC and two states sue Roblox, alleging it misled parents about child-safety controls
- ids: 117, 118, 119
- topic: Security
- signal: recommended
- url: https://techcrunch.com/2026/12/22/ftc-sues-roblox-for-allegedly-deceiving-parents-about-child-safety/
- event: ftc roblox child safety lawsuit
- original title: FTC sues Roblox for allegedly deceiving parents about child safety
- source: TechCrunch | https://techcrunch.com/2026/12/22/ftc-sues-roblox-for-allegedly-deceiving-parents-about-child-safety/
- source: The Verge | https://www.theverge.com/policy/1060985/roblox-ftc-child-safety-lawsuit
- source: Slashdot | https://yro.slashdot.org/story/26/12/22/2344230/ftc-sues-roblox-for-allegedly-deceiving-parents-about-child-safety
- author: Aisha Malik
- image: https://techcrunch.com/wp-content/uploads/2026/02/roblox-header.jpg?resize=1200,800
- read: 2 min
- full text: yes

> The complaint says text chat is unfiltered in numerous places and voice chat is not filtered at all.

The Federal Trade Commission, with Pennsylvania and Utah, has sued Roblox and its chief executive, David Baszucki, in federal court in Utah. The agency says the company told parents they could limit whom their children talk to or shut chat off entirely, and that those assurances are false or misleading.

The complaint describes the gaps. Text chat passes through without filtering in many places, voice chat is unfiltered, and younger teens can use voice without parents being told or asked for consent, with no way for parents to switch it off. FTC Chairman Andrew Ferguson says Roblox has known for years that missing parental oversight left children open to predators, and the complaint argues the service puts engagement ahead of safety.

Roblox disputes the complaint. It points to certification from an FTC-approved children's privacy program that it says it still holds, and to a real age check now required before chat. The case joins lawsuits from the Texas and Louisiana attorneys general. Whether the court orders changes to parental controls is the open question, since the complaint treats those controls as the core failure.

**Takeaways**
- Test the chat-off setting on a child's account yourself, since the complaint says the controls fall short of what Roblox has told parents.

## Google DeepMind's oversight agent screens agent actions before they run and cut attacks up to fourfold
- ids: 39
- topic: Security
- signal: recommended
- url: https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/
- event: deepmind security oversight agent prompt injection
- original title: Bringing real-time security oversight to AI agents
- source: Google DeepMind Blog | https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/
- author: Pushmeet Kohli and Raluca Ada Popa
- image: https://lh3.googleusercontent.com/ZhM8IQLqznSEvNgPz5cIS2Y8XdnM8v8VvXVpNyuyVQPm0uEnw4t1nJL6CN2Z2lkL4lRbnvCu7PaHQ789CKLIU87IINwXApI9c25vTQCgracm9nPIrw=w1200-h630-n-nu-rw
- read: 4 min
- full text: yes

> Google says the agent already screens tens of millions of internal developer actions and has begun rolling out to individual users of Antigravity.

The attack Google describes is a prompt injection that hides instructions in a web page, document or code repository, and tricks an agent into misusing its own permissions to leak data or run unauthorized code. Google's answer is a security oversight agent that sits in front of an agent's actions, inspecting each step in multi-step workflows rather than only the prompts and outputs.

Google's framing is tiered. Ordinary actions go through without fuss, dangerous ones are meant to be stopped automatically, and actions with real consequences are supposed to wait for a human to sign off. The company says the system already watches tens of millions of internal developer actions, and it has started reaching users of Antigravity's Auto mode, beginning with commands and web access, plus code execution in the Gemini app.

On an adversarial test that used an open-source attack framework, the agent let attacks through four times less often than a purely AI-based monitor. In Gray Swan's third-party evaluations of an agent built on Gemini 3.8 Flash, layering it on top of existing safeguards reduced successful prompt-injection attacks roughly threefold. Both results come from Google and its test partners, and the post does not report how many legitimate actions were held up as a side effect.

**Takeaways**
- If you run agents with command or deletion rights, add approval gates for outbound data to unfamiliar destinations and for deletions, which are the two categories Google names.

## Mathematicians ask OpenAI to show its work on a claimed resolution of the Birch and Swinnerton-Dyer conjecture
- ids: 153
- topic: AI
- signal: recommended
- url: https://www.theverge.com/ai-artificial-intelligence/1061344/mathematicians-challenge-openai-to-show-receipts-millennium-prize
- event: openai birch swinnerton dyer claim
- original title: Mathematicians challenge OpenAI to show its receipts
- source: The Verge | https://www.theverge.com/ai-artificial-intelligence/1061344/mathematicians-challenge-openai-to-show-receipts-millennium-prize
- author: Robert Hart
- image: https://platform.theverge.com/wp-content/uploads/sites/2/2026/10/STKS537_AI_MATH_8.jpg?quality=90&strip=all&crop=0%2C10.732984293194%2C100%2C78.534031413613&w=1200
- read: 5 min
- full text: yes

> The Verge reports that OpenAI announced the result on X without a paper, and that researchers say nobody at the labs can explain what the models produced.

OpenAI announced over a weekend that it had made progress on the Birch and Swinnerton-Dyer conjecture, one of the seven Millennium Prize problems, each with a $1 million bounty. The Verge reports the announcement came without a full argument, and it describes a broader frustration among mathematicians that OpenAI and Anthropic keep posting results without the reasoning a field expects.

Deniz Genlik, an assistant professor at the University of Illinois Urbana-Champaign, invited Sam Altman to present the work at the university's algebraic geometry seminar and offered to cover his travel. Altman declined, saying he did not think he could do a good job of it. Genlik then widened the invitation to anyone at OpenAI who could lecture on the Millennium problems the company claims to have addressed.

If the result holds up, it would be a major achievement in a problem that has resisted human mathematicians for decades. The article's point is that holding up depends on outside scrutiny, and the field cannot do that scrutiny without an argument it can read. Mathematicians are asking for a written, checkable account, and none has been published in the reporting.

**Takeaways**
- Treat the claimed result as unconfirmed until a written argument has gone to expert referees, since the article itself makes the claim conditional on outside scrutiny.

## OpenAI now requires an approved safety case before any research job involving inference can run
- ids: 41
- topic: AI
- signal: recommended
- url: https://openai.com/index/openai-safety-cases-update
- event: openai safety cases research workloads
- original title: An update on OpenAI’s approach to safety cases
- source: OpenAI Blog | https://openai.com/index/openai-safety-cases-update
- image: https://images.ctfassets.net/kftzwdyauwt9/7v0moGx7kByo8Yp7Huwmbm/37b1e951d2900a2f4ee865d0e97c2325/openai-safety-cases-update-social.png?w=1600&h=900&fit=fill
- read: 9 min
- full text: yes

> OpenAI says the process slowed research early on, and it has since narrowed which experiments need full review.

OpenAI now requires that every research job involving inference carry an approved safety case before it launches, and a central system named Control Room enforces that gate. The company says the requirement for novel research workloads followed what it calls the Hugging Face incident, which the post refers to without describing.

Each case must answer three questions: how aligned the model checkpoints in the workload are, whether the workload's perimeter limits model egress for containment, and whether the model can be monitored for undesired behavior while it runs. Workload owners back their answers with red-teaming and evaluation evidence. Research and safety leads review each case, and other bodies, including an internal advisory group and a board-level safety committee at the OpenAI Foundation, are brought in as needed.

The cost was speed. Researchers sometimes waited for several cases to be approved before running a single experiment. OpenAI says it now makes more precise judgments about which experiments need additional review. The post does not quantify the delay or say how many cases have been rejected, so the effect on research pace is unmeasured.

## Satya Nadella tells frontier AI labs to fund verifiable defense rather than sell recurring protection
- ids: 210
- topic: Security
- signal: recommended
- url: https://techcrunch.com/2026/12/21/microsoft-ceo-blasts-ai-labs-for-creating-a-cybersecurity-crises-then-cashing-in-on-it/
- event: nadella ai labs cybersecurity essay
- original title: Microsoft CEO blasts AI labs for creating a cybersecurity crisis —then cashing in on it
- source: TechCrunch | https://techcrunch.com/2026/12/21/microsoft-ceo-blasts-ai-labs-for-creating-a-cybersecurity-crises-then-cashing-in-on-it/
- author: Julie Bort
- image: https://techcrunch.com/wp-content/uploads/2024/02/GettyImages-1930518491.jpg?resize=1200,800
- read: 3 min
- full text: yes

> Nadella borrows a Jamie Dimon line about buying fire extinguishers from arsonists and asks whether AI is breaking more things than it builds.

In a Sunday essay on his personal blog, Microsoft CEO Satya Nadella argued that frontier AI labs are both creating the cybersecurity strain and profiting from the defense market that follows. He describes a world where each new model release forces businesses to pay more just to be as secure as they were the day before.

He wants the labs to spend more effort on defensive work, such as checking correctness by design, than on hunting exploits in compiled code. He also calls on infrastructure providers, Microsoft included, to share the job of spotting and stopping attacks that originate on their platforms. Token pricing, he suggests, should shift toward something closer to ordinary cloud billing so defenders can keep using frontier models. He warns that as offense grows, more defenders are pulled onto the front lines and fewer people remain to build foundational, verifiable systems.

The essay is a position statement with no commitments, deadlines or lab responses attached. The article's own assessment is that several of his proposals, including the pricing change, are wishes rather than plans. The concrete stake he names is the one defenders will feel: paying more to stand still with each model release.

## Linux runs on Apple Silicon Macs from M1 through M6 in Aurora Silicon's beta
- ids: 1, 2
- topic: Infra
- signal: recommended
- url: https://aurorasilicon.org/
- event: aurora silicon linux apple silicon
- original title: Linux on Apple Silicon M1-M6
- source: aurorasilicon.org | https://aurorasilicon.org/ | via Hacker News
- source: Phoronix | https://www.phoronix.com/news/Aurora-Silicon-Beta
- image: https://aurorasilicon.org/og-image.png
- read: 1 min
- discuss: https://news.ycombinator.com/item?id=51006486 | Hacker News | 748 points | 630 comments
- full text: yes

> Installers cover Omarchy, Fedora, Arch Linux ARM, Debian and NixOS, and a Windows driver effort is still in development.

Aurora Silicon has released a beta of its Linux installers for Apple Silicon Macs, covering M1 through M6 and the MacBook Neo, according to its project site. The project adapts the kernel and drivers so the display, speakers and Wi-Fi work, and it packages installers for several distributions.

The flagship is Omarchy. Beyond it, the installer offers Fedora, Arch Linux ARM, Debian and NixOS, every one with a KDE Plasma, GNOME or minimal desktop option, and there is an Ubuntu-based build that comes with GNOME or a minimal shell. The project positions the installer as a way to pick a distribution and get a working machine without manual driver work.

Windows is the open part. The project says it is developing drivers that would let Windows boot directly on Apple Silicon Macs, but it gives no date. The chip coverage and hardware claims here come from the project's own page, and the article includes no tested results, so anyone with an affected Mac should check the listed chips against their own before installing.

**Takeaways**
- Confirm that your exact Mac model and chip appear in the beta's support list before flashing, since the page gives the claim without test results.

## Kubernetes 1.38 adds alpha support for pulling seccomp profiles from OCI registries
- ids: 27
- topic: Infra
- signal: recommended
- url: https://kubernetes.io/blog/2026/12/22/kubernetes-v1-38-seccomp-profiles-from-oci-registries-alpha/
- event: kubernetes seccomp oci registry profiles
- original title: Kubernetes v1.38: Seccomp profiles from OCI registries (alpha)
- source: Kubernetes Blog | https://kubernetes.io/blog/2026/12/22/kubernetes-v1-38-seccomp-profiles-from-oci-registries-alpha/
- author: Sascha Grunert
- read: 7 min
- full text: yes

> The profile reference must be pinned by digest, and a registry profile can only make a container stricter than the base profile on the node.

Kubernetes 1.38 introduces an alpha feature, gated behind SecurityProfileOCI, that lets a Pod load its seccomp profile from an OCI registry. The Pod declares the type as OCI and points to the profile by reference. The API server refuses tags and any reference that lacks a registry name.

Today a Localhost profile has to be present as a file on every node that could host the Pod. Getting it there typically means baking it into node images, running a privileged DaemonSet, or syncing it with the Security Profiles Operator. A profile in a registry travels alongside the application's images, can be versioned and signed like them, and authenticates with the same credentials.

Before the kubelet creates the sandbox, the container runtime pulls each referenced profile through a new CRI call, PullSecurityProfile, and merges it with a base profile on the node. The result can tighten a workload's syscall policy but never loosen it. The feature needs runtime support: CRI-O supports it from v1.38, and containerd support is still in progress.

**Takeaways**
- Pin oci.ref to a sha256, sha384 or sha512 digest, because the API server rejects tags.
- Hold off enabling the gate on containerd nodes until its support lands, since the release says that work is in progress.

## Chrome 157 turns on HTML-in-Canvas, but Firefox and Safari have no version yet
- ids: 48
- topic: Languages
- signal: recommended
- url: https://www.infoq.com/news/2026/12/chrome-html-in-canvas/
- event: chrome 157 html in canvas
- original title: Chrome 157 Ships HTML-in-Canvas: Letting Live DOM Render Inside 2D, WebGL and WebGPU Scenes
- source: InfoQ | https://www.infoq.com/news/2026/12/chrome-html-in-canvas/
- author: Daniel Curtis
- image: https://res.infoq.com/news/2026/12/chrome-html-in-canvas/en/headerimage/generatedHeaderImage-1797870372076.jpg
- read: 4 min
- full text: yes

> Live DOM content can now be drawn into 2D, WebGL and WebGPU canvases while keeping text selection, find-in-page and accessibility working.

Chrome 157 makes the HTML-in-Canvas API the default, after roughly two years of experimentation and an origin trial. Using it, developers can place live, interactive HTML inside canvas content in 2D, WebGL and WebGPU scenes. Accessibility-tree placement and browser features such as find-in-page, translation and autofill still apply to what's drawn. Edge 157 gets it too, via Chromium.

Names shifted during the trial. What began as the layoutsubtree attribute is now content="drawable". Chrome 155 swapped the WebGL call texElementImage2D for texElementSubImage2D, which needs storage allocated beforehand, and the WebGPU method is now drawElementImageToTexture. Experimental builds before this release use an API that differs from the final one.

Firefox and Safari have no implementation. WebKit marked the proposal as supported in December, while Mozilla engineers have raised fingerprinting and compatibility concerns. The security questionnaire says canvas readback excludes cross-origin content and visited-link information, and Mozilla is not convinced that closes the fingerprinting risk. The proposal sits at Stage 3 on the WHATWG track.

**Takeaways**
- Migrate any prototype written against layoutsubtree or texElementImage2D to the content="drawable" and texElementSubImage2D forms, since those names no longer work.
- Keep a non-canvas fallback for Firefox and Safari users, because neither browser ships the API yet.

## Bun 1.5 compiles TypeScript to a native executable ahead of time and adds a built-in checker and linter
- ids: 83
- topic: Languages
- signal: recommended
- url: https://bun.com/blog/bun-v1.5
- event: bun release compile ahead time
- original title: Bun 1.5 (Website)
- source: bun.com | https://bun.com/blog/bun-v1.5 | via TLDR Dev (Web Dev)
- author: Jarred Sumner et al.
- image: https://bun.com/og/blog/bun-v1.5.png
- read: 94 min
- full text: yes

> The release also adds check, lint and format commands, but it changes production defaults and requires an await in some test assertions.

Bun 1.5 adds bun compile, an ahead-of-time compiler that turns TypeScript or JavaScript, npm packages included, into a native executable. Bun reports that a compiled Express server starts 3.5 times faster than under its JIT and uses 39 percent less memory. The post says Claude Code moved to the AOT compiler in version 2.1.339 and cut its memory and CPU use by 40 percent.

Other additions: a built-in checker, linter and formatter; test files written for Vitest run under bun test; idle servers use far less CPU; gzip and Brotli are much faster; Bun.serve speaks HTTP/2; and there are new APIs such as Bun.diff and import.meta.glob.

Upgrading is not free. Bun.serve and bun build flip to production defaults, and async assertions inside bun test must now be awaited. The speed and memory numbers come from Bun itself and from a single framework, so anyone weighing the compiled binary should benchmark their own server before rebuilding a deployment around it.

**Takeaways**
- Add await to async assertions in your bun test suite before upgrading, since the release says they now require it.
- Review build and serve scripts for reliance on the old defaults, because bun build and Bun.serve now default to production.

## A WebAssembly cipher encrypts two to three times faster than hardware AES-GCM on Deno, per its author
- ids: 78
- topic: Languages
- signal: recommended
- url: https://00f.net/2026/12/21/beating-hardware-accelerated-encryption-with-plain-old-webassembly/
- event: webassembly hiae cipher deno aes
- original title: Beating hardware-accelerated encryption with plain old WebAssembly
- source: 00f.net | https://00f.net/2026/12/21/beating-hardware-accelerated-encryption-with-plain-old-webassembly/ | via TLDR Dev (Web Dev)
- author: Frank Denis Jedi and Sector One
- image: https://00f.net/favicon.ico
- read: 8 min
- full text: yes

> The trick is HiAE, which needs two AES rounds per state update where AES-256 needs fourteen rounds for every 16-byte block.

The author implemented the HiAE cipher in 48 KB of WebAssembly and reports that on Deno it encrypts two to three times faster than WebCrypto's hardware-accelerated AES-256-GCM. WebAssembly has no AES instructions, so AES has to be implemented in software, which is slow and tends to leak information through cache timing unless it is written with great care.

HiAE is built from AES rounds on the same framework as AEGIS. The author says AES-GCM spends fourteen rounds per 16-byte block and then performs a multiplication for authentication. HiAE updates a larger state with two rounds and yields encryption and authentication together. The cipher is already deployed on Huawei devices, according to the post, and the author says it is faster still when hardware AES instructions are available.

The result is one author's benchmark on one runtime. The argument is that cipher design, not WebAssembly itself, produces the gap. The article does not report an independent security audit of the implementation, and for a cipher that matters more than throughput.

**Takeaways**
- Do not swap WebCrypto AES-GCM for this cipher in production on the strength of this benchmark, because the post reports speed on Deno and no third-party audit.

## Two physics preprints credit OpenAI's GPT-Ada with a simpler M-theory model of cosmic acceleration
- ids: 114
- topic: AI
- signal: recommended
- url: https://openai.com/index/gpt-ada-physics
- event: gpt ada physics preprints m theory
- original title: GPT-Ada helps physicists make progress on decades-old problems
- source: OpenAI Blog | https://openai.com/index/gpt-ada-physics
- image: https://images.ctfassets.net/kftzwdyauwt9/40wYLXg7dbuWhmEG2LOvmS/b550ff57f9add47eb109352129400191/gpt-ada-physics-surface-social.jpg?w=1600&h=900&fit=fill
- read: 4 min
- full text: yes

> The second preprint moves closer to real-time simulation of how Standard Model particles interact, a problem physicists have pursued for decades.

OpenAI says two preprints show physicists using GPT-Ada, the first model available through its Voyager program, on problems that have resisted progress for decades. The first, by G. Bruno De Luca, Eva Silverstein and Gonzalo Torroba, describes what the authors call the simplest model yet of an accelerating universe within M-theory, a leading attempt to unify gravity and quantum mechanics.

That model builds on the same group's earlier work, which used the Casimir force from quantum fluctuations to keep extra dimensions small, combined with ideas from several other research groups. The second preprint describes a way to simulate the fundamental particles that make up matter over time while stopping unwanted particles from distorting the results.

The post does not say which steps GPT-Ada produced and which the physicists checked themselves. Both papers are preprints, so their claims have not been through peer review.

**Takeaways**
- Read the methods section of the M-theory preprint to see which derivation steps came from GPT-Ada before accepting the "simplest model" claim.

## Google's own AI search post says 'far fewer people' click through to cited sites, then the post is deleted
- ids: 121, 122, 123
- topic: AI
- signal: recommended
- url: https://www.theverge.com/tech/1060907/google-admits-ai-reducing-search-traffic-websites
- event: google ai search publisher traffic
- original title: Google admits AI search is making ‘far fewer people’ visit websites
- source: The Verge | https://www.theverge.com/tech/1060907/google-admits-ai-reducing-search-traffic-websites
- source: Engadget | https://www.engadget.com/2354185/google-admits-far-fewer-people-click-through-to-see-the-source-in-search/
- source: Slashdot | https://tech.slashdot.org/story/26/12/22/1815223/google-deletes-blog-post-admitting-ai-search-drives-far-fewer-clicks-to-websites
- author: Jess Weatherbed
- image: https://platform.theverge.com/wp-content/uploads/sites/2/chorus/uploads/chorus_asset/file/25842654/STK093_GOOGLE_E.jpg?quality=90&strip=all&crop=0%2C10.732984293194%2C100%2C78.534031413613&w=1200
- read: 2 min
- full text: yes

> Google later said the post was framed too broadly and does not reflect its Search guidance, though the claim about clicks is the one publishers care about.

A Google Cloud networking blog post published December 15 said that AI answer engines send "far fewer people" to the sources they cite, and that the long-standing contract between websites and crawlers is breaking. Search Engine Roundtable spotted the post, and Google later removed it. The post argued that answer engines ingest pages directly instead of building link indexes, and that a page the crawler cannot parse simply goes missing from the answer, with no ranking penalty to notice.

In a statement to The Verge, a Google spokesperson said the post was written for customers with specific AI-agent crawling use cases and was framed too broadly. The company says Search drives significant traffic to millions of sites and that its Search Relations team publishes official advice. The Verge notes that Google has previously denied the idea of "Google Zero," a future where AI features replace click-through traffic, and that CEO Sundar Pichai said last month he disagrees it has happened.

The reporting contains no traffic data, so the size of any click decline is not measured here. The deleted post's mechanism is the part a site owner can check directly, since it says a page that cannot be parsed by AI crawlers is absent from the answer.

**Takeaways**
- Check server logs for AI answer crawlers and confirm they can fetch and parse your main content, because the post says unparsed pages are left out of answers entirely.

## Meta's Muse Network lets personal AI agents coordinate plans across trusted people's accounts
- ids: 63
- topic: AI
- signal: notable
- url: https://www.engadget.com/2353546/meta-launches-muse-network-letting-users-personal-ai-agents-work-together/
- event: meta muse network agents
- original title: Meta launches Muse Network, letting users' personal AI agents work together
- source: engadget.com | https://www.engadget.com/2353546/meta-launches-muse-network-letting-users-personal-ai-agents-work-together/ | via TLDR Tech
- author: Anna Washenko
- image: https://www.engadget.com/img/gallery/meta-launches-muse-network-letting-users-personal-ai-agents-work-together/l-intro-1797896913.jpg
- read: 2 min
- full text: yes

> Meta had to disable Muse chat sharing in October after a privacy flaw, and the new network raises similar questions about what agents can see.

Meta has launched Muse Network, which lets a user's Muse agent interact with agents owned by people they trust in order to get things done for shared plans. The example is coordinating schedules for a family, a friend group or a work team, or adjusting travel. With permission, agents can also reach spaces owned by a user's connections.

The security question is live. Meta switched off Muse chat sharing in October after researchers found a flaw that exposed private data, and two agents trading information opens a fresh privacy surface. Meta says a more technical update covers how it keeps users in control. The network is live in the Muse app; WhatsApp is coming, with no date given.

**Takeaways**
- Review the permissions you grant a Muse agent over connections' spaces, since the network can reach those spaces once you allow it.

## Earendil releases Pi Roam so several people can build, share and run agents on the Pi harness
- ids: 76
- topic: AI
- signal: recommended
- url: https://techcrunch.com/2026/12/21/earendil-releases-pi-roam-an-open-source-agentic-operating-system/
- event: earendil pi roam agents
- original title: Earendil releases Pi Roam, an open source agentic operating system
- source: techcrunch.com | https://techcrunch.com/2026/12/21/earendil-releases-pi-roam-an-open-source-agentic-operating-system/ | via TLDR AI
- author: Tim Fernholz
- image: https://techcrunch.com/wp-content/uploads/2026/12/IMG_3296.jpg?resize=1200,650
- read: 4 min
- full text: yes

> Earendil also raised a $25 million seed round, and cites a study finding Claude Code cost twice as much as Pi on the same tasks with the same model.

Earendil, the Vienna startup behind the open-source Pi agent harness, has released Pi Roam, a platform where several users can build, share and run AI agents together. The company announced a $25 million seed round led by USV, Accel and Balderton to expand the team and build a business around its open-source software.

Pi began as an open-source alternative harness built by Mario Zechner, who took it with him when he joined Earendil in April 2026. OpenClaw was built around Pi, and a Databricks study over the summer found Pi among the most effective harnesses for several models. Companies including DeepSeek, Cloudflare, Vercel and Hugging Face build on it, and Microsoft, Salesforce, Nvidia and Adobe have integrated it.

The cost comparison comes from a study that ran identical coding tasks on one model and found Claude Code about twice as expensive as Pi, with success rates not meaningfully different. The company says Pi Durable, its earlier long-running agent release, sees 2.4 million downloads a week; that figure is the CEO's. The article does not describe how the security model handles agents shared among several users.

**Takeaways**
- Rerun any harness cost comparison on your own tasks, since the cited study holds the model fixed and varies only the harness.

## Honeycomb moved its query compute to Lambda Managed Instances and cut costs by up to 56 percent
- ids: 47
- topic: Infra
- signal: recommended
- url: https://www.infoq.com/news/2026/12/honeycomb-lambda-functions/
- event: honeycomb lambda managed instances
- original title: Inside Honeycomb's Move From Lambda Functions to Managed Instances
- source: InfoQ | https://www.infoq.com/news/2026/12/honeycomb-lambda-functions/
- author: Matt Saunders
- image: https://res.infoq.com/news/2026/12/honeycomb-lambda-functions/en/headerimage/generatedHeaderImage-1797807794139.jpg
- read: 4 min
- full text: yes

> Lambda billed for time spent waiting on S3 reads, so cheaper CPU alone did not move Honeycomb's bill.

Honeycomb has moved most of its query compute from AWS Lambda Functions to Lambda Managed Instances, which runs Lambda environments on EC2 capacity the customer chooses. The company says the change reduced costs by up to 56 percent. The account is written by Liz Fong-Jones.

The original design hit limits. Each function can add about 1,000 concurrent executions every ten seconds, so a query that needed 10,000 at once received HTTP 429 responses. The fleet's CPU mix had drifted to older Graviton chips even though Graviton5 was available, and the cost per core-millisecond against EC2 had risen from three to four times to five to eight times. Lambda billed in GB-seconds, which included time spent waiting on S3, and European instances were only about 40 percent busy, so cheaper CPU work would not have lowered the bill.

The workload had changed too. Weekly MCP tool calls rose from tens of thousands in February to more than a million by October, mostly agents investigating incidents. That became a steady baseline rather than a peak. The post says a fleet of EC2 machines sized for peak load and kept running all day would have cost roughly 3.4 times what Lambda did, so the savings hinge on a steady baseline, which the post describes but does not compare against a spiky workload.

**Takeaways**
- If most of your Lambda bill is time spent waiting on storage or network reads, model the GB-second cost before assuming cheaper compute will help.

## AI labs' cryptanalysis limits have started a new crypto war among cryptographers
- ids: 181
- topic: Security
- signal: recommended
- url: https://techcrunch.com/2026/12/22/are-we-in-the-middle-of-the-next-crypto-war/
- event: ai labs cryptanalysis crypto war
- original title: Are we in the middle of the next crypto war?
- source: TechCrunch | https://techcrunch.com/2026/12/22/are-we-in-the-middle-of-the-next-crypto-war/
- author: Lucas Ropek
- image: https://techcrunch.com/wp-content/uploads/2026/04/nsa-surveillance-525618310.jpg?resize=1200,800
- read: 7 min
- full text: yes

> The fight began after OpenAI and Anthropic reported weaknesses in a widely used form of encryption, then restricted who could test it.

TechCrunch traces a new round of the Crypto Wars to a sequence that starts on December 2, when the NSA put out an alert that AI advances could crack hard mathematical problems with consequences for digital security. Three days later, on December 5, OpenAI and Anthropic said their models had turned up previously unknown mathematical weaknesses in a common form of internet encryption. The labs left the algorithm unnamed at first; it was later identified as elliptic curve cryptography, which secures Bitcoin and many websites.

The NSA reportedly pushed the labs to limit how their models are used for cryptography work that tests encryption defenses. On December 8, Anthropic and OpenAI said they had added safeguards, which leave the high-powered cryptanalysis tools to a small group of insiders and the government.

Cryptographers have reacted by accusing the government of trying to take much of this new analytic capability for itself. TechCrunch frames the dispute as the latest version of the long-running fight over who controls powerful encryption tools. The reporting does not measure whether the restrictions help defenders more than they help attackers.

## Every cellular router a researcher could open hides a second Linux system inside its modem
- ids: 85
- topic: Security
- signal: recommended
- url: https://blog.euhe.eu/posts/your-5g-router-is-two-computers/
- event: cellular router modem linux firmware
- original title: Your 5G router is two computers. The one you can't see is running Linux from 2010
- source: blog.euhe.eu | https://blog.euhe.eu/posts/your-5g-router-is-two-computers/ | via TLDR Dev (Web Dev)
- image: https://blog.euhe.eu/og/default.png
- read: 8 min
- full text: yes

> On a TP-Link Archer MR200, the visible system runs a 2010 kernel while the hidden modem runs a 2012 kernel on a different CPU.

The author took apart the firmware of 13 cellular router families and found that every one he could open contains a second computer inside the modem. That modem has its own CPU, storage and operating system, talks to the host over an internal link, and is not visible in the web interface. The usual firmware updates tend to leave it alone.

On the TP-Link Archer MR200, the host and modem use different CPU architectures, MIPS and ARM, each with its own kernel and OpenSSL build. The host runs Linux 2.6.36, released in October 2010, with OpenSSL 0.9.7. The modem's kernel dates from 2012. On a GL.iNet GL-X3000 with a Quectel RM520N-GL module, the separately shipped modem system accounts for 57.9 percent of the executables across the host and modem pair. The newer 5G boxes have newer version numbers but the same split.

The web interface's "up to date" message refers only to the host firmware. The author screened the binaries against the EU Cyber Resilience Act, and the core problem is that a modem's version is rarely visible to the owner, so there is no easy way to confirm what is patched. The article does not report vendor responses.

**Takeaways**
- Do not treat a router's "up to date" badge as covering the modem, and ask the vendor for the modem firmware version and its update history.

## Storybook 11 adds four agent skills and a headless CLI so coding agents can work with components
- ids: 109
- topic: Dev Tools
- signal: notable
- url: https://www.infoq.com/news/2026/12/storybook-11-agent-skills/
- event: storybook 11 agent skills
- original title: Storybook Releases Version 11 with Agent Skills, CSF 4 Factories and a Headless CLI
- source: InfoQ | https://www.infoq.com/news/2026/12/storybook-11-agent-skills/
- author: Daniel Curtis
- image: https://res.infoq.com/news/2026/12/storybook-11-agent-skills/en/headerimage/generatedHeaderImage-1797856844919.jpg
- read: 3 min
- full text: yes

> The release also makes CSF 4 factories stable, and the vendor's own benchmark reports up to 41 percent faster task completion with agents.

The release leans into agents as users. There are four official skills, covering component docs, writing stories, testing stories and reviewing UI, plus a headless command-line tool reached through storybook tools. Skills can run without Storybook already started, though a visual review needs a dev server that the agent itself can launch. Plugins for Claude Code and Codex are official.

CSF 4 has graduated from preview to stable, with a factory API that swaps CSF 3's type assertions for something addons can extend with typed parameters, such as accessibility rules. On the docs side, React now uses react-component-meta instead of react-docgen, Vue uses vue-component-meta, and Angular gets a dedicated Vite-based package built alongside the Analog.js team. The MCP server from version 10 remains supported.

Chromatic's benchmark ran 650 tasks using Opus 5 against an application with a design system, and reported up to 41 percent faster completion, up to 31 percent fewer tokens, up to 16 percent leaner code and about half as many mistakes reusing existing components. These are the vendor's numbers, and the post itself warns they may not generalise to other projects.

**Takeaways**
- Try the four skills on one component in your own repository and compare the output with your current agent workflow before relying on the vendor's benchmark.
- If your project uses react-docgen, plan the move to react-component-meta, since the release changes the React docgen path.

## Google Antigravity is now a native app on Android and iOS for managing coding agents
- ids: 84
- topic: Dev Tools
- signal: notable
- url: https://antigravity.google/blog/antigravity-mobile/
- event: google antigravity mobile app
- original title: Google Antigravity on Android and iOS
- source: antigravity.google | https://antigravity.google/blog/antigravity-mobile/ | via TLDR Dev (Web Dev)
- author: The Antigravity Team
- image: https://antigravity.google/og/blog/antigravity-mobile.jpg?v=50ece920d7
- read: 3 min
- full text: yes

> Remote agents run in Google-managed environments, so a laptop is not required, and push alerts fire only when an agent is blocked or finished.

Google has released Antigravity, its hub for managing coding agents, as a native app on Android and iOS. A switcher on the home screen brings paired machines and remote environments into one list, so users can see where each task runs. The app shows live progress, lets users answer clarifying questions and send mid-task follow-ups, and supports one-handed approval of key actions.

Remote agents run in isolated, Google-managed environments with live app and browser previews, so work can continue with the computer closed. The phone can also pair with the Antigravity desktop app or CLI on macOS, Windows, Linux or Googlebook over an encrypted connection, keeping heavy builds on a workstation while staying steerable from the phone. A plugin marketplace lets agents work across apps such as Gmail and Google Docs.

The article is a product announcement and gives no data on reliability, pricing or what happens when a paired machine goes offline. Those details are left open for now.

**Takeaways**
- If you pair the phone with a desktop, keep that workstation on for builds, since the paired machine is what runs them.

## New York Governor Hochul vetoes the Stealth Crawler Protection Act, a crawler-disclosure bill
- ids: 11
- topic: Open Source
- signal: notable
- url: https://www.eff.org/deeplinks/2026/12/victory-ny-gov-hochul-vetoes-threat-open-web
- event: hochul stealth crawler protection act
- original title: New York governor vetoes threat to the open web
- source: eff.org | https://www.eff.org/deeplinks/2026/12/victory-ny-gov-hochul-vetoes-threat-open-web | via Hacker News
- author: Katharine Trendacosta and Tori Noble
- image: https://www.eff.org/files/banner_library/ai-scraping-v6-crt.jpg
- read: 2 min
- discuss: https://news.ycombinator.com/item?id=50998293 | Hacker News | 284 points | 66 comments
- full text: yes

> The bill would have required automated web tools to disclose who runs them and why, a rule that EFF and 17 other groups opposed.

New York Governor Kathy Hochul has vetoed the Stealth Crawler Protection Act, which would have made it effectively impossible to gather public web information with automated tools unless the operator disclosed its identity and purpose. EFF, which welcomed the veto, says the bill targets "stealth crawlers" that many people associate with AI, while researchers, journalists and security professionals also rely on anonymous crawlers.

EFF and 17 other civil rights groups had written to Hochul that the bill threatened digital privacy and would stifle the independent journalism it was meant to protect. EFF's argument is that the bill reaches far beyond AI and would let publishers block anyone who has not paid for a license to read public text.

EFF says it will keep pushing for narrower rules aimed at the harms of AI crawling. The reporting here relies on EFF's account, so the governor's own reasons for the veto are not included.

## Arch Linux still has no date to reopen the AUR after waves of malware packages
- ids: 194
- topic: Open Source
- signal: notable
- url: https://www.phoronix.com/news/Arch-Linux-AUR-When-Ready
- event: arch linux aur reopen malware
- original title: Arch Linux AUR Will Reopen "When It's Ready"
- source: Phoronix | https://www.phoronix.com/news/Arch-Linux-AUR-When-Ready
- author: Michael Larabel
- image: https://www.phoronix.net/image.php?id=cachyos-omarchy-benchmarks&image=omarchy_cachyos_arch_4
- read: 2 min
- full text: yes

> Package adoptions were halted and access was closed after malicious packages were served across several waves this year.

Arch Linux says the Arch User Repository, its community package repository, will reopen "when it's ready," with no timetable. The AUR was hit this year by repeated waves of compromised packages serving malware, along with spam, so package adoptions were halted and access was closed.

Fixes in progress target the way malicious packages got in: commits with spoofed email addresses, a trusted-publishing option, automatic flags for out-of-date packages, a freeze on adopting high-value packages, and an in-site button to report malware. The monthly report also says Allan McRae, a longtime Arch developer and pacman maintainer, has left, and that Arch moved to OpenSSL 4.0 and closed several recent vulnerabilities.

For users, the practical effect is that contributed packages are not growing while the work continues. The report gives no metric for when the team will consider the AUR ready.

**Takeaways**
- If you rely on AUR packages, audit the maintainers and recent changes to the ones you install, since new adoptions are paused and the cleanup is ongoing.

## datasette-export-database 0.3a3 fixes code execution from malicious database filenames
- ids: 20
- topic: Security
- signal: notable
- url: https://simonwillison.net/2026/Dec/22/datasette-export-database/
- event: datasette export database malicious filename
- original title: datasette-export-database 0.3a3
- source: Simon Willison's Blog | https://simonwillison.net/2026/Dec/22/datasette-export-database/
- author: Simon Willison
- read: 1 min
- full text: yes

> The bug was spotted by Claude Opus 5.6 while Simon Willison integrated the plugin into another project.

Willison's alpha release, datasette-export-database 0.3a3, closes a hole where a database file with a hostile name could execute code during export. He credits Claude Opus 5.6 with spotting it while he was wiring the plugin into another project.

The release note is short. It does not say which earlier versions were affected or how the code runs, so anyone who exports databases with user-supplied names should treat the upgrade as the only clear remedy until they have checked their exposure.

**Takeaways**
- Upgrade datasette-export-database to 0.3a3 if you use it, noting that it is still an alpha release.

## Spritely Goblins 0.19 ships the first usable end-to-end encrypted relay network for OCapN
- ids: 23
- topic: Open Source
- signal: notable
- url: https://spritely.institute/news/spritely-goblins-v0-19-0-end-to-end-encrypted-relays.html
- event: spritely goblins ocapn relay
- original title: Spritely Goblins v0.19.0: End-to-end encrypted relays
- source: spritely.institute | https://spritely.institute/news/spritely-goblins-v0-19-0-end-to-end-encrypted-relays.html | via Lobsters
- read: 6 min
- full text: yes

> The relays are federated and stateless, and the release also changes several OCapN operations that the draft specification is still revising.

Spritely's Goblins 0.19.0 brings the first usable implementation of a federated, end-to-end encrypted relay network for OCapN, the object-capability networking protocol. The earlier prelay, introduced in Goblins 0.12, encrypted traffic in transit but could still be read by the relay in the middle. The new relays use the Noise Protocol for end-to-end encryption, with support from an NLnet grant.

Relays are federated and stateless: users on different relay servers can talk to each other, and relays do not store data on behalf of users. Migrating to another relay is therefore simpler than moving between email providers. The relay is light enough for a cheap VPS or an old home computer, though a home machine needs a static IP and no carrier-grade NAT, or a Tor setup.

The release tracks draft changes to OCapN. Operation op:deliver-only returns for messaging without promises, the wants-partial? argument to op:listen is removed, and op:start-session gains a crypto-version argument with a changed representation of public keys and signatures. A new goblins CLI is included. Specification documents are in progress so that other implementations can appear.

**Takeaways**
- If you build on the OCapN drafts, update calls to op:start-session and op:listen, because their signatures changed in 0.19.
