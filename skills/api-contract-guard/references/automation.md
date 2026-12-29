# Executable evidence

Paths below are relative to the installed skill directory. Python 3.10+ runs the helpers without pip packages. A normal review still needs only the instructions.

## OpenAPI comparison

```bash
python scripts/guard.py diff before.yaml after.yaml --output report.json
```

The command requires `oasdiff` 1.38+ on PATH, or `--oasdiff /path/to/oasdiff`. Both inputs must be local files. External `$ref` loading, Git fetching, browser opening, uploads, ambient oasdiff configuration, and `OASDIFF_*` settings are disabled. Bundle external references separately through an approved workflow before comparison.

An explicit setup command is available for Windows/Linux x64:

```bash
python scripts/install_oasdiff.py .tools
```

It downloads oasdiff 1.38.0 from its official GitHub release, verifies the platform-specific pinned SHA-256, and writes one executable without overwriting an existing file. On other platforms, install the official CLI separately. Installation requires network access and is separate from review authorization.

Error-level oasdiff changes produce confirmed **published-contract** findings, not claims that a particular frontend failed. Warnings remain in `gaps`. A clean result covers the supplied schemas; it does not cover serializers, undocumented semantics, or unseen consumers. Invalid files, unsupported flags, missing tools, disabled external references, malformed output, and timeouts produce `incomplete` rather than success.

## Regression reproduction

```bash
python scripts/guard.py repro --client ./client.mjs --export parseBooking --base ./before.json --revision ./after.json --output ./booking.contract.test.mjs
node --test ./booking.contract.test.mjs
```

The generator reads JSON fixtures and writes a new test. It never imports or executes the client itself. Running the generated test executes the supplied module, including import-time code, so inspect it and use an isolated authorized test environment.

Both checks expect the existing consumer to accept a payload: the baseline must pass; a breaking revision should fail. After a compatibility fix, both should pass. The generator supports synchronous and asynchronous exported functions and portable relative paths. It refuses to overwrite an existing test.

This generic test establishes acceptance, not correctness of all returned values. Add assertions on the consumed result for amount/unit changes, ordering, truncation, and other semantic regressions. For HTTP status/request changes, use the target's HTTP tests rather than forcing them into a payload decoder. For other test runners, write the equivalent test in the project's conventions.

## JSON and CI gate

Follow [report.schema.json](report.schema.json). Every finding needs an endpoint, severity, evidence basis, summary, evidence, and recommendation. Use concrete `path:line` citations. All reports include their actual scope, checks, and gaps.

```bash
python scripts/guard.py check report.json
```

| Exit | Meaning |
| --- | --- |
| 0 | `no_confirmed_break`, within the stated scope |
| 1 | `breaking`, with at least one confirmed finding |
| 2 | `incomplete` or invalid report/tool/input |

The gate rejects empty breaking claims, unsupported verdicts, missing evidence, extra fields, and incomplete checks disguised as success. It does not authenticate citations or judge semantic truth. Confirmed findings lead even if `gaps` also lists unreviewed areas; when no finding is confirmed and missing evidence prevents the requested conclusion, use `incomplete`.

Use CI artifacts for review; no helper posts PR comments, commits, changes source, or deploys. A nonzero `incomplete` result needs investigation and must not be reported as a confirmed breaking change.
