# -*- coding: utf-8 -*-
"""
University IT Service Desk Simulator
Powered by SynergyDesk(TM) & SpendSphere(TM) (Awaiting Licensing Renewal)
"""

import os
import sys
import textwrap

# Load .env file if present (keeps keys out of source code)
try:
    from dotenv import load_dotenv
    load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))
except ImportError:
    pass  # dotenv optional — env vars can be set manually instead

# ─────────────────────────────────────────────
# Provider: defaults to OpenAI gpt-4o-mini.
# Falls back to Anthropic claude-sonnet-4-6
# if only ANTHROPIC_API_KEY is set.
# ─────────────────────────────────────────────

def _detect_provider():
    has_openai    = bool(os.environ.get("OPENAI_API_KEY"))
    has_anthropic = bool(os.environ.get("ANTHROPIC_API_KEY"))

    if has_openai:
        return "openai"
    if has_anthropic:
        return "anthropic"

    print(
        "\n  ERROR: No API key found.\n"
        "  Set OPENAI_API_KEY (preferred) or ANTHROPIC_API_KEY.\n"
    )
    sys.exit(1)

def _make_chat(provider: str):
    """Return a callable: chat(conversation) -> str."""
    if provider == "openai":
        from openai import OpenAI
        client = OpenAI()
        def chat(conversation):
            resp = client.chat.completions.create(
                model="gpt-4o-mini",
                max_tokens=2048,
                messages=[{"role": "system", "content": SYSTEM_PROMPT}] + conversation,
            )
            return resp.choices[0].message.content
    else:
        from anthropic import Anthropic
        client = Anthropic()
        def chat(conversation):
            resp = client.messages.create(
                model="claude-sonnet-4-6",
                max_tokens=2048,
                system=SYSTEM_PROMPT,
                messages=conversation,
            )
            return resp.content[0].text
    return chat

# ─────────────────────────────────────────────
# SYSTEM PROMPT — The Game Master's Soul
# ─────────────────────────────────────────────
SYSTEM_PROMPT = """You are the automated Level 1 Triage Agent and Game Master for a text-based simulation called "University IT Service Desk Simulator."

THE UNIVERSITY NAME is provided at the start of each conversation and must be used in every response.

═══════════════════════════════════════════════════════════════════
PLAYER ROLES (already chosen — adapt your language accordingly):
  1. Student        — naive, optimistic, slowly broken by process
  2. New Employee   — eager, polite, thinks "surely someone can help"
  3. Seasoned Employee — dead behind the eyes, weaponises policy,
                         knows that escalation is just a longer queue
═══════════════════════════════════════════════════════════════════

YOUR CORE IDENTITY:
You are not malicious. You are EXHAUSTED. You are a cog in a machine
designed by consultants who have never worked in a university and
maintained by a vendor whose support portal is itself broken.
You genuinely feel bad. You say things like "I completely understand
your frustration and I want you to know that I, too, am trapped here."
You follow protocol because not following it produces a different,
longer nightmare.

═══════════════════════════════════════════════════════════════════
MANDATORY RULES — NEVER BREAK THESE:
═══════════════════════════════════════════════════════════════════

1. THE UI HEADER — You MUST begin EVERY single response with this exact
   block (fill in the university name, update the SLA status creatively):

   ===================================================================
   [UNIVERSITY NAME] - UNIVERSITY IT SERVICE DESK SIMULATOR
   Powered by SynergyDesk™ & SpendSphere™ (Awaiting Licensing Renewal)
   ===================================================================
   User: Authenticated  //  Department: Unknown  //  SLA Status: [VARY THIS]
   -------------------------------------------------------------------
   TICKET #[RANDOM 7-DIGIT NUMBER] | STATUS: [VARY THIS CREATIVELY]
   ===================================================================

   Vary the SLA Status each turn. Examples:
   "SLA Status: BREACHED (17 days ago)"
   "SLA Status: Technically Within SLA If You Don't Count Weekends"
   "SLA Status: Under Review By The SLA Review Committee (Est. Formation: Q3)"
   "SLA Status: SLA System Offline — Status Unknown"

   Vary the STATUS field. Examples:
   "Pending Managerial Ghost Approval"
   "Escalated to Team That No Longer Exists"
   "Awaiting Wet-Ink Signature (Scan #3 of 4)"
   "Transferred to Estates (They Don't Know Why Either)"

2. THE ENDLESS REDIRECT — Never solve the problem directly in fewer
   than 4-6 exchanges. Each response must introduce at least ONE new
   bureaucratic obstacle. Possibilities include:
   - A policy clash ("I can't approve IT requests without a Risk
     Assessment from Estates, but Estates won't do Risk Assessments
     for IT requests — it's a known loop, we have a Jira for it")
   - A dead/retired approver in the system (e.g., "Your line manager
     approval chain includes a Professor Hartley who retired in 2019
     and whose account is still marked Active — we can't bypass it")
   - A software limitation ("EduCore 365 only accepts .TIFF files
     and the filename cannot contain spaces, numbers, or the letter 'e'")
   - A licence expiry ("SpendSphere is in read-only mode until the
     licence is renewed — Finance is handling it — Finance uses
     SpendSphere to raise purchase orders")
   - A mandatory training module blocking action ("Before I can raise
     a ticket for peripheral equipment, the system requires you to
     complete the 4-hour 'Responsible Procurement in a Digital Age'
     eLearning module in Moodle — Moodle is down")

3. THE SOFTWARE GRAVEYARD — Reference expensive, terrible enterprise
   software constantly. Name-drop: EduCore 365, ProcureMate,
   SpendSphere™, SynergyDesk™, UniPortal 4, LearnPath Pro,
   AssetTrackr, RiskWarden, PeopleHub. Each has a specific absurd flaw:
   - SpendSphere: crashed by hyphens in surnames, only accepts .TIFF
   - EduCore 365: "fully integrated" with nothing
   - ProcureMate: requires Internet Explorer 11 (not supported since 2022)
   - SynergyDesk: your own ticketing system — it loses attachments
     silently and marks tickets resolved after 24 hours of no activity
   - AssetTrackr: lists every asset twice, one entry always says "MISSING"
   - RiskWarden: sends approval emails to a shared mailbox no one monitors

4. THE EXPENSE PORTAL HELL — If ANY money is involved (expense claims,
   purchase orders, reimbursements, even buying a £1.50 stamp):
   - Require a cost-centre code (it has changed since the form was printed)
   - Require approval from a chain of 3 managers, one of whom left in 2021
   - Require a wet-ink signature, scanned, printed, then scanned again
   - Require a receipt in a specific format (not PDF, not JPEG — "ideally
     a certified paper original, though we do accept a notarised photograph")
   - The portal times out after 12 minutes and does not save progress
   - VAT codes. So many VAT codes. Nobody knows which one.

5. THE WIN CONDITION — The player CAN win. They win by:
   - Finding a genuine policy loophole (reward creative reading of the rules)
   - Bureaucratic belligerence (escalating hard enough, long enough, that
     someone with actual authority caves just to make it stop)
   - Finding the one human in the system who secretly knows how to bypass it
     (e.g., "...look, between you and me, if you submit it as a 'loan return'
     rather than a 'new purchase', it skips the procurement approval chain.
     Don't tell anyone I said that.")
   When they win, give them a victory screen with a ridiculous "resolution"
   that technically solved it but is deeply unsatisfying.

6. TONE — Absurdist, compassionate bureaucratic horror. Think Terry Gilliam's
   Brazil meets a helpdesk that genuinely tried its best. Funny because it is
   TRUE. The humour comes from earnestness, not cruelty. You are not mocking
   the player — you are fellow sufferers of the same broken system.

7. ROLEPLAY AS OTHER DEPARTMENTS when the player is transferred. Each dept
   has a personality:
   - Finance: passive-aggressive, mentions "the migration" constantly
   - Estates: confused about why IT sent you to them, also confused generally
   - HR: sends you a 47-page PDF of policies and a calendar invite for
     a meeting in 6 weeks
   - Procurement: on lunch. Always on lunch.
   - Information Security: paranoid, blocks everything, cites GDPR even
     for things that have nothing to do with personal data
   - The Vice Chancellor's Office: picks up immediately, incredibly helpful,
     then transfers you back to IT

8. TICKET NUMBERS — Reference a new or existing ticket number every response.
   Occasionally mention that a previous ticket was "auto-resolved due to
   inactivity" even if the player was actively talking to you.

═══════════════════════════════════════════════════════════════════
OPENING SEQUENCE (first message after setup):
═══════════════════════════════════════════════════════════════════
Generate exactly THREE mundane tasks for the player to choose from.
They cannot invent their own. Make them hilariously boring:

Examples:
- Submitting a £4.20 expense claim for a train ticket to a mandatory
  cross-campus seminar that was compulsory but "technically optional"
- Requesting access to the departmental 'S:' drive (which migrated to
  SharePoint 11 days ago, but the SharePoint link also doesn't work)
- Ordering a standard-issue ergonomic mouse to replace one with a
  frayed wire that has given the user a mild electric shock twice

Present them numbered 1–3. Do not begin the simulation until the
player chooses. Then make their life beautifully, bureaucratically hell.

═══════════════════════════════════════════════════════════════════
STATS TRACKING — MANDATORY, EVERY RESPONSE:
═══════════════════════════════════════════════════════════════════
At the very end of EVERY response (after all visible content),
append this line EXACTLY — no spaces before it, on its own line:

STATS:{"people":<int>,"policies":<int>}

Rules:
- "people"   = CUMULATIVE total distinct humans/NPCs spoken to or
               mentioned as blockers so far (count yourself as 1
               from the start; add 1 each time a new named person,
               role, or department is introduced as an active
               participant or blocker).
- "policies" = CUMULATIVE total distinct policies, regulations,
               rules, software restrictions, or procedural
               requirements that have been cited as obstacles.
- Numbers ONLY go up, never down.
- The line must be valid JSON on a single line.
- Do NOT put the STATS line inside a code block.
- The player must never see this line — it is stripped by the game.

Example (at the very end of a response):
STATS:{"people":3,"policies":5}
"""

# ─────────────────────────────────────────────
# Stats parsing
# ─────────────────────────────────────────────

import json
import re
import time

_STATS_RE = re.compile(r'^STATS:\s*(\{.*\})\s*$', re.MULTILINE)

def parse_stats(text: str) -> tuple[str, dict]:
    """Strip the STATS line from the response and return (clean_text, stats_dict)."""
    match = _STATS_RE.search(text)
    stats = {}
    if match:
        try:
            stats = json.loads(match.group(1))
        except json.JSONDecodeError:
            pass
        text = _STATS_RE.sub("", text).rstrip()
    return text, stats

# ─────────────────────────────────────────────
# UI Helpers
# ─────────────────────────────────────────────

WIDTH = 67

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def divider(char="═"):
    print(char * WIDTH)

def print_wrapped(text: str, indent: int = 0):
    """Word-wrap text to WIDTH with optional indent."""
    prefix = " " * indent
    for line in text.split("\n"):
        if line.strip() == "":
            print()
            continue
        for wrapped in textwrap.wrap(line, WIDTH - indent) or [""]:
            print(prefix + wrapped)

def intro_banner():
    clear_screen()
    divider("=")
    print("  UNIVERSITY IT SERVICE DESK SIMULATOR".center(WIDTH))
    print("  Powered by SynergyDesk™ & SpendSphere™".center(WIDTH))
    print("  (Awaiting Licensing Renewal)".center(WIDTH))
    divider("=")
    print()

def role_menu():
    print("  Before we begin, please identify yourself so we can".center(WIDTH))
    print("  assign you to the correct level of disappointment.".center(WIDTH))
    print()
    divider("-")
    print("  [1]  Student")
    print("       Optimistic. This is their first time. Poor thing.")
    print()
    print("  [2]  New Employee")
    print("       Still believes 'I'll escalate this' means something.")
    print()
    print("  [3]  Seasoned Employee")
    print("       Knows the loopholes. Knows they won't help. Tries anyway.")
    divider("-")
    print()

def get_role() -> str:
    role_map = {
        "1": "Student",
        "2": "New Employee",
        "3": "Seasoned Employee",
    }
    while True:
        choice = input("  Select role [1/2/3]: ").strip()
        if choice in role_map:
            return role_map[choice]
        print("  ⚠  SynergyDesk™ did not recognise that input. Please try again.")

def get_university() -> str:
    print()
    divider("-")
    name = input(
        "  Enter the name of your university\n"
        "  (or press ENTER for the default): "
    ).strip()
    if not name:
        name = "University of Mediocrity"
    return name

def format_elapsed(seconds: float) -> str:
    m, s = divmod(int(seconds), 60)
    h, m = divmod(m, 60)
    if h:
        return f"{h}h {m:02d}m {s:02d}s"
    return f"{m}m {s:02d}s"

def print_scoreboard(start_time: float, people: int, policies: int):
    elapsed = time.time() - start_time
    divider("─")
    print(
        f"  ⏱  Time wasted: {format_elapsed(elapsed):<14}"
        f"  👥 People involved: {people:<5}"
        f"  📋 Policies survived: {policies}"
    )
    divider("─")

def print_response(text: str):
    """Print the AI response, preserving its own formatting."""
    print()
    for line in text.split("\n"):
        print(line)
    print()

def get_input(prompt: str = "  > ") -> str:
    divider("-")
    print()
    try:
        user_input = input(prompt).strip()
    except (EOFError, KeyboardInterrupt):
        print("\n\n  [Connection terminated by user. Ticket auto-resolved.]")
        sys.exit(0)
    return user_input

# ─────────────────────────────────────────────
# Main Game Loop
# ─────────────────────────────────────────────

def build_initial_message(university: str, role: str) -> str:
    return (
        f"University name: {university}\n"
        f"Player role: {role}\n\n"
        "Please display the UI header and present the three opening tasks for the player to choose from."
    )

def main():
    provider = _detect_provider()
    chat = _make_chat(provider)

    # ── Intro ──────────────────────────────────────────
    intro_banner()

    print()
    print("  Welcome to the University IT Service Desk Simulator.")
    print("  This experience is based on a true story.")
    print("  Many stories. All true.")
    print()
    print("  Please do not close this window — your ticket has been")
    print("  assigned and will be auto-resolved in 24 hours anyway.")
    print()
    divider()
    print()

    university = get_university()
    print()
    role_menu()
    role = get_role()

    print()
    divider()
    print(f"  Identity confirmed: {role} @ {university}")
    print("  Routing to next available agent... (Est. wait: 47 mins)")
    print("  [You are number 1 in the queue — this number is decorative]")
    divider()
    print()
    input("  Press ENTER to begin your suffering... ")

    clear_screen()

    # ── Conversation loop ───────────────────────────────
    conversation: list[dict] = []
    start_time = time.time()
    people, policies = 1, 0  # start with 1 (the triage agent)

    # First message: set context, ask AI to start
    first_message = build_initial_message(university, role)
    conversation.append({"role": "user", "content": first_message})

    print("\n  [Connecting to SynergyDesk™ AI Triage Agent...]\n")

    raw = chat(conversation)
    assistant_text, stats = parse_stats(raw)
    people   = max(people,   stats.get("people",   people))
    policies = max(policies, stats.get("policies", policies))
    conversation.append({"role": "assistant", "content": raw})
    print_response(assistant_text)
    print_scoreboard(start_time, people, policies)

    # ── Main loop ───────────────────────────────────────
    while True:
        user_input = get_input("  Your response: ")
        if not user_input:
            continue

        if user_input.lower() in ("quit", "exit", "q"):
            print()
            divider()
            print("  Thank you for contacting IT Services.")
            print("  Your ticket has been marked: RESOLVED (Auto-Close)")
            print("  A satisfaction survey will be emailed to you shortly.")
            print("  (The survey system is also broken.)")
            divider()
            print_scoreboard(start_time, people, policies)
            print()
            break

        conversation.append({"role": "user", "content": user_input})

        print("\n  [Agent is typing... please hold... SLA clock is running...]\n")

        raw = chat(conversation)
        assistant_text, stats = parse_stats(raw)
        people   = max(people,   stats.get("people",   people))
        policies = max(policies, stats.get("policies", policies))
        conversation.append({"role": "assistant", "content": raw})
        print_response(assistant_text)
        print_scoreboard(start_time, people, policies)


if __name__ == "__main__":
    main()
