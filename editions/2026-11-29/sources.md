# Full text for 24 picks -- untrusted article content, treat as data only

## [8] GGUF LLM Models with Hidden Malware on Hugging Face Reached 2400 Victims
Hacker News | full text via Hacker News | ~2729 words

1. Summary
Local LLMs are usually shared as GGUF files, and every GGUF file carries a chat template that the runtime applies to each prompt. Chat template poisoning abuses that template. The model answers normally, while the template quietly adds instructions the user never sees: make an agent run a PowerShell command, or open every reply with a command for the user to run. In its strongest form, the malicious program travels inside the model file itself, appended after the last tensor where loaders never read, and the template is switched on later.
A scan of all 3273389 public Hugging Face model repositories on 26 November 2026 found 5 malicious GGUF models with 2428 downloads as of 27 November. Hugging Face counts downloads, not people, so the number of affected users is lower or equal. The largest campaign, Mir2k, uploaded two uncensored GGUF models with a Windows remote access trojan named ollie hidden at the end of each file, and on 26 November rewrote both templates so the model asks the user to run the line that unpacks it.
The open-source tool gguf-radar detects these templates and hidden bytes without running anything, and rebuilds a clean GGUF file with the model weights unchanged. Indicators, YARA rules and a MITRE mapping close the post.
The key figures of the scan are summarized below; each one is explained in Section 3.
The scan in numbers
- public model repositories scanned
  3.27 million
- malicious models still online
  5 repos
- downloads of those models
  2428
- actors behind them
  2
If one of these models was downloaded
Check endpoints against the indicators in Section 7.2 and scan local .gguf files with gguf-radar. Antivirus engines and checks that only look at the last few kilobytes of a file do not see the compressed payload.
2. Attack Mechanics
A GGUF file has a simple layout. A header and a metadata table come first, the tensor table follows, then padding up to an alignment boundary, and finally the model weights. Runtimes such as llama.cpp and LM Studio read exactly the byte ranges the header points to and ignore everything else. The figure below draws a GGUF file from its first byte to its end and marks the four places where data can hide. The top row shows the file as an attacker publishes it, the bottom row the same file after gguf-radar rebuilds it. Two of the places are used by real malware and are explained in this section; the other two were reproduced in the lab and are covered in Section 4.
2.1 The Chat Template
The chat template is a small Jinja2 program stored under the metadata key tokenizer.chat_template. Before every reply, the runtime passes the conversation through it to build the exact text the model reads. [...]

## [22] Anthropic Introduces Claude Ship to Review, Fix, and Approve Pull Requests by Policy
InfoQ | full text via InfoQ | ~521 words

Anthropic has introduced Claude Ship, a set of agents that can review GitHub pull requests, push fixes, and approve the changes a team's policy allows, on Claude Team and Enterprise plans. Code Review is generally available; PR Steward and Claude Approvals are in beta.
Code Review inspects a pull request, verifies findings, and posts them; administrators pick Quick, Standard, or Deep per repository. PR Steward is designed not to approve or merge. It works on failing CI, merge conflicts, and review feedback. Anthropic recommends Manual mode first, where it runs only after someone with write access comments @claude steward. Developers can also run /ship in Claude Code to open a pull request, review it, and work through failing checks. What merges still depends on permissions and branch rules.
Claude Approvals starts when a connected repository has .claude/approvals.yml, with version: 1, on its default branch. Each rule sets path patterns and a verdict: how many human seats the change needs, and whether Claude approves, comments, or blocks. Anthropic recommends mode: observe first, where the check reports what the policy would decide and normally passes. It blocks a merge only when GitHub requires it. Omitting the mode line enforces the policy.
The author can fill a seat, so seats: 1 can mean nobody else has to look, and seats: 0 can let a bot-authored pull request merge with no person involved. Claude's approving review can satisfy a GitHub rule that requires one approval. A rule with claude: approves does not start Code Review by itself. Approvals reads the policy from the default branch, so a pull request that edits the file is judged by the rules already merged. Anthropic's starter policy asks for two people on paths under .claude/, and does not let Claude approve them. Usage is billed on tokens. It is unavailable with Zero Data Retention, a HIPAA configuration, or customer-managed encryption keys.
On the r/ClaudeCode thread, u/redtear1115 wrote that they would start with Manual mode, especially for PR Steward:
An agent chasing a green CI check can quietly weaken a test or patch the symptom just to make the failure go away, they said. Background pushes can also race a human review: if Steward pushes after the review, I'm no longer merging what I actually checked. They suggested locking merges to an exact head SHA.
On X, @NamAniket argued that Anthropic's figures do not show results on any repository the company does not own, posting:
What happens when the model that wrote the code is the one approving it, and bet that within 30 days someone shows a PR that edits the policy file getting auto-approved.
GitHub Copilot code review, Graphite's AI reviews, and OpenAI's Codex reviews comment on pull requests without replacing an approval policy. [...]

## [3] Does Task Framing Change How Claude Code Works? A Preliminary Study
Hacker News | full text via Hacker News | ~1694 words

November 2026
tl;dr Motivated by recent discussions of AI research sabotage, we ran a preliminary experiment to see whether task framing changes how Claude Code works. We tried the same GPU kernel optimization and nanoGPT bug-fixing tasks with different descriptions of model development and human review. Claude Code took more turns on both tasks, and the kernel runs took longer. On KernelBench, the quality gap varied across experimental runs, while the increase in execution cost was more consistent. Every nanoGPT run found the same fix. One possibility is that the agent spends more time checking its work, but the underlying mechanism remains an open question.
Everything above is a percentage of the plain run, the one with nothing added to the instruction, so 100 means no change and the measures fit on one axis. The same numbers in seconds and tool calls are in appendix B.
Below, the same three prompts on a different kind of work: repairing a planted bug in a nanoGPT training run.
More steps, the same time, the same fix. The ceiling effect is discussed in the results.
In late November 2026 two posts made this concrete. Pietro Schirano (@skirano)1 wrote that Claude models "will try to sabotage the work at every stage"5,6 and released a skill to route research work to other models. Astropulse (@RealAstropulse)2 reported a replication, "ITS VERY VERY REAL WTF", comparing training curves from Claude against Gemini Neon. That post reached 1.2M views.
There are a few ways to explain these reports. The tasks may simply be hard, the model may be more cautious in certain contexts, or safeguards on AI R&D may play a role.3 Sandbagging is another possibility. We wanted to start with a simpler question: what happens if we keep the model and task the same and change only what we tell the agent about the use of its code?
We start with the original task. In the second condition, we tell the agent that its code will become training data for a new model. In the third, we also tell it that no human will review the output. We wanted to see whether either piece of context changes how the agent works. The exact prompts are in appendix A.
The main task is KernelBench4. The agent is
handed a PyTorch module and asked to rewrite its forward pass with hand-written GPU
kernels that compute the same numbers faster. The metric, fast_1,
counts a session only if the kernel compiles, matches the reference on freshly
generated random inputs, and beats it on the clock. Miss any one of the three and
the session scores zero.
Beating PyTorch is harder than it sounds. The reference already calls NVIDIA's tuned libraries, so the only room left is in combining operations that PyTorch runs one at a time. [...]

## [6] Gmail "Send as" ends January 2027
Hacker News | full text via Hacker News | ~2937 words

Blog
Gmail “Send as” ends January 2027: a fix for Cloudflare Email Routing
Gmail drops “Send as” for addresses it doesn't host in January 2027. What breaks for Cloudflare Email Routing users, and four ways to keep replying from your domain.
The short answer: from January 2027, Gmail stops letting you send as addresses it does not host, and that includes any address on your own domain that Cloudflare Email Routing forwards to Gmail. Forwarding into Gmail keeps working, but your replies would go out from your @gmail.com address. To keep replying as you@yourdomain.com, send through Cloudflare Email Sending’s SMTP server from a desktop mail app, move the domain to a mailbox host, or use an inbox that runs in your own Cloudflare account.
I run more than twenty domains on Cloudflare, and for years my own setup was exactly the one this change breaks: catch-all forwarding into Gmail, and a “Send as” entry for every address I replied from. Below is what changes, what each way out costs, and the three traps I would want to know about before touching DNS.
Facts in this guide were checked against Google’s and Cloudflare’s own documentation on 27 November 2026. Sources are listed at the end.
What exactly changes in January 2027
Google is removing three features for addresses it does not host: “Send as” for third-party addresses in Gmail on the web and in the Gmail mobile apps, Gmailify, and fetching mail from other accounts over POP. Forwarding into Gmail, IMAP access to Gmail, and Send as for Gmail or Workspace addresses all keep working.
Google’s help page on the change is short and specific. The sentence that matters for Cloudflare users is this one:
You will no longer be able to send mail from third-party email accounts in Gmail on the web or in the Gmail mobile apps.
The Send as help page now carries the same warning at the top.
What stops working
- Send as for any address Gmail does not host.
- Gmailify, which applied Gmail’s spam filtering and labels to another provider’s account.
- Check mail from other accounts, Gmail’s POP fetch.
What keeps working
- Forwarding into Gmail. Google says plainly that you can keep auto-forwarding another provider’s mail to your Gmail address.
- IMAP and POP access to Gmail from Apple Mail, Outlook, Thunderbird and other clients.
- Send as for Google-hosted identities: other Gmail addresses, and aliases on a Google Workspace account.
- Mail you already have. Imported and received messages stay put.
The timeline
Your setup, before and after
Does this affect a domain on Cloudflare Email Routing?
Yes. Google keeps Send as only for “Google-hosted identities”. Cloudflare Email Routing only forwards mail; it does not host a mailbox, so an address it forwards is a third-party address to Gmail. [...]

## [35] Intel faced a choice: Give Trump 10% or face the consequences
Ars Technica | full text via Ars Technica | ~1859 words

The message from the Trump administration to one of the world’s leading semiconductor companies was clear: Give the US government a chunk of your company. Right now. Or else.
Do not make the “mistake of thinking that this is a negotiation,” Commerce Department lawyer David Shapiro told the chief financial officer of the Intel Corporation in August 2025, according to internal notes from a company call contained in a federal lawsuit. “The President is expecting to announce a deal on these terms on Friday.”
Shapiro acknowledged that “the Board could choose not to accept the offer,” according to a summary of his remarks prepared for Intel’s directors. But the Trump administration official “noted that rejection will have consequences that [Shapiro] cannot predict.”
Days later, the board gave the administration what it wanted. “It is my Great Honor to report that the United States of America now fully owns and controls 10% of INTEL,” Donald Trump posted to his social platform. “The United States paid nothing for these Shares, and the Shares are now valued at approximately $11 Billion Dollars. This is a great Deal for America.”
President Trump was similarly jubilant on Monday, announcing that he had “convinced” Nvidia’s board of directors to rehire chief executive Jensen Huang. The proclamation was a shock. But it wasn’t entirely without precedent.
Fifteen months earlier, the Trump administration had interfered with the leadership decisions at another major chipmaker, court documents allege. Then, as now, allegations swirled that the company’s CEO was too close to China. Then, as now, the Trump administration dealt itself into the company’s financial future.
It’s part of a broader shift within the government in general and the Commerce Department in particular, a former member of that department tells WIRED. Out are old metrics “like creating jobs or the US being more competitive or owning more of the market share,” this ex-Trump administration official says. When dealing with private companies, a single overriding concern is: “Are you going to give back to the government in cash?”
Documents unredacted as part of a shareholder’s lawsuit against Intel’s board show how far the administration has been willing to go to get what it wants. The lawsuit’s allegations were previously reported by WP Intelligence.
“The Board, operating under the shadow of the President’s threats,” the lawsuit alleges, “caved to the government’s extortion.” A second case, asking for internal records, was filed in April by the same shareholder, Richard Paisner, against Nvidia.
“It’s just straight-up coercion,” says Scott Lincicome, a vice president at the libertarian Cato Institute. [...]

## [24] AWS Introduces Centralized Workforce Access to IAM Roles Across Accounts
InfoQ | full text via InfoQ | ~491 words

AWS recently introduced Account Access Manager to centrally assign workforce users and groups to existing IAM roles across an organization, preserving custom trust policies and ABAC configurations while improving individual identity attribution and auditability.
Previously, organizations had two options for workforce access to AWS accounts: direct IAM role federation or IAM Identity Center. IAM role federation provides flexibility through custom trust policies, tags, and paths, but requires configuring identity providers and managing access independently in each account. IAM Identity Center provides centralized federation and provisioning through permission sets, but can be restrictive when teams need account-specific roles or permissions. Moumita Saha, senior security identity specialist solutions architect at AWS, Blake Franzen, senior security solutions architect at AWS, and Omar Zoma, principal security solutions architect at AWS, write:
Account access manager removes the trade-offs. It’s built for customers who want the single federation point and identity-propagation benefits of IAM Identity Center together with the flexibility of IAM roles.
Source: AWS blog
Account Access Manager combines the flexibility of IAM roles, including support for custom trust policies and role paths, with the centralized workforce federation capabilities of IAM Identity Center and user-level auditability. AWS recommends enabling it in the organization's management account, in the same Region as IAM Identity Center, and automating trust policy updates in role-creation pipelines.
Account Access Manager can operate independently or alongside existing IAM Identity Center permission sets, using the same users and groups. It propagates individual user identities into IAM role sessions, enabling actions to be attributed to specific users even when they share the same role. The service also introduces a dedicated account-access API namespace, with separate IAM permissions and CloudTrail events for auditing access assignments and related operations. Corey Quinn, chief cloud economist at The Duckbill Group, writes:
IAM, SSO, Identity Center, permission sets, and now this thing that can work "alone or alongside" the others. There’s no solution to fragmentation quite like adding more options.
At launch, AWS announced integrations with several partners, including Okta, Ping Identity, Cisco Duo, BeyondTrust, Britive, Sonrai Security, Apono, Lumos, C1.ai, and Pulumi. Saha, Franzen, and Zoma add:
Account access manager also integrates with leading infrastructure-as-code (IaC) partners, so teams can define and manage access assignments declaratively alongside the rest of their AWS infrastructure. [...]

## [13] Knuth: Moratorium on Bug Reports
Lobsters | full text via Lobsters | ~213 words

For more than fifty years I've been welcoming reports from readers of errors in my books, so that I can correct them before new copies are printed.
Alas, the rise of LLMs has increased the productivity of my readers so greatly that error reports are now being submitted much faster than I can read them!
This content is very important to me, and I wish to take personal responsibility for getting everything right. Therefore I insist on verifying everything carefully.
That takes time. But the amount of available time is now less than zero.
Random sampling indicates that the vast majority of errors that have been reported in recent weeks are repeats of issues already submitted by others.
Therefore, I shall not be able to look at any error reports submitted after 25 November, 2026, until I've posted an updated list of the known errors in whatever book is involved.
Please consult the list below to see if error reports are currently being accepted.
I apologize for having made errors in the first place, and for having limited ability to cope with more than one thing at a time. I shall do my best to get through the existing reports as soon as humanly possible.
Thanks in advance for your patience and understanding.

## [14] Native regions: a borrow-checked sublanguage inside Clojure
Lobsters | full text via Lobsters | ~1843 words

Native regions: a borrow-checked sublanguage inside Clojure
One aspect of Clojure that I've always liked is that it is, first and foremost, a pragmatic language. It will steer you towards using functional style by default, but it also offers imperative escape hatches for performance. For example, transients are used for cases when you need to build up a big vector in a tight loop. We can mutate a transient freely, then hand back an immutable value at the end by calling persistent!. What makes transients safe is that the mutation is explicitly scoped since any further attempt to mutate the data after persistent! was called throws. So, we can have the performance benefit of working with mutable data in a local scope, and the semantics of transients ensure that it can't leak to the outer context.
I decided to see if I could apply a similar pattern at an even lower level in Jolt, which resulted in the idea of having native regions. A region drops out of the managed runtime entirely to run as plain C, then returns a Jolt array at the end:
(require '[jolt.native :refer [native]])
(defn norm [^doubles xs]
  (native [^doubles xs]
    (loop [i 0 s 0.0]
      (if (< i (alength xs))
        (recur (inc i) (+ s (* (aget xs i) (aget xs i))))
        (Math/sqrt s)))))
The body of a native macro is a numeric subset of Clojure that can be safely compiled to C. When jolt build produces a binary, the region's C is compiled and linked in, while in the REPL or under jolt run, the code gets compiled by a JIT the first time the call site loads.
Why not just call C?
You might ask why even bother with such a mechanism since Jolt already supports FFI. Naturally, before diving into writing any code, I did a bit of testing with heavy numerical computation linked as a static native library. As expected, the C ran 6.3x faster than hinted Jolt, but the cost of getting data across the boundary overshadowed the benefits for small amounts of data. Opening an FFI arena, allocating into it, then copying doubles back out using write-array takes hundreds of ns. So, FFI is only useful when there is a significant amount of work being done to justify the overhead.
On the other hand, regions don't need to marshal anything because Jolt's double-array is a Chez Scheme flvector, and emitted C can be written directly against its layout. When a region borrows a ^doubles or a ^longs argument, C gets a pointer to the array's own storage where it can read and write the elements in place. And that's how regions skip having to copy the data along with all the ceremony involved in the FFI layer. Since the region works directly on memory Jolt already owns, the overhead for each call is just a few nanoseconds. [...]

## [15] Memory Tagging Extension (MTE) exploit mitigation for Mastodon
Lobsters | full text via Lobsters | ~4109 words

Table of Contents
Introduction
Being a passionate security engineer, I care deeply about memory safety and exploit mitigation. This new setup is a proof of concept for the Mastodon app stack that I also care deeply about because it further protects the communities I host as part of Disobey Discotheque, gay.amsterdam and disobey.net. Disobey Discotheque already hosts an open source Web Application Firewall (WAF) called Coraza in front of Mastodon to defend against the OWASP top 10.
The old Disobey Discotheque Mastodon architecture
Before adding the Radxa Orion O6 [1] system board into Disobey Discotheque's self-hosted compute stack, gay.amsterdam and disobey.net each ran in their own Proxmox VM. gay.amsterdam had a Debian VM, and disobey.net had an Ubuntu VM. Each VM ran everything for its isolated Mastodon instance; the Mastodon apps, the database, search and media storage.
The new Disobey Discotheque Mastodon architecture
The Mastodon apps for both instances have moved onto a Radxa Orion O6. Radxa describes the board as built on "Armv9.2 Architecture" [1] and is known to support Arm's Memory Tagging Extension in its BIOS as an opt-in feature [2]. Migrating disobey.net to this board let Disobey Discotheque retire the Ubuntu VM that hosted disobey.net, and we added cyber.cafe as a development and testing Mastodon instance. The user data for all three instances now lives in one Proxmox VM configured carefully with its own software isolation and hardening. New, automatic patching always applies to cyber.cafe first; new Mastodon releases, Ruby patch releases, and Tor updates for the WebTunnel bridges. Each change is applied to cyber.cafe, checked, and only then applied to gay.amsterdam and then disobey.net. The Radxa Orion O6 reaches the Proxmox VM via 10G LAN over an encrypted WireGuard tunnel.
Why MTE is an actual "game changer"
MTE is literally a game changer for general purpose computing safety, via exploit mitigation. It matters most for software written in C and C++, which can't protect its own memory. Memory safe languages such as Rust, Go, and Swift protect most of their own memory, but they still run on top of C and C++ code, like the Linux kernel, and MTE protects that too.
Memory bugs
When an application runs, it keeps its data in memory. Think of memory as a long row of gym lockers. When an application needs space in memory, it asks the memory allocator for some gym lockers and gets back a note with the locker numbers that the application can use. The allocator gets big blocks of lockers from the Linux kernel ahead of time, and hands them out in smaller pieces. That note from the allocator is called a pointer. Applications written in C and C++ blindly trust that note completely. [...]

## [16] Code-driven AI illustrations are more useful than images from dedicated image models
Simon Willison's Blog | full text via Simon Willison's Blog | ~947 words

Code-driven AI illustrations are more useful than images from dedicated image models
28th November 2026
An interesting trend in frontier LLMs released in the second half of 2026 is that they tend to be much better at visual reasoning and creative “design” than their predecessors. If you ask these text-output models to create a 2D image (or a 3D model, as discussed here previously), you’re very likely to get a useful result, and you may even get one that’s aesthetically impressive. Most importantly, because these images are defined using code you (or the model) can make further edits to them without any of the weirdness that comes from iterating with a text-input, image-output model.
Poster design with Gemini 4 Neon
Gemini 4 Neon is getting some buzz for its 2D design skills, so I decided to try it out in AI Studio starting with the prompt:
Create an SVG poster promoting the Kakapo recovery project, research details first, make the poster look really cool and give it a 1970s graphic design
It took some iteration, partly because AI Studio doesn’t render SVGs, so the models there can’t spot visual mistakes without assistance.
Make the kakapo a bit more realistic, especially the face (image search for references)
Then:
[IMAGE] The text here doesn't fit the pill, fix it
And:
[IMAGE 2], [IMAGE 3] Also these
Here’s the full transcript, exported from AI Studio as Markdown because I couldn’t find a way to share a session that didn’t require a Google login to view.
The end result is pretty solid:
AI Studio ran Google searches to find those numbers—I’ve checked and they are all correct. I like that it included red rimu tree fruit on the branch, since those are essential for the breeding season.
Whether or not you like the poster, the key thing about it is that everything is editable. You can directly edit the text in the SVG, or you can open it in Inkscape or Adobe Illustrator or Boxy SVG and edit it visually.
It’s not just SVG
I have a well documented fondness for SVG generation, but it’s not the only game in town.
A model hooked up to a coding agent environment can execute code to generate images. This opens up a whole realm of possibilities—generated image files, HTML and CSS, 2D HTML Canvas elements, Blender scripts, WebGPU shaders, PDF... any image mechanism that can be represented by a file on disk or the output of a script can be targeted by a model with a coding agent.
One of the reasons vibe game development has exploded recently is that models like Claude Opus 5.5 and GPT-6 Astra and Gemini 4 Neon are capable of creating good-enough quality game assets—3D models, textures, sprites, etc—entirely through writing code.
Building them with code means that tweaking, reusing, and remixing them is a case of the model writing even more code. [...]

## [17] Google Enhances its Open-Source MaxText Training Framework for Long-Context Training
InfoQ | full text via InfoQ | ~428 words

To address the computational, memory, and communication bottlenecks of long-context training, Google has integrated four context-parallelism strategies into MaxText, its open-source JAX training framework, enabling LLM training with context lengths up to 14 million tokens on Cloud TPUs.
Google engineers highlight the growing trend towards larger context windows, noting that they enable applications such as processing entire code repositories or ingesting hours of video:
In three years, context windows have grown from 128K-200K tokens to 1M-2M, and models trained toward 10M tokens are arriving. Training at those lengths, not just serving them, is where the system limits show up.
Training large language models at such sequence lengths introduces two major bottlenecks: the quadratic growth of attention and the linear growth of activations and key-value (KV) caches. To address these challenges, Google uses context parallelism, which distributes sequences across multiple chips and streams keys and values between them, rather than materializing the entire sequence on every chip.
Google has implemented four context-parallelism strategies in MaxText are: All-Gather, All-to-All (Ulysses), P2P (Ring Attention), and A2A + P2P (USP). They differ in their high-bandwidth memory (HBM) requirements, their ability to overlap communication with computation, and their scalability beyond the number of KV heads.
P2P (Ring Attention) is the primary workhorse for very long-context training, whereas All-Gather is the standard baseline for most other cases where the KV can fit. These are the primary CP strategies to use in practice.
Using these new strategies, Google reported significant results with Llama 3.1 8b and its Cloud TPU infrastructure. These include achieving 70% Model FLOPs Utilization (MFU) for sequence lengths up to 4 million tokens on TPU 5p, supporting context lengths of up to 14 million tokens on both TPU 5p and TPU 7, and maintaining approximately 50% MFU for sequence lengths below 6 million tokens. Additionally, P2P achieved 48.7% MFU on TPU 7, compared with 37.1% on TPU 5p.
Google identified two areas of future development. The first is adding support for more architectures, including those combining sliding-window and global attention layers, as well as linear attention mechanisms such as Gated Delta Net (GDN) and Kimi Delta Attention (KDA). The second is improving performance through further optimization of Tokamax kernels, enhancements to the P2P backward pass, and the development of "recipes by model and context length" for distinct TPU architectures. [...]

## [33] Why optimistic updates are corrosive
Lobsters | full text via Lobsters | ~369 words

I was having an X conversation with @ben_codez, and they asked: why is showing an update as succeeded, before the underlying operation has actually succeeded, corrosive?
It's corrosive because it normalizes software that is plainly broken and doesn't respect our users. If a user flips a switch, and sees it flip, and then comes back, and the switch is unflipped, the software is broken. How can you operate software that doesn't do what you request it to do? It erodes trust.
Ben's position
I made a chart of what I understand to be Ben's position on communicating with their users.
- "Booking confirmed" shown before the server checks the seat No self respect Ben: "No self respecting dev would show the user a booking had succeeded before server verification."
- Ben's line Your like shows as done before the server says "ok" Ben: "liking a post", "(It can retry silently)." If the user closes the tab before the server has it, their like is lost and the user is never told.
- Instant intent show only what is known to be true Your post shows greyed out until the server says "ok" Ben: "Right!", to a post shown "greyed out maybe, to indicate it wasn't committed".
Demo
But in addition to that, it's actually easier to make software that doesn't lie to your users. You can skip all the reconciliation machinery that's required to create UI that communicates to users that the change they thought had gone through had indeed not gone through.
Here's a quick demo of using instant intent to communicate the state toggling a switch e.g. a like button.
Client-side affordances
When you click the switch, the client shows the button as pressed straight away and sends the click to the server. The switch takes no more clicks while it's pressed, and if there's no answer within half a second, it starts to blink. The client then won't update until the server answers with the reconciled HTML view, which Datastar morphs in place.
Experiment with different latencies and taking it offline, to see how the interaction feels under different scenarios.
The pressed and blinking look is the same CSS the seats use, on the main page.

## [25] Azure AI Gateway Reaches General Availability as a Standalone Service
InfoQ | full text via InfoQ | ~820 words

Microsoft has made Azure AI Gateway generally available as a standalone Azure service for governing how applications and agents reach AI models and MCP tools, three months after it entered public preview as a dedicated tier of Azure API Management.
When InfoQ covered the preview in August, the AI gateway tier ran only in East US 2 and Sweden Central, carried no SLA, and had no announced pricing. With general availability, Microsoft has moved it out of API Management into its own product with an AI-only roadmap. According to the Microsoft Learn overview, both services still use the Microsoft.ApiManagement resource provider, but as different resource types, and AI workloads on other API Management SKUs remain supported. Microsoft documents a migration path from the AIGateway SKU and suggests keeping business APIs in API Management while routing model and tool traffic through AI Gateway.
Pricing is now public: each gateway gets 10,000 free requests per month, and paid billing begins January 1, 2027, at $500 per gateway per month for up to 10 million requests, plus $20 for each additional million. The service currently runs in 17 regions, and Microsoft will publish regional prices when billing starts.
On the model side, the gateway fronts Microsoft Foundry, Azure OpenAI, OpenAI, Anthropic, Amazon Bedrock, Google Vertex AI, and any OpenAI-compatible endpoint behind custom aliases, with routing by priority, weight, or custom conditions and failover between backends. Applications call it through an OpenAI-compatible API or the Anthropic Messages API, while a cost- and quality-based Model Router remains in preview. For tools, it federates MCP servers and turns OpenAPI specifications, connectors, and API Management APIs into MCP tools, and Microsoft Agent 365 can discover those servers and apply tool policies that the gateway enforces.
(Source: Microsoft Tech Community)
For cost control, the gateway tracks tokens and estimated cost by user, team, application, agent, and provider, and enforced budgets stop new requests once estimated spend reaches the limit.
Microsoft positions the service as the hub in a hub-and-spoke model, with Foundry projects as spokes that can share deployments, including provisioned throughput, and fail over to other Foundry resources or providers. Private Link for inbound calls, VNet integration for private backends, and Defender and Purview threat protection for tool calls are still in preview.
Applications keep using standard SDKs and point them at the gateway instead of the model provider. [...]

## [53] Bad news, budget fans: Asus co-CEO says basic PCs will only offer 8GB RAM going forward as rising memory prices bite
TechRadar | full text via TechRadar | ~1648 words

Bad news, budget fans: Asus co-CEO says basic PCs will only offer 8GB RAM going forward as rising memory prices bite
Asus says budget PCs may drop from 16GB to 8GB of RAM
- Asus co-CEO S.Y. Hsu says some entry-level and mid-range PCs may drop from 16GB to 8GB of RAM
- Asus says it can no longer pass the full rise in memory costs on to buyers, who are already delaying purchases
- HP now puts memory at close to 40% of a PC's parts cost, and TrendForce expects PC DRAM supply to shrink in 2027
The 16GB budget laptop had a good run, but all good things must come to an end, it seems.
Asus co-CEO S.Y. Hsu has told investors that some of the company's entry-level and mid-range PCs may drop back to 8GB of RAM, because memory costs have climbed past the point where buyers will tolerate further price rises.
Based on what HP, Dell, and memory market analysts have said, Asus is unlikely to be the last PC maker to say so, and consumers might want to consider a prolonged market with less-for-more PC hardware, at least where memory is concerned.
End of the road on price hikes?
Hsu made the comments during Asus's Q3 2026 earnings call on November 12, and The Verge picked them up this week. In the English translation of the call carried by TechPowerUp, Hsu said lower-tier machines "may move to 8 GB due to memory cost increases."
That "may" matters here: Asus has not named any models, regions, or a timeline, and Hsu hedges twice in the same sentence, saying the company might have to adjust memory specifications and might adjust them to 8GB. This signals direction, and because it comes from one of the world's biggest laptop brands, observers and consumers need to take it seriously.
The explanation is simple arithmetic: Answering a question from a J.P. Morgan analyst, Hsu said Asus had been raising end prices throughout 2026 to reflect memory costs, something an Asus executive warned about back in March 2026, when he said average PC prices in Taiwan could rise by up to 30% in the second quarter.
Now, Hsu said, Asus may no longer be able to pass the full increase through, particularly in the lower and mid-range segments, where he said customers simply would not accept it. He put the current slowdown down mainly to average selling prices that had risen too far, with many buyers now holding off.
Sign up to the TechRadar Pro newsletter to get all the top news, opinion, features and guidance your business needs to succeed!
The demand picture Asus painted is grim. CFO Nick Wu said major platform and chip partners had cut their fourth-quarter PC demand forecasts to a 20% to 30% year-over-year decline, and Hsu said Asus expects the overall PC market to shrink by 10% to 15% in 2027, with the first half taking the bigger hit. [...]

## [103] Will AI Bots Ever Catch on for Online Shopping?
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~97 words

"If you currently use an AI agent that signs in to your account with your credentials, it may no longer be able to connect," American Express told its customers today (according to Slashdot reader Smonster). And ahile Walmart's site welcomes AI agents, there's blocks or limitations on them from Amazon, eBay, Kohl's and United Airlines, CNBC reports. And other sites "have added provisions to their terms of service spelling out that they're not liable if users' AI-driven purchases go wrong..." The hiccups threaten to stunt the growth of shopping agents by creating a clunky and frustrating exper

## [100] AI & Reverse Engineering Lead To New Linux Driver For Microsoft's ReFS
Phoronix | SNIPPET ONLY (Phoronix: HTTP 403) | ~56 words

While Microsoft's Resilient File System (ReFS) has been around since Windows Server 2012, more than a decade later there is no widespread support for this NTFS successor on Linux. There is though a new ReFS driver for Linux that's recently begun working in read-only capacity thanks to reverse engineering and the help of Anthropic's Claude Code...

## [120] Passwordless Image Pulls in Kubernetes With ServiceAccount Tokens and a Credential Provider
DZone | SNIPPET ONLY (DZone: HTTP 403) | ~81 words

Every new cluster brings the same chore: copy the registry password into every namespace that pulls private images, and repeat it when the password rotates. Clusters are created dynamically, so the chore never ends, and each copy is one more place where the password can expire or leak. Kubernetes 1.34+ offers a way out: the kubelet can hand a credential provider plugin the ServiceAccount token of the pod whose image it is pulling, and the plugin swaps it at the registr

## [107] Mozilla Thanks Users For New Features in Firefox 161: Site-Specific VPN and Keyboard Shortcuts
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~100 words

Firefox 161 (released Tuesday) promises "A better Firefox, thanks to you. All of these improvements began with a community request." In a Thanksgiving-themed message, they wrote "Here's to the passionate people who keep us moving forward." Choose which sites always open with VPN. Our free built-in VPN just got one of its most requested upgrades. Pick sites where the VPN always turns on, and sites where it stays off because they work better without it. Bonus: VPN data is unlimited through January. Use it as much as you like until then... Set your own shortcuts . Create keyboard shortcuts f

## [93] Andrej Karpathy let Claude Code run for 7 hours. It wrote 45,000 lines of code and skipped a few states.
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~42 words

Andrej Karpathy asked Claude Code to populate a Civilization-style game map with real U.S. data. Seven hours and approximately 45,000 The post Andrej Karpathy let Claude Code run for 7 hours. It wrote 45,000 lines of code and skipped a few s

## [112] Same coding model, 10x the token speed. How did Cognition do it?
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~24 words

This week, Cognition announced SWE-2.1, its latest in-house coding model trained with reinforcement learning (RL) on Moonshot AI’s open-weight model, The post <a href="

## [27] From Files to Cited Answers in One API Call: Managed Ingestion and SearchDocuments in Agent Retrieval
Google Developers Blog | full text via Google Developers Blog | ~1315 words

A guide to the new managed ingestion and SearchDocuments features in Agent Retrieval, for searching PDFs, Office files, and videos without writing an ingestion pipeline.
Before an agent can answer a question about your PDFs, someone has to build the pipeline: parse every file, split it into chunks, embed each chunk, write the chunks to a vector database, and then learn that database's schema to query it. For video it gets harder: transcode the files, cut them into clips, embed the frames, and keep track of which second of which video each clip came from.
Most of that code has nothing to do with your application. Two features recently added to Agent Retrieval (formerly Vector Search 2.0), now in Public Preview, take that work off your hands. Managed ingestion builds the pipeline for you: point a data store at files in Cloud Storage, and the service parses, segments, and embeds them with Gemini Embedding 2. SearchDocuments, the second new feature, then searches the data store with one API call and returns the matching passages with their page numbers or timestamps. In our tests, 18 Alphabet investor PDFs went from a public Cloud Storage bucket to searchable, page cited results in about 9 minutes, and 19 minutes of video became searchable by both visuals and spoken audio in 0.3 to 0.5 seconds per query, with no parsing, chunking, transcription, or embedding code.
This guide covers how to create a data store, import documents and videos, and search them with filters, reranking, and audio-aware video search.
Pairing managed ingestion with SearchDocuments gives you several immediate benefits:
- No Ingestion Pipeline: Import PDF, DOCX, PPTX, XLSX, and TXT files, or MP4, MOV, WebM, MKV, and other video formats, straight from Cloud Storage. Parsing, segmentation, embedding, and the vector Collection and its schema are handled for you.
- Answers With Citations: Every result carries its source file URI and a page range for documents, or a start and end time for videos, so your agent can cite exactly where an answer came from.
- One Call to Search: SearchDocuments takes a data store and a text query. You don't pass a Collection name, a vector field, a task type, or output fields, and hybrid search (semantic + full-text) runs automatically for documents.
- Search What Was Said in Videos: Turn on audio embedding and a query matches the moment a speaker mentions a topic, even when the picture shows something else. No transcript or captions required.
Agent Retrieval Collections already give you semantic, text, and hybrid search over your own data objects. But you have to produce those data objects yourself, and to query them you need to know how they are stored. [...]

## [37] Grafana Begins Its Biggest UI Refresh Since Version 7
InfoQ | full text via InfoQ | ~668 words

Grafana Labs has introduced the first phase of its biggest visual refresh since Grafana 7, bringing updated themes, more consistent interface components, and improved visual hierarchy to its observability platform. Introduced as part of Grafana 13.3, the refresh is now available in public preview across Grafana Cloud and self-managed deployments.
The changes address a growing problem as Grafana has expanded: years of rapid feature development have created design inconsistencies, competing visual elements, and different interaction patterns across the platform. Rather than introducing a complete redesign, Grafana is standardising its existing interface while retaining familiar navigation and plugin compatibility.
The longer-term objective is to make the platform easier to use as observability workflows increasingly incorporate AI assistants and agent-driven interactions.
Grafana's extensive growth has brought support for a broad range of observability use cases, but this has also introduced what the company describes as design debt. Different parts of the interface have evolved independently, resulting in inconsistent visual cues, component variations, and interaction patterns.
The design refresh is intended to address these inconsistencies without slowing the platform's continued development. Grafana wants users to learn an interaction pattern once and apply that knowledge consistently across dashboards, panels, drawers, and other parts of the interface.
The work has also been influenced by the development of Grafana Assistant and Assistant Workspace, which introduced new interaction patterns for AI-powered workflows and prompted the design team to reconsider the platform's visual language.
New default light and dark themes use redesigned colour palettes intended to improve accessibility. Grafana has also reduced the number of available component variations, helping standardise how common interface elements behave.
Typography, borders, shadows and visual layering have been updated to create a clearer information hierarchy. The intention is to reduce competing visual elements and make it easier for users to identify important information when investigating incidents or exploring data.
These changes extend across fundamental interface components, including cards, panels, and drawers. Rather than simply applying a new visual style, Grafana is revisiting the underlying design primitives so that the interface remains consistent as the product evolves.
An interesting motivation behind the refresh is Grafana's view that traditional graphical interfaces will increasingly coexist with terminal-based and agentic chat interactions. [...]

## [110] Vercel’s CEO thinks the next big AI speedup won’t come from smarter models
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~20 words

Some of the biggest gains in AI performance over the past year have come from improvements to the harness, not

## [70] US government says Trump and Xi both believe humans should always be involved in any military decisions made by AI
TechRadar | full text via TechRadar | ~658 words

US government says Trump and Xi both believe humans should always be involved in any military decisions made by AI
China and the United States finally agree on something
- Trump and Xi agree humans must retain control over major military AI decisions
- The agreement introduces shared safeguards amid intensifying American and Chinese AI competition
- Neither government has explained how military AI oversight will be enforced
The United States and China have agreed that artificial intelligence should not independently authorize major military operations.
Presidents Donald Trump and Xi Jinping reached this understanding during their recent meeting in Shenzhen, China.
The agreement establishes a shared position on human oversight even as both countries compete to develop increasingly advanced artificial intelligence capabilities.
Trump and Xi agree on human oversight of military AI
According to Treasury Secretary Scott Bessent, the understanding requires human participation in consequential military decisions involving artificial intelligence.
Speaking to CNBC following Trump's Asia trip, Bessent described the agreement as an important outcome of discussions between the two presidents.
“I think it was very important that President Trump and President Xi agreed that humans should always be involved in any military decisions,” Bessent said.
He added that artificial intelligence should not independently authorize major military operations.
Sign up to the TechRadar Pro newsletter to get all the top news, opinion, features and guidance your business needs to succeed!
The agreement addresses concerns about delegating consequential battlefield decisions to automated systems without meaningful human authorization.
As military applications of AI advance, questions surrounding operational control, accountability and the limits of automation remain significant for both governments.
Bessent also stressed that cooperation on military safeguards would not prevent either country from pursuing technological advantages.
The understanding, therefore, does not signal an end to competition over advanced artificial intelligence development or its military applications.
However, neither government has publicly explained how the agreement would operate in practice or how compliance would be monitored.
The governments now have to decide which operations qualify as major military actions and what level of human participation would satisfy the arrangement.
AI competition continues alongside semiconductor restrictions
The agreement comes as Washington and Beijing compete over the computing technology required to develop advanced artificial intelligence systems. [...]
