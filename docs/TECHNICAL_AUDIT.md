# Bedrock technical audit

12 December 2026 · Working tree at `d6fba4c` including pending P0/P1 changes · [Remediation checklist](TECHNICAL_ROADMAP.md)

## Decision

**Hold production sign-off.** The standard static build fails and a configuration accepted by the app can acknowledge an enquiry without delivering it. The repository also lacks a reproducible installation and evidence of secure production settings. These are local findings. No live service was tested.

Keep the single Django application. Resolve delivery, deployment and content ownership before considering structural changes. The product brief prioritizes simplicity and explicitly excludes CRM, customer accounts and automated quotations (docs/PRD.md:19-22,103-114,137-145).

## Evidence and authority

The PRD defines acceptance (docs/PRD.md:61-101,116-126). The design system governs UI implementation (docs/DESIGN_SYSTEM.md:32,175,189-216). The design audit is a pre-change baseline (docs/DESIGN_AUDIT.md:3-7). The design roadmap records subsequent checks and the open review gate (docs/DESIGN_ROADMAP.md:27-29,45-52). Earlier About and wheel-scroll defects were addressed in this working tree.

No standalone architecture skill was available. The architecture review used the documents and source directly, alongside Bugbot and security reviews. The six empty guidance files have no line numbers. No unwritten layering or deployment convention is treated as mandatory.

| Local check | Result |
|---|---|
| Python 3.14.4, Django 6.1.3, SQLite | Observed environment, no declared support matrix |
| `python -B manage.py test` | 6 passed in an isolated database. No coverage percentage measured. |
| `python -B manage.py makemigrations --check --dry-run` and `migrate --plan` | No drift or pending local operations |
| Django test client with CaptureQueriesContext | GET /, /products/ and /projects/ each returned 200 with one query using current data |
| Synthetic POSTs with overridden mail settings | Console captured the message and returned success. Two identical in-memory POSTs returned 200 twice and produced two messages. No external mail. |
| `python -B manage.py check --deploy` | Five local warnings. Four remained with debug disabled and a temporary strong key. |
| `python -B manage.py collectstatic --dry-run --noinput` | ImproperlyConfigured, missing STATIC_ROOT |
| `python -B -m pip check` and `node --check core/static/js/main.js` | Installed dependencies consistent and JS parses. Neither checks known advisories. |

## Architecture and strengths

- Routing in core/urls.py:4-8 delegates to three function views. The base shell, showcase layout and shared entry partial keep list markup cohesive (core/templates/base.html:23-63, core/templates/showcase.html:1-16, core/templates/showcase_entry.html:1-20).
- The abstract entry model shares fields without another table or joins. Both lists have deterministic ordering with a primary-key tie breaker. Drafts are the default. The project date cutoff and home limit are applied in SQL (core/models.py:3-27, core/views.py:52-72). No observed N+1 problem warrants eager loading, caching or new indexes.
- Environment-backed secrets, debug defaulting off, host restrictions, CSRF, authentication, clickjacking middleware and password validators are present (bedrock/settings.py:49-60,75-83,119-132). The form includes CSRF, uses normal template escaping and limits subject choices and recipient (core/templates/home.html:118-149, core/views.py:80-102). No confirmed credential disclosure or production compromise.
- The wheel enhances existing service articles. Selection, keyboard focus, reduced motion and navigation are handled locally (core/static/js/main.js:64-172). Retain progressive enhancement, the existing palette and native browser APIs.

## Findings

High affects delivery, security or release acceptance. Medium affects correctness, maintainability or a bounded workflow. Low has limited immediate impact. Estimates include focused tests and exclude external approvals. S is up to half a day, M is half to two days, L is several days and needs scoping. IDs follow the roadmap. A confirmed defect has direct evidence, a potential risk depends on deployment, data or interaction. Architectural violations cite explicit project rules.

### Delivery, security and deployment

| ID | Classification | Severity / effort | Location | Evidence, recommendation and expected impact |
|---|---|---|---|---|
| T01 | Confirmed defect | High / S | bedrock/settings.py:156-167, .env.example:5-14, core/views.py:90-112 | An empty recipient leads to failure. Configuring only the recipient leaves console mail enabled. The synthetic message appeared on stdout while the page claimed receipt. Validate the production backend and recipient before serving traffic. Prevent lost leads and personal data in logs. |
| T02 | Confirmed defect | High / S | bedrock/settings.py:147-150, core/templates/base.html:19,63 | STATIC_URL alone cannot complete the standard collection step. Set a deployment destination and document who serves it. Verify public and admin assets with debug off. Prevent unstyled or unusable pages. |
| T03 | Potential risk | High / M | bedrock/settings.py:45-60,75-83, .env.example:1-3 | Local W018 flags debug. W004, W008, W012 and W016 concern HSTS, HTTPS redirect and secure session and CSRF cookies. Verify actual TLS termination and trusted proxy handling, secure cookies and enforce debug off. Enable HSTS only after HTTPS coverage is verified. Protect sessions without redirect loops. |
| T04 | Potential risk | Medium / S | bedrock/settings.py:108-113, .gitignore:1-10, tracked db.sqlite3 (binary) | The runtime database is versioned. Current auth user, session and admin log counts were zero. Future commits could expose records or overwrite state. Preserve local copies, untrack runtime data and confirm backup/restore before storing enquiries. |
| T05 | Potential risk | Medium / M | core/views.py:74-105, core/templates/home.html:125-147, bedrock/settings.py:156-167 | SMTP runs in the request with no configured timeout. Name and notes lack field-specific bounds. No request throttling is evident in the app. Set practical limits and timeout, verify upstream rate controls and safe logging. Reduce worker exhaustion and mail abuse. |
| T06 | Potential risk | Medium / S | core/views.py:106-112, core/static/js/main.js:180-194, core/tests.py:81-87 | Success renders the POST. Browser resubmission can repeat mail despite button disabling. Redirect to the contact anchor after success with one-time feedback. Keep failed input. This handles refresh, not all concurrent duplicates. |
| T07 | Technical debt | High / M | manage.py:7-18, bedrock/settings.py:1-10,65-73, repository root (manifest absent) | No tracked requirements or Python project manifest, runtime declaration or repeatable deployment command. Record tested dependencies and startup instructions. Prove a clean install and review advisories against that inventory. Avoid relying on the developer environment. |

### Application boundaries and data

| ID | Classification | Severity / effort | Location | Evidence, recommendation and expected impact |
|---|---|---|---|---|
| T08 | Confirmed defect | High / L | docs/PRD.md:73-77,123-124, core/models.py:3-27, core/admin.py:6-16, core/views.py:71-112 | PRD acceptance gap. Administrators cannot view requests. Only email is attempted. Agree on retention, access, deletion and retry semantics before storing personal data. A minimal admin-readable record or an approved PRD revision resolves the gap. |
| T09 | Confirmed defect | Medium / L | docs/PRD.md:36-44,65-77,128-135, core/urls.py:4-8, core/templates/home.html:18-82,103-149, core/templates/base.html:45-59, core/admin.py:6-16 | Missing acceptance items include distinct solutions content, client/testimonial capability, direct WhatsApp/email contact and editing services/business details in admin. About and quote anchors already cover their purposes. Confirm scope and obtain verified content before enabling missing functions. No fabricated social proof or assumed requirement for nine routes. |
| T10 | Technical debt | Medium / M | core/views.py:12-49,71-112, core/templates/home.html:118-149 | Home combines catalogue reads, field extraction, error selection, message composition and transport. Name or service errors overwrite an email error. Use one ordinary Django Form for validation, keeping field names/order. Extract a small mail function only if helpful. Keep the intentional category fallback and broader enquiry groups separate from the 12 services. |
| T11 | Potential risk | Medium / S | core/views.py:59-62, core/admin.py:14-16, core/tests.py:61-74 | A title prefix doubles as publication state. A rename can expose a published sample, while a genuine prefixed entry stays invisible. Confirm examples with the owner, unpublish those records and test renames before retiring the guard. Reduce surprises for editors. |
| T12 | Optional improvement | Low / S | core/models.py:18-27, core/views.py:52-72, core/templates/products.html:8-14, core/templates/projects.html:8-18 | Both full lists are unbounded. QuerySet truth testing materializes results but rendering reuses them. Measure at realistic volume and paginate only if slow. Check query plans before adding indexes. Keep the three-item home slice. |
| T13 | Potential risk | Medium / S | core/models.py:7-8, core/templates/showcase_entry.html:3-5, docs/DESIGN_SYSTEM.md:195 | URL and alt are independently optional. Meaningful images may have empty descriptions. Require meaningful text during editorial review or validation while allowing decorative images. Verify external HTTPS assets to avoid missing content and unnecessary third-party requests. |

### Frontend, regression protection and maintenance

| ID | Classification | Severity / effort | Location | Evidence, recommendation and expected impact |
|---|---|---|---|---|
| T14 | Architectural violation | Medium / M | docs/DESIGN_SYSTEM.md:32,206, core/static/css/style.css:1-24,811-833,924-953,1022-1040,1093-1111 | The system requires centralized colors including translucent stops and shadows. Component literals bypass those tokens. Reuse equivalent values and name repeated material roles without redesigning glass or adding a framework. Reduce cross-component drift. |
| T15 | Confirmed defect | Medium / S | docs/DESIGN_SYSTEM.md:202, core/static/css/style.css:924-953,996-1017,1149-1175 | Without backdrop filtering, the base header and panels retain translucent fills at 86% and 88%. The opaque override only targets reduced transparency. Use a solid default and enable glass when supported. This is a fallback mismatch, not a measured contrast failure. |
| T16 | Technical debt | Low / M | core/static/css/style.css:102-107,284-327,501-530,605-681,904-946,1113-1133 | Process and testimonial selectors have no current template consumers. Later equal-specificity header rules depend on order. Enhanced service selectors outrank simple overrides and two adjacent mobile blocks target the same class. Group by component and remove only verified unused selectors. Preserve hidden and reduced-motion safeguards at lines 78-80 and 488-492. |
| T17 | Potential risk | Medium / S | core/static/js/main.js:26-49, core/static/css/style.css:790-793,924-927, core/templates/home.html:89-96 | Sticky cards start at 16, 40 and 64px, inside the sticky header area. Text may be obscured with multiple projects. Current empty state cannot reproduce it. Test real or isolated test entries, account for header height in both pin and fit calculations if confirmed. |
| T18 | Technical debt | Medium / S | core/static/js/main.js:64-81,99-139,162-172, core/static/css/style.css:575-584,605-623, core/templates/home.html:18-82 | The wheel assumes nonempty articles with matching descendants. JS radius and CSS row counts separately encode the 48rem switch. An empty future admin list would break selection and interrupt later initialization. Keep server fallback, guard empty markup before making services dynamic and exercise the breakpoint. |
| T19 | Technical debt | Medium / M | core/tests.py:12-98, docs/DESIGN_ROADMAP.md:45-52 | Six tests cover visibility, category fallback, About markup and three mail paths. No persistent browser regression suite. Missing cases include CSRF enforcement, invalid service, missing recipient, zero sends, refresh, admin permissions and three-project limit. Add focused Django cases and a repeatable browser checklist before adding test infrastructure. |
| T20 | Technical debt | Medium / S | docs/PRD.md:7-12,101,128-135,155, docs/DESIGN_SYSTEM.md:42-48,155,187, core/static/css/style.css:449-455,975-977,998-1002,1136-1144 | The PRD lists brand and stack as pending despite a named brand and working Django app. ARCHITECTURE, DATABASE, SECURITY, TESTING, CODE_STYLE and AGENTS under docs are empty. The design table omits the desktop 32px hero exception and narrow 44px minimum. Header blur stays 20px despite the general 14px mobile note. Document decisions, exceptions and operating steps, leaving genuinely pending items open. |
| T21 | Technical debt | Low / S | .gitignore:1-10, core/static/images/ (binary assets), core/templates/home.html:7-8 | Twelve tracked bytecode files create interpreter-specific changes. Two unreferenced numbered poster variants total about 5.8 MiB on disk. Ignore and untrack generated files, confirm art-source ownership before moving variants outside served assets. These extra files are not homepage transfer bytes. |
| T22 | Optional improvement | Low / S | core/templates/home.html:7-8, core/templates/base.html:8-19,63 | The priority hero PNG is about 2.6 MiB. Font loading depends on Google and CSS/JS cache keys are manual. Compare a compressed responsive source against the artwork and measure loading before changing delivery. Page titles vary, but description and Open Graph title are shared. Consider route metadata when final copy exists. |

## Boundaries

This is a local source, configuration and regression review. No production infrastructure, external inbox, dependency advisory feed, cross-browser rendering or load test was inspected. Security warnings indicate configuration gaps, not demonstrated live vulnerabilities. Browser observations in the design roadmap are prior evidence. No application changes, database migrations or deployments were performed. See the [technical roadmap](TECHNICAL_ROADMAP.md) for sequencing.
