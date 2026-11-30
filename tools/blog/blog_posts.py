"""Blog content: Mariia's LinkedIn posts, her words, light formatting only."""

LI_MADS = "https://www.linkedin.com/in/mads-lorentzen/"
LI_LAURIE = "https://www.linkedin.com/in/lauriewang/"
LI_TECHTALK = "https://www.linkedin.com/company/techtalk-uk/"

FIG_BRAIN = """
<figure class="post-figure">
  <svg class="diag brain-diag" viewBox="0 0 640 500" role="img" aria-label="Me at the top for review and decisions; below, notes in Obsidian; below that, a private GitHub repo called Brain holding the shared context; at the bottom, ChatGPT and Claude on desktop and mobile, each reading the brain through a GitHub connector">
    <defs><marker id="bh" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M1 1L9 5L1 9" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></marker></defs>
    <rect class="b-me" x="210" y="16" width="220" height="64" rx="16"/>
    <text class="b-t" x="320" y="44" text-anchor="middle">Me</text>
    <text class="b-s" x="320" y="64" text-anchor="middle">review and decisions</text>
    <line class="b-line" x1="320" y1="84" x2="320" y2="116" marker-start="url(#bh)" marker-end="url(#bh)"/>
    <rect class="b-obs" x="210" y="120" width="220" height="64" rx="16"/>
    <text class="b-t" x="320" y="148" text-anchor="middle">Obsidian</text>
    <text class="b-s" x="320" y="168" text-anchor="middle">Markdown notes</text>
    <line class="b-line" x1="320" y1="188" x2="320" y2="220" marker-start="url(#bh)" marker-end="url(#bh)"/>
    <rect class="b-repo" x="170" y="224" width="300" height="72" rx="16"/>
    <text class="b-t b-on" x="320" y="256" text-anchor="middle">GitHub repo "Brain"</text>
    <text class="b-s b-on" x="320" y="278" text-anchor="middle">shared context, private</text>
    <path class="b-line" d="M240 300 C 240 340, 80 330, 80 372" marker-start="url(#bh)" marker-end="url(#bh)"/>
    <path class="b-line" d="M290 300 C 290 340, 240 330, 240 372" marker-start="url(#bh)" marker-end="url(#bh)"/>
    <path class="b-line" d="M350 300 C 350 340, 400 330, 400 372" marker-start="url(#bh)" marker-end="url(#bh)"/>
    <path class="b-line" d="M400 300 C 400 340, 560 330, 560 372" marker-start="url(#bh)" marker-end="url(#bh)"/>
    <rect class="b-gpt" x="16" y="376" width="128" height="64" rx="14"/>
    <text class="b-t" x="80" y="404" text-anchor="middle">ChatGPT</text>
    <text class="b-s" x="80" y="424" text-anchor="middle">desktop</text>
    <rect class="b-gpt" x="176" y="376" width="128" height="64" rx="14"/>
    <text class="b-t" x="240" y="404" text-anchor="middle">ChatGPT</text>
    <text class="b-s" x="240" y="424" text-anchor="middle">mobile</text>
    <rect class="b-cl" x="336" y="376" width="128" height="64" rx="14"/>
    <text class="b-t" x="400" y="404" text-anchor="middle">Claude</text>
    <text class="b-s" x="400" y="424" text-anchor="middle">desktop</text>
    <rect class="b-cl" x="496" y="376" width="128" height="64" rx="14"/>
    <text class="b-t" x="560" y="404" text-anchor="middle">Claude</text>
    <text class="b-s" x="560" y="424" text-anchor="middle">mobile</text>
    <text class="b-s" x="320" y="476" text-anchor="middle">Every assistant reads the same brain through a GitHub connector</text>
  </svg>
  <figcaption>How my setup works: one shared context that doesn't depend on any single AI.</figcaption>
</figure>"""

FIG_TRANSCRIPT = """
<figure class="post-figure">
  <div class="tx">
    <p class="tx-label">What I said</p>
    <p class="tx-bubble tx-said">"OK so we need more grout for the bathroom, ну, the grey one"</p>
    <p class="tx-label">What the transcript heard</p>
    <p class="tx-bubble tx-heard">"OK so we need more <mark>goat</mark> for the bathroom, <mark>new</mark> the grey one"</p>
    <p class="tx-label tx-right">What AI understood</p>
    <p class="tx-bubble tx-got"><svg class="ph" viewBox="0 0 256 256" aria-hidden="true"><path d="M229.66,77.66l-128,128a8,8,0,0,1-11.32,0l-56-56a8,8,0,0,1,11.32-11.32L96,188.69,218.34,66.34a8,8,0,0,1,11.32,11.32Z"/></svg> Grey grout added to your shopping list.</p>
    <p class="tx-note">No goats were harmed.</p>
  </div>
  <figcaption>Imperfect transcripts are fine for a conversation with AI.</figcaption>
</figure>"""

FIG_JUNIOR = """
<figure class="post-figure">
  <ol class="flow" aria-label="How Junior works">
    <li class="flow-step flow-me"><strong>Me, by voice</strong><span>"Remind my husband on Friday at 6pm to order cat food"</span></li>
    <li class="flow-arrow">any AI assistant</li>
    <li class="flow-step"><strong>Claude or ChatGPT</strong><span>adds it to REMINDERS.yaml in my brain</span></li>
    <li class="flow-arrow">commit</li>
    <li class="flow-step"><strong>GitHub Actions</strong><span>tests, builds and deploys the bot</span></li>
    <li class="flow-arrow">deploy</li>
    <li class="flow-step flow-strong"><strong>Junior on Cloudflare</strong><span>wakes every 15 min and sends it on time</span></li>
    <li class="flow-arrow">Friday, 6pm</li>
    <li class="flow-step flow-tg"><strong>Telegram: husband</strong><span class="flow-msg">Order cat food <b>Done</b></span></li>
    <li class="flow-split">
      <div><p class="flow-arrow">taps Done</p><p class="flow-step"><strong>Junior</strong><span>records it as done</span></p><p class="flow-arrow">&nbsp;</p><p class="flow-step flow-me"><strong>Telegram: me</strong><span>"Husband: order cat food, done"</span></p></div>
      <div><p class="flow-arrow">no tap</p><p class="flow-step"><strong>Junior</strong><span>asks again until it's done, up to 6 times</span></p></div>
    </li>
  </ol>
  <figcaption>How Junior works, from a sentence I say out loud to a tap on the Done button.</figcaption>
</figure>"""

FIG_CULTURE = """
<figure class="post-figure">
  <blockquote class="post-quote">
    <p>Is this personal or cultural?</p>
    <cite>The question I now ask myself in conflict at work, after reading <em class="title">The Culture Map</em> by Erin Meyer</cite>
  </blockquote>
</figure>"""

FIG_GLASSES = """
<figure class="post-figure">
  <img src="../../assets/blog/ai-glasses.jpg" width="842" height="730" loading="lazy" alt="Two photos: me wearing the prototype smart glasses, and the glasses held over a phone on a desk at the test session">
  <figcaption>Me in the prototype glasses, and the glasses at the test session.</figcaption>
</figure>"""

FIG_JOBS = """
<div class="glance post-glance">
  <div class="stat"><span class="stat-number">~1 hr</span><span class="stat-label">per application before: tailoring, research, proofreading</span></div>
  <div class="stat"><span class="stat-number">2 in 15<span class="stat-small"> min</span></span><span class="stat-label">tailored, scored and reviewed applications, last time</span></div>
  <div class="stat"><span class="stat-number">~9<span class="stat-small"> cents</span></span><span class="stat-label">per GPT review, on top of two subscriptions I already had</span></div>
</div>"""

FIG_SKILLS = """
<figure class="post-figure">
  <div class="bars" role="img" aria-label="Share of UK business analyst postings mentioning the skill: SQL 36 percent, Jira about 6 percent">
    <div class="bar-row"><span class="bar-name">SQL</span><span class="bar-track"><span class="bar-fill" style="width:36%"></span></span><span class="bar-val">36%</span></div>
    <div class="bar-row"><span class="bar-name">Jira</span><span class="bar-track"><span class="bar-fill bar-alt" style="width:6%"></span></span><span class="bar-val">~6%</span></div>
  </div>
  <figcaption>Share of UK business analyst postings that ask for the skill, last year (766 postings), from <a href="https://datanerd.tech/">datanerd.tech</a>.</figcaption>
</figure>"""

POSTS = [
    dict(
        slug="ai-glasses",
        title="I got paid £20 to eat breakfast wearing AI glasses",
        date="Late 2025", order=1, tag="Product test",
        excerpt="A startup asked me to test a prototype of smart glasses that track what you eat. Here's what I actually thought.",
        body=f"""
<p>A startup asked me to test a prototype of smart glasses that track what you eat. Their idea: people who already wear glasses daily would barely notice them. You just eat, and the glasses detect that you're chewing themselves.</p>
<p>As someone who works with data and product, I was curious how they solve the hard part: turning real messy eating into clean structured data.</p>
<p>It's hard.</p>
{FIG_GLASSES}
<ul class="checks">
  <li>✅ Chewing detection worked: glasses knew when I started eating. Photo still needed a button press, but felt more natural than opening an app</li>
  <li>⚠️ Portion estimates were off (apparently this is a known challenge at this stage)</li>
  <li>⚠️ Pancakes with different fillings: no x-ray functionality unfortunately 😄</li>
  <li>😅 I kept forgetting to put them on. I don't usually wear glasses. Habit change is a UX problem, not a tech one</li>
</ul>
<p>The thing that stayed with me: even when the tech works, getting people to actually use it consistently is the real product challenge.</p>
<p>Also my nose hurt after a while.</p>
"""),
    dict(
        slug="the-culture-map",
        title="The Culture Map: is this personal or cultural?",
        date="Late 2025", order=2, tag="Reading notes",
        excerpt="Just finished reading The Culture Map by Erin Meyer, and I highly recommend it. Some insights that really stuck with me.",
        body=f"""
<p>Just finished reading <em class="title">The Culture Map: Breaking Through the Invisible Boundaries of Global Business</em> by Erin Meyer, and I highly recommend it!</p>
{FIG_CULTURE}
<p>Some insights that really stuck with me:</p>
<ul>
  <li>I now understand my own culture better and recognise patterns in how I work, especially compared to colleagues from different backgrounds.</li>
  <li>I get why I naturally click with some people faster than others, it's not just personality, it's also cultural context.</li>
  <li>I've always tried not to take conflict personally at work, but now I'll also be asking myself: Is this personal or cultural?</li>
  <li>Yes, everyone is different, but cultural mindset matters. For me as a business analyst, this is another tool I can use when working with cross-functional and global teams.</li>
</ul>
<p>The book is short, easy to read, and offers practical insights that are truly rewarding. A great tool for anyone working in international teams or client-facing roles.</p>
<p>If you have any other eye-opening reads to recommend, I'd love to hear them! 😊</p>
"""),
    dict(
        slug="ai-second-brain",
        title="My AI second brain",
        date="November 2026", order=3, tag="Build in public", series=True,
        excerpt="I've spent over ten years designing processes and systems for other people. This week I finally built one for myself.",
        body=f"""
<p>I've spent over ten years designing processes and systems for other people. This week I finally built one for myself 🧠</p>
<p>The spark was a free <a href="{LI_TECHTALK}">TechTalk</a> webinar where <a href="{LI_LAURIE}">Laurie Wang</a> shared a simple idea: give your AI one shared "brain" with everything about you, so you stop explaining yourself in every new chat.</p>
<p>I loved it, but I had a few extra requirements. I use two AI assistants today and plan to try more, and I want the same context on my phone. So the brain couldn't live inside any single AI tool.</p>
<h2>My setup</h2>
<p>Notes in Obsidian, stored in a private GitHub repo that both ChatGPT and Claude can read, on desktop and mobile.</p>
{FIG_BRAIN}
<p>How I filled it: ChatGPT interviewed me using the questions from Laurie's guide. Claude reviewed the result and reorganised it into clear sections.</p>
<p>One head is good. One head and two AIs are better 😄</p>
<h2>Risks I accepted on purpose</h2>
<p>Yes, keeping personal context on GitHub carries a security risk 😅 The repo is private and holds no passwords or financial details, so I accepted the remaining risk on purpose for a quick experiment. Reviewing it properly is in my backlog.</p>
<p>I also skipped the five-tool comparison the BA in me wanted. Obsidian could do the job, and I wanted to find out fast whether this was worth my time. Setup took one working day.</p>
<h2>The result</h2>
<p>One shared context that doesn't depend on any single AI. It stays up to date as I work, so I can start a conversation with any assistant and it already knows the latest on every project I've set up. No more re-explaining myself.</p>
<p>👉 The next day I plugged this brain into a job search assistant built on an open-source project, and applied to 10 roles this week. More on that in <a href="../job-search-agent/">the next post</a>, including what it costs to run.</p>
<p>🙏 Thank you <a href="{LI_LAURIE}">Laurie Wang</a> and <a href="{LI_TECHTALK}">TechTalk</a> for the spark.</p>
"""),
    dict(
        slug="job-search-agent",
        title="From an hour per application to two in 15 minutes",
        date="November 2026", order=4, tag="Build in public", series=True,
        excerpt="Tailoring one CV used to take me at least 30 minutes. A full application took about an hour. So I sketched an agent, then checked whether someone had already built it.",
        body=f"""
<p>Tailoring one CV used to take me at least 30 minutes. A full application took about an hour ⏳</p>
<p>Find the role, research the company, rewrite the bullet points, cut what isn't relevant, proofread, submit. Even with a master CV for each target role, I couldn't skip any of it.</p>
<p>The time wasn't the worst part. The research was. You read about a company's values, you start to picture yourself there, and then you never hear back 😅 After a while my pace slowed right down.</p>
{FIG_JOBS}
<h2>Build or buy</h2>
<p>So I sketched what I wanted: one agent to score my fit, one to tailor my CV, and a second AI to review the result independently. With strict checks, so nothing gets invented.</p>
<p>Before building anything, I checked whether someone had already done it. Within minutes I found <a href="https://github.com/MadsLorentzen/ai-job-search">ai-job-search</a> by <a href="{LI_MADS}">Mads Lorentzen, PhD</a>: fresh, MIT-licensed and doing most of what I'd planned 🎯</p>
<p>It was built for the Danish job market, so I copied it to a private repo and adapted it in a day:</p>
<ul>
  <li>UK job boards and UK hiring norms</li>
  <li>It reads my job-alert emails twice a week and shows me the top 5 roles</li>
  <li>LinkedIn can't be scraped, so I paste those roles into the chat and get a fit score</li>
  <li>Claude drafts the CV and cover letter, GPT reviews them, Claude applies the fixes</li>
  <li>CV facts come from one file only. No invented numbers, titles or experience</li>
</ul>
<h2>My new process</h2>
<p>I look at the shortlist, pick the roles I like, type /apply, and get a reviewed CV and cover letter back. Then I submit myself.</p>
<p>The result: last time I applied to two roles in 15 minutes, both tailored, scored and reviewed 🚀 The agent filters out the roles that don't fit, so I save my time and energy for the ones that do, and for interview prep.</p>
<p>The cost: two subscriptions I already had (about £38 a month together), plus the OpenAI API for GPT reviews. One review costs about 9 cents, so a $10 top-up lasts a long time 💸</p>
<h2>What I keep tweaking</h2>
<ul>
  <li>Every portfolio link in my CVs now carries a company tag, so I can see which applications led to a visit</li>
  <li>Next, I'm testing whether the agent can find LinkedIn roles on the company's own careers page, so the scored shortlist is waiting for me before I even open it</li>
</ul>
<p>Honestly, this has been so much fun 😄 I'm genuinely impressed by what these tools can do, and I love experimenting with them. I've already seen a real productivity boost, and I can see plenty more to improve, so I'll keep going. Next on my list is connecting this agent to my AI OS, so my morning report covers the job search too.</p>
<p>This isn't a product or a "do it like me" guide. It's a setup that works for me, and I'm sharing it simply because I'm excited about it ✨</p>
<p>🙏 Thank you <a href="{LI_MADS}">Mads Lorentzen, PhD</a>, for sharing your work openly.</p>
"""),
    dict(
        slug="talking-to-ai",
        title="I've stopped typing to AI. I just talk to it now",
        date="November 2026", order=5, tag="Working with AI",
        excerpt="I'd read this advice many times, but only tried it properly while building my AI OS. Halfway through, I gave up on the keyboard.",
        body=f"""
<p>I've stopped typing to AI. I just talk to it now 🎙️</p>
<p>I'd read this advice many times, but only tried it properly while building my AI OS. Halfway through, I gave up on the keyboard and started speaking to ChatGPT and Claude instead. It changed a lot.</p>
<p>At first I checked every transcript and fixed the misheard words. Then one day I was in a hurry and sent it as it was. Both assistants understood me perfectly. Even when I mix two languages in one sentence, which I do all the time 😄 Since then, when I'm thinking out loud with AI, I just hit send. Anything that goes to people, I still read carefully.</p>
{FIG_TRANSCRIPT}
<h2>Why I went back to the built-in voice input</h2>
<p>I also tried <a href="https://wisprflow.ai/">Wispr Flow</a>, a voice keyboard that works in any app on your phone or laptop. It's clever: it removes the "umm"s and the "no wait, I changed my mind" bits. But that cleverness was the problem for me. When it didn't catch a word, it guessed, and with two languages in the mix the result sometimes drifted from what I meant. A bit like a game of broken telephone. For many people it will be great. For my bilingual rambling, the built-in voice input in Claude and ChatGPT works better, and there's no extra tool to set up.</p>
<h2>My favourite habit: a brain dump chat</h2>
<p>I keep a separate "brain dump" chat. I talk for 10 minutes straight about ideas, plans, whatever is in my head. The AI structures it, and then either files it away or I take one piece into a new chat or project to work on.</p>
<p>What I've noticed:</p>
<ul>
  <li>Speaking is much faster than typing, and I give far more context without trying</li>
  <li>Imperfect transcripts are fine for a conversation with AI</li>
  <li>My thoughts don't need to be organised before I share them</li>
</ul>
<p>If you haven't tried talking to your AI yet, give it a go for a day ✨</p>
"""),
    dict(
        slug="junior-reminder-bot",
        title="Junior, the bot that does the nagging",
        date="November 2026", order=6, tag="Build in public", series=True,
        excerpt="I've delegated the household reminders to a bot called Junior. Now it does the nagging, and I get to be the nice one.",
        body=f"""
<p>I've delegated the household reminders to a bot called Junior 🤖 Now it does the nagging, and I get to be the nice one.</p>
<p>My husband and I chat on Telegram, so that's where reminders about bins, vet visits and small chores work best. He kindly agreed to be Junior's first user, and he turned out to be an excellent tester.</p>
<p>I'd built a small Telegram bot earlier, but it only ran while my laptop was on, so I gave it this new job.</p>
<h2>Version one: GitHub Actions</h2>
<p>On paper it checked for reminders about 30 times a day. In reality it ran 3 or 4 times a day, because scheduled runs kept getting skipped. That's fine for "sometime this week", but no good for "tonight at 7". Then it lost a ✅ press: my husband did the job, tapped the button, and the bot never heard about it 😅</p>
<h2>Version two: Cloudflare Workers</h2>
<p>It wakes up every 15 minutes during the day and handles the button instantly. The free plan covers it many times over, since it uses about 100 requests a day out of 100,000.</p>
{FIG_JUNIOR}
<h2>No app to open</h2>
<p>I don't open any app to set a reminder. I tell any of my AI assistants, in plain words, something like "remind my husband on Friday at 6pm to order cat food, and repeat every two hours until it's done". The AI adds it to a file in my AI OS, the bot redeploys itself, and the reminder arrives in Telegram with a ✅ button. When he taps it, I get a message. No more "did you do it?" 😄</p>
<p>I use it for my own reminders too, with the same ✅ button. Whichever AI I'm talking to, I say who the reminder is for, and Junior sends it to me or to my husband.</p>
<p>It's a small automation, but it's one of my favourites so far.</p>
<p>My husband reviewed and approved this post 😊</p>
"""),
    dict(
        slug="bookmarks-skills-data-and-stanford",
        title="Two things I've bookmarked: BA skills data and Stanford AI courses",
        date="November 2026", order=7, tag="Learning",
        excerpt="Around 4.7 million job postings ranked by skill, and two free Stanford courses for looking under the hood of the tools I use every day.",
        body=f"""
<p>Two things I've bookmarked this week 📚</p>
<h2>What UK business analyst roles ask for</h2>
<p>The first is <a href="https://datanerd.tech/">datanerd.tech</a> by Luke Barousse. He has analysed around 4.7 million job postings and ranks the most requested hard skills by role and country. For business analyst roles in the UK last year (766 postings), SQL comes first at 36%, ahead of Power BI and Excel. Jira, the tool most BAs spend their days in, shows up in only about 6%.</p>
{FIG_SKILLS}
<p>The tool counts technical skills only, so it doesn't capture the analysis side of the job. It made me curious what a deeper look at business analyst roles would show.</p>
<h2>Two free Stanford courses</h2>
<p>I've also found two free Stanford courses: <a href="https://cme295.stanford.edu/">CME295 on transformers and large language models</a>, and <a href="https://cs329z.stanford.edu/">CS329Z on engineering AI agents</a>. They're serious courses, so I'm not planning to do them end to end. I'll pick the lectures that help me understand what's happening under the hood of the tools I use every day.</p>
"""),
]
