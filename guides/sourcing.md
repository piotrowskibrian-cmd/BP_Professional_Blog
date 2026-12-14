---
title: The Offer Letter Sourcing Guide
layout: guide
date: 2026-12-13 18:00:00 -0600
permalink: /guides/sourcing/
unlisted: true
sitemap: false
code_label: Copy and paste
description: Find the people who do the work, not just the ones applying. Boolean, X-ray, GitHub, Reddit, talent mapping, outreach that gets replies, and AI agents, with free downloads.
companion_url: /guides/intake-meeting/
companion_title: Intake Meeting Guide
---

## Start here

The best candidates for hard roles aren't applying. In the 2026 State of the CIO survey, cybersecurity tied with AI as the hardest tech skill to hire for ([CIO](https://www.cio.com/article/4184685/the-11-hardest-it-roles-to-fill-in-2026-and-whats-changed.html)). The strongest security engineers already have jobs, and they get recruiter messages every week. If you wait for applicants, you're choosing from the few who happen to be looking.

Sourcing means finding the people who do the work, then giving them a reason to talk. Most recruiters stop at a LinkedIn search. This guide goes further: it starts from the work itself, the code, research, competitions, and credentials that name the people behind them, and works back to the person.

**The example used throughout:** a Senior Cybersecurity Engineer who protects a company's cloud systems and responds to attacks. Swap in your own role as you go. The method works for any job where the work leaves a trail.

Every step has an AI prompt you can copy into Claude, ChatGPT, Gemini, or Microsoft Copilot. Many companies allow only one AI tool at work, often Copilot, so use the one your company approves. Anywhere you see **\[BRACKETS\]**, replace it with your own information.

**Free downloads:** the [Offer Letter Outreach Tracker](/assets/downloads/offer-letter-outreach-tracker.xlsx) (Excel; also opens in Google Sheets and Numbers) to track outreach, follow-ups, and reply rates, and the [Recruiting Agent Starter Kit](/assets/downloads/offer-letter-recruiting-agent-starter-kit.zip) to set up an AI agent that helps you source.

### Using this guide for any industry

The example is cybersecurity, but the method works for any role. Ask three questions about the job you're filling:

1. **What does the work produce?** Code, research, sales results, a portfolio, a license.
2. **Where does that work show up in public?** That's where you search in Step 3.
3. **Who certifies it?** That's how you verify in Step 4, and sometimes it's where you find people in the first place.

**If you're hiring licensed professionals, go to the licensing agency.** Most fields that require a license have a public lookup run by the state board or national body that issues it. You can confirm someone's license is active, and many lookups let you search by license type and city, which gives you a list of everyone licensed to do the work in your area. A few examples:

- **Nurses:** [Nursys](https://www.nursys.com), plus each state's board of nursing
- **Financial advisors:** [FINRA BrokerCheck](https://brokercheck.finra.org)
- **Accountants:** [CPAverify](https://cpaverify.org), plus each state's board of accountancy
- **Doctors and other clinicians:** the [NPI Registry](https://npiregistry.cms.hhs.gov) and each state's medical board
- **Lawyers, therapists, contractors, and skilled trades:** the state bar or state licensing board

Read each lookup site's terms before you use it. Some allow looking people up but not copying their records in bulk.

For roles without a license, the work still leaves a trail:

| Kind of role | Where the work shows up |
| --- | --- |
| Software, data, and other tech roles | GitHub, technical blogs, open-source projects |
| Sales | Awards and top-seller recognition, LinkedIn posts about results |
| Marketing and design | Portfolios, personal websites, published campaigns |
| Research and science | Published papers, patents, Google Scholar |
| Operations and supply chain | Certifications, case studies, company news about projects they led |

## Step 1: Map the target before you search

Don't open a search bar first. Spend time with the hiring manager mapping where the right person works today. A good map turns a search for "security engineers" into a search for the people who have defended the same kind of systems against the same kind of threats.

Ask the hiring manager four questions:

1. **What do we protect, and on what?** For the example role: customer data in the cloud, on AWS, with Splunk and CrowdStrike. Someone who has secured the same stack ramps up in weeks, not months.
2. **What does great look like in the first year?** A faster incident response, a cloud security program built from scratch, passing an audit. Real outcomes beat a list of tools.
3. **Which employers build this experience?** Companies of a similar size and industry, security vendors, consulting firms, and government agencies. Mark any you can't recruit from, like clients or partners (see Ground rules).
4. **What do they call the job there?** The same role goes by different titles: security engineer, cloud security engineer, detection engineer, incident responder, security analyst III.

Put it in one table you'll keep coming back to:

| What we protect | Tools | Employers | Titles to search |
| --- | --- | --- | --- |
| \[CLOUD PLATFORM\], \[TYPE OF DATA\] | \[SECURITY TOOLS\] | \[COMPANY TYPE A\], \[COMPANY TYPE B\] | Cloud security engineer, detection engineer |

**AI prompt: Build your target map**

```
Act as an experienced technical recruiter. I'm hiring a [JOB TITLE] in [LOCATION OR REMOTE].

What the role does: [2-3 SENTENCES FROM THE JOB DESCRIPTION]
Tools and platforms: [LIST]

1. List the kinds of employers where people build this exact experience today.
2. List the job titles this role goes by at different employers.
3. List the certifications that are common for this role, and which ones actually matter.
4. Tell me where people in this field leave a public trail of their work outside LinkedIn.

Only name specific companies if you're confident they're real, and mark anything I should verify.
```

## Deep dive: Talent mapping

Most sourcing starts with a search box. Talent mapping starts with a question: **where does the work I'm hiring for actually happen, and who does it?** You chart the teams and people doing this work across a set of target companies, then watch for the moments they might be open to a move. Do it once for a hard role and you'll fill it faster. Keep it up to date and you'll have people ready before the next one opens.

### 1. Pick your target companies by skill, not by industry

The companies you compete with for customers often aren't the ones you compete with for talent. For a senior security engineer, the people you want work anywhere that runs serious security operations:

- **Banks, insurers, and payment companies,** which run large security teams under heavy regulation.
- **Hospital systems and health insurers,** frequent targets with growing teams.
- **Managed security service providers and incident response firms.** People there handle many clients' incidents, often around the clock, and build skills fast.
- **Large retailers and logistics companies** with big cloud footprints.
- **Government contractors,** where many people already hold security clearances.
- **Companies whose security job posts list your tools.** If they're hiring for Splunk, CrowdStrike, and AWS too, their team already uses your stack.

Aim for 15 to 25 companies. Check every one against your company's do-not-recruit list before you start.

### 2. Build the team picture

For each company, find who does the work, using only public information:

- **LinkedIn search** by current company and security titles. Or X-ray it:

  ```
  site:linkedin.com/in "[COMPANY]" ("security engineer" OR "detection engineer" OR "SOC" OR "incident response")
  ```
- **Their job posts.** These are a gift. They name the tools, hint at team size, and often say who the role reports to ("reporting to the Director of Security Operations"). A run of similar openings can also mean people are leaving.
- **Their security blog and GitHub.** Many companies publish security research and open-source tools. Authors and contributors are named, and some GitHub organizations list their public members.
- **News and press releases** about new security leaders, reorganizations, or acquisitions.

Put it all in one spreadsheet:

| Column | What goes in it |
| --- | --- |
| Name and profile link | Where you found them |
| Title and level | As they list it |
| Team | Security operations, detection, cloud security, incident response, application security, or governance and risk |
| Reports to | Your best guess, marked as a guess |
| Location | City, or remote |
| Time in role | From their profile |
| Signals | Anything from the table below |
| Tier | A (ideal), B (strong), C (maybe) |
| Last checked | The date. Maps go stale within months |

For the companies that matter most, sketch a simple org chart: leader, managers, teams. The gaps tell you something too. A team with five engineers and no manager listed may be about to change.

### 3. Watch for signals

Signals don't mean someone wants to leave. They mean it's a good moment to start a respectful conversation.

| Signal | Why it matters | Where to see it |
| --- | --- | --- |
| Their company was acquired | Research using U.S. Census data found that [acquired workers are about twice as likely to leave](https://knowledge.wharton.upenn.edu/article/employees-of-acquired-companies) as similar people hired the usual way | News, press releases |
| Layoffs | Most employers with 100 or more employees must give [60 days' notice](https://www.dol.gov/general/topic/termination/plantclosings) of plant closings and mass layoffs, so notices often appear before the layoff. The people who stay also start looking | State WARN notice pages, news |
| New security leader | New leaders often reorganize, and people reassess | Press releases, LinkedIn |
| Return-to-office mandate | Remote security engineers often won't move | News, employee posts |
| Same title for three years or more | They may be ready for a step up you can offer | Their profile |
| Many similar openings at once | The team may be losing people | Their careers page |

**Handle signals with care.** Never open with "I heard you might be getting laid off." Lead with the role and their work. If they bring up what's happening at their company, then talk about it.

### 4. Put the map to work

- **Contact your A tier first,** and name their work in your first message (see Step 7).
- **Show the map to your hiring manager.** "There are about 40 people at this level within commuting distance, and here's who they are" ends wishful thinking about the role faster than anything else.
- **Use it for pay.** In states with pay transparency laws, your target companies' job posts list salary ranges. Put them next to yours.
- **Keep it alive.** Recheck the A tier every quarter. When the next security role opens, you start with warm names instead of a blank search.

**AI prompt: Build a talent map**

```
I'm hiring a [JOB TITLE] in [LOCATION OR REMOTE]. The must-have skills and tools are [SKILLS AND TOOLS].

1. Suggest 20 types of organizations, and examples of each, where people with these skills are likely to work, including ones outside my industry. Explain why each is a good fit.
2. For each, tell me what public sources (job posts, security blogs, GitHub, news) would show how big their security team is and what tools they use.
3. List the signals that might make people at these organizations open to a conversation, and how to bring up the role respectfully.
4. Give me spreadsheet column headings for tracking the map.

I'll check every company against my company's do-not-recruit list. Mark anything you're unsure about so I can verify it.
```

## Step 2: Boolean that works

Boolean search combines titles, credentials, and work words so you find people by what they've done, not just their title. Build it in three blocks and join them with AND:

- **Titles:** every name for the job, joined with OR.
- **Credentials:** certifications the role needs, if any.
- **The work:** platforms, tools, and tasks that prove the experience.

For the example role:

```
("security engineer" OR "cloud security engineer" OR "detection engineer" OR "incident response")
AND (CISSP OR OSCP OR GIAC OR "AWS Security")
AND (AWS OR Splunk OR CrowdStrike OR SIEM)
```

Certifications help, but many excellent security engineers don't have them. If the search comes back thin, drop the credentials block first and lean on the work.

**Google X-ray: searching LinkedIn without LinkedIn Recruiter.** Google indexes public profiles, so you can search them from Google:

```
site:linkedin.com/in ("security engineer" OR "detection engineer") (AWS OR Splunk) "[CITY OR REGION]"
```

**X-ray the rest of the web.** The same trick works on any site:

- **Code:** `site:github.com ("detection rules" OR "incident response" OR "threat hunting")`
- **Write-ups and blogs:** `("writeup" OR "write-up") ("privilege escalation" OR "cloud security") "[CITY OR REGION]"`
- **Resumes posted online:** `filetype:pdf ("security engineer" OR "incident responder") resume (Splunk OR CrowdStrike)`

**Tips:** start broad and narrow down, not the other way around. Exclude employers you can't recruit from with `NOT ("[COMPANY A]" OR "[COMPANY B]")`. If a search returns zero results, remove one block at a time to see which one is too narrow.

**AI prompt: Write your search strings**

```
Act as an expert technical sourcer. Write Boolean search strings to find a [JOB TITLE] in [LOCATION OR REMOTE].

Must-haves: [TOOLS, PLATFORMS, YEARS, CERTIFICATIONS IF REQUIRED]
Titles this role goes by: [LIST FROM STEP 1]
Employers to exclude: [LIST]

1. Write one LinkedIn Recruiter keyword string.
2. Write one Google X-ray string for public LinkedIn profiles.
3. Write three X-ray strings for other sites: GitHub, technical write-ups, and PDF resumes.
4. Explain each block in one line so I can adjust it.

Use only standard Boolean operators: AND, OR, NOT, quotes, and parentheses.
```

## Deep dive: Search beyond Google

Every search engine builds its own index and ranks results its own way. Run the same X-ray string in Google, Bing, and DuckDuckGo and you'll get different people. Most recruiters only ever use Google, so the people Bing and DuckDuckGo surface are the ones nobody else is calling.

**The three-engine rule:** for any hard role, run your best string in all three. Paste the results into one spreadsheet, remove duplicates by profile link, and add a column for which engine found each person. After a few searches you'll know which engine works best for which kind of role.

| Engine | Why use it | Operators worth knowing |
| --- | --- | --- |
| Google | Biggest index. Your starting point | `site:` `intitle:` `inurl:` `filetype:` `"exact phrase"` `OR` `-` and parentheses |
| Bing | A separate index, with operators Google doesn't have | `loc:` (country), `inbody:`, `contains:`, `ext:`, `language:`, plus `site:` `intitle:` `filetype:` |
| DuckDuckGo | Different ranking, a quick way to block noisy sites, and !bangs | `site:` `-site:` `intitle:` `inurl:` `filetype:` and !bangs |

### Google: know its limits

Google caps how many terms a single search can hold, and it drops the extra terms without telling you. If a long string returns strange results, cut it in two. For security roles, run the skills search and the certifications search separately rather than stacking everything in one string.

### Bing: the operators Google doesn't have

- **`loc:` limits results by country,** for example `(loc:US OR loc:CA)`. It filters by where the page is from, not where the person lives, so still check location on the profile. ([Microsoft's operator list](https://support.microsoft.com/en-us/bing/advanced-search-keywords))
- **`contains:` finds pages that link to a file type.** `contains:pdf` turns up personal websites that link to a resume PDF, even when the PDF itself isn't indexed. Results can be inconsistent, so treat it as a bonus search.
- **`inbody:` looks for words in the page text,** which helps cut out pages that only mention a skill in a menu or footer.
- **`ext:` matches the file extension in the link,** while `filetype:` matches what Bing thinks the file is. Try both when hunting for resumes.

For the example role:

```
(intitle:resume OR intitle:cv) ("security engineer" OR "detection engineer") (CISSP OR OSCP OR GIAC) (Splunk OR CrowdStrike) (loc:US OR loc:CA) -template -sample

("incident response" OR "threat hunting") "about me" (AWS OR Azure) contains:pdf
```

### DuckDuckGo: clean results and shortcuts

- **Operators:** `site:`, `-site:`, `intitle:`, `inurl:`, and `filetype:` for PDF, Word, Excel, PowerPoint, and HTML files. ([DuckDuckGo's syntax page](https://duckduckgo.com/duckduckgo-help-pages/results/syntax))
- **Block noisy sites.** From any result, block a site from all your results. DuckDuckGo lets you block up to five, which is perfect for the job boards and resume-template sites that clutter resume searches.
- **!bangs jump into other sites' own search.** Type `!gh detection rules sigma` to search GitHub directly, or `!so` for Stack Overflow. There are over a thousand of them.

```
intitle:resume ("security engineer" OR "SOC engineer") (CISSP OR OSCP) filetype:pdf -site:indeed.com -site:ziprecruiter.com
```

### Build your own search engine

Google's [Programmable Search Engine](https://programmablesearchengine.google.com/) lets you build a free search engine that only looks at the sites you pick. Experienced sourcers use them to [X-ray profiles filtered by location and security clearance](https://www.ere.net/articles/diy-how-to-build-your-own-custom-search-engine). You can also save **refinements**: buttons that add keywords to every search automatically, so you type a job title once and click through ready-made filters.

For the example role, build one that searches:

```
github.com/*
*.github.io/*
reddit.com/r/netsec/*
hackerone.com/*
ctftime.org/*
medium.com/*
```

Then add refinements like these:

| Refinement | Keywords it adds |
| --- | --- |
| Detection | `"detection engineering" OR "threat hunting" OR sigma` |
| Cloud | `AWS OR Azure OR GCP` |
| Incident response | `"incident response" OR DFIR OR forensics` |
| Clearance | `"security clearance" OR "TS/SCI" OR "secret clearance"` |

Share the link with your team, and everyone runs the same searches the same way.

**AI prompt: Translate a string for other engines**

```
Here is a Google X-ray string I use for [JOB TITLE]:
[PASTE STRING]

1. Rewrite it for Bing, using loc:, inbody:, or contains: where they help.
2. Rewrite it for DuckDuckGo, and list the sites I should block to cut noise.
3. Flag any operator that won't work the same way in each engine.
4. If the string is too long for Google, split it into two or three shorter searches.
```

## Deep dive: The hiring manager loop

The fastest way to waste a week is to source 100 people from a description the hiring manager agreed to but doesn't really mean. Intake notes are what the manager *says* they want. Their reaction to real profiles shows what they *actually* want. Get that reaction before you source at scale.

### 1. Send calibration profiles within two days of intake

Pick 6 to 10 real profiles from your first searches, on purpose:

- **Three or four that match the intake notes exactly**
- **Two stretch profiles:** strong people with a different background, like a SOC analyst who builds detections on the side, or someone from a managed security firm instead of an in-house team
- **One or two outliers** that test an assumption, like no CISSP but years of incident response

Share them however your company allows (links, or short summaries with no names if that's the rule).

### 2. Ask for a yes, no, or maybe, and a reason for each

The reasons are the point. "No" teaches you nothing. "No, they've only worked on Azure and we're all AWS" changes your search string. Ask for feedback within 24 to 48 hours, and book a 15-minute call if it doesn't come.

| Profile | Yes, no, or maybe | The manager's reason | What I'll change |
| --- | --- | --- | --- |
| 1 |  |  |  |
| 2 |  |  |  |
| 3 |  |  |  |

### 3. Rewrite the search, then repeat once

Update your must-haves, search strings, and target companies from what you learned. Send a second, smaller batch to confirm you've got it. Two rounds is usually enough. If the manager says yes to people who miss their own must-haves, those weren't must-haves, so take them out of the description.

### 4. Keep a weekly 15-minute check-in

Bring three things: how many people you've contacted, your reply and screen rates from the Outreach Tracker, and the top reason people are saying no. If candidates keep turning the job down for the same reason (pay, on-site days, on-call load), the manager hears it from data, not opinion. That's how you get a pay range raised or a requirement dropped.

**AI prompt: Learn from calibration feedback**

```
I'm sourcing for a [JOB TITLE]. Here are my intake notes:
[PASTE NOTES]

Here is the hiring manager's feedback on calibration profiles (yes, no, or maybe, with reasons):
[PASTE FEEDBACK, NO NAMES]

1. What does the feedback show the manager really cares about, compared with the intake notes?
2. Which must-haves should change, be added, or be dropped?
3. Rewrite my Boolean search string to match.
4. List any patterns I should raise with the manager, such as rejecting people for reasons that aren't in the job description.
```

## Step 3: Follow the work

Security people leave a public trail of real work: the bugs they found, the tools they built, the competitions they won. Start from the work and trace it back to the person. Many of the best never update LinkedIn, and few recruiters look anywhere else.

**Where the work shows up:**

- **Vulnerability credits.** When a company fixes a security flaw, its advisory often thanks the researcher who reported it by name. Large software companies publish these acknowledgments on their security pages.
- **Bug bounty leaderboards.** Platforms like HackerOne and Bugcrowd show top researchers, and many companies keep a public "hall of fame" for people who reported bugs to them.
- **Capture-the-flag competitions.** CTFtime ranks teams in hacking competitions. Strong local or university teams are full of future security engineers.
- **Practice platforms.** Hack The Box and TryHackMe have public profiles and rankings that show hands-on skill.
- **Open-source security tools.** On GitHub, look at who builds and maintains detection rules, scanners, and incident response tools. The commit history shows who does the work.
- **Write-ups and blogs.** Security people publish how they solved a challenge or investigated an attack. A clear write-up shows both skill and communication.

**How to work it:**

1. Pick the two or three trails that match your role. For the example role, start with GitHub detection work and incident response write-ups.
2. Note every promising person, what they did, and where you found it.
3. Look each person up (Step 4) to confirm who they are professionally and where they work today.

**One rule that matters here:** many security people use handles instead of their real names on purpose. If someone keeps their identity separate, don't try to unmask them. Reach out through the platform, under their handle.

**AI prompt: Find people through their work**

```
I'm sourcing for a [JOB TITLE] with experience in [SKILLS, E.G., CLOUD SECURITY, DETECTION ENGINEERING].

1. List the public places people in this field show their work: credits, leaderboards, competitions, code, write-ups.
2. Write Google or site-specific search strings for each one.
3. Tell me what a strong signal looks like on each, and what's just noise.

Only use public sources. Don't guess at names, and don't try to identify people who use pseudonyms.
```

## Deep dive: GitHub

A resume says what someone did. GitHub shows it. For security roles, the strongest signal isn't someone's own projects. It's their work merged into the shared tools and detection rules the whole industry uses, because other experts reviewed it before accepting it.

There are two ways in: search for people, or search for the work and follow it to the people. The second finds better talent.

### Search for people directly

Go to github.com/search and choose **Users**. These filters can be combined ([GitHub's guide to searching users](https://docs.github.com/en/search-github/searching-on-github/searching-users)):

| Filter | What it does | Example |
| --- | --- | --- |
| `type:user` | People only, no organizations | `type:user` |
| `location:` | Matches what people typed in their profile | `location:"Chicago"` |
| `language:` | The main language of their repositories | `language:python` |
| `followers:` | How many people follow them | `followers:>=25` |
| `repos:` | How many repositories they own | `repos:>10` |
| `created:` | When they joined GitHub | `created:<2018-01-01` |
| `is:sponsorable` | People others pay to support their open-source work | `is:sponsorable` |

For the example role:

```
type:user location:"Austin" language:python followers:>=25
type:user location:Canada language:go repos:>5 created:<2019-01-01
```

**Tips:**

- **Location is free text.** Run every version people use: `Chicago`, `"Chicago, IL"`, `Illinois`, `Chicagoland`. Many people leave it blank, which is why the next approach matters.
- **Treat followers and account age as hints, not filters.** A low follower count can hide a great engineer. Use them to sort, not to rule people out.
- **You can't search by email domain.** GitHub blocks it for privacy, so you can't pull everyone from one company this way.

### Search the work, then find the people

**1. The shared detection rule libraries.** These are the best talent maps for the example role:

- **[SigmaHQ/sigma](https://github.com/SigmaHQ/sigma):** the main library of Sigma detection rules, where detection engineers, threat hunters, and defenders work on rules together.
- **[elastic/detection-rules](https://github.com/elastic/detection-rules):** Elastic's detection rules, built in the open and accepting community contributions.
- **[splunk/security\_content](https://github.com/splunk/security_content):** Splunk's open library of detections and analytics.

On each one, open **Insights → Contributors** to see who has contributed. Each Sigma rule file also lists its author, so browse to the folder for the area you're hiring for (cloud, Windows, Linux) and you'll find the people who wrote those rules.

**2. Merged pull requests.** Search pull requests inside a repository to see who got work accepted:

```
repo:SigmaHQ/sigma is:pr is:merged aws
repo:elastic/detection-rules is:pr is:merged "credential access"
```

**3. Topics.** Browse pages like github.com/topics/threat-hunting, /detection-engineering, /incident-response, and /dfir. Sort by recently updated, and look at who maintains the active tools.

**4. Curated "awesome" lists.** Lists like [awesome-detection-engineering](https://github.com/infosecB/awesome-detection-engineering) link to the tools, rule sets, and write-ups the community rates. Every entry has an author.

**5. Issues.** People who file clear, detailed bug reports or answer questions on security tools are showing exactly the troubleshooting skill you're hiring for.

**Weak signals:** stars and forks. Lots of people star a tool they never use. Contributors and people active in issues are the strong signals.

### Read a profile in five minutes

- **Pinned repositories:** what they're proudest of.
- **Their own work vs. copies:** filter out forks, which are often untouched copies of someone else's project.
- **Work merged into other projects:** search `is:pr is:merged author:USERNAME` to see contributions others accepted. This shows they can work with a team and take review.
- **READMEs and documentation:** clear writing is a real skill for security engineers, who write incident reports and runbooks.
- **The contribution graph:** a busy graph is good, but **a quiet one means nothing.** Most engineers do their real work in private company repositories. Never rule someone out because their graph is empty.
- **Links:** profile README, blog, LinkedIn, or website. These are where your outreach goes.

### Contacting people the right way

GitHub's [Acceptable Use Policies](https://docs.github.com/en/site-policy/acceptable-use-policies/github-acceptable-use-policies) don't allow using information from GitHub for spam, including unsolicited bulk email. In practice:

- **Use the contact details they chose to share:** the email on their profile, their website, or their LinkedIn.
- **Don't pull email addresses out of commit history,** even though some sourcing tools do it. Developers know when that's happened, and it starts the conversation with distrust.
- **Never pitch a job in an issue, pull request, or discussion.** That space belongs to the project.
- **Name the work.** "I read your Sigma rule for suspicious AWS console logins" gets a reply. "I came across your impressive profile" doesn't.

**AI prompt: Read a GitHub profile**

```
I'm sourcing for a [JOB TITLE]. The must-have skills are [SKILLS].

Here is what I see on a GitHub profile (pinned repositories, READMEs, and merged pull requests):
[PASTE TEXT, NOT PERSONAL CONTACT DETAILS]

1. What does this work show about their skills, in plain English?
2. How well does it match the must-haves? Say what's strong, what's missing, and what I can't tell from GitHub alone.
3. Name the one specific piece of work I should mention in my first message, and why it matters for this role.
4. Suggest two questions to ask in a first call to check the gaps.

Don't guess at anything the profile doesn't show.
```

## Step 4: Verify and find contact info

A great GitHub profile or a name in an advisory is a lead, not a candidate. Before you reach out, confirm three things: who they are professionally, that their skills match, and a professional way to reach them.

- **Certification lookups.** ISC2, GIAC, and CompTIA let you verify certifications, and many certifications come with a public digital badge, often on Credly. Treat certifications as a bonus, not a requirement.
- **Their own site or profile.** Many security people link their GitHub, blog, and LinkedIn from one place. If they've connected them publicly, you can use that link.
- **LinkedIn, last.** Use it to confirm the current employer and title, not to find the person in the first place.
- **Work email patterns.** Contact tools such as ZoomInfo, RocketReach, ContactOut, or Lusha, if your company pays for one, suggest and verify work emails. Check your company's rules on which tools you may use.

Stick to professional channels: work email, LinkedIn, or the platform where you found their work. Don't reach out at home or through personal social media, and don't connect a handle to a real name the person hasn't connected publicly.

**AI prompt: Check a lead before you reach out**

```
I found [NAME OR HANDLE] through [WHERE: GITHUB, ADVISORY CREDIT, CTF RANKING]. Their work: [WHAT THEY DID].

1. List what I should verify: current role, skills that match [JOB TITLE], and location or remote fit.
2. Tell me where to check each one using public sources, including certification lookups.
3. Suggest a professional way to reach them on the platform where I found them.

Don't guess at personal contact details, and don't try to identify anyone who uses a pseudonym.
```

## Deep dive: Finding and verifying contact details

Finding the person is half the job. Reaching them the right way is the other half. Get it wrong and you bounce, land in spam, or start the conversation feeling like a data broker.

### Where to look, in order

1. **What they published themselves:** the email on their GitHub profile, personal website, blog contact page, or LinkedIn contact info. This is always the best choice, because they chose to share it.
2. **Contact tools your company pays for,** like the ones in Step 4. Check what they return before you trust it.
3. **Their work email, worked out from the company's format.** Use it carefully. Many people don't want job offers in an inbox their employer can read. If it's your only option, keep the message short and offer to move to personal email or LinkedIn.

**Never use team or security addresses.** Security teams publish addresses like security@ and files called security.txt so people can report vulnerabilities. Sending a job pitch there wastes the time of the team you're trying to impress, and they'll remember.

### Working out a company's email format

One confirmed address shows you the pattern for the whole company. Look for addresses the company has published itself: press releases, blog author bios, research papers, and contact pages. Search:

```
"@[COMPANYDOMAIN.com]" (press OR media OR contact OR author)
```

The most common formats:

| Format | Example for Jane Smith |
| --- | --- |
| first.last | jane.smith@ |
| first initial + last | jsmith@ |
| first + last initial | janes@ |
| first name only | jane@ (common at small companies) |
| first\_last | jane\_smith@ |

### Verify before you send

Run the address through an email verifier (Hunter, NeverBounce, and ZeroBounce are common) before sending. Two things experienced sourcers know:

- **Catch-all domains can't be verified.** Some companies' mail servers accept mail for every address, real or not, so a verifier can't tell you whether the mailbox exists. Many large companies are set up this way. Send to the most likely format once. If it bounces, stop and use another channel.
- **Never send to every possible format at once.** Eight versions of the same email look like spam, hurt your company's email reputation, and can put all your future messages in junk folders.

**Phone numbers are worth finding too.** A personal mobile number they've published, or one your contact tools return, is one of the most underused ways to reach people. See "Deep dive: Pick up the phone" for how to use it well.

### Privacy laws you should know

This isn't legal advice. Check with your company's legal or privacy team, especially if you source outside the U.S.

- **Europe and the UK (GDPR).** Sourcing usually relies on what the law calls "legitimate interest," which means weighing your reason against the person's privacy. If you collect someone's details from anywhere other than them, you have to tell them, [at the latest within one month](https://www.legislation.gov.uk/eur/2016/679/article/14/adopted?view=plain). In practice: contact people soon after you find them, link your company's privacy notice in your first message, and delete details for people you never contact.
- **California.** Since January 1, 2023, California's privacy law has [covered job applicants' personal information](https://hklaw.com/en/insights/publications/2022/12/california-employee-data-exemption-expires-on-january-1). Make sure your company's privacy notice covers people you source, not just people who apply.
- **Canada.** Canada and Quebec have their own privacy laws. Ask your privacy team how they apply to sourced candidates.

The habits that keep you safe everywhere:

- **Save only job-related information,** and note where you found it.
- **Make it easy to say no.** End your first message with a line like "If you'd rather not hear from me, just say so and I'll remove your details." Then do it.
- **Answer requests quickly.** If someone asks what you have on them or asks you to delete it, tell your privacy team the same day.

**AI prompt: Work out an email format**

```
I'm trying to reach a [JOB TITLE] at [COMPANY]. Here are email addresses the company has published (from press releases, blog bios, or papers):
[PASTE ADDRESSES]

1. What email format does this company most likely use? How confident are you, and why?
2. Build the most likely address for [FIRST NAME] [LAST NAME], and give one backup format.
3. Draft a short first email that names their work, says how I found it, offers to move to their personal email or LinkedIn, links our privacy notice at [LINK], and makes it easy to say no.

Don't guess personal email addresses or phone numbers.
```

## Step 5: Mine what you already own

Your fastest candidates are often already in your system. They know your company, and some of them almost said yes before.

- **Silver medalists.** Search your applicant tracking system for finalists from the last two years who were turned down for similar roles, or who said no themselves. Timing changes. A "not now" in 2025 can be a "yes" in 2027.
- **Past applicants.** Search the ATS with the same Boolean blocks from Step 2. Many systems support it.
- **Former employees.** People who left on good terms already know your clients and culture, and many will come back for the right role.
- **Referrals, asked the right way.** "Do you know anyone?" gets a blank stare. Ask a specific question instead: "Who's the best person you've worked with during a security incident?" Ask your own engineers, your recent hires, and candidates who weren't the right fit but liked the process.
- **Your hiring manager's network.** Security leaders know who's good, because they've worked incidents beside them. Have them list five people they'd hire tomorrow, then reach out with their blessing.

**AI prompt: Find past candidates in your ATS**

```
I need to search our applicant tracking system for past candidates for a [JOB TITLE].

Must-haves: [LIST]
Our ATS supports: [BOOLEAN / KEYWORD ONLY / FILTERS, AND WHICH ONES]

1. Write a search for past applicants and finalists with this experience.
2. Suggest filters: date range, prior stage reached, and reason not hired.
3. Write a short, warm re-engagement message for someone who interviewed with us before.
```

## Step 6: Other places people show up online

Beyond the work trail in Step 3, security people gather and talk shop in a few online places. These are better for learning who's respected than for mass outreach.

| Where | Who you'll find | How to use it |
| --- | --- | --- |
| Reddit communities like r/netsec and r/cybersecurity | Practitioners who answer technical questions well | Read for a few weeks; notice who others trust |
| Infosec communities on Mastodon and Bluesky | Researchers and engineers sharing their work | Follow, learn the names, engage before you pitch |
| Security newsletters and podcasts | Guests and contributors who explain hard topics clearly | Note who's featured; their bios link to their work |
| Google Scholar and research papers | Specialists in a niche area, like malware analysis or cryptography | Search by topic; check authors' current roles |
| Patents | Engineers who built security products | Google Patents by topic and company |
| Industry people news | Recent promotions and moves | "New hires" and "people on the move" columns |
| Layoff notices (WARN filings) | Whole security teams who are available now | Your state's WARN notice page |

A few rules for these: read what someone wrote before you contact them, mention it specifically, and never message someone through an account they use for their life outside work. Many of these communities dislike recruiters who show up only to pitch. Be a reader first.

**AI prompt: Find where this talent shows up**

```
I'm sourcing for a [JOB TITLE] with [KEY SKILLS]. Besides LinkedIn, where do people in this field talk shop and share their work online?

1. List 6 to 8 places: communities, newsletters, research, public records.
2. For each, tell me how to search it and what a strong signal looks like.
3. Tell me the polite, accepted way to reach out on each, and where outreach isn't welcome.

Don't include conference attendee lists or professional association directories.
```

## Deep dive: Sourcing on Reddit

Reddit is where many security people talk shop, under handles, with no resume to polish. It isn't a place to blast job messages. It's the best place to learn who the respected practitioners are, then follow them to the work they've chosen to publish under their own name.

### Where to look

For the example role, start with these communities. Before you do anything else, read each one's rules in its sidebar. Many ban job posts and recruiter messages outright.

| Community | Who's there | Best use |
| --- | --- | --- |
| r/netsec | Researchers sharing technical write-ups and tools | Find original research, then follow it to the author's blog or GitHub |
| r/cybersecurity | The broadest security crowd, from students to leaders | Spot people who give detailed, trusted answers |
| r/AskNetsec | Practitioners answering technical questions | Find people who explain things clearly and correctly |
| r/blueteamsec | Defenders: detection, threat hunting, incident response | The best match for the example role |
| r/computerforensics | Digital forensics and incident response specialists | Niche incident response talent |
| r/sysadmin | IT and systems people, some moving into security | Career changers with strong hands-on skills |

### Four ways to search

1. **Google X-ray, the most precise.** Reddit's own search is uneven, so search it from Google:

   ```
   site:reddit.com/r/blueteamsec ("detection rule" OR "threat hunting" OR "incident response")
   site:reddit.com/r/netsec (github.com OR github.io) (detection OR "cloud security")
   site:reddit.com/user ("security engineer" OR "detection engineer") "[CITY OR REGION]"
   ```
2. **Reddit's own search operators.** Reddit search supports `subreddit:`, `author:`, `title:`, `selftext:` (the text of a post), and `site:` (the domain a post links to), with AND, OR, and NOT in capital letters. For example:

   ```
   subreddit:netsec site:github.com (detection OR "threat hunting")
   subreddit:blueteamsec title:("I built" OR "I wrote" OR "released")
   ```
3. **Follow the links out.** Most r/netsec posts link to a research blog or GitHub project. Sort the community by Top for the past month or year, open posts where the person sharing it wrote the research, and follow the link. Researchers often put their real name, employer, and LinkedIn on their own blog. That's the professional identity they chose to publish, and it's where your outreach should go.
4. **Read the post history.** Click a promising username to see what they've posted and commented. You're looking for months of detailed, correct answers in your skill area that other people thank or build on. Ignore karma counts and off-topic posts, and only note what's about their work.

### Post where they've invited you

r/netsec runs a quarterly Information Security Hiring Thread. Companies leave a comment with their openings and must clearly list citizenship, visa, and security clearance requirements. Check the community for the current quarter's thread, read past posts for the expected format, and include the pay range. Some other communities run weekly career threads. Use those instead of posting jobs anywhere else.

### Reaching out

- **Best path: off Reddit.** Reach out through the blog, GitHub, or LinkedIn the person linked from their own work, and mention the specific post or project.
- **If you message on Reddit,** send one message, specific to what they wrote. Say who you are, the role, and the pay range, and make it easy to say no. Use a real, established account: Reddit can limit messages from new or low-karma accounts, and many people switch off chat entirely.
- **Give before you ask.** Recruiters who show up only to pitch get ignored or banned. Reading, and occasionally answering a career question well, earns you a name people recognize.

### Rules for Reddit

- **Never unmask a handle.** If someone hasn't linked their username to their real name, don't try to figure it out from their post history.
- **Work only.** Post histories include people's personal lives. Note only what's about their work, and never mention anything else in outreach.
- **No mass messages, no copy-paste comments, no fake accounts.** All three get accounts banned, and they make your company look bad in exactly the communities you want to hire from.

**AI prompt: Search Reddit for talent**

```
I'm sourcing for a [JOB TITLE] with [KEY SKILLS]. Help me use Reddit the right way.

1. Suggest 5 to 8 subreddits where people with these skills talk shop, and what each is best for.
2. Write Google X-ray strings (site:reddit.com) and Reddit search strings (subreddit:, title:, site:) to find people sharing real work in these skills.
3. Tell me what signals in a post history show real expertise, and what to ignore.
4. Write a short, respectful first message to someone whose post impressed me, mentioning the post.

Respect each community's rules. Never suggest identifying people who use a pseudonym.
```

## Deep dive: Discord and TikTok

These two aren't equal. For a senior security engineer, Discord is a real sourcing channel. TikTok is for your employer brand and your early-career pipeline. Spend your time to match.

| Platform | Best for | Worth it for the example role? |
| --- | --- | --- |
| Discord | Hands-on practitioners, people training for certifications, CTF players | High |
| TikTok | Students, career changers, brand awareness | Low for senior roles, good for entry level |

### Discord: the closest thing to Reddit

The big security training platforms run large Discord servers, and some have official job channels:

- **TryHackMe** has a channel in its Discord where recruiters post jobs. To get permission, [email their support team from your company email address](https://help.tryhackme.com/en/articles/6495918-jobs-board).
- **OffSec**, the company behind the OSCP certification, has a [public jobs-board channel](https://help.offsec.com/hc/en-us/articles/34590138875796-Job-Ad-in-OffSec-Discord-Server) under its Career and Growth menu. Their help page explains how to request a post.
- **Hack The Box** describes its Discord as the place members [chat about labs and share resources and jobs](https://www.hackthebox.com/community).

**Finding more servers.** Discord's public server pages show up in search engines, so you can X-ray them:

```
site:discord.com/servers (cybersecurity OR infosec OR "blue team" OR "incident response")
```

**How to work it:**

1. Join, read the rules channel first, and set a clear profile: your name, your company, and that you're a recruiter. No stealth accounts.
2. Post openings only in the jobs channel, and only after you have permission where the server requires it.
3. Read the help and study channels the way you'd read a Reddit post history. The people who answer hard questions patiently and correctly, week after week, are your senior talent.
4. Check their Discord profile for a linked GitHub, blog, or LinkedIn, and reach out there.
5. Many servers ban unsolicited DMs. If you want to message someone, ask in public first: "Mind if I send you a DM about a role?"

Don't use tools to scrape member lists or messages. It breaks server rules, and it's the fastest way to be banned from a community you'll want to come back to.

### TikTok: build the pipeline, don't mine it

Searching hashtags won't give you a list of senior security engineers. TikTok is for making people want to hear from you, and for reaching people early in their careers.

- **Show the work.** A 60-second video of your hiring manager explaining what the team actually does, or a day in the life of an engineer, does more than any job post. Get your marketing team's approval before posting anything about your company.
- **Find creators, then go to their professional profile.** Security creators post under tags like #cybersecurity, #infosec, and #blueteam, and most link their LinkedIn or a website in their bio. Reach out there, not in their comments.
- **Watch for video resumes.** Some job seekers post short video resumes with tags like [#TikTokResumes](https://www.wearedevelopers.com/blog/tiktok-for-recruiting). These are mostly early-career people, a good fit for SOC analyst or apprentice roles.
- **Recruit adults only.** Many viewers are students, and some are under 18. Point people to your careers page, not your DMs.

**AI prompt: Find the right communities**

```
I'm sourcing for a [JOB TITLE] with [KEY SKILLS] in [LOCATION OR REMOTE].

1. Suggest Discord servers and creator communities where people with these skills spend time, and say whether each one is best for senior talent, early-career talent, or employer brand.
2. For each, tell me whether it likely has a jobs channel, and what to check in the rules before I post.
3. Write X-ray strings to find more communities like these (for example site:discord.com/servers).
4. Draft a short job post written like a person, not an ad, that I could share in a community's jobs channel, with the pay range [PAY RANGE].

Only suggest approaches that follow each platform's and community's rules. I'll verify each community exists before joining.
```

## Step 7: The first message that gets a reply

People who aren't looking ignore generic messages. Two things move the reply rate more than anything else:

1. **Name their real work in the first line.** You found them through their work, so lead with it. "Your write-up on \[TOPIC\] is why I'm reaching out" beats "I came across your impressive profile."
2. **Have the hiring manager send the first message to the top 10 to 15 people.** Security engineers reply to a security leader faster than to a recruiter, and they can tell in one line whether the sender understands the work.

**First message (about 120 words):**

> **Subject:** \[ROLE\] leading \[TYPE OF WORK\] in \[REGION\]
>
> Hi \[NAME\],
>
> Your \[WRITE-UP, TOOL, OR RESEARCH\] on \[TOPIC\] is why I'm reaching out.
>
> We're hiring a \[JOB TITLE\] to \[WHAT THEY'D LEAD OR BUILD\]. \[ONE LINE ON WHY IT'S DIFFERENT: GROWTH, CLIENTS, FLEXIBILITY.\]
>
> - &#91;PAY RANGE\]
> - &#91;THE BEST REASON THIS ROLE BEATS THEIR CURRENT ONE\]
> - &#91;ONE MORE CONCRETE DETAIL\]
>
> Open to a 20-minute call this week or next?

**Follow-up, 5 to 7 days later (about 60 words):** add one new reason, not a repeat. For example, the thing past candidates liked most about the role, remote flexibility, or what their first project would be.

Include the pay range. Senior people won't spend a call finding out whether you're in their range, and a growing number of states require it in postings anyway.

**AI prompt: Write your outreach**

```
Write a short first message and a follow-up for a passive candidate.

Candidate: [ROLE] at [TYPE OF COMPANY], known for [THEIR WORK: TOOL, WRITE-UP, OR RESEARCH]
Our role: [JOB TITLE], [PAY RANGE], [LOCATION OR REMOTE]
Why someone would move: [2-3 REAL REASONS]

1. First message under 120 words. Open by naming their work. End with a request for a 20-minute call.
2. Follow-up under 60 words with one new reason, sent 5 to 7 days later.
3. A version the hiring manager can send in their own voice.

Sound like a real person, not a template. No flattery.
```

## Deep dive: Make your company stand out

Everything in this guide gets you in front of the right person. What you say about your company decides whether they reply. And most recruiters say the same thing: "fast-growing company," "great culture," "exciting opportunity." Strong engineers have read those words hundreds of times. They prove nothing, so people skip them.

Your job is to find what's actually different about this role at your company, then prove it with facts.

### Start with what people weigh

Pay comes first. In Randstad's 2026 research, [salary and benefits were still the top factor engineers consider](https://www.randstad.com/workforce-insights/employer-branding/why-best-engineering-talent-looking-beyond-salary-randstad/), but the gap to the next four priorities was small. Flexibility is close behind: in one 2026 job seeker survey, [81% preferred a hybrid schedule and 62% would accept lower pay to keep flexible or remote options](https://www.careergroupcompanies.com/blog/what-candidates-are-prioritizing-in-2026).

So lead with the pay range, and be clear about where and when people work. Then show what else makes the job worth it.

### Find your real difference

After the intake meeting, ask the hiring manager and two or three people on the team:

1. What will this person own in their first 90 days?
2. What's hard about the work here, in a way a strong engineer would find interesting?
3. What tools, budget, and authority will they have?
4. Where did the last people in this role go next?
5. Why did you join, and why have you stayed?
6. What's honestly not great about the job?

The answers to questions 2, 4, and 5 are usually where your story is. Question 6 keeps you honest and tells you what to address before candidates find it themselves.

### Compare yourself to the market

Use your talent map and your target companies' job posts. Fill in a table like this:

| Factor | Us | Typical target company | Win, lose, or even? |
| --- | --- | --- | --- |
| Pay range |  |  |  |
| Remote, hybrid, or on-site |  |  |  |
| On-call load |  |  |  |
| Team size and scope |  |  |  |
| Tools and budget |  |  |  |
| Training and certifications paid for |  |  |  |
| Career path |  |  |  |
| The manager |  |  |  |
| How fast we hire |  |  |  |

Pick the two or three places you clearly win. Those go in every message.

### Turn adjectives into proof

| Instead of | Say |
| --- | --- |
| "Great work-life balance" | "Eight engineers share on-call, so you're on call one week in eight." |
| "Cutting-edge tech" | "You'll build detections in Splunk and own our AWS security tooling, with budget to try new tools." |
| "Growth opportunities" | "The last two people in this role became team leads within three years." |
| "We invest in our people" | "We pay for one certification a year, including the exam and study time." |
| "Fast-paced environment" | "Our interview process is three conversations over two weeks, and you'll hear back within two days of each." |

Where you lose, say so and say why the job is still worth it. "Our base pay is mid-market, but the role is fully remote and you'd lead our cloud security program" earns more trust than pretending.

### Your hiring process is part of the pitch

A clear, fast, respectful process is something most companies don't offer. Tell people up front how many steps there are, who they'll meet, and how quickly they'll hear back. Then keep the promise.

Write your two or three proof points into a short "why this role" note. Use one in your first message and a different one in each follow-up, so every touch gives the person a new reason to reply. Check anything you plan to post publicly with your marketing team first.

**AI prompt: Find what makes your role different**

```
I'm recruiting a [JOB TITLE] at [COMPANY TYPE]. Here are my notes from the intake meeting and team conversations:
[PASTE NOTES]

Here's what similar roles at target companies offer, from their job posts:
[PASTE PAY, REMOTE POLICY, AND OTHER DETAILS]

1. Where do we clearly win, where are we even, and where do we lose?
2. Turn our top three wins into specific, factual proof points (numbers, examples, names of tools), not adjectives.
3. For each place we lose, suggest an honest way to address it.
4. Write a three-sentence "why this role" summary I can draw from in outreach.

Only use facts from my notes. Flag anything I should confirm with the hiring manager.
```

## Deep dive: Outreach that gets replies

The best sourcers aren't better writers. They're more disciplined. They follow up, test what they send, and track what works.

### Follow up: most replies come after the first message

Gem's data on recruiting email found [one email got a 15% reply rate, while four emails got 35%](https://lp.gem.com/rs/972-IVV-330/images/2019-Definitive-Guide-Best-Practices-Sourcing.pdf). Its 2026 report found [the best sequence is three to four emails, spaced four to five days apart](https://lp.gem.com/rs/972-IVV-330/images/Email%20Outreach%20Benchmarks%20Report%202026.pdf?version=0), with little gained after that.

A four-touch plan:

| Touch | When | What to send |
| --- | --- | --- |
| 1 | Day 1 | Your first message: their work, the role, the pay range, an easy question |
| 2 | Day 5 | One new proof point about the role. Keep it to two or three sentences |
| 3 | Day 10 | Try a different channel (email if you started on LinkedIn, or the reverse) with another proof point |
| 4 | Day 15 | Close the loop: "I'll stop here. If the timing's ever better, I'd love to talk." |

Every follow-up must add something new. "Just bumping this up" gives them no reason to reply. After four touches, stop. Silence means not now, and you want the door open for next time.

### Keep it short and personal

LinkedIn's data found [InMails of 200 to 400 characters were 16% more likely to get a response](https://www.shrm.org/topics-tools/news/talent-acquisition/analysis-short-personalized-inmails-work-best) than the average InMail of 800 characters, and [messages sent one at a time got about 20% more responses than bulk messages](https://www.shrm.org/mena/topics-tools/news/talent-acquisition/analysis-short-personalized-inmails-work-best). LinkedIn also found that sharing a previous employer with the person [made a response 27% more likely](https://business.linkedin.com/talent-solutions/resources/talent-acquisition/refine-outreach-inmail?ss=1), so mention it when it's true.

### Test one thing at a time

You won't know what works until you test it. Pick one thing to change, write two versions (A and B), and alternate them for people in the same kind of role:

- **The opening line:** naming their work vs. naming the role
- **Pay range** in the first message vs. in the second
- **Length:** three sentences vs. six
- **The ask:** "Open to a 15-minute call?" vs. "Worth a look?"
- **The subject line,** for email

Send each version to at least 20 people before you decide, and only compare versions sent to similar people over the same weeks. Keep the winner, then test the next thing.

### Track it, or you're guessing

For every person you contact, log where you found them, the channel, the message version, each touch, and what happened. Then look at the numbers by channel, source, and version every two weeks:

- **Reply rate:** replies divided by people contacted
- **Positive reply rate:** interested replies divided by people contacted
- **Screen rate:** phone screens divided by people contacted
- **Which touch got the reply:** tells you whether your follow-ups are pulling their weight

For a rough benchmark, one vendor's 2026 data across more than 4 million messages put [average cold email replies at about 5% and LinkedIn messages at about 17%](https://www.pin.com/blog/recruiting-outreach-benchmark-report/). Your own numbers matter more than anyone's averages. The free [Offer Letter Outreach Tracker](/assets/downloads/offer-letter-outreach-tracker.xlsx) does the math for you.

**AI prompt: Build a follow-up sequence**

```
Here is my first message to a [JOB TITLE]:
[PASTE MESSAGE]

Here are three proof points about the role:
[PASTE PROOF POINTS]

1. Write three follow-ups for days 5, 10, and 15. Each one must add one new proof point and stay under 400 characters.
2. Make the day 10 message work for a different channel: [EMAIL OR LINKEDIN].
3. Make the day 15 message a polite close that leaves the door open.
4. Write a B version of my first message that changes only [THE THING I'M TESTING].
```

## Deep dive: Pick up the phone

Most recruiters have stopped calling. That's exactly why it works. A strong engineer gets a stack of recruiter messages every week and almost no calls. A short, respectful call from someone who knows their work stands out, and you learn more in two minutes of conversation than in five messages: what they care about, what would make them move, and whether the answer is really no.

### When to call

- **Make a call one of your four touches.** If you have a number, swap it in for touch 2 or 3 and leave a voicemail.
- **Right after a positive reply.** "Thanks for getting back to me. Do you have 10 minutes today or tomorrow?" beats five rounds of messages about a time.
- **When someone goes quiet mid-process.** A call gets the real reason faster than another email.
- **Use the number they shared or a personal mobile from your contact tools,** not their work desk line.

### The first 30 seconds

Assume they're at work and busy. Earn the next minute:

> "Hi \[NAME\], this is \[YOUR NAME\] from \[COMPANY\]. I read your \[SPECIFIC WORK\]. Do you have two minutes, or is there a better time?"

If yes: say the role, the pay range, and the one thing that makes it different, in under a minute. Then ask a question and listen: "What would a next role need to have for you to consider it?"

If it's a no: thank them, ask if you can stay in touch, and ask who else they'd recommend. Strong engineers know other strong engineers.

### Voicemail and follow-up

- Keep voicemails to 20 to 30 seconds: your name, the specific work you noticed, the role in one line, and your number said twice, slowly.
- Then send a written message on the channel you've been using: "Just left you a quick voicemail about \[ROLE\]. Here are the details in writing." The voicemail gets attention. The message is what they act on.

### Calls and texts: the rules

This isn't legal advice, so check with your legal team. In the U.S., regulators and courts have generally found that [recruiting calls aren't telemarketing](https://www.venable.com/-/media/files/publications/2019/08/compliant-communications-know-the-laws-that-govern.pdf), because you aren't asking anyone to buy anything. But [prerecorded calls and texts sent by an automatic dialing system need prior consent, including from recruiters](https://www.littler.com/node/586986), and courts haven't all agreed on recruiting texts. So:

- **Dial each call yourself.** No auto-dialers or prerecorded messages.
- **Text only one person at a time, by hand,** and only after a call or a reply, unless your company has consent and a tool your legal team approved.
- **Say who you are and where you work** in every call, voicemail, and text.
- **If someone asks you to stop, stop,** and mark them "Do not contact" in your tracker.

**AI prompt: Prepare for a call**

```
I'm about to call a [JOB TITLE] candidate about a role. Here is their work: [PASTE SUMMARY OF THEIR WORK]. Here are my proof points: [PASTE PROOF POINTS]. Pay range: [RANGE].

1. Write a 30-second opening that names their work and asks if it's a good time.
2. Write a 60-second pitch for the role.
3. Give me three open questions to learn what would make them consider a move.
4. Write a 25-second voicemail and a short follow-up message.
5. List likely objections and an honest response to each.
```

## Deep dive: AI workflows and agents

Every step in this guide has an AI prompt. This section shows how to chain them together, when an AI agent can help, and the one file that makes all of it work better: a sourcing brief written in Markdown.

### The workflow, start to finish

| Step | What AI does | What you do |
| --- | --- | --- |
| 1. Intake | Turns your intake notes into a sourcing brief | Check it with the hiring manager |
| 2. Talent map | Suggests target companies and public sources | Check the do-not-recruit list and confirm the companies exist |
| 3. Search strings | Writes and translates strings for Google, Bing, DuckDuckGo, GitHub, and Reddit | Run the searches yourself |
| 4. Review profiles | Compares the public work you paste in against the brief, with evidence | Decide who's a fit |
| 5. Calibration | Turns the hiring manager's feedback into a better brief | Have the conversation |
| 6. Outreach | Drafts first messages, follow-ups, and call notes | Edit every message and send it yourself |
| 7. Review the numbers | Reads your tracker export and spots patterns | Decide what to change |

The pattern is simple: **AI researches and drafts. You decide and you contact.**

### Can AI agents help?

Yes. An AI agent doesn't just answer a question. It takes steps on its own: searching the web, reading pages, filling in a spreadsheet, and checking its work. Used well, an agent can take a sourcing brief and come back with a researched talent map, search strings tested on public sites, and a draft shortlist with evidence for each person.

The major AI tools now offer agents or custom assistants you can set up with standing instructions, and recruiting platforms are building them in. LinkedIn's Hiring Assistant, [its first AI agent for recruiters, became available globally in English in 2025](https://news.linkedin.com/2025/hiring-assistant-globally-available), and LinkedIn says recruiters [choose which projects it helps with and stay in control throughout](https://business.linkedin.com/talent-solutions/recruiter.). Use what your company has approved.

**What not to let an agent do:**

- **Contact anyone.** No sending messages, connection requests, or emails on your behalf. Every message goes out from you, after you've read it.
- **Automate activity on sites that ban it.** LinkedIn [doesn't permit crawlers, bots, or browser extensions that scrape or automate activity](https://www.linkedin.com/help/linkedin/answer/a1341387) on its site, and GitHub, Reddit, and Discord have similar rules. An agent working from public web search and the pages you open is fine. An agent logging in as you and clicking through profiles is not.
- **Make decisions about people.** AI can rank evidence against a brief. A person decides who to contact and who moves forward.
- **See confidential information in a tool your company hasn't approved.**

### The laws are catching up

Check with your legal team before using AI to screen or rank people. A few examples:

- **Illinois:** since January 1, 2026, employers must [notify people when AI is used in recruitment and hiring, and may not use AI in ways that discriminate](https://law.washu.edu/?p=6454).
- **New York City:** employers using automated tools in hiring or promotion need [an annual independent bias audit](https://law.washu.edu/?p=6454).
- **California:** since October 1, 2025, state regulations [apply anti-discrimination law to automated decision systems and require keeping related records for four years](https://law.washu.edu/?p=6454).

The safest design is the one in this guide: AI helps you research and write, and a person makes every decision.

### Set up your agent with .md files

An agent is only as good as its instructions. If you type them into a chat each time, the agent forgets them and you start over. The fix is to write them once in .md files the agent reads every time it works. These are plain-text files with a few symbols for structure (`#` for headings, `-` for bullets), and most agent tools now read them.

There are three kinds of file worth building:

**1. An always-on instructions file: AGENTS.md.** This is the agent's standing orders: who you are, how you recruit, and the rules it must never break. AGENTS.md is [an open format, described as a README for agents](https://agents.md/). It [emerged in August 2025 from a collaboration between OpenAI, Google, Cursor, and others](https://addyosmani.com/agents/15-agents-md/), and was later donated to a Linux Foundation group so no single company controls it. It started with coding agents, but the idea works for any job. Some tools use their own file name for the same thing, such as CLAUDE.md.

**2. Skill files: SKILL.md.** A skill teaches the agent one repeatable task, like "source candidates for a role" or "turn hiring manager feedback into a better search." [A skill is a folder containing a SKILL.md file](https://agentskills.io/), with a name and a description at the top and instructions underneath. The agent [reads every skill's name and description when it starts, and loads the full instructions only when a task matches](https://firecrawl.dev/blog/agent-skills). So you can give an agent ten recruiting skills and it only reads the one it needs.

**3. A brief for each role.** The must-haves, calibration notes, target companies, search strings, and proof points for this search. It changes every week. The skills point to it.

How they fit together:

| File | What it holds | How often it changes |
| --- | --- | --- |
| AGENTS.md | How you recruit, your voice, your rules | Rarely |
| SKILL.md files | Step-by-step instructions for one task each | When you improve a process |
| Role brief | Everything about this search | Every week |

A simple folder:

```
recruiting-agent/
├── AGENTS.md
├── roles/
│   └── senior-cybersecurity-engineer.md
└── skills/
    ├── source-candidates/
    │   └── SKILL.md
    ├── calibration-review/
    │   └── SKILL.md
    └── write-outreach/
        └── SKILL.md
```

### What goes in AGENTS.md

```
# Recruiting agent instructions

## Who I am
I'm a recruiter at [COMPANY TYPE]. I hire [KINDS OF ROLES] in [LOCATIONS].
You help me research and draft. I decide and I contact people.

## How I recruit
- Start from the work: code, research, licenses, results. Then find the person.
- Search beyond LinkedIn: Google, Bing, and DuckDuckGo X-rays, GitHub,
  community sites, and licensing agency lookups.
- Every candidate needs evidence for each must-have, with a link.
- Calibrate with the hiring manager before sourcing at scale.

## My voice
- Plain, friendly, short. No "exciting opportunity" or "fast-paced."
- Name one specific piece of the person's work.
- Always include the pay range.

## Rules you must never break
- Never contact anyone, send messages, or connect with anyone for me.
- Never log in as me or automate activity on LinkedIn, GitHub, Reddit,
  Discord, or any site that bans it. Use public search and pages only.
- Use only public, work-related information.
- Never guess or mention age, race, gender, religion, disability,
  family status, or any other protected trait. Never use them to rank.
- Never try to identify people who use a pseudonym.
- Never recruit from anyone on the do-not-recruit list in the role brief.
- Mark anything you can't confirm as UNVERIFIED.

## Where things are
- Role briefs: roles/
- Skills: skills/
```

### What a skill looks like

```
---
name: source-candidates
description: Finds and reviews candidates for an open role using the
  role brief. Use when I ask to source, find candidates, or build a
  shortlist for a role.
---

# Source candidates

1. Read the role brief in roles/ for the role I name. If anything
   in it is missing, ask me before you start.
2. Build a talent map: 15 to 25 target companies by skill, not industry.
   Remove anyone on the do-not-recruit list.
3. Write search strings for Google, Bing, DuckDuckGo, and GitHub from
   the must-haves. Run them using public web search only.
4. For each promising person, collect evidence for each must-have,
   with links to their public work.
5. Give me a table: name or handle, link, evidence per must-have, gaps,
   the one piece of work to mention, and your confidence (high, medium,
   low) with a reason.
6. Stop there. Don't draft messages or contact anyone unless I ask.
```

Other skills worth writing: **calibration-review** (turn the hiring manager's yes, no, and maybe reasons into an updated brief), **write-outreach** (a first message and three follow-ups from the brief's proof points), **prep-call** (an opener, pitch, questions, and voicemail), **screen-prep** (paste a resume and get a full screening plan built from the role brief), **candidate-summary** (turn screening notes into a one-page summary for the hiring manager), **intake-summary** (turn intake notes into a role brief), **market-watch** (a weekly briefing on your target companies), **fraud-signals** (flag reused contact details for a person to review), **pipeline-digest** (a Monday digest of your numbers), **no-ghosting** (find who's waiting on you and draft the update), and **employer-brand** (recruiting posts, job postings, and candidate messages in your brand voice).

### Using them in the tool your company approves

- **Agent tools that read files directly** (many coding-style and desktop agents): put the folder where the agent works and it picks up AGENTS.md and the skills on its own.
- **Microsoft 365 Copilot:** [Agent Builder lets you describe an agent in plain language and generates its name, instructions, and knowledge setup](https://techcommunity.microsoft.com/blog/microsoftmechanicsblog/create-agents-fast-with-agent-builder-in-copilot/4559139). Paste your AGENTS.md into the instructions, and add your role briefs and skills as knowledge files. Agents can use [up to 20 knowledge sources, including SharePoint sites, folders, and files](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-build-agents).
- **Chat tools with projects or custom assistants:** paste AGENTS.md into the standing instructions, and upload the skills and the role brief as files.

### Tips from building these

- **Start with one skill.** Get source-candidates working well before writing the rest.
- **Test it on a search you've already finished.** You know who the good candidates were, so you'll see quickly what the agent misses.
- **Every mistake becomes a rule.** If the agent suggests someone from a company on the do-not-recruit list, don't just fix the shortlist. Add a line to the skill so it never happens again.
- **Keep candidate data out of the files.** The files hold how you work, not who you found. Shortlists go in your ATS or tracker.
- **Date your files** and keep the old versions, so you can see what changed when results change.

**Free download:** the [Recruiting Agent Starter Kit](/assets/downloads/offer-letter-recruiting-agent-starter-kit.zip) (a .zip file) has AGENTS.md, a role brief template, twelve ready-to-edit skills from intake to pipeline reporting and employer brand, three simple scripts, and a short guide to building your own recruiting tools.

**AI prompt: Write your own AGENTS.md**

```
Help me write an AGENTS.md file for an AI agent that helps me recruit.

About me: I recruit [KINDS OF ROLES] at [COMPANY TYPE] in [LOCATIONS].
How I like to work: [DESCRIBE YOUR PROCESS]
My writing voice: [DESCRIBE IT, OR PASTE A MESSAGE YOU'VE SENT]
Tools my company approves: [LIST]

Include sections for who I am, how I recruit, my voice, rules the agent must never break, and where files are. The rules must include: never contact anyone for me, never automate activity on sites that ban it, use only public work-related information, never use protected traits, and mark anything unconfirmed as UNVERIFIED. Then interview me with five questions to fill any gaps.
```

## Ground rules

Good sourcing is persistent, not creepy. These keep you, your company, and the candidate out of trouble.

- **Keep a do-not-approach list.** Before you search, ask legal or your leadership which companies are off-limits: clients, partners, and anyone covered by a non-solicitation agreement. Recruiting from them can cost your company a customer.
- **Don't ask partners for referrals.** Asking a client's or partner's staff for names can count as soliciting their people.
- **Public and professional only.** Use public records and professional channels. No home addresses, and no messages through someone's family or personal social accounts. Call only numbers people have published or your company's approved contact tools provide. If someone works under a handle, respect it: never connect it to their real name yourself.
- **Respect a no.** One follow-up, then stop. Note it in your tracker so the next recruiter doesn't message them again next month.
- **Check AI output.** AI tools can invent names, firms, and projects. Verify every lead against a real source before you reach out.
- **Follow your company's rules** on which contact tools and AI tools you may use, and what candidate information you may put into them.
