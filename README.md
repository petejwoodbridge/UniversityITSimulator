# University IT Service Desk Simulator 🎫

> *"Your ticket has been received. Your ticket has been assigned. Your ticket has been escalated. Your ticket has been auto-resolved due to inactivity. Please re-submit your ticket."*

A text-based survival simulator powered by AI, in which you attempt to accomplish one (1) simple administrative task at a university. You will fail. You will be redirected. You will be transferred to Procurement, who are at lunch. You will eventually either find a loophole, weaponise bureaucratic belligerence, or close the window and take the electric shock again.

**This game is a love letter to everyone who has ever lost a week of their life trying to claim back £4.20.**

---

![A screenshot of the simulator in action. A seasoned employee has asked to identify the retired manager haunting their approval chain. The response is not encouraging.](docs/screenshot.png)

*Actual gameplay. Professor Hartley retired in 2019. Their account remains Active. No one knows why. No one will fix it.*

---

## What Is This?

You play as a Student, a New Employee, or a Seasoned Employee (dead behind the eyes, weaponises policy, has stopped believing in managers) at a fictional university. You are given one of three excruciatingly mundane tasks to complete — things like:

- Submitting a £4.20 expense claim for a train you had to take because the mandatory seminar was "technically optional"
- Requesting access to the S: drive, which now lives in SharePoint, except the SharePoint link is also broken
- Ordering a replacement mouse after the current one gave you a mild electric shock. Twice.

Then the game begins. And nothing works. And everyone is sorry. And there are so many forms.

The IT service desk agent is not evil. They are exhausted. They are a cog in a machine designed by consultants who have never set foot in a university, maintained by a vendor whose own support portal is currently down, running on software that only accepts .TIFF files and crashes if your surname contains a hyphen.

You will be redirected to Finance (passive-aggressive, mentions "the migration" constantly). Finance will redirect you to Estates (confused about why IT sent you to them, also confused generally). Estates will raise a ticket in RiskWarden, which sends approval emails to a shared mailbox that no one monitors. HR will send you a 47-page PDF and a calendar invite for a meeting in six weeks. Procurement is at lunch.

**You can win.** But it requires either finding a genuine loophole, escalating with such sustained bureaucratic fury that someone with actual power caves just to make it stop, or discovering the one human in the system who, in a whisper, will tell you how to submit it as a "loan return" to skip the procurement chain. Don't tell anyone they said that.

---

## The Score

Every turn, you see three live counters of your suffering:

| Counter | What it tracks |
|---|---|
| ⏱ **Time wasted** | Wall-clock time since you made the mistake of opening a ticket |
| 👥 **People involved** | Cumulative headcount of every human, ghost, and department dragged into this |
| 📋 **Policies survived** | Every regulation, restriction, software limitation, or procedural requirement cited against you |

Numbers only ever go up.

---

## The Software

The game references the university's enterprise software ecosystem, which cost several million pounds and does not work:

| System | What it was supposed to do | What it actually does |
|---|---|---|
| **EduCore 365** | "Fully integrated student and staff lifecycle management" | Fully integrated with nothing |
| **SpendSphere™** | Expense and procurement portal | Crashes if your surname has a hyphen. Read-only until licence is renewed. Finance uses SpendSphere to raise the purchase order to renew SpendSphere. |
| **SynergyDesk™** | IT ticketing and triage | Silently discards attachments. Auto-resolves tickets after 24 hours of inactivity, including while you are actively talking to it. |
| **ProcureMate** | Purchase order management | Requires Internet Explorer 11 |
| **AssetTrackr** | Hardware inventory | Lists every asset twice. One entry always says MISSING. |
| **RiskWarden** | Risk and compliance approvals | Sends approval emails to a shared mailbox. Nobody monitors it. |
| **LearnPath Pro** | Mandatory eLearning | Down. Has been down since last Tuesday. |
| **PeopleHub** | HR system | Contains Professor Hartley. He retired in 2019. |

---

## Getting Started

### Requirements

- Python 3.11+
- An OpenAI API key (defaults to `gpt-4o-mini` — cheap to run) **or** an Anthropic API key
- The capacity to emotionally handle what is about to happen to you

### Install

```bash
git clone https://github.com/yourusername/UniversityITSimulator.git
cd UniversityITSimulator
pip install -r requirements.txt
```

### Configure your API key

Create a `.env` file in the project root:

```
OPENAI_API_KEY=your-key-here
```

Or for Anthropic (fallback):

```
ANTHROPIC_API_KEY=your-key-here
```

If both are set, OpenAI is used. If neither is set, you will receive an error message that is significantly more helpful than anything you will encounter inside the game.

### Run

```bash
python game.py
```

Or on Windows, double-click `play.bat`.

You will be asked for the name of your university. If you do not provide one, it defaults to the University of Mediocrity, which is accurate for most cases.

---

## How to Win

The game does not end until one of the following occurs:

1. **You find a loophole.** Read the policies carefully. There is always a gap. The consultants who wrote them also didn't understand the software.

2. **You escalate hard enough.** Sustained, polite, documented, relentless escalation will eventually cause someone with actual authority to approve the thing just to make you stop. This is a real technique. It works in real life too.

3. **You find The Person.** Every university IT ecosystem contains exactly one human who knows how all of it actually works. They are not in any org chart. They have been there for twenty-three years. They will help you, but only in a whisper, and only if you ask the right way.

4. **You type `quit`.** Your ticket is marked RESOLVED (Auto-Close). A satisfaction survey is sent to your email. The survey system is also broken.

---

## Roles

| Role | Vibe | Starting assumption |
|---|---|---|
| **Student** | Optimistic. This is their first encounter with institutional IT. Poor thing. | "Surely someone can just... fix it?" |
| **New Employee** | Eager. Polite. Still believes "I'll escalate this" means something. | "There must be a process." |
| **Seasoned Employee** | Dead behind the eyes. Knows every loophole. Knows they won't work. Tries anyway. | "Right. Who's the ghost approver this time." |

---

## Planned Updates

- [ ] **Email Mode** — play entirely through your real inbox. Each email is a turn. Works on any device, any email client, screen readers included. The IT service desk replies to your actual email address, which is deeply unsettling. *(See `docs/email-mode-plan.md` when it exists.)*

---

## Contributing

If you work in university IT and want to contribute scenarios, you are welcome here. You have earned it. You have suffered enough to have opinions.

If you work for a vendor who supplied software to a university, this is satire and we wish you well.

---

## Tech Stack

- Python 3.11
- OpenAI API (`gpt-4o-mini` by default) / Anthropic API (fallback)
- `python-dotenv` for key management
- Standard library only for the UI (`textwrap`, `time`, `re`, `json`)
- Suffering (not a dependency, but it helps to have some prior experience)

---

## Licence

MIT. Do whatever you want with it. Just don't try to submit the licence agreement as an expense claim. You'll be in there for weeks.

---

*Built by someone who once spent eleven working days trying to get access to a shared drive that turned out to be called something different in SharePoint. The drive contained one Excel file. The Excel file was empty.*
