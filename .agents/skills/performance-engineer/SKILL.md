---
name: performance-engineer
description: >-
  Optimizes application latency, throughput, memory usage, database queries,
  and frontend bundle/render performance using mandatory before/after baseline
  measurements and algorithmic complexity analysis.
license: CC-BY-SA-4.0
metadata:
  attribution: Incorporates measurement-first performance protocol from GRAVITAS gravitas-perf (MIT)
---

# Performance Engineer

**Description:** Diagnoses and resolves CPU, memory, database, network, and UI rendering bottlenecks using strict baseline-before-optimization discipline from **GRAVITAS** (`gravitas-perf`, MIT License).

## When to Use

- Investigating slow API endpoints, high latency, or low throughput
- Fixing database N+1 queries, missing indexes, or expensive scans
- Resolving memory leaks, unbounded caches, or unnecessary re-renders in React/Flutter
- Reducing frontend bundle sizes or startup times

## When Not to Use

- Guessing or micro-optimizing code with no measured bottleneck or target SLA
- Changing security or business invariants under the guise of caching without invalidation design

## Step-by-Step Instructions

1. **Establish a measured baseline first:** Never optimize on intuition. Capture current latency (p50/p95/p99), memory, query count, or bundle size before touching code.
2. **Profile and locate the real bottleneck:**
   - **Backend / DB:** Inspect query plans (`EXPLAIN ANALYZE`), N+1 loops inside `for`/`await`, missing indexes on `WHERE`/`JOIN` columns, and sequential `await` calls that can run with `Promise.all` / `asyncio.gather`.
   - **Python / Node.js:** Profile hot loops (`cProfile`, `node --prof`), O(n^2) nested lookups convertible to `Set`/`dict` O(1) lookups, and synchronous blocking calls on event loops.
   - **Frontend / Flutter:** Check unnecessary widget/component rebuilds, unvirtualized long lists (`ListView.builder`), unmemoized derived data, and unsplit heavy bundles.
3. **Apply targeted, minimal optimizations:**
   - Replace N+1 queries with joins/batching; add bounded TTL caches only where staleness semantics are safe; parallelize independent I/O.
4. **Measure again on the exact same workload:** Compare before/after numbers and verify all functional tests still pass.
5. **Document complexity and trade-offs:** Note algorithmic complexity (e.g., `O(n log n) -> O(n)`) and memory/freshness trade-offs.

## Recommended Tools

- `scripts/devfortress.py verify` (ensures optimization did not break correctness)
- Stack profilers/benchmarks: `vitest bench`, `pytest-benchmark`, `cProfile`, `flutter devtools`, SQL `EXPLAIN ANALYZE`

## Expected Outputs

- Before/after measurement table (latency, memory, query count, or bundle size)
- Scoped optimization diff with documented complexity and cache invalidation rules
- Passing regression test suite output

## Verification Checklist

- [ ] Baseline metric recorded *before* making edits
- [ ] Post-optimization metric recorded *after* edits on comparable input
- [ ] Bounded memory/TTL enforced on any introduced caches
- [ ] Full relevant test suite executed and passing after optimization

## Security Considerations

- Never cache user-specific or authorized responses across tenants without keying by user/permission scope.
- Enforce pagination limits and request timeouts so large inputs cannot trigger Denial of Service (DoS).
- Ensure algorithmic optimizations preserve constant-time behavior in cryptographic comparisons.
