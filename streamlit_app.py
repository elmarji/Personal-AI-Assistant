"""Your personal AI assistant.

Run it from the terminal:
    streamlit run app.py
"""

import os
import re
import sqlite3
import uuid
from contextlib import closing
from pathlib import Path

import openai
import streamlit as st
from dotenv import load_dotenv

# ---------- Part 1: the personality ----------
# Change these to make the assistant your own.
TITLE = "Danny's AI Assistant for a Industry Engineer Roleplay"

SYSTEM_PROMPT = """You are Marcus, a practice customer for a Data Centre Industry Infrastructure Engineer: a technical presales engineer aligned to a specific industry.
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


# ---------- Settings ----------
MODEL = "google/gemma-4-26b-a4b-it:floor"
MAX_REPLY_TOKENS = 300  # the longest reply allowed, in tokens
MAX_MESSAGES = 20  # the most messages one visitor can send in a chat
DB_PATH = Path(__file__).parent / "chats.db"  # the SQLite file that stores conversations

# On your Codespace, the key comes from .env. Once deployed, it comes
# from the app's secrets. Either way, it never appears in this file.
load_dotenv(override=True)
client = openai.OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ["OPENROUTER_API_KEY"].strip(),
)

st.title(TITLE)

# ---------- Part 2: this chat's history ----------
# The model remembers nothing between calls, so the app keeps the whole
# conversation here and sends all of it every time.
#
# Each chat gets an ID that lives in the page's address (?chat=...), and every
# message is saved to a SQLite database (chats.db). Bookmark the page and open
# it later to pick up where you left off.
#
# Streamlit can run each rerun (and each button callback) on a different
# thread, and a SQLite connection only works on the thread that opened it.
# So every database job opens its own short-lived connection.


def run_sql(sql, params=()):
    """Run one SQL statement, commit it, and return any rows it produced."""
    with closing(sqlite3.connect(DB_PATH)) as db, db:
        return db.execute(sql, params).fetchall()


run_sql(
    """CREATE TABLE IF NOT EXISTS messages (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        chat_id TEXT NOT NULL,
        role TEXT NOT NULL,
        content TEXT NOT NULL,
        created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
    )"""
)
run_sql("CREATE INDEX IF NOT EXISTS messages_chat_id ON messages (chat_id)")

chat_id = st.query_params.get("chat", "")
if not re.fullmatch(r"[0-9a-f]{32}", chat_id):
    chat_id = uuid.uuid4().hex
    st.query_params["chat"] = chat_id


def save_messages(*messages):
    with closing(sqlite3.connect(DB_PATH)) as db, db:  # commits when the block ends
        db.executemany(
            "INSERT INTO messages (chat_id, role, content) VALUES (?, ?, ?)",
            [(chat_id, m["role"], m["content"]) for m in messages],
        )


if "messages" not in st.session_state:
    rows = run_sql(
        "SELECT role, content FROM messages WHERE chat_id = ? ORDER BY id", (chat_id,)
    )
    st.session_state.messages = [{"role": role, "content": content} for role, content in rows]


def clear_chat():
    st.session_state.messages = []
    run_sql("DELETE FROM messages WHERE chat_id = ?", (chat_id,))


st.sidebar.button("Clear chat", on_click=clear_chat, use_container_width=True)

for message in st.session_state.messages:
    st.chat_message(message["role"]).write(message["content"])

messages_sent = len([m for m in st.session_state.messages if m["role"] == "user"])
if messages_sent >= MAX_MESSAGES:
    st.info("You've reached the message limit for this chat. Thanks for trying it out!")
    st.stop()

# ---------- Part 3: the call ----------
user_text = st.chat_input("Say something")
if user_text:
    st.session_state.messages.append({"role": "user", "content": user_text})
    st.chat_message("user").write(user_text)

    try:
        response = client.chat.completions.create(
            model=MODEL,
            # The personality goes first, then the conversation so far
            messages=[{"role": "system", "content": SYSTEM_PROMPT}] + st.session_state.messages,
            max_tokens=MAX_REPLY_TOKENS,
        )
    except openai.APIError as error:
        st.session_state.messages.pop()  # forget the message that didn't get a reply
        st.error(f"Couldn't get a reply from the model: {error}")
        st.stop()

    reply = response.choices[0].message.content or "(The model sent back an empty reply.)"
    st.session_state.messages.append({"role": "assistant", "content": reply})
    # Save the question and the reply together, so a failed call saves nothing
    save_messages(*st.session_state.messages[-2:])
    st.chat_message("assistant").write(reply)