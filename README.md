<p align="center">
  <img src="assets/locksmith.png" width="220" height="220" alt="A fox locksmith examines the brass lock on a server cabinet">
</p>

<h1 align="center">Production Readiness Skill</h1>

<p align="center">
  <em>Dedicated to the people who build the first version and the people who keep it running.</em>
</p>

<p align="center">
  <strong>Can one customer open another customer’s record?</strong><br>
  Give Claude Code or Codex a playbook for secure builds, targeted fixes, and launch reviews backed by evidence.
</p>

<p align="center">
  <a href="#quick-start"><img src="https://img.shields.io/badge/works_with-2_agents-A63C0A?style=flat-square" alt="Works with 2 agents"></a>
  <a href="#quick-start"><img src="https://img.shields.io/badge/agent-Claude_Code-A63C0A?style=flat-square" alt="Claude Code install"></a>
  <a href="#quick-start"><img src="https://img.shields.io/badge/agent-Codex-A42232?style=flat-square" alt="Codex install"></a><br>
  <a href="skills/production-readiness/references/standards.md"><img src="https://img.shields.io/badge/baseline-OWASP_ASVS_5-A42232?style=flat-square" alt="OWASP ASVS 5 baseline"></a>
  <a href=".github/workflows/validate-skill.yml"><img src="https://img.shields.io/badge/validation-GitHub_Actions-354255?style=flat-square" alt="GitHub Actions validation workflow"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-9A480C?style=flat-square" alt="MIT license"></a>
  <a href="https://github.com/DARSHAN120806/production-readiness-skill/stargazers"><img src="https://img.shields.io/github/stars/DARSHAN120806/production-readiness-skill?style=flat-square&amp;color=A63C0A" alt="GitHub stars"></a>
</p>

<p align="center">
  <a href="#quick-start"><strong>Install the skill</strong></a> ·
  <a href="#what-it-checks">What it checks</a> ·
  <a href="#try-an-example">Try an example</a> ·
  <a href="#read-the-results">Read the results</a>
</p>

---

> [!TIP]
> Start with one feature. Ask the skill to review account settings, tenant isolation, or checkout before using it for a full launch review.

## Quick start

Clone the repository or [download the ZIP](https://github.com/DARSHAN120806/production-readiness-skill/archive/refs/heads/main.zip). Then copy the entire [`skills/production-readiness`](skills/production-readiness) folder into the project you want to work on.

```bash
git clone https://github.com/DARSHAN120806/production-readiness-skill.git
```

| Agent | Folder in your project | Invoke it explicitly |
| --- | --- | --- |
| Claude Code | `.claude/skills/production-readiness/` | `/production-readiness` |
| Codex | `.agents/skills/production-readiness/` | `$production-readiness` |

<details>
<summary>Show copy commands for Windows PowerShell</summary>

From your app's root, set the directory where you downloaded or cloned this repository, then run the lines for the agent you use.

```powershell
$skill = 'C:\path\to\this-repository\skills\production-readiness'

# Claude Code
New-Item -ItemType Directory -Force .claude/skills | Out-Null
Copy-Item -LiteralPath $skill -Destination .claude/skills -Recurse -Force

# Codex
New-Item -ItemType Directory -Force .agents/skills | Out-Null
Copy-Item -LiteralPath $skill -Destination .agents/skills -Recurse -Force
```

</details>

<details>
<summary>Show copy commands for macOS and Linux</summary>

From your app's root, set the directory where you downloaded or cloned this repository, then run the lines for the agent you use.

```bash
skill="/path/to/this-repository/skills/production-readiness"

# Claude Code
mkdir -p .claude/skills
cp -R "$skill" .claude/skills/

# Codex
mkdir -p .agents/skills
cp -R "$skill" .agents/skills/
```

</details>

Follow the invocation with a task, for example `Review account settings for access-control and privacy gaps. Give me a report.`

## What it checks

| Area | Examples |
| --- | --- |
| [Access control](skills/production-readiness/references/access-control.md) | Account recovery, sessions, record ownership, admin privileges, tenant isolation |
| [Web and API security](skills/production-readiness/references/web-and-api-security.md) | Input validation, injection, browser security, outbound requests, proxy configuration |
| [Abuse and rate limiting](skills/production-readiness/references/abuse-and-rate-limiting.md) | Per-account and per-IP limits, bots, duplicate orders, webhook retries |
| [Data and supply chain](skills/production-readiness/references/data-and-supply-chain.md) | Secrets, privacy, encryption, dependencies, CI permissions, deployment configuration |
| [Deployment and recovery](skills/production-readiness/references/deployment-and-recovery.md) | Alerts, capacity, backups, migrations, rollback, incident response |
| [Feature-specific checks](skills/production-readiness/references/feature-specific-checks.md) | Payments, uploads, AI, real-time services, support tools, public content |

## Try an example

<details>
<summary><strong>Can a customer open another customer’s record?</strong></summary>

> Review access to account profiles. Check that the server enforces record ownership for reads and writes, and verify that a denied write leaves the record unchanged.

The skill looks for the server-side permission check and verifies allowed and denied behavior with synthetic users. It also checks related list and export paths when they’re in scope. See the [maintainer scenario](evals/cross-tenant-access.md).

</details>

<details>
<summary><strong>Build a feature with secure defaults</strong></summary>

> Build the account settings page. Enforce ownership on each server-side action, validate editable fields, and verify access with local test users.

</details>

<details>
<summary><strong>Review an existing feature and fix scoped gaps</strong></summary>

> Review orders and billing for cross-account access and duplicate writes. Fix the issues you can verify in the checkout code and run the relevant tests.

</details>

<details>
<summary><strong>Review launch readiness</strong></summary>

> Review this app for a public launch. Prioritize release blockers and show which checks still need evidence from our hosting environment.

</details>

## Read the results

| Status | Meaning |
| --- | --- |
| ✅ **Verified** | Project evidence supports the control in the inspected scope. |
| ❌ **Failing** | The implementation or configuration has a confirmed gap. |
| ⚪ **Unverified** | Evidence is missing or the check could not be run in the available environment. |
| ➖ **Not applicable** | The project lacks the feature or condition that calls for the check. |

The [report template](skills/production-readiness/assets/readiness-report.md) records release blockers, changes made, verification scope, and remaining checks. For an account privacy review, evidence might show that the owner can update their profile and that a different account's denied request leaves the record unchanged.

## Repository layout

- [`skills/production-readiness/SKILL.md`](skills/production-readiness/SKILL.md) defines the workflow and tells the agent which references to read.
- [`references/`](skills/production-readiness/references) contains the detailed controls and standards.
- [`assets/`](skills/production-readiness/assets) contains the report template.
- [`evals/`](evals) contains maintainer scenarios for checking the skill's behavior.
- [`.github/workflows/`](.github/workflows) contains automated package validation.

The skill follows the [Agent Skills specification](https://agentskills.io/specification). Its [standards reference](skills/production-readiness/references/standards.md) maps coverage to OWASP, NIST, and Google SRE.

Released under the [MIT License](LICENSE), which is also included in the installable skill folder.

If the skill helps you catch a bug or prepare a release, [star the repository on GitHub](https://github.com/DARSHAN120806/production-readiness-skill) so other builders can find it.
