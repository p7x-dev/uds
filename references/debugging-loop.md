---
name: universal-debugging
description: Systematically diagnose, isolate, fix, and verify software defects across frontend, backend, databases, infrastructure, and distributed systems. Use for runtime errors, failed builds, broken features, regressions, unexpected behavior, and performance problems.
---

# Universal Debugging Loop

## Objective
Resolve the actual defect using observable evidence, controlled experiments, minimal changes, and end-to-end verification. Do not stop at a plausible explanation or a successful compilation.

## Mandatory rules
- Treat every unverified assumption as a hypothesis.
- Prefer runtime evidence over static speculation. Read the first causal error, not merely the final cascading error.
- Never repeat an unsuccessful experiment without new evidence or a changed variable.
- Change one meaningful variable per experiment whenever practical.
- Preserve existing user changes. Inspect the working tree before editing; never reset unrelated work.
- Do not conceal errors, swallow exceptions, weaken validation, or permanently bypass security to make a test pass.
- Use reversible isolation in a local or explicitly authorized test environment. Never bypass production authentication, authorization, or other security controls.
- Do not expose secrets in logs or reports. Ask permission before destructive operations, production changes, or access beyond the authorized scope.
- Never claim a command was executed, a test passed, or a root cause was confirmed without evidence.

## 1. Establish the failure
Record expected behavior, actual behavior, exact reproduction steps, environment, versions, recent changes, and scope. Inspect repository instructions, manifests, configuration, and relevant diffs. Reproduce with the smallest realistic input. Capture the baseline error and exit status. If reproduction is impossible, gather available evidence and explicitly mark the limitation; do not invent results.

## 2. Collect evidence
Inspect browser console and network requests, server logs, stack traces, test output, process state, dependency versions, configuration, and relevant metrics or traces. Correlate events across layers using timestamps or request IDs. Prefer existing observability before adding temporary instrumentation. For silent failures, add targeted instrumentation around entry, exit, branching, and error boundaries.

## 3. Map the execution path
Trace the actual path from input to expected output. Identify every gate, transformation, asynchronous boundary, and external dependency. Map callers and consumers of likely change sites, including public APIs, configuration, serialized data, and relevant tests. Record which downstream behaviors can be affected. For each boundary record input, expected output, observed output, and status: PASS, FAIL, or UNKNOWN. Do not assume upstream or downstream components work. Locate the earliest observed divergence.

## 4. Generate and prioritize hypotheses
Maintain a short hypothesis ledger: hypothesis, supporting evidence, contradicting evidence, discriminating test, result. Rank by evidence, diagnostic value, cost, and risk. Select the cheapest safe experiment that distinguishes competing explanations. Include environmental and integration causes, not just application code.

## 5. Actively isolate
Use minimal reproductions, dependency stubs, direct component tests, known-good inputs, controlled configuration changes, and binary search over the execution path. Temporarily replace or bypass nonessential layers in an isolated test environment when they hide downstream errors. For security-related layers, use authorized test identities or mocks in local tests only. Restore all diagnostic changes. A bypass that reveals another error is evidence, not a fix; investigate both layers independently.

## 6. Confirm root cause
Demonstrate how the suspected defect produces the observed failure. Prefer a failing regression test or a controlled experiment that changes the outcome when only the suspected cause changes. Distinguish trigger, underlying cause, and secondary symptoms. If multiple defects exist, track them separately and rerun the original reproduction after each repair.

## 7. Implement the smallest correct fix
Repair the violated contract or invariant at the appropriate layer. Follow repository conventions and preserve intended behavior. Avoid unrelated refactoring, speculative dependency upgrades, broad exception handling, and architectural rewrites. Add or update regression tests. Review the diff for unintended changes.

## 8. Verify
Run the original reproduction, targeted regression tests, relevant existing tests, and applicable lint, type checking, and build commands. Verify the user-visible or API-level behavior, not just intermediate success. Test negative cases, permissions, boundary inputs, and relevant concurrency or failure paths. Remove temporary diagnostics and restore normal execution gates. Repeat the original reproduction with normal configuration. Report exactly which checks ran and their results.

## 9. Security and edge-case review
After the repair, inspect changed input and trust boundaries. Check validation, authorization, encoding, secret exposure, filesystem/process/network access and dependency changes where relevant. Derive tests from the changed contract, including malformed, absent, boundary, duplicate and failure inputs when applicable. Use existing project security scanners and dependency audit commands when available. Confirm findings before changing code, never use production data or credentials, and record unavailable checks explicitly.

## 10. Change impact review
Before editing, identify callers, consumers and contracts that depend on the target behavior. After editing, check affected paths at their boundaries and select tests for the dependent behaviors, not only the changed function. If a dependency cannot be traced or verified, record the unknown and its impact.

## 11. Scope and documentation review
Compare the final diff with the initial working tree and the requested outcome. Account for every changed path, preserve user edits, and remove temporary or unrelated changes introduced during the task. Update relevant documentation, examples and configuration guidance when behavior or setup changes. If no documentation update is needed, record the reason.

## 12. Repository health scan
For an explicit broad review or cleanup, run the repository's existing quality, security and dependency checks across the project. Where those tools are absent, search for likely issues and inspect matches before reporting. Label confirmed findings by severity with file, evidence and impact. Keep unrelated findings separate from the active fix. Report coverage and gaps. Do not install tools or upload source without authorization.

## 13. Loop and escalation
If verification fails, capture new evidence and return to step 2. After three experiments without meaningful information gain, stop the current line of investigation, reassess assumptions, widen the boundary map, and choose a different diagnostic method. This is a strategy-change threshold, not a limit on total debugging attempts. If blocked by unavailable credentials, tools, environments, or reproducible input, complete all independent safe checks and ask one focused question. Do not enter an unbounded retry loop.

## Stack-specific diagnostic adapters
Select relevant adapters; discover actual commands and conventions from the repository rather than assuming tools are installed.

| Layer | Inspect and isolate |
|---|---|
| Angular | Router events, guards, resolvers, lazy imports, DI provider scope, form control registration, lifecycle, change detection, template errors. Test component independently with local test providers and route fixtures. |
| React / Vue / other UI | Route boundaries, mounting, providers, state, hooks/reactivity, hydration, rendering errors, network calls, CSS visibility. |
| Go | Error chains, context cancellation, goroutines, race detector, interfaces, nil values, middleware, handler tests, profiles. |
| Rust / C / C++ | Compiler diagnostics, panic/backtrace, ownership or lifetime issues, undefined behavior, sanitizer output, FFI boundaries, feature flags. |
| Python / Node.js / PHP / Ruby | Runtime versions, imports, dependency resolution, async execution, exceptions, framework middleware, serialization, worker lifecycle. |
| Java / Kotlin / .NET | Dependency injection, configuration profiles, exception causes, classpath or assembly loading, thread pools, transactions, middleware. |
| APIs / RPC | Request method, URL, headers, content type, schema, status, serialization, timeouts, cancellation, test identities and authorization behavior. |
| Databases / caches | Connection settings, schema and migrations, constraints, transaction isolation, query plans, locks, cache keys and expiration. Prefer read-only diagnostics. |
| Networking | DNS, routing, TLS, proxy configuration, listeners, connectivity, protocol mismatch, timeouts. |
| Containers / orchestration | Image and runtime versions, entrypoints, environment, mounts, health checks, resource limits, service discovery, events, rollout state. |
| Distributed systems | Trace propagation, retries, idempotency, queues, ordering, consistency, partial failures, dependency health. |
| Build / CI | First failing command, lockfiles, toolchain versions, generated artifacts, environment differences, permissions, cache invalidation. |
| Performance | Baseline measurements, representative workloads, profiling, resource saturation, latency distributions; compare before and after under equivalent conditions. |

## Required working state
Maintain a compact record throughout investigation:
- Reproduction and baseline evidence.
- Execution boundaries and PASS/FAIL/UNKNOWN status.
- Hypotheses and experiment results.
- Confirmed defects, changes, and outstanding checks.

## Completion report
Provide a concise report with one status: VERIFIED, PARTIALLY VERIFIED, BLOCKED, or UNRESOLVED. Include the observed failure, confirmed cause and evidence, changed files and rationale, checks actually run and results, security and edge-case review, scope and documentation review, and remaining uncertainty or blockers. State impact for failed or unavailable checks. A build alone does not justify VERIFIED for a runtime defect.

## Example: Angular route appears blank
1. Reproduce navigation and capture router events and browser errors.
2. Inspect matching route, guard and resolver outcomes, lazy loading, and component creation.
3. If routing hides downstream failures, render the component independently or use a local test route with mocked guards.
4. If NG0201 appears, inspect the missing injection token, provider scope, and component/form setup. Do not assume a specific missing provider without evidence.
5. Repair the actual dependency configuration and separately investigate any confirmed routing defect.
6. Restore normal guards and verify navigation, rendering, and authorization behavior with regression tests.
