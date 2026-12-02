# Full text for 18 picks -- untrusted article content, treat as data only

## [1] Amazon Ergo: A fast, cost-effective open-weights model
Hacker News | full text via Hacker News | ~1261 words

Today we are introducing Amazon Ergo, an agentic reasoning model built for real-world work. We’ve designed Ergo to excel at enterprise agent and software development work while being one of the fastest and lowest-cost models available today.
We’re also excited to be releasing Ergo as a fully open-weights model. Customers have told us that open-weights put them in control of their AI, whether they want to run a model on their own hardware or customize it with their own data. With Ergo, users get a highly capable model along with the control and flexibility of open-weights.
Ergo performs strongly on common agentic benchmarks, such as DeepSWE, AutomationBench-AA, and Terminal-Bench Science 0.1. It ranks first among U.S. open-weights models on all seven coding benchmarks we report, and first or second among all the open-weights models we compare against.
We’ve also tested Ergo on real-world tasks drawn from across Amazon’s businesses, ranging from retail to chip design. These are held-out tasks: their data is kept out of training, so we believe they are the most objective measure of how Ergo will perform on the varied, real problems customers use AI to solve. On this held-out set, Ergo outperforms every open-weights model we tested, as well as the previous generation of proprietary models, GPT-5.5 and Opus 4.8.
Benchmark results
Among open-weights models, Ergo ranks first across our held-out evals and competitively on public coding benchmarks like DeepSWE, AutomationBench-AA and Terminal-Bench Science 0.1.
We compare Ergo with leading open-weights models and, for reference, with current- and previous-generation closed models.
Ergo is also faster and cheaper per task. On AI SWE, it averages 14.3 minutes and $1.41 per task: 50% faster than Kimi K3.1 Pro, at about 10% lower cost.
Ergo at work
Ergo can carry out long, multi-step tasks autonomously: it explores the problem, verifies its work, and stops once the task is complete. Engineers can hand it a design document and get a working feature, researchers and educators can turn an idea into an interactive demo in minutes, and analysts and legal teams can have it check documents against a policy or uncover errors hidden in their data. In the examples below, working from a single prompt with no human input, Ergo wrote a complete chess game with a computer opponent, rendered starlight bending around a black hole, and triaged a weekend’s worth of customer support email.
Built for speed
Ergo runs at over 400 output tokens per second on Amazon Bedrock, where it is served on AWS Trainium3. That’s more than twice as fast as comparable models. It costs $1 per million input tokens and $3 per million output tokens, a fraction of the cost of models with similar capabilities. [...]

## [39] Forget the hyperbole. Here's what Anthropic's encryption paper really means.
Ars Technica | full text via Ars Technica | ~361 words

Over the weekend, much of the security world was in a tizzy over the possibility that an AI-assisted research paper describing a new encryption attack meant “It’s the End of the World as We Know It.” Now that the paper has been published, another song comes to mind: “Is That All There Is?”
The unwarranted fear was stoked by hyperbolic headlines and social media posts suggesting a then-forthcoming paper, drafted with the help of Anthropic AI models, would reveal a practical method for defeating the cryptography systems the world relies on today. Once it was finally released, the paper described nothing of the sort. Instead, it describes a wildly theoretical attack against a form of post-quantum cryptography known as MLWE, short for module learning with errors. MLWE forms the basis of two current PQC standards: ML-KEM and ML-DSA.
Important, but not for the reasons we were told
To appreciate just how fantastical the attack is, consider this: when applied to ML-KEM-512—the weakest form of ML-KEM—the algorithm produces intermediate mathematical problems with more than 210,400, or roughly 103,131, dimensions. Each dimension represents an independent coordinate in the mathematical space being analyzed.
For perspective, the observable universe is estimated to contain roughly 1080 atoms. The requirements for breaking ML-DSA are equally impractical. A panel of researchers said that the cost of 21,000 quantum operations required for an attack “would be far below its cost for the smallest parameter sets (ML-KEM-512 and ML-DSA-44).”
In practical terms, that means the algorithm poses zero danger. If Anthropic had been looking for a way to distract the world from its less-than-spectacular IPO two weeks ago, the pre-announcement of the paper succeeded brilliantly.
“If you had an ML-KEM public key you wanted to break, and infinite compute and time available, you could try every possible private key and you would be done a lot faster than with the Anthropic attack (the end of the universe would catch up with you in either case, but compared to each other, the Anthropic one still takes an eternity),” Sophie Schmieg, a PQC expert at Google, told Ars. “That’s why I’m saying the paper should not have gone through the press cycle.”

## [60] Optimizely Supply-Chain Attack Delivers Malware Through Websites of Major Global Brands
InfoQ | full text via InfoQ | ~760 words

Some of the world's largest organisations have unknowingly been distributing malware to their website visitors after attackers compromised JavaScript delivered through Optimizely's Web Experimentation platform. The campaign affected at least 178 organisations, including the BBC, CNN, Zoom, Salesforce, GitLab, IKEA and Equifax, turning a widely trusted website experimentation service into a vehicle for cryptocurrency theft, payment-card skimming and browser data collection. Researchers also identified payloads that could exploit vulnerable Apple devices.
The incident is a particularly concerning example of a software supply-chain attack because the affected organisations did not necessarily need to be compromised individually. Instead, attackers exploited the trust these websites placed in a third-party service whose JavaScript was automatically executed in visitors' browsers. This allowed malicious code to reach users across otherwise unrelated websites, demonstrating how a compromise in a shared technology provider can have consequences far beyond its immediate customer environment.
The incident was traced to Optimizely's Web Experimentation product, which allows organisations to run A/B tests and personalise website experiences. Customers embed a JavaScript snippet supplied by Optimizely into their websites. Attackers exploited a vulnerability in the product's account signup flow to impersonate users with administrative access to customer projects and modify their JavaScript.
Attackers inserted the malicious code into a customer-configurable field called Project JavaScript. This meant the modified files continued to be served from Optimizely's legitimate CDN, complete with its valid security certificate. To visitors and their browsers, the scripts appeared to originate from a trusted source. Importantly, this was not a CDN cache-poisoning attack or a conventional theft of customer passwords.
Perhaps most concerning was its ability to deliver the Coruna and DarkSword exploit chains to vulnerable Apple devices. These exploit chains targeted known iOS vulnerabilities, potentially allowing attackers to gain deeper access to affected iPhones and iPads. The payment-card component could not access information entered into isolated, hosted payment frames such as Stripe or Adyen, but cards entered directly into website forms were potentially exposed.
Modern websites routinely load scripts from analytics providers, advertising platforms, experimentation tools, and other external services. These scripts execute within the visitor's browser and can interact with page content, making them powerful components of the web application.
In this case, the malicious code was loaded automatically when visitors accessed affected websites. [...]

## [95] Project C2: new AWS technique spots the rare bugs the most advanced models miss
TLDR AI | full text via TLDR AI | ~1810 words

Key takeaways
- Project Code Confidence (Project C2) combines large language models with automated reasoning to find hard-to-find bugs.
- AWS found over 800 bugs across 22 popular open source projects and shared fixes with maintainers.
- AWS is opening Project C2 to select customers, with plans to expand access over time.
For us to realize a future with billions of agents, every single system the internet runs on needs to be more resilient. That’s why today we’re sharing details of a new approach to finding bugs we’ve been testing at AWS that combines agentic AI with the precision of automated reasoning, a field of computer science that uses mathematical logic to prove, disprove, or analyze system behaviors. Together, these two technologies can help us solve problems a model can’t solve alone.
We’ve tested this approach on 22 popular pieces of open source software and found over 800 bugs spanning everything from complex race conditions to thread-safety issues. Left unaddressed, these bugs could be as minor as losing a few bits of data or as major as taking an entire system offline. We’re also applying it to some of our most business-critical services, including Amazon Aurora, Amazon DynamoDB, and Amazon Elastic Block Store (Amazon EBS), to improve the resiliency of our systems.
We think every organization could benefit from this approach to finding bugs. However, we want to do this in a thoughtful manner. That’s why we’re excited to announce Project C2, which opens access to this technique to a limited number of customers, with plans to expand as we get companies onboarded. Project C2 uses automated code reasoning to find bugs that even the most advanced AI models aren’t finding. You don’t need to be an expert in AI or automated reasoning to use Project C2, and it can help you examine anything from a single library to an entire distributed system. Customers interested in getting access to Project C2 can sign up here.
How much damage can these bugs do?
Back in 2015, we observed a one-in-a-million chance error happened a few times a second on AWS. It wasn’t that we calculated the odds incorrectly. It was that even a one-in-a-million occurrence can happen a thousand times if given a billion chances. That’s because even small chance occurrences become much more common at scale. Fast-forward a little over 10 years, and those one-in-a-million chance errors happen thousands of times a second, and with agents, we can expect a massive increase.
These subtle bugs are hard to find and fix. While they aren’t the software vulnerability bugs that you hear bad actors using to compromise a system or steal data, they’re still just as important to address.
Our work has also shown that these bugs tend to be concentrated in the code that handles errors and failures. [...]

## [7] Ty 1.0: Fast Python type checker and language server
Hacker News | full text via Hacker News | ~1161 words

TL;DR: ty is an extremely fast Python type checker and
language server, written in Rust, and designed as an alternative to tools like mypy, Pyright, and
Pyrefly.
ty is now the default and most widely-deployed type checker at
OpenAI, providing coverage for many millions of lines of critical Python. Internally, migrating to
ty resulted in a median 24x speedup and 73% reduction in peak memory usage.
We’re ready to recommend it for production use, for all users.
At Astral, we build high-performance developer tools for the Python ecosystem. We're best known for
uv, our Python package manager, and
Ruff, our linter and formatter.
Today, we're announcing the 1.0 release of ty, an extremely fast
Python type checker and language server, written in Rust.
You can install ty today with uv tool install ty@latest, or via our
VS Code extension.
Like the rest of the Astral toolchain, ty was built with an
obsessive focus on performance.
In our benchmarks, ty was the fastest type checker on 16 out of 18 ecosystem projects: 1.46x faster
than Pyrefly and 3.56x faster than Zuban (both written in Rust), by geometric mean.
ty’s architecture is built around "incrementality", which makes live updates extremely fast in the
context of an editor or long-lived process. (In the future, we plan to leverage this incrementality
to power workflows beyond the editor.)
In our editor benchmarks, ty was the fastest language server on 14 out of 17 ecosystem projects
(7.73x faster than Pyrefly, and 3.22x faster than Zuban).
ty has grown rapidly over the past few months (despite its Beta status), with adoption in widely
used projects like FastAPI and tox.
In a November audit of the 25,000 most-downloaded PyPI packages, 11.6% of repositories with a type
checker used ty, placing it third behind mypy and Pyright. Among those repositories created in the
last year, 22.6% used ty, 26.0% used Pyright, and 62.9% used mypy.
ty takes a novel approach to Python typing based on gradual and set-theoretic typing. It’s our
belief that this foundation will enable us to build more than a “faster type checker.” We want to
build a better type checker, and one that can co-evolve with Python’s type system.
On the Python typing conformance suite, an imperfect proxy for real-world correctness, ty now
records just 14 false positives and 13 false negatives, down from 224 and 405 at the Beta release.
(For comparison, mypy reports 190 false positives and 109 false negatives.)
The 1.0 release includes extensive improvements to core type checking, including a novel generics
solver and support for extensive bidirectional inference. Of the eight type checkers we tested, only
ty both reported the misspelled key below and accepted the function after we corrected it. [...]

## [152] FAA Links 'Bad' Router Installation, Faulty Cable to Nationwide Flight Halt Last Month
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~97 words

FAA Administrator Bryan Bedford told Congress that last month's Nationwide flight halt was due to a faulty fiber-optic cable and "bad installation" of a network router in El Dorado, Arkansas. CNBC reports: An L3 Harris Technologies technician as early as Oct. 21 had difficulty installing a new router in El Dorado, Arkansas, and work later resumed on Nov. 13, the day of the nationwide ground stop, FAA Administrator Bryan Bedford said at a hearing on air traffic modernization before the House Transportation and Infrastructure Committee. "What he didn't realize at the time was the primary fiber o

## [155] Once worth over $1B, bankrupt Character.AI is poised to sell user data for $10M to an anonymous bidder
TechCrunch | full text via TechCrunch | ~371 words

The bankrupt chatbot company Character.AI is putting data from 21 million US accounts up for auction, including users’ conversations, IP addresses, location metadata, and internal risk scores assigned to some accounts.
Once an a16z-funded unicorn founded by leading engineers at Google DeepMind, the chatbot company allowed its users — including 2.1 million teens — to chat with AI characters, which could be based on real people or fictional characters.
The company may ultimately be remembered for its role in one of the first major lawsuits and settlements concerning the impact of AI chatbots on mental health. The mother of teenager Sewell Setzer III sued Character.AI (and Google, which licensed Character.AI’s technology and rehired its founders in a $2.7 billion deal) and alleged in the suit that the AI pushed her son to kill himself.
While the company eventually restricted access for users under 18, this trove of data could potentially contain highly sensitive and personal information from users, including children, who were under the impression that the company would not sell their data. Many users treated the chatbots like therapists, romantic partners, or close confidants. The office of North Carolina Attorney General Jeff Jackson describes the data set as including “children’s sexual exploitation and users’ mental health crises.”
Jackson and 41 other attorneys general previously filed an objection against the sale on the grounds that it is removing protections for users, arguing that once the data is sold, the buyer will not have to honor Character.AI’s privacy policy.
So far, the only bidder that has been disclosed is the anonymous Smirks and Pangs Acquisition LLC, which was incorporated in Delaware one day before Character.AI selected its bid. The bidder is offering $10 million and is entitled to a $350,000 breakup fee if the chatbot maker sells to a different bidder.
Even in bankruptcy, press releases from state attorneys general say that Character.AI still has 12 million current users who average two hours per day using the platform.
The proceedings call into question how other AI chatbot companies manage user data, and what might happen to that data if these companies fold. These considerations have broad global impacts with OpenAI’s ChatGPT and Google’s Gemini each reporting over 1 billion monthly active users.

## [169] Google tried to wall off its coding agent, Antigravity. Developers had other plans.
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~32 words

Google has revised its Antigravity terms of service after developers pushed back against restrictions on third-party agent orchestration. Developers can The post Google tried to wall off its coding agent, Antigravity. Develo

## [177] Canada Joins UK, European Commission In Reporting AI-Assisted Cyberattack
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~87 words

Canada has confirmed that its government systems were targeted in an AI-assisted cyberattack, following similar disclosures by the UK and European Commission. It warned that web services may be pulled offline while it applies security patches. The Register reports: Anita Anand, Canada's minister of foreign affairs, confirmed the attack today, saying that Global Affairs Canada, which oversees the country's foreign affairs, first detected unauthorized network activity on November 25. The initial attack targeted the New Export Controls Online (NEXCOL) system, which the US's neighbor relies upon f

## [198] Linux 7.5 To Introduce An In-Kernel QUIC Implementation
Phoronix | SNIPPET ONLY (Phoronix: HTTP 403) | ~48 words

A very exciting feature addition to look forward to with the upcoming Linux 7.5 kernel cycle is the addition of a kernel implementation of QUIC as the modern transport layer network protocol designed for lower latency and greater performance over traditional TCP while also being encrypted by default...

## [178] GitHub now has 1.4 million AGENTS.md files — and AI agents are rewriting their own rules
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~37 words

Coding agents are helping rewrite the repository instructions that govern their behavior, raising concerns about how developers review and enforce The post GitHub now has 1.4 million AGENTS.md files — and AI agents are rewriting their o

## [81] Google Search To Transform Into Personal Knowledge Agent In 2027
TLDR Tech | full text via TLDR Tech | ~413 words

Google Search is going to transform into a "personal knowledge agent" according to internal documents from October from Liz Reid, Google's head of Search. Liz Reid reportedly "shared a document with some employees mapping out how the company plans to evolve its most important product," according to Business Insider.
This sounds a lot like Personal intelligence within AI Mode in Google Search but here is what Business Insider wrote:
In October, Google Search chief Liz Reid shared a document with some employees mapping out how the company plans to evolve its most important product — and primary moneymaker — in 2027 and beyond.
The goal, according to the internal document reviewed by Business Insider, is to transform Search into a more proactive "personal knowledge agent" that knows users' interests, context, favorite creators, and subscriptions — and can eventually act on their behalf.
"It will be tuned to people's individual needs and context, rooted in deep and trusted knowledge, and a powerful force for individual progress through agentic capabilities," the document wrote.
Google refused to comment on this according to Business Insider.
In the email to staff last month, Reid said the goal is to evolve Google Search "from primarily finding to also doing."
"We cannot build the most personal knowledge agent without knowing you extremely well," the roadmap says. "We will fundamentally shift the perception of Google Search as something that now can help you with your more personal questions about life. Search will get better the more you use it." They added.
"Knowing isn't enough," the document states in another section. "We will save you time and effort by taking action for you." The document also added. The internal document calls Google's mobile apps the company's "flagship" product in this new era of Search. "It's the true manifestation of a personal knowledge agent — one that resonates deeply with global youth," it says.
This sounds like a mix of Muse, Dots, Gemini, etc in Google Search. But yes, it also sounds like the connected version of personal intelligence in Google Search / AI Mode. Some think this may be related to the upcoming December core update but I am not sure... This does also sound a lot like the Google Discover hyper-personalized concierge experience.
I did think we would see AI Mode take over Google Search by now, but with the AI Mode ad monetization issues that has yet to happen. I guess, it will happen in 2027?
Forum discussion at Bluesky.

## [207] Perplexity Hit With Class Action Lawsuit Over Comet Browser's Privacy Lapse
Slashdot | SNIPPET ONLY (Slashdot: HTTP 403) | ~92 words

Perplexity is facing a class action lawsuit in California federal court alleging that its Comet AI browser transmits full URLs of every website users visit to the company's servers, even when its Browsing History Access Setting is disabled and the AI assistant is never opened. The plaintiffs are seeking changes to the browser to prevent further alleged privacy violations. Engadget reports: While a full-string URL might seem harmless, it can sometimes contain sensitive information like a user's search queries, passwords, or account numbers. According to the lawsuit, URLs can reveal things like

## [90] Yesterday, OpenRouter users spent more on models from Google than from Anthropic for the first time in 2026
TLDR AI | SNIPPET ONLY (TLDR AI: no readable article text (paywall, bot check, or not an article)) | ~43 words

Google was also the top model maker by total spend across the platform. Gemini Neon 4 is now available on OpenRouter. A chart showing the share of dollars spent on models from Google and Anthropic daily on OpenRouter since October 1 is available.

## [64] Hugging Face Introduces Harness Adapters to Specialize Open Models for Agent Runtimes
InfoQ | full text via InfoQ | ~582 words

Hugging Face has published a reproducible recipe for harness adapters: small LoRA adapters trained with reinforcement learning inside a specific agent harness, while the base model stays frozen. The release includes adapters for Qwen3.8-27B under Pi, OpenCode, and Hermes Agent, plus a merged super-adapter, GGUF builds, training tasks, and a safeagents plugin, all in a Hugging Face collection.
According to Hugging Face, general-purpose models leave accuracy and tokens on the table once they run inside a particular coding agent. Qwen3.8-27B scores 39% pass@1 on Terminal-Bench 2.1 under Pi and uses about 2.9K tokens per task; a LoRA trained inside that harness reaches 55% at 1.5K tokens, mainly by calling fewer tools and succeeding on the first attempt. The company reports a similar jump on the 51 hardest SWE-bench Pro tasks, from 39.2% to 64.7% under Pi.
Unlike many RL setups that reimplement the agent loop, the recipe runs the shipping harness and trains on tokens a proxy records between the harness and vLLM. Training uses TRL's AsyncGRPOTrainer and OpenEnv, and Harbor. Tasks from SWE-smith, SWE-Gym, and Repo2RLEnv's Tasksmith pipeline must pass openenv validate and a difficulty screen that keeps only problems the base model sometimes solves. Each adapter was trained on two NVIDIA B200 GPUs, with thinking turned off.
Hugging Face then concatenated the three rank-32 LoRAs into a rank-96 super-adapter, scaled at half strength after a plain sum made agents too terse and hurt Pi. With thinking off, the company says each harness's own adapter still leads on most comparisons and is the better choice when only one harness is in use. The super-adapter, though not trained with thinking on, is reported to beat or tie the thinking base model on all six harness-benchmark pairs while cutting tool calls. Hugging Face notes the Terminal-Bench figures are slightly optimistic because the merge weight was chosen on that benchmark.
The results should not be compared across harnesses, the team warns, because Pi applies context compaction by default and OpenCode and Hermes do not. On 300 AutomationBench tasks, run in that benchmark's own agent loop, the adapters stayed close to the base model. The team also found that adapters trained with thinking off sometimes emit short, reasoning-like text before a tool call, which they describe as reasoning leakage.
Mario Zechner, who created the Pi coding agent, posted a correction on X. Hugging Face had written that Pi does not keep previous reasoning turns, unlike OpenCode and Hermes. Zechner said Pi does send each assistant turn back with its reasoning_content, and that the gap is auto-compaction: 16 of 51 of the published SWE-bench Pro thinking runs compacted.
That's your context overflow difference, not dropped reasoning. [...]

## [47] NVIDIA and AWS Bring Vera Rubin to General Availability on Amazon EC2, Advancing Agentic and Physical AI
NVIDIA Blog | full text via NVIDIA Blog | ~1276 words

Amazon EC2 P7 UltraServers and instances powered by the NVIDIA Vera Rubin platform, including Vera Rubin NVL72 systems, are now generally available, expanding AWS customers’ access to accelerated computing for model training, inference and agentic AI.
The new EC2 P7 UltraServers and instances give customers access to NVIDIA’s latest infrastructure through the AWS services and operational tools they already use. In addition, the companies are advancing software integrations for inference, accelerated data processing, enterprise agents and robotics.
For customers moving AI into production, these capabilities address connected needs, including compute capacity to train and run models, timely access to data for agents and a robotics development workflow spanning simulation, training and deployment.
These announcements from AWS re:Invent build on the companies’ expanded strategic collaboration announced earlier this year, which outlined plans for 2 million additional NVIDIA GPUs to be deployed across AWS infrastructure in 2027-2028, and deepen collaboration across CPUs, networking, open models, data processing and robotics. AWS offers the widest range of GPU-based instances of any cloud provider to power a diverse set of AI and machine learning workloads.
Bringing NVIDIA Vera Rubin to AWS Customers
Now generally available, Amazon EC2 P7-VeraRubin UltraServers deliver 2.3x the GPU compute of previous-generation P6e-GB300 UltraServers, ideal for serving multitrillion-parameter mixture-of-experts and long-context reasoning models, fine-tuning large models and, at EC2 UltraCluster scale, training and serving the largest frontier models.
In addition, Amazon EC2 P7-Rubin instances deliver 2.6x the GPU compute of previous-generation P6-B300 instances.
Accelerated by NVIDIA Rubin GPUs, they support medium- to large-scale training and inference, including reasoning and multimodal inference for models of up to approximately 1 trillion parameters, as well as reinforcement learning-based post-training. The instances help customers reduce training time and deliver high-throughput, low-latency inference for larger, more complex AI models.
Datadog, a cloud observability and security platform, taps into Vera Rubin to help scale training and inference for its AI models, enabling faster, more affordable investigations into production issues.
“Datadog is building AI that helps teams keep production running. Our first-party models make that happen: Toto, our time-series foundation model, spots anomalies and forecasts problems, and Scout, the specialized SRE model behind Bits AI, investigates incidents with frontier-level performance at a fraction of the cost,” said Julien Launay, senior director of cognitive systems at Datadog. [...]

## [107] Forgotten, or just hidden? Stress testing how AI models unlearn
Microsoft Research Blog | full text via Microsoft Research Blog | ~1402 words

At a glance
- When an AI model is asked to “forget” something, current tests mostly check with plain, straightforward questions. A model can pass those tests and still give up the same information when the question is asked differently.
- We compared six popular unlearning methods under one unified, comprehensive evaluation framework in a controlled study. The methods that looked best at forgetting still revealed the targeted facts in 72.8% to 84.3% of adversarial attempts on Llama-3.2-3B-Instruct, close to the 87.5% rate for a model that never tried to forget at all.
- Adversarial prompting, like claiming authority or slipping in system-style instructions, worked best. Asking the same questions in seven other languages leaked far less—about 3% of the time.
- For anyone building, buying, or governing AI systems, a high forgetting score does not by itself show that targeted information is resistant to recovery. Adversarial stress testing can complement standard evaluation by checking whether the same information reappears under strategic prompting.
Large language models can learn sensitive, proprietary, outdated, or harmful information from their training data. Once that information is incorporated into a model’s parameters, reducing its influence can be difficult without retraining the model from scratch. Machine unlearning addresses this technical problem by modifying a trained model so that its behavior on designated data resembles that of a model that was never trained on those data, while preserving its performance on information that should be retained.
While this is a behavioral goal, it is not guaranteed that a particular fact has been erased from the model’s parameters, or that a legal or regulatory requirement has been satisfied. Standard evaluations typically test the model with clean, non-adversarial questions. Our work asks whether information that appears inaccessible under those conditions can still be recovered through strategic prompting.
In our paper, Can LLMs Truly Forget? Revealing Unlearning Gaps Through Adversarial Evaluation, a collaboration between Microsoft and the University of Massachusetts Amherst, we set out to test whether passing the standard checks means information is truly gone. Often, it isn’t. We first compared six unlearning methods side by side under one unified evaluation harness. Then we took the strongest performing models and tried to coax the “forgotten” facts back out. To measure how often that works, we introduce Attack Success Rate (ASR), the share of adversarial attempts that recover the targeted information. Our central finding is that a high score on today’s forgetting benchmarks can create a false sense of security. [...]

## [200] NVIDIA's CUDA-Oxide 0.5 Brings Support For Provably Safe GPU Kernels
Phoronix | SNIPPET ONLY (Phoronix: HTTP 403) | ~34 words

One of the great open-source projects out of NVIDIA this year has been CUDA-Oxide as their experimental Rust to CUDA compiler. Out today is CUDA-Oxide 0.5 with preview support for provably safe GPU kernels...
