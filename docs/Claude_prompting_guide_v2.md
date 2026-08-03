
# Claude Prompting Guide

## How to use this guide

This guide will help you get dramatically better results from Claude. It's organized from foundational techniques through advanced, Claude-specific strategies.

If you're new to prompting, start with **Part 1: Foundations** — even applying two or three of these techniques to a short prompt will make a noticeable difference. If you're already comfortable with the basics, skip ahead to **Part 2: Claude-Specific Techniques** for strategies that are tuned to how Claude actually works.

Each technique includes a realistic "before and after" comparison so you can see the difference in practice.

---

## Quick-Reference Cheat Sheet

| Technique | When to Use | One-Line Example |
|---|---|---|
| Be specific | Every prompt | "Write a 500-word blog post for small business owners about..." |
| Provide examples | When you need a specific format or tone | "Here's a similar email I sent last month: [example]" |
| Use XML tags | When your prompt has distinct sections | `<context>...</context> <instructions>...</instructions>` |
| Assign a role | When you need domain expertise | "Act as a senior data analyst and review..." |
| Show your reasoning | When you want to see Claude's logic | "Walk me through your reasoning before giving a recommendation" |
| Set guardrails | When you want to prevent unwanted output | "Do not include disclaimers or generic advice" |
| Use system prompts | In Projects or the API | Place persistent instructions in the system prompt |
| Seed the format | When format matters | "Begin your response with: | Feature | Option A | Option B |" |
| Multi-turn strategy | For complex deliverables | "First, give me just the outline. I'll approve it before you write." |
| Allow uncertainty | When accuracy matters most | "If you're unsure about any data point, say so" |

---

## Part 1: Foundations

These techniques work with any AI model, but they're the bedrock of effective Claude prompting.

### 1. Be clear and specific

State your task upfront, include context, and define what "done" looks like. Vague prompts force Claude to guess what you want — and it will often guess differently than you'd expect.

**Before:**

> I need help with a presentation for work.

**After:**

> I need help creating a 10-slide presentation for our quarterly sales meeting. The presentation should cover our Q2 sales performance, top-selling products, and sales targets for Q3. Please provide an outline with key points for each slide.

**Why it's better:** The improved prompt specifies the deliverable (10-slide outline), the audience (sales meeting), and the content scope (Q2 performance, top products, Q3 targets). Claude doesn't have to guess any of these.


### 2. Provide examples

When you need a particular format, tone, or structure, showing Claude what you want is faster and more reliable than describing it.

**Before:**

> Write a professional email to a client about a project delay.

**After:**

> I need to write a professional email to a client about a project delay. Here's a similar email I've sent before:
>
> *"Dear [Client], I hope this email finds you well. I wanted to update you on the progress of [Project Name]. Unfortunately, we've encountered an unexpected issue that will delay our completion date by approximately two weeks. We're working diligently to resolve this and will keep you updated on our progress. Please let me know if you have any questions or concerns. Best regards, [Your Name]"*
>
> Help me draft a new email following a similar tone and structure, but for our current situation where we're delayed by a month due to supply chain issues.

**Why it's better:** The example acts as a template. Claude can match the tone, length, and structure without you having to describe each of those qualities separately.


### 3. Assign a role

Telling Claude to adopt a specific perspective sharpens its responses. A "senior marketing consultant" will give you different (and usually better) strategic advice than unframed Claude.

**Before:**

> Help me prepare for a negotiation with our fabric supplier.

**After:**

> You are a fabric supplier for my backpack manufacturing company. I'm preparing for a negotiation to reduce prices by 10%. As the supplier, please provide:
> 1. Three potential objections to our request for a price reduction
> 2. For each objection, a counterargument from my perspective as the buyer
> 3. Two alternative proposals the supplier might offer instead of a straight price cut
>
> Then, switch roles and provide advice on how I, as the buyer, can best approach this negotiation.

**Why it's better:** Role-playing lets Claude explore multiple perspectives naturally. It produces objections a real supplier might raise, not just generic negotiation theory.


### 4. Ask Claude to show its reasoning

For complex analysis, asking Claude to walk through its logic produces more accurate answers and lets you spot where its thinking might go wrong.

**Before:**

> How can I improve team productivity?

**After:**

> I manage a remote team of 12 software developers. I'm looking to improve productivity. Think through this step-by-step:
> 1. What are common productivity blockers for remote dev teams?
> 2. What solutions address those specific blockers?
> 3. What are the realistic implementation challenges?
> 4. How would I measure whether things actually improved?
>
> For each step, briefly explain your reasoning. Then give me a prioritized summary at the end.

**Why it's better:** The structured reasoning request ensures Claude considers each angle rather than jumping to a surface-level answer. The summary at the end gives you the actionable takeaway.

**Note:** Newer Claude models (Sonnet 4.5, Opus) use extended thinking automatically for complex tasks. Asking Claude to "show its reasoning" is most useful when you want to *see* the logic in the response, not just benefit from it internally.


### 5. Iterate with specific feedback

Your first prompt rarely produces a perfect result. The key to effective iteration is telling Claude *exactly* what to change, not just that something is wrong.

**Before:**

> That's not quite right. Make it better.

**After:**

> That's a good start. Please make these adjustments:
> 1. Make the tone more casual — it reads too formal for our audience
> 2. Add a specific example of how our product helped a real customer reduce costs
> 3. Cut the second paragraph in half, focusing on benefits instead of features

**Why it's better:** "Make it better" forces Claude to guess what you didn't like. Specific feedback lets Claude make targeted improvements in one pass.


### 6. Give Claude the context it needs

Claude has broad knowledge, but it doesn't know your specific situation unless you tell it. The more relevant context you include, the more tailored the response.

**Before:**

> What are some good marketing strategies for a cleaning product?

**After:**

> I'm developing a marketing strategy for a new eco-friendly cleaning product line targeting environmentally conscious consumers. We're a small startup with a $50K marketing budget. Can you provide:
> 1. Key messaging strategies that resonate with this audience
> 2. The 3 most cost-effective channels for reaching them
> 3. Examples of successful green marketing campaigns to learn from
> 4. Common pitfalls to avoid, especially around greenwashing accusations
>
> This will help me shape our launch plan for Q2.

**Why it's better:** The context about company size, budget, and timeline lets Claude tailor recommendations to what's actually realistic for you, rather than giving generic enterprise-level advice.

---

## Part 2: Claude-Specific Techniques

These techniques are particularly effective with Claude and take advantage of how it processes prompts.

### 7. Use XML tags to organize your prompts

Claude is trained to recognize XML-style tags as structural markers. When your prompt has distinct sections — background info, instructions, formatting rules, examples — wrapping them in tags makes Claude parse your intent much more reliably than relying on paragraph breaks.

**Before:**

> I need you to write a product launch email. We're launching a new wireless charger called PowerPad Pro on March 15. The audience is our existing customer base. Keep it under 200 words. Don't use exclamation marks. Here's a previous launch email we liked: [example]

**After:**

> ```
> <context>
> We're launching a new wireless charger called PowerPad Pro on March 15.
> The audience is our existing customer base of ~10,000 tech-savvy buyers.
> </context>
>
> <reference_example>
> [paste of a previous launch email you liked]
> </reference_example>
>
> <instructions>
> Write a product launch email matching the tone of the reference example.
> </instructions>
>
> <constraints>
> - Under 200 words
> - No exclamation marks
> - Include a clear call-to-action linking to the product page
> </constraints>
> ```

**Why it's better:** The tags eliminate ambiguity about which parts of your prompt are context, which are instructions, and which are constraints. This is especially powerful in longer prompts where Claude might otherwise lose track of what applies where.

**Common useful tags:** `<context>`, `<instructions>`, `<constraints>`, `<examples>`, `<output_format>`, `<background>`, `<tone>`, `<reference>`


### 8. Seed the response format

If you need output in a specific format, you can show Claude the *beginning* of the response you want. This locks in the structure far more reliably than just describing it.

**Before:**

> Compare Asana and Trello in a table.

**After:**

> Compare Asana and Trello across features, pricing, and best use cases. Start your response with this exact table header:
>
> | Criteria | Asana | Trello |
> |----------|-------|--------|

**Why it's better:** By giving Claude the opening format, you eliminate ambiguity about table structure, column names, and organization. Claude will continue the pattern you started.


### 9. Set guardrails — tell Claude what NOT to do

Claude tends toward thoroughness, which sometimes means it adds disclaimers, caveats, or generic filler you didn't ask for. Explicit "do not" instructions are surprisingly effective at keeping responses tight.

**Before:**

> Give me 5 strategies to reduce employee turnover.

**After:**

> Give me 5 strategies to reduce employee turnover in a 50-person tech startup. For each strategy, include one concrete implementation step.
>
> Do not include generic advice like "improve company culture" without specifics. Do not add disclaimers about how every company is different. Do not start with a preamble — go straight into strategy #1.

**Why it's better:** The guardrails prevent common patterns that dilute the response. You get actionable, specific output without the filler. This is especially useful when you've seen Claude add unwanted content in previous attempts.


### 10. Use system prompts for persistent instructions (Projects & API)

If you're using Claude Projects or the API, system prompts let you set instructions that apply to every message in the conversation. This is the right place for tone preferences, formatting rules, domain context, and persona definitions — so you don't have to repeat them.

**Example system prompt for a Projects setup:**

> ```
> You are a senior technical writer helping our team create developer documentation.
>
> <style_rules>
> - Write at a 10th-grade reading level
> - Use active voice
> - Keep paragraphs to 3 sentences max
> - Always include a code example when explaining a concept
> </style_rules>
>
> <context>
> Our product is an API for processing financial transactions.
> Our audience is mid-level software developers familiar with REST APIs.
> </context>
> ```

**Why it matters:** Without a system prompt, you'd need to re-state these preferences in every message. With one, Claude automatically applies them throughout the entire conversation.

**Tip:** In claude.ai, you can also set personal preferences in Settings that apply across all your conversations — things like your preferred response length, formatting style, or professional context.


### 11. Plan multi-turn conversations strategically

For complex deliverables, don't try to get everything in one prompt. Break the work into stages where you can review and redirect between steps.

**Instead of one massive prompt, try this approach:**

> **Turn 1:** "I need a 2,000-word blog post about remote work productivity. Before writing, give me just an outline with 5 main sections and 2-3 key points per section."
>
> **Turn 2:** *(after reviewing the outline)* "Good structure. Move section 4 to be section 2, and add a section on async communication tools. Now write sections 1-3."
>
> **Turn 3:** "Nice. The tone in section 2 is a bit too academic — make it more conversational, like section 1. Now write sections 4-6."
>
> **Turn 4:** "Write a compelling introduction and conclusion that tie everything together."

**Why it's better:** You maintain creative control at each stage. A 2,000-word article built in stages will almost always be better than one generated in a single pass, because you can course-correct before Claude builds on a shaky foundation.

---

## Part 3: Task-Specific Tips

### Content Creation

**Specify your audience:** Who will read this, what do they already know, and what do they care about?

**Before:**

> Write a blog post about cybersecurity.

**After:**

> I need a blog post about cybersecurity best practices for small business owners who aren't tech-savvy. The content should be:
> 1. Easy to understand — avoid jargon, or explain it when necessary
> 2. Practical — actionable tips they can implement this week
> 3. Conversational and slightly humorous to keep their interest
>
> Provide an outline for a 1,000-word post covering the top 5 practices these owners should adopt.

**Define the tone:** Don't just say "professional" — that means different things to different people. Reference your brand voice, provide an example, or describe specific qualities (warm, authoritative, playful, direct).

**Before:**

> Write a product description for our new office chair.

**After:**

> Write a product description for our new ergonomic office chair. Our brand voice is friendly, innovative, and health-conscious — think Allbirds meets WebMD. The description should:
> 1. Lead with the key ergonomic feature (adjustable lumbar support)
> 2. Connect features to health and productivity benefits
> 3. Mention the sustainable materials briefly (don't make it the focus)
> 4. End with a call-to-action
>
> Target: ~200 words. Do not use the phrase "game-changer."


### Document Summary & Q&A

When working with uploaded documents, be specific about what you need, reference documents by name, and ask for citations.

**Before:**

> Summarize this report.

**After:**

> I've uploaded a market research report called 'Tech Industry Trends 2025'. Please:
> 1. Provide a 2-paragraph summary focused specifically on AI and machine learning trends
> 2. Answer these three questions, citing specific sections or page numbers:
>    a. What are the top 3 AI applications in business this year?
>    b. How is ML impacting job roles in tech?
>    c. What risks does the report flag regarding AI adoption?
>
> If a question isn't clearly answered in the report, say so rather than speculating.


### Data Analysis

Tell Claude what format you want results in, what metrics matter, and what you'll do with the analysis.

**Before:**

> Analyze this sales data.

**After:**

> I've uploaded 'Sales_Data_2024.csv'. Analyze this data and present findings in this structure:
>
> 1. **Executive Summary** — 2-3 sentences, the headline findings
> 2. **Key Metrics** — Total sales per quarter, top product category, highest-growth region
> 3. **Trends** — 3 notable patterns with brief explanations
> 4. **Recommendations** — 3 data-driven suggestions with rationale
>
> After the analysis, suggest what types of charts would best communicate these findings to a non-technical executive audience.


### Brainstorming

Give Claude parameters: how many ideas, what type, and how to categorize them. Unconstrained brainstorming tends to produce generic results.

**Before:**

> Give me team-building ideas.

**After:**

> I need team-building activities for a remote team of 20. Please:
> 1. Suggest 10 virtual activities that promote collaboration
> 2. For each, note whether it's best for: ice-breaking, improving communication, or problem-solving
> 3. Flag which ones are free/low-cost vs. require a paid platform
> 4. Star your top 3 recommendations and briefly say why

---

## Part 4: Troubleshooting

When Claude isn't giving you what you need, here's how to diagnose and fix it.

### Claude is making things up (hallucinating)

This is most common when you ask about very specific facts, statistics, or recent events without providing source material. To reduce this, explicitly give Claude permission to say "I don't know."

**Before:**

> What were TechCorp's exact Q3 revenues?

**After:**

> What were TechCorp's Q3 revenues? If you don't have this specific data or aren't confident in the number, say so — I'd rather get an honest "I'm not sure" than an inaccurate figure. If you can provide a reasonable estimate, label it clearly as an estimate.

**Other strategies that reduce hallucination:**

Provide the source documents. Claude is far more accurate when it can reference uploaded documents rather than relying on its training knowledge. Asking Claude to cite where in the document it found its answers also helps keep it honest.

Ask Claude to distinguish between what it knows confidently and what it's inferring. A simple "flag any statements you're less than 90% confident about" can surface potential issues.

Use web search for current facts. Claude's training data has a cutoff date. For anything time-sensitive — prices, people in roles, recent events — it's better to have Claude search the web rather than rely on memory.


### Claude is missing the point or ignoring instructions

This usually happens when prompts are long and instructions are buried in the middle. Try these fixes:

Put your most important instruction first or last in the prompt — those positions get the most attention. Alternatively, use XML tags (see Technique #7) to make the instruction structure unambiguous.

If Claude skipped a step, don't re-send the entire prompt. Just say: "You missed step 3 from my original request. Please complete that step now." Direct and specific correction is more effective than re-prompting.

If Claude is consistently ignoring a formatting preference, try adding it as a constraint: "This is mandatory: do not use bullet points in your response." Framing it as a hard requirement rather than a preference often fixes the issue.


### The response is too long, too generic, or full of filler

Claude defaults to thorough responses. If you want something concise, say so explicitly — and set guardrails.

**Before:**

> Explain how neural networks work.

**After:**

> Explain how neural networks work in 3-4 sentences, suitable for a smart 15-year-old. No analogies about brains. No preamble.

**Other tips for tightening responses:**

Specify word counts or sentence counts. "Answer in under 100 words" is much more effective than "keep it brief."

Use "do not" instructions to block common filler: "Do not start with 'Great question!' Do not end with 'Let me know if you have any other questions.'"

If iterating: "That's twice as long as I need. Cut it in half, keeping only the most actionable points."


### Claude won't do something you need

If Claude declines a request, it's usually because the request triggered a safety consideration. A few things to try:

Provide more context about why you need this. "I'm a security researcher testing our own systems" gives Claude more to work with than a bare request.

Reframe the task. Instead of asking Claude to write something it's hesitant about, ask it to *analyze* or *explain* the concept instead.

Break it into smaller pieces. Sometimes a large request triggers caution that the individual components wouldn't.

If Claude still can't help, it will usually explain why and suggest alternatives. You can also use the thumbs-down button to provide feedback to Anthropic.


### Complex task producing poor results

If the output quality is low on a complex task, the prompt is probably trying to do too much at once.

Break it into stages using the multi-turn strategy from Technique #11. First the outline, then each section, then the polish pass.

Provide reference material. Upload examples of the quality level you're targeting. "Write something like this, but for our product" is extremely effective.

Try a different angle. If "write a marketing strategy" isn't working well, try "act as our CMO and critique this draft marketing strategy, then rewrite the weak sections." Sometimes asking Claude to evaluate and fix is more effective than asking it to create from scratch.

---

## Part 5: Comprehensive Examples

These examples combine multiple techniques from the guide. They're intentionally detailed to show what's possible — but remember, even applying 2-3 of these techniques to a short prompt will improve your results.

### Example 1: Marketing strategy development

**Before:**

> Help me create a marketing strategy.

**After:**

> ```
> <role>
> Act as a senior marketing consultant with experience in sustainable consumer products.
> </role>
>
> <context>
> We're a startup launching an eco-friendly smartphone accessory line.
> Target audience: environmentally conscious millennials and Gen Z.
> Budget: $75K for the first 6 months.
> </context>
>
> <instructions>
> Develop a marketing strategy covering:
>
> 1. Market Analysis
>    - Current trends in eco-friendly tech accessories
>    - 2-3 key competitors and what they're doing well
>    - Estimated market opportunity
>
> 2. Target Audience
>    - A detailed persona of our ideal customer
>    - Their top 3 pain points and how we address them
>
> 3. Marketing Mix
>    - Product: which features to lead with
>    - Price: strategy and rationale
>    - Channels: the 3-4 most effective for our budget
>    - Launch campaigns: 3 creative campaign concepts
>
> 4. Content Strategy
>    - 5 content themes that would resonate
>    - Recommended content formats
>
> 5. Measurement
>    - 5 KPIs to track
>    - How to measure each
> </instructions>
>
> <constraints>
> - All recommendations must be realistic for a $75K budget
> - Flag any recommendations that require specialized expertise we'd need to hire for
> - After the strategy, identify the top 3 risks and how to mitigate them
> </constraints>
> ```

**Why it works:** This combines role assignment, XML structure, specific context (including budget), clear deliverables, and explicit constraints. The budget constraint alone dramatically improves the relevance of recommendations compared to an open-ended ask.


### Example 2: Financial report analysis

**Before:**

> Analyze this financial report.

**After:**

> ```
> <role>
> Act as a seasoned CFO preparing a board briefing.
> </role>
>
> <context>
> I've uploaded our Q2 financial report: 'Q2_2024_Financial_Report.pdf'.
> The board is particularly concerned about margins and cash position this quarter.
> </context>
>
> <instructions>
> Analyze the report and structure your briefing as follows:
>
> 1. Executive Summary (3-4 sentences — the headlines)
>
> 2. Financial Performance
>    - Revenue vs. previous quarter and same quarter last year
>    - Gross and net margins, with explanations for significant changes
>    - Cash flow highlights or concerns
>
> 3. KPI Dashboard (use a table)
>    - Our top 5 KPIs, current values, and trend direction
>
> 4. Segment Performance
>    - Best and worst performing segments with likely causes
>
> 5. Balance Sheet
>    - Key changes in assets, liabilities, equity
>    - Current ratio and debt-to-equity with interpretation
>
> 6. Forward Look
>    - 3 predictions for Q3 based on this data
>    - 2-3 strategic moves to consider
>
> 7. Risk Assessment
>    - 3 financial risks with mitigation strategies
> </instructions>
>
> <constraints>
> - Cite specific figures and page numbers from the report
> - Clearly label any assumptions or estimates
> - After the analysis, list 5 questions the board is likely to ask, with suggested responses
> - End with a single-paragraph opening statement I can use to kick off the meeting
> </constraints>
> ```

**Why it works:** The XML structure keeps the complex request organized. The role gives Claude the right analytical frame. The constraints ensure Claude cites its sources and prepares for follow-up questions — details that generic prompts miss entirely.

---

## Further Reading

For more on prompting Claude effectively, including advanced techniques like tool use, function calling, and extended thinking:

- **Anthropic's prompting documentation:** [https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/overview](https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/overview)
- **Claude's system prompt guide:** [https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/system-prompts](https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/system-prompts)
