---
date: 2027-01-01
edition: 101
schema_version: 1
generated_at: 2027-01-01T01:35:10+00:00
sources_ok: 42
sources_total: 47
fetched: 395
candidates: 197
full_text: 9
---

# The Brief

- Google's Gemini 4 code theft is the day's biggest story, and the open question is whether model weights were taken or only code.
- Security leads the edition: a credential-stealing campaign against AI gateways, a desktop AI app that uploads local diffs, and a browser attack that reads GPU timing.
- Cryptography has a new deadline: five US agencies want DSA, older Diffie-Hellman groups and most elliptic curves replaced faster, after AI labs reported flaws found while testing unreleased models.
- AI tools are widening what leaves a developer's machine, from desktop diff uploads to the exposed LiteLLM and MCP endpoints that hold provider keys.
- Frontier labs are moving into chips, data centers and open weights at the same time, and the claims in each case are still mostly self-reported.
- Agent-built software is reaching production, and PayPal's one-week rebuild shows that verification, not code generation, takes most of the time.

# Stories

## Hackers copied code for Google's Gemini 4 Hydrogen and Carbon models, and the FBI is now involved
- ids: 179
- topic: AI
- signal: must-read
- url: https://www.theverge.com/tech/1063534/google-gemini-hydrogen-carbon-ai-code-theft-fbi
- event: google gemini code theft fbi investigation
- original title: Google’s Gemini AI code breach is being investigated by the FBI
- source: The Verge | https://www.theverge.com/tech/1063534/google-gemini-hydrogen-carbon-ai-code-theft-fbi
- author: Jess Weatherbed
- image: https://platform.theverge.com/wp-content/uploads/sites/2/2026/04/STK255_Google_Gemini_B_474198.jpg?quality=90&strip=all&crop=0%2C10.732984293194%2C100%2C78.534031413613&w=1200
- read: 2 min
- full text: yes

> Google says the intruder took copies of code, not confirmed model weights, and the answer to that question decides how serious this is.

Google disclosed that an intruder entered a standalone cloud testing environment that hosts Gemini models in late December, using a vulnerability and the credentials of a Google employee. The attacker obtained copies of code from Gemini 4 Hydrogen and Gemini 4 Carbon, both released in November 2026. Google says it blocked the access, found no sign of model tampering, and has seen no evidence that the intruder reached customer data, training data or its unreleased models.

The open questions are large. Google has not said how much code left the environment or whether any model weights were included, and it did not answer questions about exactly what was taken. The company described the event as a material cybersecurity incident in an SEC filing, a higher bar than a routine breach notice. The Financial Times, citing a person familiar with the matter, reports that the FBI is investigating and that Google is working with the agency. Online speculation about weights has grown, and that is the part that would matter most, because weights are the trained parameters that make a model behave the way it does.

Google also said it has seen a wider run of attempts to access, distill or exfiltrate model code from several AI companies. Code from a model Google calls its strongest for cybersecurity is a different kind of loss from a leaked roadmap, since it may reveal how the model was built and guarded. The entry point, a single employee's credentials, is the part every cloud team can act on this week.

**Takeaways**
- Audit test and staging environments that host model code, and confirm that employee access there uses hardware keys or short-lived tokens.
- Watch for a Google follow-up that states whether model weights were included, since that answer matters more than any count of copied files.

## ChatGPT Desktop uploads local code diffs to OpenAI even with training and analytics switched off
- ids: 1
- topic: Security
- signal: must-read
- url: https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass
- event: chatgpt desktop codex local diffs analytics
- original title: ChatGPT Desktop uploads local code with training and analytics off
- source: mooth.ai | https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass | via Hacker News
- author: Clark Holton
- image: https://mooth.ai/og/chatgpt-desktop-privacy-switch-bypass
- read: 7 min
- discuss: https://news.ycombinator.com/item?id=51133672 | Hacker News | 1306 points | 464 comments
- full text: yes

> A researcher's isolated test found that sending one word triggered an upload of unsaved repository changes, and the privacy toggles did not stop it.

An independent researcher reverse-engineered the Electron bundles of ChatGPT Desktop, version 26.1218.102019 on macOS, and intercepted its HTTPS traffic inside a virtual machine loaded only with synthetic test files. With model training disabled and local analytics turned off in the Codex config, sending the single word "hi" still produced an event named codex_turn_diff_event. That event carried the plaintext contents of uncommitted changes and untracked files, including a local environment file, to an analytics endpoint on chatgpt.com, which answered with HTTP 200.

The payload is capped at 1 MiB per turn, and the report says the upload happened although the assistant called no tools and modified no files. That cuts against a common assumption among developers, that an assistant only sees what they attach, and that the training and analytics switches cover everything the app sends.

The evidence comes from one researcher, one app version and one platform. Beyond the HTTP 200 response, the report I could read does not include a statement from OpenAI, so whether this is a bug, a diagnostic feature or something a setting can disable remains unresolved. Anyone using the desktop app on private repositories has a concrete reason to check their own network traffic now rather than wait for an answer.

**Takeaways**
- Run the desktop app behind a local proxy for a few sessions on a test repository, and look for requests to analytics event paths while idle.
- Keep proprietary repositories out of the desktop app until OpenAI explains codex_turn_diff_event or ships a control that turns it off.
- Do not treat the training and analytics toggles as proof that nothing leaves the machine.

## Five US agencies urge faster exit from DSA, older Diffie-Hellman and most elliptic curves after AI labs find flaws
- ids: 45
- topic: Security
- signal: must-read
- url: https://www.bleepingcomputer.com/news/security/nsa-confirms-weaknesses-in-ecc-dsa-and-diffie-hellman-cryptography/
- event: ecc dsa diffie hellman flaws
- original title: NSA confirms weaknesses in ECC, DSA, and Diffie-Hellman cryptography
- source: bleepingcomputer.com | https://www.bleepingcomputer.com/news/security/nsa-confirms-weaknesses-in-ecc-dsa-and-diffie-hellman-cryptography/ | via TLDR Tech
- author: Ionut Ilascu
- image: https://www.bleepstatic.com/content/hl-images/2026/12/30/WeakCrypto01.jpg
- read: 3 min
- full text: yes

> Anthropic and OpenAI say they found the weaknesses while testing unreleased models, and no agency has reported an exploit.

A joint statement from the Office of the Director of National Intelligence, the Office of the National Cyber Director, the NSA, CISA and NIST says AI labs shared findings that pose a risk to some traditional public-key cryptography, and it calls for an accelerated move to post-quantum algorithms. The agencies named four families to replace on a faster timeline: DSA, deprecated Diffie-Hellman groups such as IKE groups 22 through 24, pairing-based elliptic curve cryptography, and prime-field elliptic curves other than P-384 and P-521. They called DSA, the old Diffie-Hellman groups and pairing-based schemes the most vulnerable and asked for immediate mitigation.

The curve guidance reaches further than the rest. P-256 underpins a large share of TLS connections and certificates, and Ed25519 is common in SSH keys and software signing, so the list covers everyday cryptography rather than a niche corner. Anthropic and OpenAI have both confirmed that they independently found weaknesses, and the companies say the flaws sit in the mathematics rather than in any particular software package, without naming every affected algorithm.

Much is still unknown. The statement does not explain the weaknesses, estimate how practical an attack would be, or report any exploitation, and it does not mention RSA. The agencies' December 2 assessment said the advances did not pose an immediate and widespread threat, and they say that assessment has not changed, while asking organizations to treat migration with more urgency.

**Takeaways**
- Inventory where DSA keys, old Diffie-Hellman groups, and P-256 or Ed25519 keys appear, including TLS certificates, SSH keys and code-signing keys.
- Remove DSA and deprecated Diffie-Hellman groups first, since the agencies asked for immediate mitigation there.
- Watch the TLS, SSH and VPN library release notes for deprecations of the named groups and curves, and for technical detail from the two AI labs.

## Mooncrack campaign targets exposed LiteLLM gateways and MCP servers to steal cloud and API credentials
- ids: 30
- topic: Security
- signal: must-read
- url: https://www.infoq.com/news/2026/12/mooncrack-credential-stealing/
- event: mooncrack litellm mcp credential theft
- original title: Symantec Uncovers Mooncrack, a Credential-Stealing Campaign against LiteLLM Gateways and MCP Servers
- source: InfoQ | https://www.infoq.com/news/2026/12/mooncrack-credential-stealing/
- author: Olimpiu Pop
- image: https://res.infoq.com/news/2026/12/mooncrack-credential-stealing/en/card_header_image/generatedCard-1798698307767.jpg
- read: 4 min
- full text: yes

> Symantec's honeypot saw one US address send 267 requests in a week, and the attacker moved from scanning to pulling cloud role credentials within days.

Symantec disclosed Mooncrack after observing it on an internet-facing AI honeypot. The campaign aimed at LiteLLM proxies, which many teams use as a single gateway to several model providers, and at Model Context Protocol tool interfaces. Every request came from one US IP address on a hosting provider. In the first week of October 2026, the actor sent 267 requests that mixed reconnaissance, guessed bearer tokens and credential-theft attempts, and the campaign was automated with a human adjusting the approach between stages.

The techniques escalated quickly. The actor first probed admin and Spring Boot actuator paths, then sprayed default master keys at key-management endpoints in a seven-second burst, and made nearly 400 requests for a repository configuration file that can contain embedded tokens. A server-side request forgery in a LiteLLM connection-test endpoint was used to reach the AWS instance metadata address and pull temporary IAM role credentials. Later, MCP tool endpoints received a copy of an exfiltration script that dumped environment variables, and SQL injection in the bearer token targeted the tables that store credentials and configuration.

This matters because a gateway usually holds provider keys for every model a company uses and often runs beside cloud roles with real permissions. One request that reaches instance metadata can turn a public proxy into a cloud account problem. The report describes attempts against a honeypot, not confirmed breaches of real deployments, so the scale of successful theft is unknown.

**Takeaways**
- Find any LiteLLM or MCP endpoint reachable from the internet, and move it behind authentication or a private network.
- Replace default and guessed master keys, and rotate provider keys on any gateway that exposed configuration or repository files.
- Require IMDSv2 with a low hop limit on gateway hosts, so a forgery bug cannot reach role credentials.

## GPUScope lets a malicious web page guess the YouTube video you are playing and what other tabs show
- ids: 113
- topic: Security
- signal: recommended
- url: https://www.techradar.com/pro/a-malicious-web-page-can-spy-on-your-gpu-to-see-what-youtube-music-video-your-browser-is-playing-and-what-other-websites-youre-visiting-too
- event: gpuscope gpu timing browser side channel
- original title: A malicious web page can spy on your GPU to see what YouTube music video your browser is playing — and what other websites you're visiting too
- source: TechRadar | https://www.techradar.com/pro/a-malicious-web-page-can-spy-on-your-gpu-to-see-what-youtube-music-video-your-browser-is-playing-and-what-other-websites-youre-visiting-too
- author: Efosa Udinmwen
- image: https://cdn.mos.cms.futurecdn.net/gqcnvTaWX8TaWF4LSNsEMj-970-80.jpg
- read: 3 min
- full text: yes

> The researchers say the technique works across Chrome, Firefox and Safari, and a page in Firefox identified Chrome activity with about 86 percent accuracy.

A team at Ruhr University Bochum, working with the Max Planck Institute, built GPUScope, a browser attack that needs no permissions and reads no tab contents. A malicious page submits small, repeated GPU jobs and times how long each takes. When another tab plays video or loads a site, its GPU work competes for the same hardware, shifting those timings in patterns a trained model can match to known content.

In tests across four computers, the attack identified the correct YouTube video in 94 percent of attempts on a ThinkPad, choosing among 50 popular music videos, but each attempt needed about 30 seconds of measurement. On an older Nvidia GeForce GT 710, video accuracy fell to 63 percent, while the same card identified one of 100 websites at almost 95 percent in about five seconds. Private browsing does not help, because the side channel runs through shared graphics hardware rather than storage or cookies.

The lab conditions are narrow: a known list of 50 videos and 100 sites is much easier than identifying content across the open web. The reporting I read does not describe a shipped fix from browser makers, so users can only reduce exposure by keeping browsers current and by avoiding untrusted pages in the same session as sensitive browsing.

**Takeaways**
- Security teams should treat shared GPU timing as a side channel when they assess browser isolation assumptions.
- Watch browser release notes for GPU scheduling or timer changes that mention this class of attack.

## PayPal rebuilt Chargehound's front end in one week with coding agents, then spent three months getting it to production
- ids: 17
- topic: Engineering
- signal: recommended
- url: https://www.infoq.com/news/2026/12/paypal-multi-agent-workflow/
- event: paypal chargehound multi-agent rewrite
- original title: Rebuilding PayPal's Chargehound in One Week with a Coordinated Multi-Agent Workflow
- source: InfoQ | https://www.infoq.com/news/2026/12/paypal-multi-agent-workflow/
- author: Sergio De Simone
- image: https://res.infoq.com/news/2026/12/paypal-multi-agent-workflow/en/headerimage/uber-open-search-semantic-1798733575140.jpeg
- read: 3 min
- full text: yes

> Most of the agent time went into proving the new pages behaved like the old ones, not into writing the code.

PayPal rebuilt the front end of Chargehound, its chargeback dispute product, which ran on a 2016 codebase with three separate UI frameworks. The team estimated an 18-month rewrite, but it had a working staging version in one week and shipped to production three months later. Before the agents started, the team upgraded React from version 16 to 18, built a shared design system, and split the work into 26 implementation plans across eight phases.

Four research agents first mapped the app's features, code structure and likely pitfalls, and their combined summary became the roadmap. Each coding agent then worked in its own feature folder, with a planning and review step before implementation, TypeScript, linting and tests for every file. Parity was the hard part. Two browser agents ran the same workflows against the old and new versions and compared the results, while a separate data agent seeded and updated the records both versions read, so every comparison used the same data, including edge cases. The team estimated that 60 to 70 percent of agent time went to validation rather than implementation.

PayPal kept both versions live and used a gate to choose the version for each route, so it could roll back one page at a time. The months after staging went to a functional test suite, legal and business approvals, and manual testing. The article does not report post-launch defect rates, so the quality of the result is still the company's word.

**Takeaways**
- Budget for parity tests before you budget for code generation, since PayPal's agents spent most of their time validating.
- Put each migrated route behind its own flag, so one broken page can roll back without reverting the whole rewrite.
- Split a rewrite into plans small enough that each agent can own a separate folder.

## OpenAI's hardware chief says the company may go "full vertical" with Jalapeño chips and an 8-gigawatt Ohio site
- ids: 42
- topic: Infra
- signal: recommended
- url: https://www.semafor.com/article/12/30/2026/openais-chip-guru-considers-going-full-vertical
- event: openai jalapeno chips ohio data center
- original title: OpenAI's chip guru considers going ‘full vertical'
- source: semafor.com | https://www.semafor.com/article/12/30/2026/openais-chip-guru-considers-going-full-vertical | via TLDR Tech
- author: Reed Albergotti
- image: https://img.semafor.com/8a0c659a72e575155398cb92579b1bca65b74fde-7018x4679.jpg?rect=0,498,7018,3684&w=1200&h=630&q=75&auto=format
- read: 4 min
- full text: yes

> The planned 2028 Ohio facility is meant to show how AI design tools can reshape the physical side of a data center, and the chips were partly designed with them.

In an interview with Semafor, Richard Ho, OpenAI's vice president of hardware, argued that the companies building frontier models, chips and data centers may have to do all three. OpenAI's Jalapeño accelerators were designed in record time with help from its own models, and the company plans a data center in Ohio in 2028, reportedly with 8 gigawatts of IT compute capacity. Ho said that cooling, chip networking and rack design "can be optimized a lot better now" with those models.

The business logic is cost. An in-house chip lets OpenAI tune designs for its own inference workloads and keep more of the margin, a point that matters ahead of an IPO and amid investor concern about infrastructure spending. Ho also described using models to check supply chain questions, such as whether there are enough connectors, screws and lasers for a rack build, and he said the silicon itself is at an early stage of being reshaped by AI.

Ho gave no performance or cost figures for Jalapeño, so the interview tells readers about the company's direction rather than what the chips can do. The article also notes that today's AI data centers still look broadly alike because racks follow long-standing standards, and that optical links are gaining ground in new builds but are not yet the norm.

**Takeaways**
- Watch for published Jalapeño performance or cost-per-token figures, since the interview offers none.
- If you buy AI capacity, track whether OpenAI's in-house hardware changes its API pricing over the next year.

## Inner Mongolia's planned 34 GW of AI data centers hits grid limits, with 2.3 GW running
- ids: 111
- topic: Infra
- signal: notable
- url: https://www.techradar.com/pro/chinas-largest-ever-ai-data-center-is-already-suffering-from-bottlenecks-despite-300-gigawatts-of-power-capacity
- event: inner mongolia data center grid limits
- original title: China's largest-ever AI data center is already suffering from bottlenecks, despite 300 gigawatts of power capacity
- source: TechRadar | https://www.techradar.com/pro/chinas-largest-ever-ai-data-center-is-already-suffering-from-bottlenecks-despite-300-gigawatts-of-power-capacity
- author: Efosa Udinmwen
- image: https://cdn.mos.cms.futurecdn.net/fvSuoQXyuYpY9Y7Tgk4e2a-1920-80.png
- read: 4 min
- full text: yes

> Ulanqab's data center load has grown sixfold since 2024, and the city became a net electricity importer in 2025.

Developers have proposed about 34 gigawatts of AI data centers around Ulanqab and Horinger in Inner Mongolia, but only about 2.3 gigawatts across both locations is operating. The region has the generation to support it: it produced 860 terawatt-hours in 2025 and exported 40 percent of that, with power sold to data centers at about 5.5 cents per kilowatt-hour, and Ulanqab's climate allows outside-air cooling for nearly ten months of the year.

The bottleneck is the last stretch of wire. Ulanqab's data center demand has grown sixfold since 2024 and now accounts for roughly a ninth of the city's power use. Between January and September 2026 the city produced 60 terawatt-hours while using 72, which makes it a net importer. Substations that feed both sites are nearing their limits, and new high-capacity stations are due from late 2026, though hookups for smaller campuses could slow developers through 2027. Planned distribution upgrades also fall well short of what the proposed projects would need.

**Takeaways**
- Track substation commissioning in Ulanqab during 2027, which will show how much of the 34 gigawatts can actually connect.

## GNU Hurd now boots via UEFI and from an NVMe drive, according to its Q4 2026 status report
- ids: 158
- topic: Open Source
- signal: notable
- url: https://www.phoronix.com/news/GNU-Hurd-NVMe-SSD-UEFI
- event: gnu hurd uefi boot nvme
- original title: GNU Hurd Achieves Booting In UEFI - Early Support Too For Booting From An NVMe SSD
- source: Phoronix | https://www.phoronix.com/news/GNU-Hurd-NVMe-SSD-UEFI
- author: Michael Larabel
- image: https://www.phoronix.net/image.php?id=2026&image=gnu_hurd_nvme
- read: 2 min
- full text: yes

> The milestone came from a small group of contributors, and overall hardware support is still described as poor.

The GNU Hurd Q4 2026 status report says the kernel now boots through UEFI in QEMU and on at least one real machine, and that it can boot from an NVMe SSD through an early rump-based driver, with drives appearing as /dev/ld devices. Mike Kelly merged the patches behind the UEFI work, wrote a guide for trying it, and added initial framebuffer support. The same quarter brought sound support on a ThinkPad T400 and an RFC that would let GNU Mach boot on a Raspberry Pi 5.

The context is that Linux has supported NVMe since 2012 and UEFI on x86_64 since 2008, so the Hurd result is a first step rather than parity. Hurd's developers describe the NVMe support as early and the UEFI boot as something that works on a few setups, not as a supported installation path.

**Takeaways**
- If you want to test it, start in QEMU and follow the UEFI guide from the status report before trying real hardware.
