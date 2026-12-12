# Technical remediation roadmap

12 December 2026 | [Evidence, severity, effort and impact](TECHNICAL_AUDIT.md)

Only T01, T02 and T07 were authorized for this pass. See the [installation and deployment instructions](../README.md). The separate [design review gate](DESIGN_ROADMAP.md#review-gate) remains open. No approval for P2 or P3 is implied. Each checkbox is independently reviewable. Include tests with the relevant fix.

## 1. Establish a reproducible release baseline

- [x] **T07** Record supported Python and tested Django dependencies. Demonstrate a clean install, advisory review, system checks and six baseline tests in a disposable environment.
- [ ] **T04** Preserve a backup before untracking SQLite. Verify a fresh database migrates and a separate backup restores. Confirm no runtime data appears in Git status.
- [x] **T02** Configure a separate collection directory. Test dry-run, actual collection and debug-off local asset serving.
- [ ] **T02 staging** Publish the collected directory and verify the hero, CSS, JS and admin assets at the deployment URL.
- [ ] **T03** Confirm allowed hosts, secret provisioning and proxy ownership. Verify TLS redirects without loops, secure cookies and the HSTS rollout decision. Run deploy checks in staging and document any equivalent edge controls.
- [x] **T01** Reject invalid enquiry mail configuration at deployment check and submission. Test missing recipient, console backend, zero deliveries and successful local SMTP handoff.
- [ ] **T01 staging** Confirm a controlled message reaches an approved inbox and personal data stays out of logs.

### Review gate | 12 December 2026

Stop for review here. No other findings were implemented. The original audit remains a baseline.

| Finding | Local verification |
|---|---|
| T07 | A disposable CPython 3.14.4 environment passed six baseline tests. PyPI release metadata reported seven advisories for Django 6.1.3 fixed in 6.1.4. A second clean Linux environment installed the final requirements. pip check, Django checks, migrations and all nine tests passed. The PyPI release records for Django 6.1.4, asgiref 3.13.0, sqlparse 0.6.1 and tzdata 2026.1 listed no advisories at review time. Windows installation was not tested. |
| T02 | Dry-run and real collection each reported 135 files in an isolated copy. With debug off, a temporary local static server returned HTTP 200 with matching contents for all four paths listed in the README. No hosting configuration was deployed. |
| T01 | Missing host, sender and recipient produced core.E002, E005 and E006. Valid loopback settings cleared the mail errors. A local SMTP receiver accepted one synthetic enquiry with the expected recipient and contents. Regression tests cover non-delivery backends, incomplete settings, zero delivery, transport failure and success. No outside email was sent. |

Deployment checks still report security.W004, W008, W012 and W016 with debug off. These remain under T03. Local results do not certify staging or production.

**Exit condition.** A clean environment can start, serve assets and deliver a test enquiry securely. Do not certify production from local tests alone.

## 2. Protect the enquiry flow

- [ ] **T10** Move field validation to a Django Form without changing field names, order, labels or preserved input. Test simultaneous errors.
- [ ] **T05** Add realistic field bounds and transport timeout. Confirm rate limits at the appropriate layer. Exercise timeout, retry and invalid-service paths with isolated mail.
- [ ] **T06** Redirect after successful POST. Verify confirmation at the contact anchor, one mail after refreshing the resulting GET, and a populated form on failure.
- [ ] **T19** Extend regression tests for CSRF, publication cutoff, home limit, mail configuration and permissions. Record a browser smoke path covering menu, wheel, quote pending state, recovery, reduced preferences and narrow screens.

**Exit condition.** Normal submission, refresh and failed delivery have separate predictable outcomes. No new queue or frontend framework is needed for these checks.

## 3. Resolve product acceptance before launch

Start owner decisions during phase 1. Treat missing requirements as open until implemented or formally deferred in the versioned PRD.

- [ ] **T08** Decide whether enquiries must be retained in admin. If retained, define minimum fields, authorization, deletion, backup and notification-failure semantics first. Test staff permissions and recovery.
- [ ] **T09** Map PRD sections 4 and 6 to routes, sections and admin actions. Obtain verified business details and content. Agree on outstanding solutions, client, testimonial and contact scope. Keep sample content unpublished.
- [ ] **T11** Review sample records with the owner. Verify drafts stay hidden after renaming and published completed work remains visible before changing the prefix guard.
- [ ] **T13** Check meaningful and decorative image examples, descriptive alternatives and HTTPS availability.
- [ ] **T20** Document the actual Django boundaries, database lifecycle, deployment checks and test commands. Reconcile recorded design exceptions and update PRD decisions with version history.

**Exit condition.** Recheck docs/PRD.md lines 116-126 against the release candidate. Record explicit decisions for unresolved requirements.

## 4. Frontend maintenance after review

Keep the warm desert palette, glass hierarchy and service wheel. Coordinate any overlapping visual work with the outstanding design review.

- [ ] **T15** Verify solid fallback with filtering unavailable and reduced transparency active. Confirm regular glass rendering remains unchanged.
- [ ] **T17** Test two and three entries with different heights and short viewports. Adjust offsets only if needed. Verify all headings remain readable.
- [ ] **T18** Test empty, single and full service lists before dynamic publishing. Check direct links, arrow keys, normal scrolling and resizing across 48rem.
- [ ] **T14** Consolidate material color tokens with before/after screenshot comparison.
- [ ] **T16** Remove unused rules separately from cascade reordering. Check hidden, keyboard, mobile and reduced-motion states after each change.
- [ ] **T21** Untrack generated bytecode and retain original artwork safely. Verify clean status after tests and correct static asset references.

## 5. Measure before optimizing

- [ ] **T12** Record query counts, response time and page size at realistic catalogue volumes. Defer pagination and indexes unless measurements justify them.
- [ ] **T22** Compare hero transfer and rendering quality on mobile, verify cache invalidation and document font fallback. Review route metadata with approved copy.

Avoid splitting apps, replacing SQLite, adding service layers or adopting a new build system without a specific operational problem.
