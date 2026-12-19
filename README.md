<div align="center">

<img src="docs/pics/hero.jpg" alt="Eclyra, autonomous AI penetration testing" width="100%" />

# Eclyra

### Open-source autonomous AI penetration testing on your own infrastructure

[![Code: AGPL-3.0](https://img.shields.io/badge/code-AGPL--3.0-0A2472)](LICENSE) [![Runs on: local LLM](https://img.shields.io/badge/runs%20on-local%20LLM-2667FF)](#quick-start) [![Docs](https://img.shields.io/badge/docs-docs.eclyra.dev-2667FF)](https://docs.eclyra.dev) [![Demo](https://img.shields.io/badge/demo-demo.eclyra.dev-2667FF)](https://demo.eclyra.dev) [![Website](https://img.shields.io/badge/site-eclyra.dev-0A2472)](https://eclyra.dev) [![$ECLYRA CA](https://img.shields.io/badge/%24ECLYRA%20CA-coming%20soon-2667FF)](https://eclyra.dev/token)

[**Website**](https://eclyra.dev) · [**Quick Start**](#quick-start) · [**Docs**](https://docs.eclyra.dev) · [**Demo**](https://demo.eclyra.dev) · [**Full Documentation**](docs/full.md)

</div>

**Point Eclyra at a target you are authorized to test and it runs the whole assessment on its own**, then documents every finding with the exact command and raw output.

- **Open source.** AGPLv3 and self-hosted. Every agent's methodology is plain Markdown you can read, diff and fork.
- **Evidence with every finding.** Each vulnerability ships with the exact command and raw output. Exploitation is reported by the agents, so have an analyst confirm severity before you act.
- **Local LLM and Privacy Gateway.** Real IPs, hosts and credentials are tokenized locally, so the model reasons on placeholders.
- **Attack paths.** Agents declare what enabled what, and the server keeps each link as a hypothesis (**Possible Attack Path**) unless its own records support it. [How it works](docs/full.md#id-attack-paths--declared-evidence-backed-possible)

> [!WARNING]
> Only test systems you own or have explicit written permission to test.

---

## Quick Start

```bash
git clone https://github.com/ECLYRA/ECLYRA.git
cd Eclyra
./install.sh
```

`install.sh` configures your LLM provider interactively (no need to edit `docker-compose.yml`) and builds the full stack:

```bash
./install.sh           # skip form if .opencode.env already configured
./install.sh --init    # force reconfiguration (cloud or local model)
./install.sh --help    # show usage
```

Supports **cloud providers** (Anthropic, OpenAI, OpenRouter…), **local models** (Ollama, llama.cpp, any OpenAI-compatible URL) and **Azure AI Foundry / Azure OpenAI** in native mode ([configuration](docs/full.md#ii3c-role-of-the-variables); which models finish a campaign: [Compatible Models & Hardware](docs/full.md#ii3d-compatible-models--hardware)).

> **Re-running `install.sh` on an existing install** lists what the rebuild would delete (custom or modified agents included), asks `Continue? [y/N]` (default No), and on yes moves `data`, `eclyra-settings` and `workflows` to timestamped `*.backup-<date>` folders instead of deleting them. Unattended: `./install.sh --yes` or `ECLYRA_ASSUME_YES=1`. [Details](docs/full.md#re-running-installsh-on-an-existing-install).

Then run your first assessment and watch it live (`--log` streams the session's commands while they run):

```bash
./eclyra.sh "TARGET: example.com"
./eclyra.sh --log <session_id>
```

**Prerequisites:** Docker & Docker Compose, and an LLM API key (or a local model). GPU setup, environment variables and the full flags reference live in the [Full Documentation](docs/full.md).

### Updating, resuming a session, rolling back

```bash
./eclyra.sh -s <session_id>                 # resume a session (the id OpenCode prints as "Continue opencode -s ...")
git pull && docker compose up -d --build      # update (not ./install.sh, which rebuilds from scratch)
```

Before an update, finish or close the campaigns still open and tag the images in service: a rollback
pins those tags in `docker-compose.yml`. Step-by-step commands, including how to find the session of a campaign and
how to put `./workflows` back for the previous image: [Updating, resuming a session and rolling back](docs/full.md#ii12-updating-resuming-a-session-and-rolling-back).

---

## What it looks like

<table>
<tr>
<td width="50%" valign="top"><img src="docs/pics/enumeration.png" alt="Recon and environment model summary in the terminal" /><p align="center"><b>Recon and environment model</b></p></td>
<td width="50%" valign="top"><img src="docs/pics/matrix.png" alt="Signal detection matrix mapping detected technologies to agents" /><p align="center"><b>Signal to agent dispatch</b></p></td>
</tr>
</table>

---

## Feature grid

| | |
|---|---|
| 🧠 **50 specialist agents** | One agentic system reasons, plans and dispatches specialist agents across every surface it discovers. |
| 🌐 **Every surface** | Web, APIs, Active Directory, Kubernetes, cloud (AWS, Azure, GCP), CI/CD, databases, IoT firmware and AI/LLM endpoints, chained end to end. |
| 🔒 **Privacy Gateway** | Reversible local tokenization turns real IPs, hosts, URLs and credentials into deterministic placeholders, rehydrated only locally at the moment a tool runs. |
| 🏠 **Local model** | Run the whole assessment on a local LLM (Ollama, llama.cpp) so your infrastructure values stay on your own perimeter. |
| 🧾 **Evidence, not scores** | Every finding ships with the exact command and raw output. |
| 🛡️ **Security by design** | The AI never runs a command directly, every action flows through a controlled, logged MCP interface. |
| 🤖 **Pentests your AI too** | A dedicated LLM agent probes AI/LLM inference endpoints for the OWASP LLM Top 10 with garak-backed probes. |
| ♾️ **CI/CD native** | Trigger a pentest in the pipeline and get findings back as artifacts. |
| 🔌 **MCP** | Orchestrate 140+ offensive tools over MCP. |

Built for **security teams**, **DevSecOps engineers**, **red teamers** and **ethical hacking** professionals.

---

## Terminal Explorer, attack paths and reports (Community)

- **Terminal Explorer.** Type `/explore` in the Eclyra console (or press `<leader>d`) for a read-only view of projects, campaigns, findings, the Prioritized Treatment Plan, the framework assessment, attack paths and reports. It reads the local store, makes no model call and masks evidence before display. [Docs](docs/full.md#ib-terminal-explorer--executive-views-in-the-console)
- **Attack paths (architecture D).** Agents may *declare* that one finding enabled another; the server validates each declaration and labels a path by its weakest link: **Evidence-Backed** only when every step is supported by the server's own records, otherwise **Possible**. Community has no observation layer, so every path it shows is a **Possible Attack Path** (declared by an agent or inferred from the topology), a lead and never a proof. [Docs](docs/full.md#id-attack-paths--declared-evidence-backed-possible) · [Research](https://github.com/ECLYRA/eclyra-attack-paths-research)
- **Markdown reports.** Every campaign gets a local Markdown report (`eclyra-report/v2`): Cyber Score, coverage, treatment plan, framework assessment, attack paths, findings with their raw evidence, and limitations. The only model-written prose, the executive summary, is labelled « not verified by the server ». [Docs](docs/full.md#ic-executive-security--cyber-score-treatment-plan-frameworks)
- **Privacy: prompt tokenization.** The console plugin `conf/plugins/eclyra-privacy.ts` replaces real values in each message you type with the same placeholders the Privacy Gateway uses for tool calls and outputs, before the model sees it, and fails closed. Only values its detectors recognise are replaced. [Docs](docs/full.md#ia-privacy-gateway--reversible-local-tokenization)

---

## How It Works

Eclyra operates as a strategic **AI security agent** orchestrator aligned with ISO 27001, NIST SP 800-115, and MITRE ATT&CK methodologies.

When you provide a target, the platform automatically:

1. 🔍 **Discovers** the target environment (ports, services, protocols)
2. 🧠 **Fingerprints** the technology stack (frameworks, CMS, APIs)
3. 🎯 **Models** the attack surface
4. 🚀 **Deploys** specialized sub-agents based on detected technologies
5. 🔬 **Executes** an **intelligent vulnerability scanning** loop with reactive adaptation
6. ✅ **Validates** findings with evidence (requests, payloads, responses)
7. 📝 **Generates** a structured audit report

### Sub-Agent Orchestration

Eclyra dynamically selects and dispatches specialized agents depending on the technologies discovered:

| Detected Technology | Agent Triggered |
|---|---|
| WordPress, Drupal, Joomla, Magento, PrestaShop, Moodle | CMS-specific agent |
| PHP, Node.js, Flask, ASP.NET, Spring Boot, Ruby on Rails, Go | Stack-specific agent |
| GraphQL | GraphQL agent |
| LLM / AI inference endpoint (OpenAI-compatible, Ollama, vLLM, TGI) | LLM agent |
| Active Directory | AD agent |
| Kubernetes | Kubernetes agent |
| AWS, Azure, GCP | Cloud-provider agent |
| Entra ID (Microsoft identity) | Identity agent |
| GitHub, GitLab, Jenkins | SCM & CI/CD agent |
| Terraform, Ansible | Infrastructure-as-Code agent |
| Docker, container registries | Container agent |
| HashiCorp Vault | Secrets agent |
| PostgreSQL, MySQL, MSSQL, Oracle | Database agent |
| Redis, RabbitMQ, Kafka, MQTT | Messaging & cache agent |
| Firmware / IoT images | Firmware agent |
| Headless browser required | Headless browser agent |

Multiple agents can execute **in parallel** across hybrid architectures.

Planes that require credentials to be meaningful (cloud accounts, CI/CD, secret stores, databases, Active Directory, Kubernetes) are **never dispatched on inference**. They fire only when a concrete artifact is found (a key, a token, a reachable metadata endpoint) or when you authorize them explicitly, and are otherwise flagged in the report.

The orchestrator dispatches its specialists natively, through opencode's `task` tool: it picks from the list of installed agents (name and description), and each specialist runs with its own playbook.

**Custom agents.** The shipped agents always come from the image, so an update always brings their new version. Put your own agents in `eclyra-settings/agents/`: a new file adds an agent; a file named like a shipped one (for example `aws.md`) replaces it. To customise a shipped agent, copy it there and edit it:

```bash
docker compose exec opencode cat /opt/eclyra/default-agents/aws.md > eclyra-settings/agents/aws.md
docker compose restart opencode
```

Upgrading an older install: at the first start, `eclyra-settings/agents` is backed up to `eclyra-settings/agents-backup-<date>/`, unmodified copies of shipped agents are removed from it, and your modified files are kept and listed in the start log. An old `docker-compose.yml` that still mounts the agents folder keeps working with a warning: run `git pull`, then `docker compose up -d`.

> **Note:** For the complete list of agents, their structure, lifecycle, and how to create custom agents, see [Full Documentation, AI Agents](docs/full.md#v-ai-agents).

### Architecture Overview

```
User ──> EclyraCLI ──> OpenCode (AI Brain) ──> MCP (Security Gatekeeper) ──> Docker Toolbox (Real Tools)
```

```mermaid
sequenceDiagram
  participant U as User
  participant O as OpenCode
  participant A as AI Agent
  participant M as MCP Eclyra
  participant T as Docker Toolbox

  U->>O: User prompt
  O->>A: Delegate task
  A->>M: MCP function call
  M->>T: Execute real tool
  T-->>M: Results
  M-->>A: Structured output
  A-->>O: Next decision
  O-->>U: Summary / result
```

The AI reasons and plans. The MCP controls what can be executed. The Toolbox runs isolated tools inside Docker. **The AI never directly touches the system**, this is **security by design**.

> **Note:** For the full architecture breakdown (deployment diagrams, network flows, security boundaries), see [Full Documentation, Architecture](docs/full.md#iv-architecture).

---

## Scope Definition

Eclyra supports flexible scope definition directly from the command line.

**Quick pentest (zero config):**

```bash
./eclyra.sh "TARGET: http://172.19.0.3:3000"
```

**Bug bounty mode (flags activate automatically):**

```bash
./eclyra.sh "TARGET: http://172.19.0.3:3000 PROGRAM=\"Juice Shop\" FOCUS=sqli,xss,idor NOISE=moderate FORMAT=h1"
```

Key flags include `FOCUS`, `EXCLUDE`, `CREDS`, `TOKEN`, `NOISE`, `SEVERITY`, `FORMAT`, and more, all interpreted naturally by the AI.

> **Note:** For the complete flags reference, asset types, EXCLUDE/FOCUS free-form syntax, and advanced multi-target scoping, see [Full Documentation, Scope Definition](docs/full.md#ii7c-launch-eclyra-with-tui-console).

---

## Integrated Toolbox

Eclyra ships with a purpose-built Docker image containing **140+ security tools** compiled and optimized in a multi-stage build:

| Category | Tools (examples) |
|---|---|
| Port scanning | Naabu (discovery), nmap (targeted service probes) |
| Web scanning | Nuclei, ffuf, dirb, sqlmap, Arjun, wafw00f |
| Recon & crawling | Subfinder, Katana, Waybackurls, httpx |
| CMS | WPScan, CMSeeK, WhatWeb |
| Active Directory | NetExec, BloodHound, Impacket (30+ scripts) |
| Kubernetes | kubectl, Kubescape, Kubeletctl, kube-bench, rbac-police |
| Cloud CLIs | aws, az, gcloud, gsutil, bq |
| Databases & cache | psql, mysql, redis-cli, sqlite3 |
| Firmware / IoT | binwalk, unsquashfs, sasquatch, firmwalker |
| Cracking | hashcat, john, 7z2john |
| Network | Hydra, curl, dig, SNMP tools |
| Browser | Lightpanda (headless) |

All tools are directly accessible, no path configuration needed.

> **Note:** For the complete tools list with installation details and how to add new tools, see [Full Documentation, Toolbox](docs/full.md#vi-toolbox).

---

## Documentation Guide

Eclyra's [Full Documentation](docs/full.md) covers everything you need to operate the platform. Here is a quick reference to the most important sections:

| Topic | What You'll Find | Link |
|---|---|---|
| **GPU & Driver Setup** | NVIDIA troubleshooting for Docker, WSL, and native Linux | [GPU Guide](docs/full.md#ii2--eclyra--gpu-troubleshooting-guide-official) |
| **Environment Variables** | LLM provider configuration, API keys, model selection | [Environment Config](docs/full.md#ii3-configuration-of-environment-variables) |
| **Startup & Build** | install.sh behavior, docker compose build, stack management | [Build & Launch](docs/full.md#ii6-build-and-launch-eclyra) |
| **Update & Rollback** | Open campaigns before an update, resuming a session (`-s`), pinning the previous images | [Update & Rollback](docs/full.md#ii12-updating-resuming-a-session-and-rolling-back) |
| **Scope & Flags** | TARGET syntax, bug bounty mode, FOCUS/EXCLUDE, credentials | [Scope Definition](docs/full.md#ii7c-launch-eclyra-with-tui-console) |
| **Assessment Workflow** | Step-by-step: discovery, fingerprinting, agents, reporting | [Assessment Engine](docs/full.md#ii7d-how-to-use-the-eclyra-assessment-engine) |
| **Real-Time Session Logs** | Monitor commands executed by the MCP server live | [Session Logs](docs/full.md#ii7e-step-1--start-an-assessment) |
| **AI Agents** | Agent structure, lifecycle, how to create or modify agents | [AI Agents](docs/full.md#v-ai-agents) |
| **Architecture** | Deployment diagrams, security boundaries, execution flow | [Architecture](docs/full.md#iv-architecture) |
| **Toolbox** | Complete tool list, adding tools, Docker image internals | [Toolbox](docs/full.md#vi-toolbox) |
| **MCP Workflows** | Workflow structure, creating custom workflows, best practices | [MCP Workflows](docs/full.md#vii-mcp-workflows) |
| **Available Tools List** | Full table of 142 security tools with paths and sources | [Tools List](docs/full.md#vi10-toolbox-list) |
| **Privacy Gateway** | Reversible local tokenization of tool calls, outputs and the prompt you type | [Privacy](docs/full.md#ia-privacy-gateway--reversible-local-tokenization) |
| **Terminal Explorer** | `/explore` keys and views, the same data as JSON from a shell | [Terminal Explorer](docs/full.md#ib-terminal-explorer--executive-views-in-the-console) |
| **Executive security** | Cyber Score, Prioritized Treatment Plan, framework assessment, report sections | [Executive security](docs/full.md#ic-executive-security--cyber-score-treatment-plan-frameworks) |
| **Attack paths** | Declared, Evidence-Backed and Possible paths, and their limits | [Attack paths](docs/full.md#id-attack-paths--declared-evidence-backed-possible) |
| **Training Labs** | Recommended vulnerable labs to train Eclyra | [Pentester Labs](docs/full.md#vi11-bonus-pentester-lab-to-train-eclyra) |

---

## Use Cases

Eclyra is designed as a versatile **security testing platform** for:

- 🔒 **Security teams**, run continuous **automated penetration testing** across your infrastructure
- ⚙️ **DevSecOps pipelines**, integrate **AI-driven security research** into CI/CD workflows
- 🎯 **Bug bounty hunters**, accelerate **ethical hacking** with autonomous target analysis
- 🔬 **Security researchers**, explore attack surfaces with an **AI cybersecurity platform** that adapts in real time
- 🎓 **Training & education**, learn offensive security with guided, reproducible assessments

---

## Example Prompts

```bash
# Web application pentest
./eclyra.sh "TARGET: http://172.19.0.3:3000"

# Active Directory assessment
./eclyra.sh "TARGET: 192.168.1.10"

# Bug bounty with specific focus
./eclyra.sh "TARGET: https://app.example.com PROGRAM=\"Example BB\" FOCUS=sqli,rce,ssrf EXCLUDE=H1 FORMAT=h1"
```

> **Note:** For more prompt examples including DVGA, Juice Shop, and headless browser scenarios, see [Full Documentation, Prompt Examples](docs/full.md#iii-uses).

---

## Contributing

Eclyra is open source and welcomes contributions. Whether you want to add new agents, integrate tools, create workflows, or improve documentation, see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

---

## License

Eclyra Community is licensed under the **GNU Affero General Public License v3.0** (AGPL-3.0-only). See [LICENSE](LICENSE). Parts of the code are under the [GNU GPL v3.0](LICENSES/GPL-3.0.txt).
