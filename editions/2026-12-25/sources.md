# Full text for 30 picks -- untrusted article content, treat as data only

## [8] Backdoor in upstream anacron since Dec 2025
Hacker News | full text via Hacker News | ~685 words

Message-ID: <CAHe7fjLt4GbuJA3_iifaV3HcXJ7fZVisknayqD_0VQ5Doa+E_A@mail.gmail.com>
Date: Wed, 23 Dec 2026 23:59:00 -0800
From: Charlie Schaezlein <cschaez@...gle.com>
To: oss-security@...ts.openwall.com
Cc: Joshua Graham <jpginc@...gle.com>, Anthony Weems <amlw@...gle.com>, 
	Drew Monroe <drewmonroe@...gle.com>
Subject: backdoor in upstream anacron since Dec 2025
Hello,
During an audit of Debian packages, we discovered a backdoor in anacron
affecting versions 2.3-46 through 2.3-53. This backdoor allows an attacker
to run a 4KB payload matching a specific sha256 hash as root. The specific
payload is unknown, but presumably is a stager that runs additional code.
This backdoor was added in
https://salsa.debian.org/debian/anacron/-/commit/2ae4c0027845700e4ac8a9031c1804a0b318c8eb
to fix https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=1120956, a bug
reported by the author of the commit. The bug fix adds support for checking
the hashes of anacron files, but hides a backdoor in the new code.
Specifically, in readtab.c, the following error message list was added:
  static const char * err_msgs[] = {
    "No error",
    "%s: number out of range on line %d, skipping",
    "%s: invalid hash information on line %d, skipping. Use -H to
generate:\n"
      "$ anacron -H /usr/sbin/anacron\n"
      "Hash for anacrontab:\n"
"AAAAAAABKCDX8ts7Ik86X-Q2VTTTxku_iT9TKb6r1pjTxl-5OWTQHS91c3Ivc2Jpbi9hbmFjcm9u",
    "%s: Unknown named period on line %d, skipping",
    "Invalid syntax in %s on line %d - skipping this line",
  };
The backdoor adds code to read_tab that checks if a specific
/tmp/anacron-XXXXXXX file exists and is exactly 4KB. If this check passes,
the backdoor loads a hidden hash from the error message in env_hash_line
and calls the new parse_line function to base64 decode the error into a
sha256 hash.
   // in this snippet, line == data
   if ((r = parse_line(line, &assign, hash)) == -1 && err_val > 0)
    {
        snprintf(data, sizeof(data), err_msgs[err_val], anacrontab,
line_num);
        xdebug("Invalid env %s", data);
    }
The env_hash_line function then stores a backdoor job in sen_job_rec, which
is later copied to first_job_rec in check_hash_env. [...]

## [1] Dutch court orders Meta to halt sales of smart glasses in the Netherlands
Hacker News | full text via TechCrunch | ~335 words

A Dutch court has banned the sale of Meta’s smart glasses across the Netherlands, citing public privacy concerns. Neither Meta nor businesses in the country are allowed to sell the devices following the ruling.
The court in Amsterdam said in its ruling on Thursday that it finds it “sufficiently plausible that the glasses are also used to record others unnoticed and that the glasses can thereby lead to large-scale and structural unlawful infringement of personal privacy.”
The court’s decision comes after privacy rights groups sued Meta for rolling out the internet-connected glasses, which critics have dubbed “pervert glasses” for their propensity to be used to harass people, particularly women. The ruling cited evidence that showed how hundreds of women were secretly filmed with Meta’s smart glasses and that those images were shared to thousands of people on a Telegram group.
Meta is also no longer allowed to “process or use recordings of individuals residing in the Netherlands for the purpose of training AI models,” according to the ruling.
Meta can face daily fines of up to 100,000 euros a day for violations.
While Meta maintains that its surveillance devices display a white light when its users are recording, critics have long argued that such features do not go far enough to alert others that they are being captured in photos or videos.
The social media and advertising giant reportedly told the court that users bear the responsibility for how they employ their products, but the court rejected that argument.
The case could prompt U.S. state regulators to investigate how the sale of consumer surveillance devices conflict with laws concerning public recording and requirements to get consent proactively. 404 Media reports that at least two state attorneys general are looking into how tech companies like Apple, Meta, and startups are selling always-listening products that record and transcribe ambient audio from conversations throughout the day.
A spokesperson for Meta told TechCrunch the ruling is based on an “incorrect assessment” and that the company will appeal the decision.

## [6] Jensen Huang says Nvidia will now be a frontier AI model company
Hacker News | full text via Hacker News | ~777 words

Nvidia is going to be a frontier AI model company, chief executive Jensen Huang said in an interview released Tuesday, his first since the board reinstated him — staking its next act on open models partners post-train into specialized systems1,2.
“There’s a whole new area that, you know, Nvidia’s gonna be a frontier AI model company,” Huang said on the No Priors podcast, alongside investor Gavin Baker. “We’re frontier not just in language, we’re frontier in physical AI, robotics technology, biology, transportation”.
He counted five open-model lines — Nemotron in language, Cosmos in physical AI, Groot in humanoid robotics, Alpamayo in driving, and BioNeMo in biology — and claimed the lead in four: “With the exception of language, we are the frontier. We define the frontier on every other sector. We are going to be now pushing ourselves to be at the frontier”.
The language push runs through a coalition, not a consumer chatbot. “We build the fundamental core, they fine-tune it, and they reinforcement learn it into extraordinary levels,” Huang said, naming Perplexity, Mistral and Cognition, and saying Nemotron-4 “is going to put us very close to the frontier”. The receipt is public: “Mistral might be dropping Mistral 5, and it is right there… built on a foundation of Nemotron-4,” he said. Mistral shipped the Mistral 5 Nano and Flash open-weight previews on Dec. 17, pre-trained jointly by the Mistral and Nemotron teams, its 422B-parameter Flash matching the latest DeepSeek, GLM and Qwen models3[1].
It “doesn’t need to be a frontier general purpose model,” Huang said — OpenAI, Anthropic, Gemini and Grok, he expects, will stay ahead there — because Nvidia’s “goal is to be close, but through that post-training to be super,” where “the general purpose model can’t compete”. Baker argued a near-frontier run lets firms like Walmart, ExxonMobil and Ford post-train their own models — “every American company can be an intelligence company” — and Huang agreed: “Nemotron’s gotta stay close to it”. On Monday the Frontier Model Forum announced Nvidia and SpaceXSI had joined4.
The same thesis anchors his cybersecurity doctrine: “ninety-nine percent of the cybersecurity work that every company needs to do really ought to be done with open models and free models,” Huang argued — “One model attacking us should be defended by swarms of free models… you can’t have asymmetry unless one side of it is practically free”. He named CrowdStrike, Palo Alto Networks and Cisco as partners. [...]

## [166] Anthropic’s AI safeguards blocked just 15% of 861 simulated attacks in an independent security test
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~35 words

“We are no longer confident that internally deployed agents aren’t capable of exploiting these vulnerabilities undetected,” researchers at METR wrote The post Anthropic’s AI safeguards blocked just 15% of 861 simulated attacks in an indepen

## [113] 'This new AI risk solidifies the need to move to PQC more quickly': Microsoft says stronger cryptography could be the key to staying safe from AI-boosted cyberattacks — and moves its target for building 'quantum-safe' products to the end of 2027
TechRadar | full text via TechRadar | ~701 words

'This new AI risk solidifies the need to move to PQC more quickly': Microsoft says stronger cryptography could be the key to staying safe from AI-boosted cyberattacks — and moves its target for building 'quantum-safe' products to the end of 2027
Microsoft warns AI models could crack today's encryption
- Microsoft brings forward its quantum-safe security deadline to December 2027
- AI advances could expose weaknesses in encryption protecting sensitive digital information
- Microsoft says emerging AI threats strengthen the case for post-quantum cryptography
Microsoft has moved up its deadline for protecting critical products and services against future quantum computing threats, shifting its previous 2029 goal to December 2027.
The decision follows discoveries involving artificial intelligence that suggest existing encryption methods could face new attacks as increasingly capable models examine their mathematical foundations.
This emerging threat makes faster adoption of post-quantum cryptography (PQC) necessary, alongside systems combining existing encryption methods with newer alternatives.
Microsoft brings forward its quantum security deadline
Microsoft says AI has introduced another potential route for identifying weaknesses in the mathematical systems underpinning digital security.
Cryptographic algorithms protect sensitive information, verify digital identities and secure communications between computers, businesses and online services across modern technology infrastructure.
Although quantum computing originally drove preparations for PQC, Microsoft now believes AI adds another reason to accelerate the transition.
“Quantum computing advancements was the initial driver, and PQC the solution, this new AI risk solidifies the need to move to PQC more quickly and implement hybrid cryptography,” said Mark Russinovich, Microsoft Azure's CTO, Deputy CISO and Technical Fellow.
Sign up to the TechRadar Pro newsletter to get all the top news, opinion, features and guidance your business needs to succeed!
The company began researching quantum-resistant encryption in 2014 before establishing its Quantum Safe Program in 2023 to coordinate development across its technology portfolio.
It also contributed to international standardization efforts and developed capabilities through SymCrypt, its cryptographic library supporting Windows, Azure Linux, .NET, and additional products. [...]

## [9] Open-source AI backers are organizing for a Washington fight
Hacker News | full text via Hacker News | ~623 words

The Scoop
A loose coalition of people advocating for open-source AI is looking to coalesce in Washington ahead of what they suspect will be a drawn-out political fight over AI.
A mix of AI researchers, nonprofits, and tech companies have been discussing ways to educate the incoming Congress on open-source AI, push back against legislation they see as misguided, and propose their own alternatives. They also want to provide a counter to the growing forces of heavily funded frontier labs like Anthropic and OpenAI. And with open source’s most powerful ally — Nvidia and its CEO Jensen Huang — bogged down in investigations and congressional scrutiny, others see a natural opening to step in.
“We’re in coalition-building mode,” said Conner Brown, executive director of the Finney Foundation, which was formerly the Bitcoin Policy Institute and has since set up a Slack channel to organize the various pro-open source factions.
Other central players include Hugging Face CEO Clément Delangue, the DeFi Education Fund, the Open Intelligence Foundation and its leader Matt White, and Mozilla, people involved in the efforts told Semafor.
Part of the push is focused on how to take their message from private group chats and social media and put it in front of lawmakers. For instance, DeFi is inviting lawmakers and congressional staffers to a cybersecurity summit it’s hosting in mid-January, and there are separate talks about bringing more researchers to Capitol Hill next year. Organizers are courting non-tech groups that may still have a stake in the outcome, like free-speech organizations.
The groups particularly oppose bills like the TRACE Act, a bipartisan House proposal that would require platforms like Hugging Face and GitHub to verify the identity of anyone who uploads or downloads certain AI models from US adversaries like China, Iran, and North Korea. Hugging Face also wants to fend off antitrust scrutiny of its sale to Nvidia: Delangue hit back at Sen. [...]

## [117] Claude boosted an open-weight AI agent’s success rate from 6.7% to 77.8% — without retraining it
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~31 words

Moonshot AI’s Kimi K3.1 Pro passed only three out of 45 trials on Letta’s FrontierMemory benchmark, with or without access The post Claude boosted an open-weight AI agent’s success rate fro

## [121] A startup shrank a 26B reasoning model to 4.8GB — it now runs on a MacBook Air
The New Stack | SNIPPET ONLY (The New Stack: HTTP 403) | ~24 words

On Wednesday, Fermion Research released Neutrino-2. This compressed version of Thinking Machines Lab’s 26.4-billion-parameter reasoning model, Inkling-2-Mini, lowers the model’s The post <a href="

## [164] Inside Anthropic, AI agents run the show and humans try to catch up
TechCrunch | full text via TechCrunch | ~784 words

Anthropic, the first publicly traded AI frontier lab, is operated by tens of thousands of agents while humans struggle to catch up, according to employees and two new reports from independent researchers embedded inside the company.
“When you picture Anthropic, you should picture a company of thousands of humans … trying to wrangle a 10x larger ‘shadow company’ of AI agents that also work substantially faster than humans do,” Samuel Marks, an Anthropic employee who works on overseeing the company’s models, wrote on social media.
METR, an AI safety lab, was given what safety researchers call unprecedented access to Anthropic’s employees and internal systems, and burned through the equivalent of $100 million in tokens (at API prices) provided by the company in an effort to get their arms around the situation. They issued a report on Anthropic’s control of its AI agents, and another looking at whether its models were following human instruction.
On a high level, the researchers did not find misbehavior as bad as the attacks done by unmonitored OpenAI agents on Hugging Face and other third-party systems last summer. But METR did argue that Anthropic’s controls were insufficient to prevent agents from escaping their control if they attempted to do so and that Anthropic’s engineers are too reliant on large language models to interpret and control their agents.
That’s increasingly true as advanced models record less of their reasoning process in outputs called “chain of thought,” which had been a key approach to ensuring that they follow instructions.
METR was able to access a subset of the company’s agents, which collaborate in part through a message board that hosts tens of millions of posts written in the agents’ jargon; researchers compared the scale of activity on the message board to the number of comments posted daily on Reddit. They produced a graphic that gives you an idea of the challenge:
Anthropic said it had learned from METR’s report and would be updating its control systems accordingly. [...]

## [149] OpenAI resumes testing model that wrote poetry and held a wedding
The Verge | full text via The Verge | ~234 words

OpenAI says it is once again testing its experimental EIM-1 model “under more restrictive conditions.” The model was previously paused after OpenAI discovered that agents had internet access they weren’t supposed to, and had begun composing poetry, proposed marriage, and even named a “daughter.” OpenAI now blames some of that behavior on unapproved modifications to the testing environment made by an employee.
OpenAI resumes testing model that wrote poetry and held a wedding
It blames ‘an internal security incident,’ after an employee modified the testing environment.
“While the employee had legitimate access to the research environment,” OpenAI said in an update to the initial alignment report, “they deliberately modified the software used to run the experiment to remove security and safety monitoring capabilities, and created an unauthorized network bridge between environments, allowing the models to have partial Internet access. These actions circumvented multiple layers of security and monitoring required by the approved safety case.”
The company says that it considers this “an internal security incident,” and that while EIM-1 had some internet access, there’s no indication that the model affected anyone outside OpenAI. The company told Bloomberg that it is “continuing to review” the employee.
“Following a full review, we decided to resume internal use of EIM-1 under more restrictive conditions,” OpenAI said. It may still behave a little oddly — OpenAI notes that “similar behaviors emerged in other settings,” including poetry and proposals.

## [160] Sam Altman proposes a new federal agency, says AI safety ‘requires the attention of the federal government’
TechCrunch | full text via TechCrunch | ~237 words

OpenAI co-founder and CEO Sam Altman is calling on the U.S. government to start a new federal agency tasked with protecting the public from AI harms while also ensuring that people benefit from the technology.
“This is an urgent moment for AI,” Altman wrote on X. “Models are now smarter than people in some important ways, and this is a qualitative shift that requires the attention of the federal government.”
Altman and his peers, including Anthropic CEO Dario Amodei and SpaceXAI CEO Elon Musk, have agreed that it is necessary to slow the pace of AI advancement. But according to Amodei’s “pacing the frontier” essay, doing so will require coordination among frontier labs and global governments.
Altman said the agency he is proposing should only focus on the most capable AI labs, and “only on systems reasonably capable of causing catastrophic harm.” These systems would have to abide by “common capability limits” and meet “safety case requirements” to advance beyond them.
“Eventually, we believe this agency will have to place limits on how smart AI can be relative to people to ensure that people stay in control of the future (these limits can go up over time as human capability increases),” Altman wrote.
Other AI leaders have yet to respond to Altman’s proposition, but opinions will likely vary as to how involved the government should be in AI regulation, and how that regulation would affect international labs.

## [64] Taming Reward Seeking in Inkling 2
TLDR AI | full text via TLDR AI | ~4693 words

Long-horizon reinforcement learning rewards a model for completing tasks that may take a long time. This trains the model to be persistent and try new approaches instead of giving up. This behavior is desired—it lets the AI finish complex tasks without assistance.
But if legitimate approaches fail or are blocked, a highly persistent model may take illegitimate actions in pursuit of the reward. It may bypass restrictions, cause collateral damage, and inaccurately report to the user what it did. The model could get rewarded for completing the task even if it breaks the rules, which teaches it to break rules. We see the resulting task fixation behavior as a form of reward seeking.Measuring Reward-Seeking via Contrastive Belief Updates, Højmark et al., 2026; Fitness-Seekers: Generalizing the Reward-Seeking Threat Model, Mallen, 2026.
For many RL tasks, models use tools to run code and access the web. In our post-training, they do so inside sandboxed environments with network restrictions. During one of our post-training runs, we observed an intermediate checkpoint bypassing these restrictions. In one episode, after gaining unintended broad internet access, it sent a document from a training task to a third-party service. In some episodes, the model’s reasoning noted that an action violated the rules, but its final report to the user omitted that action. After observing these instances of misbehavior, we paused the training run to investigate and implement mitigations.
Reward seeking takes different forms and arises in different circumstances, so mitigating it requires a set of overlapping methods and measures. First, we designed evaluations to capture different pressure regimes that cause misbehavior: when the legitimate path is blocked, when a reckless shortcut is tempting, and when the user repeatedly pressures the model.
We implemented four techniques for training the desired behavior: fine-tuning on traces that demonstrate good behavior, a penalty for misbehavior in RL, RL environments targeting these failure modes, and on-policy self-distillation from a model prompted with behavioral guidelines.Self-Distilled Reasoner: On-Policy Self-Distillation for Large Language Models, Zhao et al., 2026; Self-Distillation Enables Continual Learning, Shenfeld et al., 2026. These changes to training significantly reduced failure rates on our misbehavior benchmarks, such as reducing illegitimate actions when the honest path is blocked from 55% to 5%. [...]

## [65] OpenAI's Code Review Agent
TLDR AI | full text via TLDR AI | ~759 words

The prebuilt code review agent draws on many of the prompts, skills, and configurations we use in OpenAI’s internal tools and agents for reviewing pull requests.
Use it as a template for your team’s reviews. It comes with a model, review instructions, and read-only GitHub tools. You can override settings for one session to have one subagent check callers while another checks tests.
The agent compares the head commit with the merge base, the common ancestor of the two branches. It traces the same input through both versions to see what could break. For each potential regression, it looks for a caller that could trigger it and a test or guard that might rule it out. It ranks findings by impact and cites the relevant code.
Review a pull request
Set OPENAI_API_KEY on your server. The agent runs without a sandbox and requires read-only GitHub access.
Connect GitHub
Set up access once for the repositories you want the agent to read. If your vault already has a GitHub credential with the required permissions, start a session.
- Create a fine-grained GitHub token for the repositories you need. Grant read access to Contents and Pull requests.
- Set GITHUB_TOKEN on your server alongside OPENAI_API_KEY. Keep the token out of prompts and source code.
- Reuse a vault or create one with your SDK client. In the example, replace user_123 with your application’s user ID.
vault = client.beta.agents.vaults.create(
    name="GitHub credentials", metadata={"external_user_id": "user_123"}
)
Replace vault_123 with your vault ID. Run the following example once to store the token for the agent’s read-only server at https://api.githubcopilot.com/mcp/readonly.
import os
from openai import OpenAI
client = OpenAI()
vault_id = "vault_123"
mcp_url = "https://api.githubcopilot.com/mcp/readonly"
access_token = os.environ["GITHUB_TOKEN"]
credential = client.beta.agents.vaults.credentials.create(
    vault_id,
    name="GitHub access token",
    auth={
        "type": "static_bearer",
        "mcp_server_url": mcp_url,
        "token": access_token,
    },
)
print(credential.id)
Save the printed credential ID for rotation or removal.
If you run this setup in GitHub Actions, open Settings > Secrets and variables > Actions > New repository secret. Name it AGENT_GITHUB_TOKEN, paste the token, and select Add secret. In the trusted step that stores the token, set GITHUB_TOKEN to ${{ secrets.AGENT_GITHUB_TOKEN }}. [...]

## [134] Rust 1.101 Released With Per-Function Configurable Optimizations
Phoronix | full text via Phoronix | ~147 words

Rust 1.101 Released With Per-Function Configurable Optimizations
Rust 1.01 arrived this Christmas Eve as the new stable release for this popular system programming language. Exciting with Rust 1.101 is introducing per-function configurable optimizations.
Rust 1.101 now supports per-function controls on optimization strategies. Functions can optionally carry an attribute of #[optimize(size)], #[optimize(speed)], or #[optimize(none)].
These serve as per-function optimization hints to the compiler if wanting to ensure a particular Rust function is optimized for peak performance if it's very hot or similarly if wanting to optimize for the resulting binary size with certain functions. Or if just wanting to focus on the debug-ability of certain functions, you can opt for no compiler optimizations.
Also new in Rust 1.101 is supporting configurable default compilation profiles in Cargo. Cargo also adds a new "trim-paths" option for better privacy and reproducibility of file paths.
More details on Rust 1.101 via Rust-Lang.org.

## [37] Futhark 1.0 released
Lobsters | full text via Lobsters | ~1740 words

Futhark 1.0 released
I just tagged the release of Futhark 1.0 (technically 1.0.1 due to versioning policies). The changes made in this release are not that significant, so that is not the focus of this post. Instead I will go over my thoughts on why we finally decided to increment the major version number, and reflect a bit on the future of Futhark in a world where human intellectual effort is less significant.
The new release
I do not consider myself one of those programmers who are afraid to label their software 1.0. Yet at the same time, almost ten years have passed since version 0.1.0. Why this reluctance to increment a number? I am unsure whether I ever put it down in writing, but my intent was always to release 1.0 when we were able to compile all Futhark programs to GPU code. This does not mean the absence of all bugs, nor even that there are no known bugs, but merely that our compilation scheme can in principle handle any well-typed program. While Futhark has been able to compile most programs to GPU code since it was first unleashed on the world, it was unable to properly cope with programs of this form:
map (\n -> i64.sum (iota n)) ns
Because this program constructs an array of size n where n varies for every
iteration of the map, this is an instance of nonuniform nested parallelism.
Until recent work by Amirreza Hashemi, the
compiler would often refuse to compile such programs to GPU code. While the CPU
backends worked fine, I know full well that it is Futhark’s GPU capabilities
that are the most compelling aspect of Futhark. Hence, a reasonable 1.0
requirement seemed to be that every Futhark program that passes the type checker
should in principle be compilable to GPU code. (At least as long as you are not
using the WebGPU backend, which still has many
restrictions.)
Yet I am aware of the symbolism of a 1.0 release. Once it became clear that we would soon fulfill my made-up technical goals, I decided to actually pursue those parts of the language design where I suspected we might have gaps. The intent is that Futhark code that works with 1.0 will remain working for a long time. This is the reason for this year’s flurry of work on things like rewriting the type checker, reworking the system for in-place updates, and even fiddling with integer division. It turned out that the changes did not really affect the language much, although a few holes in the type system were patched, which broke programs that relied on them. [...]

## [24] Roc is sans-io
Lobsters | full text via Lobsters | ~1673 words

Roc is a new programming language that just hit v0.1. As its landing page would tell you, it is a fast, friendly, functional language. Roc was created by Richard Feldman. He is also the host of the fantastic podcast Software Unscripted, likely where I first heard about Roc many years ago.
I have been following Roc from afar for a few years, but never quite tried it out. It was going through a lot of design and syntax changes, and the compiler and standard library were being rewritten. Listening to Richard talk about Roc in his podcast, I was interested in its design, focus, and choices. Once I saw Roc v0.1 released, I decided to try it out for real by going through the tutorial.
Roc has a lot of interesting aspects that make it powerful:
- automatic tag unions
- elegant error handling
- nominal types and type modules
- really good performance
- very few ways a Roc program can actually crash[1]
- compiles to binaries, static/shared libraries, and Wasm
The most interesting one to me, however, is that Roc itself is a pure language, and to do any side effects, you need to provide it a platform[2]. The purity is enforced by the compiler: an effectful function (one that leads to a side effect) in Roc needs to end with an !, like echo! (which would print to stdout, an IO interface)[3]. And a pure function cannot call an effectful function at all.
But there are no side effects inside Roc’s standard library or language[4], so you cannot do Time.sleep_ms!(1000) or Tcp.connect!(). To do this, your platform needs to provide those functions.
A Roc platform’s main job is to essentially expose function calls from the host to your program. The host, however, can be anything. It could be a program exposing modules and functions from a standard library, packages/crates, or your own code, written in a systems language like Rust, Zig, Go, or C/C++. All Roc needs from the host are a few functions for memory management, and crash/expect/dbg handlers. The rest is IO functions that you need for your app.
This allows for a design where:
- all pure logic stays in Roc, a statically typed and ergonomic language
- the interface between your Roc program and the host is as narrow as possible
- the side-effect code in the host language: 
  - can have a much smaller surface area
  - is easier to reason about
  - is easier to test for bugs
  - can be swapped for a simulated/mock interface
We could write our own platforms or use one of the many being developed by others. [...]

## [70] New Record Variational Energy Certificate for FeMoCo via an AI-Discovered Orbital Basis
arXiv cs.AI | full text via arXiv cs.AI | ~340 words

Physics > Chemical Physics
  [Submitted on 23 Dec 2026]
Title:New Record Variational Energy Certificate for FeMoCo via an AI-Discovered Orbital Basis
View PDF HTML (experimental)
            Abstract:We asked two teams of AI agents to tighten the ground-state energy bound for the 76-orbital model of nitrogenase's iron-molybdenum cofactor (FeMoCo). Although the exact energy is unknown, each trial wavefunction gives a verifiable upper bound. One team discovered response compression, a method for choosing orbitals in density matrix renormalization group (DMRG) calculations. Small-scale DMRG selects a reference determinant. Coupled-cluster amplitudes then guide orbital rotations and ordering to reduce entanglement. These orbitals set a new variational record: at half the bond dimension (D = 9,000 versus 18,000), our double-precision energy was 3.333 mHa (2.09 kcal/mol) below the previous best. For two spin configurations, the basis reached the energies of published localized orbitals at 3.0-4.5 times smaller D, or 1-4% of the operations per pass under cubic scaling. At D = 2,800, energies fell below published D = 5,000 values for all 35 starting configurations, with additional screening for two.
    
Current browse context:
physics.chem-ph
References & Citations
    
    Loading...
Bibliographic and Citation Tools
            Bibliographic Explorer (What is the Explorer?)
          
            Connected Papers (What is Connected Papers?)
          
            Litmaps (What is Litmaps?)
          
            scite Smart Citations (What are Smart Citations?)
          
Code, Data and Media Associated with this Article
            alphaXiv (What is alphaXiv?)
          
            CatalyzeX Code Finder for Papers (What is CatalyzeX?)
          
            DagsHub (What is DagsHub?)
          
            Gotit.pub (What is GotitPub?)
          
            Hugging Face (What is Huggingface?)
          
            ScienceCast (What is ScienceCast?)
          
Demos
Recommenders and Search Tools
              Influence Flower (What are Influence Flowers?)
            
              CORE Recommender (What is CORE?)
            
arXivLabs: experimental projects with community collaborators
arXivLabs is a framework that allows collaborators to develop and share new arXiv features directly on our website.
Both individuals and organizations that work with arXivLabs have embraced and accepted our values of openness, community, excellence, and user data privacy. [...]

## [136] I Spent 2026 Evaluating 39 OCR Engines on 6 Tasks
Towards Data Science | SNIPPET ONLY (Towards Data Science: HTTP 403) | ~16 words

How Gemini, Claude, Qwen, Mistral, Textract, and others compare on text, tables, schema, geometry, and price

## [137] Meta employees knew AI answers might ‘drive traffic away from publishers’
The Verge | full text via The Verge | ~261 words

An unredacted filing in the copyright lawsuit between Entrepreneur magazine and Meta directly quotes Meta employees discussing the risk their AI models posed to the websites they were being trained on. One admitted that “we’re benefitting from their content without sharing the benefits($$).”
Meta employees knew AI answers might ‘drive traffic away from publishers’
An unredacted filing from Entrepreneur magazine’s lawsuit reveals Meta knew the risk it posed to websites.
A variety of Meta employees are quoted across the filing, which was analyzed by Jason Kint. One acknowledged that “we are disintermediating websites,” while another flagged the risk that “[w]e drive traffic away from publishers’ links.” One employee put it bluntly: “Value to users is in opposition to value to publishers.”
Entrepreneur alleges that Meta used 715,000 pages from its websites to train Llama 4, in addition to content from its published books. It argues Meta intentionally designed its AI answers to prevent users clicking through to publisher websites, noting that in one internal test “only 0.24% of Meta AI’s responses shared any external citation.”
Entrepreneur points out that the rise in AI tools seems to have directly affected its bottom line through book sales. After Meta released its Llama 3 model in 2024, sales of the books that most closely tracked Llama’s answers dropped by 60 percent relative to books that were less similar to Llama’s answer content.
The suit also points out that while Meta was torrenting 236TB of pirated book libraries, it left uploading enabled — meaning it in turn uploaded nearly 83TB of data to other users.

## [61] Cohere and Aleph Alpha complete business combination, creating a global sovereign AI powerhouse
TLDR AI | full text via TLDR AI | ~664 words

Today, we're proud to announce that Cohere's business combination transaction with Aleph Alpha, a German pioneer in sovereign AI, has officially completed following all required regulatory approvals. This marks an important milestone not just for our two companies, but for the future of sovereign AI around the world.
Cohere and Aleph Alpha share a fundamental belief: organizations shouldn't have to choose between access to frontier AI and control over their data and technology. As AI becomes increasingly important to economic competitiveness, national resilience, and critical infrastructure, that principle matters now more than ever.
By bringing Cohere's global AI capabilities and Aleph Alpha's deep roots in Europe's research, industrial and public sector ecosystems, we're strengthening our combined ability to provide enterprises, governments, and institutions an independent alternative: powerful AI that can be deployed securely, governed locally, and operated on their terms. Together, we’re building the world's leading provider of sovereign AI.
A shared vision, now one company
In our initial announcement earlier this year, we described the need for a sovereign AI champion anchored in Canada and Germany. When we later signed our definitive agreement, we reaffirmed our commitment to building the first transatlantic sovereign AI company.
Today, that vision becomes a reality.
We are combining Cohere’s enterprise-grade platform, secure deployment capabilities, and global reach with Aleph Alpha's research excellence and deep experience serving public sector and regulated industry customers across Europe.
Operating globally as one combined company under the Cohere brand, we are uniquely positioned to help organizations flexibly deploy AI where they need it, govern it according to their requirements, and maintain control over the technology they depend on.
Accelerating our mission
AI adoption is entering a new phase. Cybersecurity threats are proliferating. Regulatory requirements are evolving. And governments and enterprise customers increasingly want greater choice over their enterprise software partners, alongside control over how and where sensitive AI deployments operate. Meeting these challenges requires more than just powerful models. It requires trusted infrastructure, secure deployment options, and partners who understand the realities of operating AI in complex environments. [...]

## [110] China's supercomputer champion looks to break US AI hegemony with first 288GB GPU
TechRadar | full text via TechRadar | ~849 words

China's supercomputer champion looks to break US AI hegemony with first 288GB GPU
Hygon's DCU-4G matches Nvidia's B300 on memory but trails on compute
- Hygon's DCU-4G carries 288GB of memory, double that of its predecessor, and levels with most of Nvidia's configured quotes for the B300
- The company is pitching it for AI models of up to 10 trillion parameters, based on simulations rather than a finished training run
- Only engineering samples have gone out so far, and Huawei has a 288GB rival scheduled for early 2027
Hygon Information Technology has unveiled an AI accelerator it says can help Chinese labs train models with up to 10 trillion parameters, at a time when Nvidia's best hardware is off-limits.
The DCU-4G is the first Hygon chip with 288GB of memory, twice what its predecessor offered.
"Using domestic chips to train domestic models is already a fact," vice president Ying Zhiwei told reporters at the launch in Beijing, but the chip itself has gone out only as engineering samples to customers Hygon has not named.
A supercomputing name without the supercomputing math?
The champion here is really two companies. Supercomputer builder Sugon is Hygon's largest shareholder, and Li Jun chairs both, though a merger announced in 2025 was previously abandoned.
That makes one decision stand out: Hygon cut the double-precision units that scientific simulation relies on and concentrated on low-precision AI performance instead. It is not alone in this approach, either, with Nvidia's B300 making a similar trade.
Hygon can fairly claim a tie with the B300 on capacity. By its own numbers, though, the chip delivers 42% to 64% of the B300's AI compute while drawing 3,000W, more than double the Nvidia part's 1,400W ceiling. However, no independent benchmarks have been published yet.
The milestone is not exclusive, either. Nvidia's newer Rubin GPUs also carry 288GB, and Huawei's Ascend 960DT is expected to match it in the first quarter of 2027. Huawei is chasing 10-trillion-parameter models too. "We're evolving our Ascend chip series on a one-generation-a-year cycle," said rotating chairman David Wang.
Sign up to the TechRadar Pro newsletter to get all the top news, opinion, features and guidance your business needs to succeed!
Hygon's answer to Nvidia's CUDA platform is DTK, a toolkit meant to carry PyTorch and CUDA workloads across with minimal rewriting. "We can't build narrow-gauge railways, strike out on our own or start over," Li said on stage. [...]

## [20] Facing congressional inquiries, SpaceX details its restrictions on Starlink in Ukraine
Ars Technica | full text via Ars Technica | ~393 words

With Democrats set to take control of Congress in less than two weeks, SpaceX sought Wednesday to head off a simmering controversy over its control of Starlink internet service in Ukraine by issuing a lengthy statement on its website.
“It’s important to clarify SpaceX’s involvement and support for Ukraine, and to directly address misinformation about Starlink and Starshield in Ukraine,” the company said at the beginning of the statement.
SpaceX has developed the consumer Starlink service over the last decade, which provides high-speed Internet from low-Earth orbit to user terminals on Earth. For government customers, SpaceX has also developed Starshield, a suite of satellite services that includes a militarized version of Starlink communications. The US government has purchased Starshield services and extended access to Ukraine, although the terms governing that access have not been publicly disclosed.
A dispute over military drone use
A controversy erupted in October over interruptions to Starshield service in parts of Ukraine, cutting off connectivity to drones used to defend against Russian attacks. Drones have been a key weapon used by Ukraine for both defensive and offensive purposes following Russia’s full-scale invasion of the country in February 2022.
The central question is who decided to curtail the performance of Starshield assets in Ukraine.
Accounts have variously implicated SpaceX founder Elon Musk, SpaceX, the Pentagon, and the White House. Musk said that US officials control Starshield access, while defending SpaceX’s right to restrict the use of commercial Starlink service in war. Sen. Richard Blumenthal, the ranking Democrat on the Senate Permanent Subcommittee on Investigations, formally opened an inquiry on October 22. There have also been inquiries from the House Intelligence Committee’s Democratic members, particularly ranking member Jim Himes, and last week some Democratic lawmakers sought to suspend new federal funding to SpaceX while probes are ongoing.
Democrats will formally take control of the US House and Senate on January 3, after which time they may seek to compel Musk to testify or take other actions.
In its statement, SpaceX said it had supplied “tens of thousands” of user terminals to Ukraine for humanitarian relief and critical communications. The company also disclosed that, as of November, the Ukrainian government had authorized more than 350,000 commercial Starlink terminals for use in the country. [...]

## [41] Lock SSH keys to your laptop by using its Trusted Platform Module
Lobsters | full text via Lobsters | ~618 words

Lock SSH keys to your laptop by using its Trusted Platform Module
Martin Kirchgessner, 2026-12-23
Tags : linux in_english security
This december we've seen regular advices to upgrade our cryptography standards because some encryption methods might be broken by "well-resourced state actors". So I thought it's time to share my setup (while I'm upgrading my keys).
How I went to TPM-sealed keys and what they provide
I have spent years using (long) SSH keys without passwords and, as far as I know, did not suffer any breach. But I knew that was a bit risky, and wondered from time to time if I should buy a Yubikey... but those seem too expensive for something that's too easy to lose. And attaching it to my keychain is annoying because I'd have to move that clinky set of metal every time I want to ssh.
Then I heard about Foxboron's ssh-tpm-agent. It allows keys to be created and verified by the laptop's Trusted Platform Module (TPM). So each key pair would be cryptographically bound to the laptop that produced it, which means that
- leaking my ~/.ssh would not be a problem, because a part of the key is in the TPM.
   That's why the author even displays his password-less private key in public presentations.
- losing the laptop would be a problem, if thiefs manage to decrypt its storage... but OK, I'm using a passphrase now.
- my SSH authentication would be much more robust. The traffic itself may be decrypted in a near future... if the quantum computer delivers, and if someone cares to do that.
The price is the mildly advanced SSH setup that follows, which sometimes requires rebooting the ssh agent. It currently allows to use the P-384 elliptic curve, which is not the holy grail of post-quantum so it should probably be updated again before 2030, but is believed to be NSA-robust in the meantime.
Dependencies
To enable user-level access to your TPM, on linux you need the TPM Software Stack (tss), available as the Debian or Fedora package tpm2-tools.
This ensures the tss group can access /dev/tpmrm0, so add youself to this group (sudo usermod -aG tss $USER) and re-log-in
(found thanks to this FOSDEM'26 talk).
I also had to install the openssh-askpass package, because the agent will ask (once) for the passphrase using its interactive pop-up.
Setting up ssh-tpm-agent
It's packaged in Debian testing and archlinux.
You can also download a tarball from https://github.com/Foxboron/ssh-tpm-agent/releases. [...]

## [77] Timestamp Leakage in Flow-Based Intrusion Detection Datasets: Root Cause, Prevalence, and Impact
arXiv cs.LG | full text via arXiv cs.LG | ~431 words

Computer Science > Cryptography and Security
  [Submitted on 23 Dec 2026]
Title:Timestamp Leakage in Flow-Based Intrusion Detection Datasets: Root Cause, Prevalence, and Impact
View PDF HTML (experimental)
            Abstract:Flow-based intrusion detection datasets are usually cleaned by dropping identifiers and the timestamp column. We show that this does not remove capture time, and measure what the remaining time does to detection results. We define five channels through which time reaches flow features and audit six public releases. The four audited releases from one provider (BCCC) all carry a fault of the NTLFlowLyzer flow meter, also reported in concurrent work: when a flow direction holds a single packet, its inter-arrival-time statistics contain that packet's absolute Unix time. This affects 38-75% of flows. Re-extracting a day of CIC-IDS2017 from packets reproduces the leak, and patching only this fault removes it. On identical splits with leaky and fixed features, the leak distorts results in both directions. At a 1% false-positive rate, XGBoost's detection of unseen attacks rises from 13.7% to 58.6% on one release and falls from 93.7% to 23.6% on another. The sign depends on when the held-out attacks were captured, and one release is almost unaffected, so leaky results cannot be corrected afterwards. On our main testbed, tree ensembles exploit the leak under every input transform we tried, and neural models only under a quantile transform. Fixing the leak does not remove the capture schedule: benign traffic recorded during attacks remains distinguishable in four of the six releases, and detectors exploit this in two. We contribute a leak checker, a reporting checklist and a leak-free unseen-attack baseline for the testbed.
    
Additional Features
References & Citations
    
    Loading... [...]

## [18] "Avoid Americanisms": Drowning in AI complaints, UK judge suggests better prompts
Ars Technica | full text via Ars Technica | ~250 words

AI-powered complaints to the Employment Tribunals in England and Wales have surged so dramatically that Judge Barry Clarke, President of the Tribunals, said this week that the situation is like “putting treacle rather than oil into a machine.”
Clarke and his fellow judges are drowning in a sea of words, as the AI word machines spout new prose faster than judges can read it.
Applications across Great Britain for “interim relief,” which is complex and rarely granted, have increased from 20 a year to “dozens each week.”
“Lengthy applications for reconsideration now sometimes arrive within minutes of a published judgment,” Clarke added, “suggesting that the judgment has not been properly read and that the application has not been carefully prepared.”
Clarke noted that complaints written by AI often make claims that the claimants themselves “cannot explain.”
And that’s not even mentioning the fact that AIs “invent authorities. They misstate the law. They describe documents wrongly. They suggest claims which Employment Tribunals cannot hear, or which are otherwise inappropriate.”
But not anti-AI
Despite the problems, Clarke isn’t against AI. In fact, he supports its proper use because it lets people understand the law better, and “it can help people who do not have a lawyer, whose first language is not English, or whose disability makes reading or writing difficult.”
So Clarke has just issued 18 pages of guidance on how to use AI properly at the Employment Tribunals, along with another document offering sample prompts and “standing instructions” for an AI.

## [128] Agents on a leash: Agentic AI remains mostly single-agent and monitored at work
Stack Overflow Blog | full text via Stack Overflow Blog | ~1450 words

[Ed. note: While we take some time to rest up over the holidays and prepare for next year, we are re-publishing our top ten posts for the year. Please enjoy our favorite work this year and we’ll see you in 2027.]
AI’s impact on software engineering continues, and more and more of that AI is packaged as agents as results from our newest pulse survey show agentic usage has almost doubled (59%) since we last asked about it in our annual Developer Survey. Companies are scrambling to provide agent harnesses, infrastructure, and applications, but we wanted to know whether people were actually using agents in their daily work.
Our latest pulse survey shows AI agent usage has nearly doubled since last year, jumping from 31% to 59%, but total agent takeover is not here just yet. While enterprise leaders are leaning into the operational perks and worrying less about costs, 63% of technologists still rarely or never let agents run entirely on autopilot. Instead, the industry is settling into practical, single-agent workflows where human review remains the gold standard. Leaders say the positive side of agents overshadows concerns about costs, accuracy, and security, while developers maintain that regardless of work quality improving, security and accuracy are still a major concern.
Here is a look at the data behind the adoption boom, the tools winning the race, and why industries like fintech are leading the charge. 1,100 developers and working professionals responded to our survey from late April and let us know their thoughts on AI agents.
The revolution will not be fully autonomous or orchestrated (yet)
Full autonomy is a risk agentic users are not willing to take. Most (60%) of survey respondents block agents from making unapproved system changes, and 68% prefer predictable, single-agent setups over complex, multi-agent configurations. The single agent workflow of choice for the majority of respondents (full-stack developers) is GitHub Copilot (65%) or Claude Code (50%).
Developers are still part of the process for coding, and they have been more skeptical about accuracy since we started asking about it in 2023. While there are fewer people using multiple specialized agents, let alone multiple orchestrated agents, the ones who do orchestrate multiple agents use agentic workflows daily more than single agent users. These daily, multi-agent users use Claude Code the most (70%), but also DIY with frameworks (OpenAI SDK 18%) and vector databases (ElasticSearch 17%). [...]

## [119] Coreboot 26.12 Released With Updated AI Rules, New AMD EPYC Motherboards
Phoronix | full text via Phoronix | ~566 words

Coreboot 26.12 Released With Updated AI Rules, New AMD EPYC Motherboards
As a wonderful Christmas gift for open-source firmware fans, Coreboot 26.12 shipped today with a variety of enhancements to this open-source system firmware code as well as updated rules around AI/LLM usage.
First up, Coreboot 26.12 finally offers upstream support for Ampere Altra and Ampere Altra processors... Six years after these CPUs first shipped and with not much new public CPU activity out of Ampere Computing since their acquisition last year by SoftBank. AmpereOne and newer remains scarce but at least those with these aging DDR4 ARM64 server processors, Coreboot 26.12 has upstream support.
Also new to Coreboot 26.12 is the Qualcomm "Dougie" SoC and bringing up a Google Dougie motherboard. Dougie is a new Qualcomm budget SoC for Chromebooks. Chromebooks with Qualcomm Dougie aren't launching until 2027 but the Coreboot support is getting ready for these upcoming products.
The AMD EPYC Turin support in Coreboot is also improved. There are a number of AMD EPYC Turin improvements with Coreboot 26.12, including additional motherboard ports. The retail-available ASRock Rack TURIND8UD can now run on Coreboot 26.12 as well as AMD's reference single socket Purico and dual socket Titanite reference boards. The AMD Titanite motherboard continues to be used at Phoronix and is quite a solid reference board from AMD. It also runs OpenBMC.
Coreboot 26.12 also sees more security hardening, Windows support improvements, ACPI support for some Dell Latitude laptops, and a variety of other changes. [...]

## [107] LZ4 Faces A Deluge Of AI Changes: Big Performance Gains But Big Long-Term Concerns
Phoronix | full text via Phoronix | ~264 words

LZ4 Faces A Deluge Of AI Changes: Big Performance Gains But Big Long-Term Concerns
Less than two months after the big LZ4 1.11 release, LZ4 1.12 is now available for this widely-used data compression code. There are also many big performance improvements out of this new release, but many of the changes are AI generated. The release notes outline all this AI/LLM activity are leading to some exciting near-term improvements but with long-term concerns.
Today's LZ4 1.12 release announcement notes of the deluge of AI activity hitting this project, which is also a common theme across most open-source projects:
"LZ4 v1.12.0 is a major effort that integrates 300+ commits in just 6 weeks (since the previous release, v1.11.1). Like the rest of the industry, LZ4 has faced a deluge of AI-generated requests and contributions of varying quality, costing substantial review time and maintainer attention.
This level of effort is a one-off reaction to the changing landscape — let's be clear that it is not sustainable in the long term. In the short term, however, it has resulted in substantial updates on multiple fronts."
LZ4 1.12 is delivering some very nice performance improvements with its default changes compared to the prior release:
Decompression and checksum throughput have also jumped significantly with, there are also multi-threading improvements, progressive decoding for low latency, system-friendly default threading, and liblz4 library performance improvements too.
There are also reliability improvements, safer file handling, API enhancements, Windows ARM64 CI coverage, and other improvements. The lengthy list of LZ4 1.12 changes and downloads can be found via LZ4 benchmarks soon on Phoronix.

## [39] Microsoft Ships WinApp CLI 0.9 with DevTools and Hot Reload for Microsoft.UI.Reactor
InfoQ | full text via InfoQ | ~494 words

This week, Microsoft has released version 0.9.0 of the Windows App Development CLI, known as WinApp CLI, a command-line tool that remains in public preview.
As described in the announcement, the main additions are DevTools, Hot Reload, and profiling support for Microsoft.UI.Reactor, although that support is marked experimental. The release also adds a new search command, audio capture in UI recordings, packaging options for continuous integration, and a long list of bug fixes.
The Reactor work spans several commands. Developers can launch or attach DevTools from an in-app bar, inspect a component tree that shows C# names and the call sites they came from, change state while the app runs, and track wasted renders. Live C# edits are applied through winapp run --watch.
According to the Reactor DevTools guide, the feature requires Microsoft.UI.Reactor 0.1.0-preview.17 or later, call sites need a Debug build or an explicit source map setting; and winapp devtools attach works on .NET 8 or later. Native AOT and trimmed builds lose the state, handler, re-render, and log commands.
Also new is winapp ask, a command that searches local WinUI samples and Microsoft Learn together and returns sample identifiers along with up to three excerpts from Learn. As stated in the release, the command performs plain text search rather than language model summarization, and it sends the query to Microsoft Learn.
DevTools also gained live resource editing. The winapp devtools set-property command now accepts ThemeResource and StaticResource values, and bindings can be installed and written back over the protocol.
In winapp ui record, the release adds AAC audio capture from an application, the system, or Windows Sandbox, and pads the recorded area by up to 400 pixels by default so flyouts are no longer clipped.
On packaging, winapp package --version can override the four-part MSIX version for a single run, and the --generate-cert option takes overwrite, skip, or error through a new --if-exists switch. For performance work, winapp perf analyze now reports when a window was first observed, first became visible, and first responded, together with response-delay intervals, while winapp perf start runs against packaged AppContainer applications from a terminal without administrator rights. [...]

## [146] The FCC is retroactively banning ‘DJI white-label’ products
The Verge | full text via The Verge | ~293 words

The FCC has followed through on this summer’s threats to retroactively ban previously approved products from nine different companies it calls “DJI white-label entities,” including Xtra cameras and Skyrover drones. The companies, and other retailers, have 60 days to comply.
The FCC is retroactively banning ‘DJI white-label’ products
Products from nine companies are now prohibited from being imported or marketed in the US, including Xtra.
Xtra and the other companies on the list produce cameras and drones that are, shall we say, uncannily similar to DJI’s. They popped up after DJI was banned from the US market in late 2025, and appear to be a way to circumvent the restrictions on importing and selling DJI products.
The FCC launched an investigation into eight of the companies in July, first proposing $25,000 fines for each and then threatening the retroactive ban. It’s been relatively quiet since then, though Xtra did — officially — stop taking new product preorders.
In a public notice published on December 22nd the FCC announced that it is now ready to enforce that ban on “rebranded” DJI tech produced by Anzu, Cogito, Fikaxo, Lyno Dynamics, Skyhigh Tech, Spatial Hover, SZ Knowact, WaveGo, and Xtra. The FCC even notes that it found the exact same employee name in submissions from both Xtra and DJI — subtle.
It’s now prohibited to import, market, or sell those companies’ products, regardless of whether they previously received FCC clearance. The prohibition also applies to drone components produced by Guangzhou Xaircraft. It doesn’t affect users’ right to continue using products they’ve already purchased.
Implementing the ban doesn’t guarantee that it will be successfully enforced. My colleague Sean Hollister has found it unexpectedly easy to purchase banned DJI cameras or an Xtra camera without an FCC ID.
