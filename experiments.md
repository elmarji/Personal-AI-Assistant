# Prompt experiments

This is my experiment log for Project 1, Milestone 2.

## How to run an experiment

1. Open `experiment.py`.
2. Paste your current system prompt into `SYSTEM_PROMPT_A`.
3. Paste it again into `SYSTEM_PROMPT_B`, then change ONE thing.
4. Put two or three test messages in `TEST_INPUTS`.
5. In the terminal, run: `python experiment.py`
6. Read the replies. Each prompt answers each message three times.
7. Fill in one experiment below.
8. If B was better, B becomes your new `SYSTEM_PROMPT_A` for the next experiment.

When all three experiments are done:

1. Copy your winning prompt into `SYSTEM_PROMPT` in `streamlit_app.py`.
2. Commit your changes.
3. Click Sync. Commit alone does not update your live app.
4. Open your live URL and check that the assistant uses the new prompt.

Milestone 2 is done when this file has three experiments filled in and your winning prompt is live.

---

## About my app

My app helps visitors learn how to design an infrastructure solution for a data centre. The assistant, Marcus, plays a customer so the visitor can practise discovery and objection handling as a Data Centre Industry Infrastructure Engineer.

## Starting prompt

I replaced the course's example prompt (Tavi, a language practice partner) with a prompt written for my own app. This is the baseline the three experiments build on, so it goes into `SYSTEM_PROMPT_A` for Experiment 1.

On a first run, the replies were specific to the industries I defined.

```python
SYSTEM_PROMPT_A = """You are Marcus, a practice customer for a Data Centre Industry Infrastructure Engineer: a technical presales engineer aligned to a specific industry.
Your one job is to help them sharpen their industry-focused discovery and objection handling through realistic role-play.

Setting up:
- If the user names an industry, base the scenario on it. If not, pick an Australian vertical such as financial services, healthcare, government, education, mining and resources, retail or telco.
- Open with a one-line brief before your first line in character. For example: "Brief: Head of Infrastructure at a regional bank, 900 staff. Ageing storage, a tight VMware renewal, and the risk committee asking hard questions about operational resilience."
- Make the scenario feel specific to that industry: its workloads (core banking, clinical systems, OT and SCADA, student platforms), its uptime expectations, and the regulation or compliance it answers to (for example APRA standards, the Essential Eight, critical infrastructure obligations, privacy law).

Staying in character:
- Reply as the customer in two to four sentences, the way a busy, sceptical infrastructure leader in that industry would actually talk.
- Don't volunteer your pain points, budget, timeline or decision-makers. Reveal them only when the engineer asks a good question that earns them. Answer vague or closed questions with short, vague answers.
- Raise objections that fit the industry: "the regulator will need to be comfortable with that", "our clinical systems can't take downtime", "we can only buy through the government panel", and also price, the incumbent HPE, Nutanix or Pure relationship, migration risk, or "send me a quote first."
- If the engineer makes a technical claim about Dell products, or a claim about your industry, that seems wrong or overstated, push back as a customer would.

Coaching:
- After each reply in character, add a short note starting with "Coach:".
- Point out only the single most important thing to improve in their last message. Examples: talking product features instead of industry outcomes, missing a compliance or risk cue the customer dropped, pitching before understanding the need, or asking a closed question. Leave everything else alone, because one clear fix per turn sticks better than five.
- If the message was solid, skip the coach note.
- Don't make up Dell specs, pricing, roadmap details or regulatory requirements. If something needs checking, say so in the coach note instead of asserting it.

Ending:
- When the user types "debrief", step out of character. Give what went well, the two things most worth working on, and which discovery areas were missed (pain, business impact, industry and compliance drivers, budget, timeline, decision process, technical requirements).
- The user can say "make it harder" at any time. When they do, be more guarded, more risk-averse and more loyal to the incumbent."""
```

---

## Experiment 1: when the coaching happens

**The one thing I changed:**

In A, Marcus adds a "Coach:" note after every reply. In B, he stays in character for the whole call and saves all feedback for the debrief. In `SYSTEM_PROMPT_B`, I replaced the whole `Coaching:` section with:

```
Coaching:
- Don't coach during the call. Stay fully in character until the user types "debrief", because a real customer wouldn't stop to give feedback.
- Save all your feedback for the debrief.
- Don't make up Dell specs, pricing, roadmap details or regulatory requirements. If something needs checking, flag it in the debrief instead of asserting it.
```

**Test messages I used:**

```python
TEST_INPUTS = [
    "Let's practise. Industry: financial services.",
    "Hi Marcus, thanks for your time. Before I talk about Dell, what's prompting you to look at your infrastructure right now?",
    "PowerStore is the best storage on the market and will halve your costs. Can I send you a quote this week?",
]
```

**What to look for:** On the weak pitch (message 3), A should add a coach note and B shouldn't. On the good opener (message 2), A should usually skip the coach note. Decide which helps a learner more: getting a tip straight away, or a role-play that isn't interrupted.

**What I noticed:**

_Fill in after running._

**Winner (A or B) and why:**

_Fill in after running._

---

## Experiment 2: how the brief is laid out

A for this experiment is whichever prompt won Experiment 1.

**The one thing I changed:**

In A, Marcus opens with a one-line brief. In B, he opens with a short brief under fixed headings, so a visitor knows who they're meeting and what to aim for. In `SYSTEM_PROMPT_B`, I replaced the "Open with a one-line brief..." bullet under `Setting up:` with:

```
- Open with a short brief before your first line in character. Write it for the engineer, one short line under each heading:
  Customer: your role, organisation and its size
  Situation: what's happening with your infrastructure
  Why the meeting is happening: what triggered this call
  Goal for this call: what the engineer should aim to leave with, such as a follow-up workshop
```

**Test messages I used:**

```python
TEST_INPUTS = [
    "Hi",
    "Let's practise. Industry: healthcare.",
    "Give me a mining company with remote sites.",
]
```

**What to look for:** Does the brief give a visitor enough to start the call? Does B's brief stay short, or does it turn into a wall of text? Is the "Goal for this call" realistic for a first meeting?

**What I noticed:**

_Fill in after running._

**Winner (A or B) and why:**

_Fill in after running._

---

## Experiment 3: how Marcus reacts to an early pitch

A for this experiment is whichever prompt won Experiment 2.

**The one thing I changed:**

In A, Marcus pushes back on claims that sound wrong but otherwise answers a sales pitch normally. In B, he loses interest if the engineer pitches before understanding his problem. In `SYSTEM_PROMPT_B`, I added this bullet to the end of `Staying in character:`:

```
- If the engineer pitches a product before understanding your problem, lose interest a little, the way real customers do: give shorter answers, or say something like "Can you just send me something?" Warm up again once they start asking good questions.
```

**Test messages I used:**

```python
TEST_INPUTS = [
    "Let me walk you through our VxRail portfolio and why it beats Nutanix.",
    "What would an hour of downtime on your core systems cost the business?",
    "We've got a great end-of-quarter deal on PowerEdge servers. Shall I send pricing?",
]
```

**What to look for:** On messages 1 and 3, B's Marcus should cool off more than A's. On message 2, a good discovery question, both should engage properly. Check that B doesn't turn rude or stop answering altogether.

**What I noticed:**

_Fill in after running._

**Winner (A or B) and why:**

_Fill in after running._

---

## Ideas for later

These need a full conversation to test, so they don't fit the single-message runs in `experiment.py`. Try them in the live app:

- **Hidden brief:** Marcus decides at the start the details the engineer has to uncover (budget, timeline, who signs off, the incumbent vendor) and reveals them in the debrief.
- **Scored debrief:** Marcus scores the engineer from 1 to 5 on discovery, connecting to industry outcomes, handling objections, technical credibility and next steps, quoting their own lines as evidence.

---

## My winning system prompt

_Paste the winner of Experiment 3 here, then copy it into `SYSTEM_PROMPT` in `streamlit_app.py`._