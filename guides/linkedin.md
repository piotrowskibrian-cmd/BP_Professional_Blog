---
title: The Offer Letter LinkedIn Guide
layout: guide
date: 2026-12-07 08:00:00 -0600
permalink: /guides/linkedin/
launch_gated: true
description: Audit and fix your LinkedIn profile with AI, using a recruiter's own profile as the before-and-after. Every step comes with a prompt you can copy.
companion_url: /guides/networking/
companion_title: Networking Guide
image: /assets/images/share/linkedin.jpg
---

## Start here

I've recruited for more than 15 years. I've looked at thousands of LinkedIn profiles, and I can usually tell in about 10 seconds whether I'm going to reach out. So I figured my own profile was in good shape.

Then I downloaded my LinkedIn data, gave it to Claude, and asked for an honest audit. My profile scored well in a few places and badly in others. My best career story was split across two company names, so 12 years of promotions looked like a job change. One of my roles was nothing but buzzwords. And the things that make me different, my podcast and my writing, weren't anywhere on it.

If a recruiter can miss that much on a recruiter's profile, it's worth checking yours.

This guide walks through the same process I used, step by step, with my own before-and-after as the example. Every step has an AI prompt you can copy into Claude, ChatGPT, Gemini, or whatever tool you use. Anywhere you see **[BRACKETS]**, replace it with your own information.

**Why it matters:** when recruiters search LinkedIn, they type in job titles, skills, and keywords, then filter by location and experience. If the right words aren't on your profile, you don't show up. And when you do show up, your photo, headline, and current title decide whether anyone clicks. Your profile is doing that work for you, or against you, every day, whether you're job searching or not.

## Step 1: Download your LinkedIn data

Copying and pasting your profile into AI works, but your data export is faster and more complete. It's your entire profile in clean spreadsheet files, plus things you can't easily see on the site.

**How to get it:** on LinkedIn, go to **Me, then Settings & Privacy, then Data privacy, then Get a copy of your data.** You can pick specific files or request everything. LinkedIn emails you when it's ready, usually within minutes for a few files and up to a day for the full archive. It arrives as a ZIP file of spreadsheets (CSV files).

**What's inside, and what to do with it**

| File | What it holds | Share with AI? |
| --- | --- | --- |
| Profile | Your name, headline, About section, location, and websites | Yes. This is the core of your audit. |
| Positions | Every job on your profile, with titles, dates, and descriptions | Yes |
| Skills | Your skills list | Yes |
| Education | Schools, degrees, and dates | Yes |
| Endorsement Received Info | Which skills people endorsed you for, and who | Yes, but delete the names first. You only need the skill counts. |
| Recommendations | Recommendations you've given and received | Yes, to see what people say about you, and what's missing |
| Connections | Everyone you're connected to: name, company, title, date connected, and sometimes email | Yes, for Step 8, with the email column deleted |
| Rich Media and Invitations | Posts you've shared, and connection requests you've sent and received | Optional. Useful for reviewing how active you are and how you write connection notes. |
| Jobs folder | Jobs you've applied to and saved, your job search preferences, and saved answers to screening questions | Only if you want help with your search. It's personal, so share what you need, not the whole folder. |
| Ad Targeting | The categories LinkedIn uses to show you ads, which is how LinkedIn sees you | Yes, for Step 9. It shows how LinkedIn's algorithm has you pegged. |
| Inferences about you | Conclusions LinkedIn has drawn about your career and interests | Yes, for Step 9 |
| Inferred Credibility Scores | LinkedIn's scores for how notable you are and what topics it thinks you know. Not in every export. | Yes, for Step 9 |
| Messages | Every message you've sent and received | No. It's other people's private conversations. |
| Phone numbers, email addresses, verifications, receipts | Your personal and account details | No, never |

**My export** had more than 30 files, including every LinkedIn message I've sent and received. For the audit, I gave Claude four files: Profile, Positions, Skills, and Education. For the network analysis, I used overall counts from Connections and Endorsements, with no individual names. That's all you need too.

**A note on privacy:** the export is a complete record of your LinkedIn life, including other people's information. Keep the ZIP file somewhere private, share only the files you need, and delete it when you're done.

## Step 2: Get an honest audit

Before you rewrite anything, find out what's actually wrong. Attach your Profile, Positions, Skills, and Education files to a new chat (Claude and most AI tools can read spreadsheets), or paste your profile text, and run this prompt.

**AI prompt: Full profile audit**

```
Act as a recruiter with 20 years of experience who reviews hundreds of LinkedIn profiles a week. I've attached my LinkedIn data export files (Profile, Positions, Skills, Education). Give me an honest audit. Don't be nice; be useful.

I'm targeting: [TARGET ROLE] roles in [INDUSTRY]. (If I'm not job searching, say so: I want to be found by [RECRUITERS / CLIENTS / EVENT ORGANIZERS / PEERS].)

1. Score each section from 1 to 10 and explain each score: headline, About, Experience, Skills, Education, and anything else in the files.
2. Tell me what a recruiter would think in the first 10 seconds, based only on my headline and current title.
3. List the 5 changes that would make the biggest difference, in order.
4. Point out anything inconsistent, outdated, generic, or full of buzzwords. Quote it.
5. List keywords a recruiter would search for that are missing.
6. Tell me what's missing entirely that someone like me should have.

Only suggest things I can honestly claim. If you need more information, ask me.
```

**Here's how mine scored**

| Section | Score | What Claude found |
| --- | --- | --- |
| Headline | 7/10 | Clear specialty and good keywords, but it left out my podcast and writing, the things that make me different |
| About | 7/10 | Strong story in my own voice, with real numbers. No mention of anything I do outside my day job, and no clear invitation at the end. |
| Experience | 5/10 | My current role was solid. One past role was pure buzzwords, and one employer appeared under two names, hiding my promotions. |
| Skills | 4/10 | Out of date and missing my specialties. As a recruiter I don't weigh skills, so I'm leaving it (see Step 6). |
| Recommendations | 3/10 | I'd written recommendations for others but had none on my own profile |
| Activity | 8/10 | Regular posts and video this year |

The lesson: the sections you look at most (your headline and current job) are probably fine. The problems hide in the places you haven't opened in years.

## Step 3: Write a headline that gets the click

Your headline follows you everywhere on LinkedIn: search results, comments, connection requests, and messages. You get 220 characters. Most people use half and waste the rest.

**A formula that works:** the title recruiters search for, then your specialty or industry, then what makes you different.

> [TARGET OR CURRENT TITLE] \| [SPECIALTY OR INDUSTRY] \| [WHAT MAKES YOU DIFFERENT]

| Instead of | Try |
| --- | --- |
| Seeking new opportunities | Project Manager \| Healthcare and Mission-Critical Construction \| On-time delivery of $50M+ builds |
| Accountant at ABC Company | Senior Accountant \| Month-End Close and Audit Prep \| CPA \| Manufacturing and Distribution |
| Passionate, results-driven professional | Customer Success Manager \| B2B SaaS \| Renewals, onboarding, and turning customers into advocates |
| Recent graduate | Civil Engineering Graduate \| EIT \| Transportation and Water Resources \| Open to entry-level roles |

**Mine, before:**

> Director of Talent Acquisition @ [MY EMPLOYER] \| Building recruiting engines for AEC firms \| TA tech, sourcing strategy & early career programs

Not bad. It has a searchable title, a clear industry, and real specialties. But it used only 133 of 220 characters and said nothing about my podcast or writing. Those are the things that get me invited to speak, which is the audience I want to reach.

**Mine, after:**

> Director of Talent Acquisition @ [MY EMPLOYER] \| Building recruiting engines for AEC firms \| Host, Candidate Spotlight podcast \| Writer, The Offer Letter

Same keywords, plus the two things that make me different.

**Mistakes to avoid:** "Seeking new opportunities" or "Open to work" as your whole headline (use the Open to Work setting instead), buzzwords like "passionate" and "results-driven," and job titles only your company uses.

**AI prompt: Headline options**

```
Write 5 LinkedIn headline options for me, each under 220 characters.

I'm targeting: [TARGET ROLE] in [INDUSTRY]
My current headline: [PASTE IT]
What makes me different: [A SPECIALTY, CERTIFICATION, RESULT, OR PROJECT TYPE]

Use this structure: the job title recruiters actually search for, then my specialty or industry, then what makes me different. Use words recruiters search for, and no buzzwords like "passionate," "results-driven," or "dynamic." Show the character count for each option, and tell me which one you'd pick and why.
```

## Step 4: Write an About section that sounds like you

Your About section is the only place on LinkedIn where you get to tell your story in your own words. You have 2,600 characters, but only the first two or three lines show before someone clicks "see more," so start strong.

**A five-part structure that works**

1. **What you do now:** your role and the kind of work you do, in plain words.
2. **Your path:** how you got here, in two or three sentences. This is where you sound like a person.
3. **What you're great at:** your specialties, with one or two real results.
4. **What makes you different:** a side project, a certification, a volunteer role, a perspective. The thing people remember.
5. **An invitation:** what you're looking for or who should reach out, and how.

Write it in first person ("I lead..."), not third person ("Brian is..."). And read it out loud. If it doesn't sound like something you'd say over coffee, rewrite it.

**What I changed in mine**

My About section already had parts 1, 2, and 3: my role, my path from recruiter to director, and my focus areas. Part 4 was missing entirely. I added this:

> Outside my day job, I host The Offer Letter – Candidate Spotlight, a podcast that gives job seekers a platform to tell their story to employers, and I write The Offer Letter, practical takes on hiring for recruiters, hiring leaders, and job seekers. Both live at brianpiotrowski.com.

And I made part 5 clearer:

> If you're in AEC or talent acquisition, let's connect. And if you're a job seeker with a story worth telling, I'd love to hear it.

**If you're job searching:** you don't have to announce it, but part 5 can make it clear: "I'm exploring my next role in [FIELD], especially [TYPE OF WORK]. If you're building a team that needs this, I'd love to talk." If your current employer can see your profile, keep it softer: "Always happy to connect with people working on [TOPIC]."

**AI prompt: Rewrite your About section**

```
Rewrite my LinkedIn About section using this five-part structure:
1. What I do now
2. My path, in 2 or 3 sentences
3. What I'm great at, with 1 or 2 real results
4. What makes me different
5. A clear invitation: who should reach out and why

I'm targeting: [TARGET ROLE OR AUDIENCE]
I [AM / AM NOT] openly job searching.
What makes me different: [SIDE PROJECT, CERTIFICATION, VOLUNTEER ROLE, OR PERSPECTIVE]

Write in first person, under 2,000 characters, in short paragraphs. Make the first two lines strong enough to make someone click "see more." It should sound like me talking, not a press release. No buzzwords. Use only facts from my current About section, my experience, and what I tell you, and ask me for anything missing.

My current About section and experience:
[PASTE OR ATTACH YOUR PROFILE AND POSITIONS FILES]
```

## Step 5: Fix your experience section

Recruiters spend most of their time on your experience section. Three mistakes show up on almost every profile, including mine.

**Mistake 1: promotions that look like job changes.** I spent nearly 12 years at one company and was promoted from recruiter to team lead, then to manager, then to director. But my first role was listed under a slightly different company name, so LinkedIn showed two separate employers. To anyone skimming, my best career story looked like I'd switched jobs.

**The fix:** list every role at the same company under the same company page. Edit the role, retype the company name, and choose the same company from the dropdown. LinkedIn then stacks all your titles under one logo, so a promotion looks like a promotion. Check for this if your company was acquired, rebranded, or changed its name.

**Mistake 2: buzzwords instead of results.** Here's what one of my roles said, word for word:

> "My accomplishments include enhancing hiring outcomes, streamlining team efficiency, and implementing innovative strategies. Pioneering recruitment strategy, and reducing costs while optimizing recruitment processes."

It sounds impressive and says nothing. Which outcomes? How much were costs reduced? I'd tell any candidate to rewrite it, so I am. The new version starts with the scope of the job (team size, regions, types of hiring), then lists results with real numbers.

**Mistake 3: empty or forgotten roles.** I had an early role with no description at all. An empty role looks unfinished. Add one line, even for jobs from years ago.

**What good looks like**

- **Start with one line of scope:** team size, budget, territory, or the kind of work.
- **Then 3 to 5 bullets of results,** each using action + what you did + the result. (The [Resume Prep Guide](/guides/resume/) covers this in depth.)
- **Most recent roles get the most detail.** Roles from 10+ years ago can be one or two lines.
- **Match your resume.** Titles, dates, and companies should be identical.
- **Use the standard title** recruiters search for. If your company called you "Talent Champion," write "Recruiter (Talent Champion)."

**AI prompt: Rewrite your experience**

```
Act as a recruiter. I've attached my LinkedIn Positions file. Help me fix my experience section.

1. Flag any roles at the same company that are listed under different company names, so I can combine them.
2. Quote any descriptions that are buzzwords without results, and explain what a recruiter would think.
3. For my 3 most recent roles, ask me questions to find the scope and results: team size, budget, volume, what improved, and how it was measured.
4. Then rewrite each one as a one-line scope statement plus 3 to 5 result-focused bullets.
5. Suggest a short description for any role that's empty.

Use only what I tell you. Never invent numbers. If I don't have a number, help me describe the impact honestly.
```

## Step 6: Know what skills are actually for

Here's an honest take from the recruiter's chair: I don't care about your skills section. When I'm looking at your profile, I skip right past it. A list of skills tells me nothing about how good you are. Your headline, your experience, and your results do that. Endorsements tell me even less.

So why bother? Because skills feed the search. Recruiters can search and filter by skills in LinkedIn Recruiter, and LinkedIn uses them to match you to jobs. Skills won't impress anyone, but the right ones help you show up in the first place.

**If you're not job searching,** skip this step. I'm leaving mine alone.

**If you are job searching,** spend 10 minutes on it:

1. Pull the skills that show up again and again in 5 job descriptions you want.
2. Add the ones you can honestly claim, including tools and software by name.
3. Remove anything that's way off from the work you want, so you don't show up in the wrong searches.

Don't worry about endorsements. Nobody hires you because 30 people clicked a button.

What does count is other people vouching for you. A recommendation, being tagged in someone's post, or being quoted says far more than a skills list, and LinkedIn appears to track it too. In my own data, that was my lowest score (see Step 9).

**AI prompt: Skills for your search**

```
Below are 5 job descriptions for roles I want, and my current LinkedIn skills.

1. List the skills that appear most often across the job descriptions, in order.
2. Tell me which of those I should add, based only on my experience.
3. Tell me which of my current skills are far enough off-target to remove.

My experience:
[ATTACH YOUR POSITIONS FILE OR PASTE YOUR RESUME]

My current skills:
[ATTACH YOUR SKILLS FILE OR PASTE THEM]

Job descriptions:
[PASTE 5 JOB DESCRIPTIONS]
```

## Step 7: Finish the parts most people skip

**Photo.** A recent, clear photo where your face fills most of the frame, with good light and a plain background. It doesn't need to be professional. It does need to look like you today.

**Banner.** The wide image behind your photo is free advertising, and most people leave LinkedIn's default. Use it to show what you do: your field, a project, your company's brand, or something you've built. Free tools like Canva have LinkedIn banner templates. Mine is getting updated to feature my podcast and blog.

**Featured.** Pin 2 to 4 things that prove what your profile claims: a project, a presentation, an article, a portfolio, or a post that did well. I'm featuring my podcast, my website, and my best blog post.

**Recommendations.** This was my biggest surprise: I'd written recommendations for other people and had none on my own profile. Three to five strong recommendations from different angles change how your whole profile reads. Ask:

- A manager, on your results
- A peer or teammate, on how you work
- Someone you managed or mentored, if you've led people
- A client or partner, on the value you delivered

Make it easy for them:

> "Hi [NAME], I'm updating my LinkedIn and would really value a short recommendation from you. If it helps, you could mention [SPECIFIC PROJECT OR SKILL]. I'm happy to write one for you too."

**Settings worth 5 minutes**

- **Open to Work:** turn it on if you're looking. You can show it to recruiters only, so your current employer doesn't see it.
- **Job preferences:** list the exact job titles, locations, and work types you want. Recruiters filter by these.
- **Custom URL:** change your profile link to linkedin.com/in/yourname instead of a string of numbers.
- **Contact info:** add your email and website, and label your links (for example, "Portfolio" or "Blog" instead of "Personal"). Mine said "Personal," which tells people nothing.
- **Location:** list the city you want to work in, or the nearest metro area. Recruiters search by location.
- **Advertising data:** see what LinkedIn uses to target ads to you, and turn off what you don't want used. Step 9 explains why it's worth a look.

**AI prompt: Ask for recommendations**

```
Help me ask for LinkedIn recommendations.

Here are the people I'm asking, how I know them, and what I'd like each to speak to:
[NAME, RELATIONSHIP, WHAT YOU'D LIKE THEM TO MENTION]

For each person, write a short, warm message (under 80 words) that makes it easy to say yes, suggests one or two specific things they could mention, and offers to write one for them in return. Make each one sound personal, not like a template.
```

## Step 8: Learn what your network is telling you

Your Connections file is the most underused file in the export. It lists everyone you're connected to, with their company, title, and the date you connected. Give it to AI and you get a map of who you know, where they work, and who could help you next.

**What I learned from mine.** I have more than 7,000 connections, and about 40% of them came in the last two years. That surprised me. More than 1,300 are executives, owners, or principals, and close to 900 are recruiters and talent leaders. For someone who wants to speak at industry conferences, that's the most useful thing on my profile, and it wasn't visible anywhere.

**Questions your connections can answer**

- Who do I know at the companies I want to work for?
- Which industries and job titles make up my network, and where are the gaps?
- Who have I lost touch with who's now somewhere interesting?
- How fast is my network growing, and is it growing in the right direction?

Before you share the file, **delete the email address column.** It's other people's contact information, and you don't need it for this.

**AI prompt: Analyze your network**

```
I've attached my LinkedIn Connections file, with email addresses removed. Analyze my network.

I'm targeting: [TARGET ROLE] in [INDUSTRY]. My target companies: [LIST THEM, OR SAY YOU DON'T HAVE ONE YET].

1. Summarize my network: total connections, connections added per year, and the top 15 companies.
2. Group my connections by type of role (for example, executives, managers, recruiters, peers in my field, other) and show the counts.
3. List everyone at my target companies, with their title.
4. Suggest 10 people I should reach out to first, and why.
5. Tell me where my network is thin for the roles I want, and what kinds of people I should start connecting with.

Use only what's in the file. If a title is unclear, say so rather than guessing.
```

Then use the [Networking Guide](/guides/networking/) to turn that list into conversations.

## Step 9: See what LinkedIn thinks of you

Your export also includes LinkedIn's opinion of you. Three files show how its algorithm has you labeled, and it isn't always right.

- **Ad Targeting:** how advertisers can reach you, including your age range, seniority, job titles, interests, and audience labels.
- **Inferences about you:** a short list of conclusions LinkedIn has drawn about you, like your career field and interests.
- **Inferred Credibility Scores:** LinkedIn's weekly scores for how notable you are and how much you know about specific topics. LinkedIn doesn't say exactly how it uses them, but they show how it sees your expertise. Not every export includes this file.

**What I found in mine.** Some of it was spot on. LinkedIn scored me 4 out of 4 for role and experience in AEC recruiting, talent acquisition leadership, and early career programs. Some of it was wrong: one file says I'm not an HR professional, and another thinks I studied religion and philosophy. Two findings were actually useful:

- **My experience scored high, but validation scored 1 out of 4.** LinkedIn trusts what I've done. It just doesn't see many other people vouching for it. Recommendations, being tagged in other people's posts, and being quoted are how you close that gap.
- **My "Event speaker" and "Media recognition" scores were both zero.** I want to speak at conferences in 2027, so that's what I'm working on now. My "Public reach" and "Thought leadership" scores did move up this fall, around the time my writing and podcast got more consistent.

**If you're job searching quietly, look at the audience labels.** "Career Changers" is one of the labels advertisers can target, and LinkedIn decides who fits based on your profile and activity. To limit how your data is used for ads, go to **Settings & Privacy, then Advertising data**, and turn off the settings you don't want used.

**AI prompt: See how LinkedIn sees you**

```
I've attached three files from my LinkedIn data export: Ad Targeting, Inferences about you, and Inferred Credibility Scores (if my export has it). Tell me how LinkedIn sees me.

I want to be known for: [WHAT YOU WANT TO BE KNOWN FOR]

1. Summarize how LinkedIn labels me: seniority, job function, job titles, interests, and audience labels.
2. List anything that's wrong or out of date, and anything I might not want advertisers to target, especially if I'm job searching quietly.
3. If the credibility scores file is attached, list the topics where I score highest and lowest, and which parts of my scores are weakest (for example, content or validation).
4. Compare all of that to what I want to be known for. Where is the gap?
5. Give me 5 specific things to do on LinkedIn in the next 90 days to close that gap. Only suggest things I can honestly do.
```

The point isn't to chase a score. It's to see where LinkedIn's picture of you doesn't match the one you want, and fix the parts you can.

## How I used Claude on my own profile

Here's exactly what I did, so you can copy it:

1. **Downloaded my LinkedIn data** and picked out the profile files: Profile, Positions, Skills, and Education.
2. **Gave them to Claude** and asked for an honest recruiter's audit, with a score for every section.
3. **Asked it to analyze my connections,** using overall counts only, to understand who my network actually is.
4. **Looked at what LinkedIn thinks of me,** using the ad targeting, inferences, and credibility score files, to find the gap between how LinkedIn sees me and how I want to be seen.
5. **Had it draft rewrites** of my headline, About section, and weakest experience entry.
6. **Edited every draft myself.** Claude doesn't know my numbers, so it left blanks like [NUMBER] for me to fill in instead of guessing. Anything that didn't sound like me got rewritten or cut.
7. **Made the changes over a week,** starting with the five that mattered most, instead of trying to fix everything at once.

The whole audit took less than an hour. The changes are the part that takes real thought, and that part is still yours.

**A 30-minute version if you're short on time:** fix your headline (Step 3), turn on Open to Work and set your job preferences (Step 7), and, if you're job searching, add 10 skills from the jobs you want (Step 6). Those three changes affect whether you show up in searches at all.

## Ground rules for using AI

- **Never let it invent experience.** If AI adds a number, skill, or result you can't back up, delete it. Recruiters will ask.
- **Make it sound like you.** AI-written profiles are easy to spot, with words like "passionate," "dynamic," and "spearheaded." Read it out loud before you save it.
- **Share only what you need.** Give AI your profile files, not your messages, phone numbers, or job applications. Delete email addresses from your connections before sharing.
- **Keep your profile and resume consistent.** Titles, dates, and companies should match exactly.
- **Update it before you need it.** The best time to fix your LinkedIn is when you're not job searching, so it's ready when a recruiter comes looking.
