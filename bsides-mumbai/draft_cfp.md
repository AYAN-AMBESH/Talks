# Headline

**Splice: An Authorization-Enforced Intercepting Proxy Where Scope Is Policy, Not a Checkbox**

---

## Abstract (250 words)

I wanted to solve a fundamental problem in web application pentesting. When you are deep in an engagement, your proxy (Burp, ZAP, mitmproxy) is running, and a client asks: "Can you prove you never touched that out-of-scope host?"

Currently, our methodology relies on "advisory scope". You set a UI filter and hope you didn't accidentally forward a request.

**Core idea:** Advisory scope is a post-hoc claim and a compliance liability. Scope should be a strict architectural boundary, not a UI toggle.

I am sharing a tool I built called Splice. It is a MITM HTTP/HTTPS proxy built around one absolute constraint: out-of-scope hosts are unreachable.

**First Step:** Define your scope in an OPA/Rego policy file.
This file is version-controlled alongside your engagement artifacts. Every request is evaluated before a single upstream socket is dialed.

```text
Browser -> Splice (policy_eval) -> Target

```

If a request violates policy, it dies immediately. It produces a locally generated 403 and a cryptographically signed audit log. There is no "click to bypass." It is proof, not a promise.

**Next phase:** Rethinking the site map.
What do you think a flat HTTP history tab actually tells you about an attack surface? Not enough.

**Core idea:** A flat history cannot answer complex path questions. Splice turns the site map into a real graph database.
Endpoints, parameters, and findings become nodes and edges. You can run `db_shortest_path` to find the exact chain from an unauthenticated entry point to a sensitive sink.

To test for vulnerabilities, Splice uses hot-loadable, sandboxed Lua plugins for secret-hunting and missing-header detection. No JVM, no restart, no rebuild.

**Tool Chaining:**
The entire tool ships as one signed, cross-compiled binary with no runtime dependencies.

```text
Browser -> Splice -> Burp -> Target

```

You keep your existing methodology and workflow, but gain audit-grade scope enforcement for free. In this talk, I will walk through the architecture, the threat model, a live demo of the enforced-deny path, and the attack-path graph query.

---

## Talk Type

**Technical talk — 40 minutes + 10 min Q&A**

---

## Target Audience

Web application pentesters, red teamers, and anyone who has had to defend their Rules of Engagement compliance to a client or legal team.

**Prerequisite level:** Intermediate.
I assume you know how MITM proxies work (CONNECT tunneling, CA certificates). No prior knowledge of OPA/Rego or graph databases is required.

---

## Key Takeaways

**1. The Compliance Gap**
Why relying on "advisory scope" is a liability and what enforced scope looks like at the architecture level.

**2. Context Mapping with Graphs**
How a graph site-map changes the questions you can answer about an attack surface compared to a flat request history.

**3. The Plugin Contract**
How hot-loadable, sandboxed Lua checks give you the power of traditional extensions without the massive attack surface or Java overhead.

**4. Zero-Friction Methodology**
How to chain Splice with your existing tooling so adoption cost is near zero.

---

## Outline

| Time | Section |
| --- | --- |
| 0–5 min | **The compliance gap:** Advisory scope in Burp/ZAP and why clients care. |
| 5–15 min | **Architecture deep-dive:** The OPA policy engine, graph site-map, and Lua plugin runner. |
| 15–25 min | **Live demo:** The enforced deny path, audit logs, and running attack-path graph queries. |
| 25–35 min | **Chaining tools:** `Browser -> Splice -> Burp -> Target` topology. |
| 35–40 min | **Wrap-up:** Threat model, limitations, and what's next. |

---

## Speaker Bio

**Ayan Ambesh (whokilledtulpa)**
Security Researcher, NFSU Delhi

Made by someone who knows how to break into systems but still Googles CSS flexbox. I focus on offensive tooling, network security, and building better methodologies for web application penetration testing.