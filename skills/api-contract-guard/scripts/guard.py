#!/usr/bin/env python3
"""Offline OpenAPI comparison, consumer regression generation, and JSON report gating."""

import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
from urllib.parse import quote

VERDICTS = {'no_confirmed_break': 0, 'breaking': 1, 'incomplete': 2}


def incomplete(scope, reason):
    return {'verdict': 'incomplete', 'scope': scope, 'findings': [],
            'checks': [], 'gaps': [reason]}


def validate_report(report):
    required = {'verdict', 'scope', 'findings', 'checks', 'gaps'}
    if not isinstance(report, dict) or set(report) != required:
        raise ValueError('Report must contain exactly verdict, scope, findings, checks, gaps')
    if not isinstance(report['verdict'], str) or report['verdict'] not in VERDICTS or not isinstance(report['scope'], str) or not report['scope'].strip():
        raise ValueError('Invalid verdict or review scope')
    for field in ['findings', 'checks', 'gaps']:
        if not isinstance(report[field], list):
            raise ValueError(f'{field} must be an array')
    if not all(isinstance(item, str) and item.strip() for item in report['gaps']):
        raise ValueError('Gaps must be nonempty strings')
    for finding in report['findings']:
        keys = {'endpoint', 'severity', 'basis', 'summary', 'evidence', 'recommendation'}
        if not isinstance(finding, dict) or set(finding) != keys:
            raise ValueError('Invalid finding fields')
        for field in ['endpoint', 'summary', 'recommendation']:
            if not isinstance(finding[field], str) or not finding[field].strip():
                raise ValueError(f'Finding {field} must be a nonempty string')
        if finding['severity'] not in ['high', 'medium', 'low'] or finding['basis'] not in ['published_contract', 'consumer']:
            raise ValueError('Invalid finding severity or evidence basis')
        evidence = finding['evidence']
        if not isinstance(evidence, list) or not evidence or not all(isinstance(item, str) and item.strip() for item in evidence):
            raise ValueError('A confirmed finding needs evidence')
    for check in report['checks']:
        if not isinstance(check, dict) or set(check) != {'name', 'status'}:
            raise ValueError('Checks require name and status')
        if not isinstance(check['name'], str) or not check['name'].strip() or check['status'] not in ['passed', 'failed', 'not_run']:
            raise ValueError('Invalid check name or status')
    verdict = report['verdict']
    if (verdict == 'breaking') != bool(report['findings']):
        raise ValueError('Only breaking reports contain confirmed findings')
    if verdict == 'incomplete' and not report['gaps']:
        raise ValueError('Incomplete reports must explain missing evidence')
    if verdict == 'no_confirmed_break' and any(check['status'] != 'passed' for check in report['checks']):
        raise ValueError('Incomplete checks cannot produce a passing verdict')
    return report


def diff_specs(base, revision, executable='oasdiff'):
    scope = 'Supplied OpenAPI contracts only; runtime consumers and business semantics are not verified.'
    try:
        base, revision = Path(base).resolve(strict=True), Path(revision).resolve(strict=True)
        if not base.is_file() or not revision.is_file():
            raise ValueError('Both specifications must be local files')
        binary = shutil.which(str(executable)) or str(executable)
        if Path(binary).is_file():
            binary = str(Path(binary).resolve())
        with tempfile.TemporaryDirectory(prefix='contract-guard-') as directory:
            config = Path(directory)/'empty.yaml'
            config.write_text('{}\n', encoding='utf-8')
            result = subprocess.run(
                [binary, 'breaking', str(base), str(revision), '--format', 'json', '--fail-on', 'ERR',
                 '--allow-external-refs=false', '--fetch=false', '--open=false', '--config', str(config)],
                cwd=directory, env={key: value for key, value in os.environ.items() if not key.startswith('OASDIFF_')},
                capture_output=True, text=True, encoding='utf-8', timeout=60,
            )
        if result.returncode not in [0, 1]:
            return incomplete(scope, f'oasdiff could not compare these files (exit {result.returncode}).')
        changes = json.loads(result.stdout)
        if not isinstance(changes, list):
            raise ValueError('Unexpected oasdiff JSON format')
        findings, gaps = [], []
        for change in changes:
            if not isinstance(change, dict) or not isinstance(change.get('text'), str) or not isinstance(change.get('level'), int):
                raise ValueError('Malformed oasdiff change')
            if change['level'] < 3:
                gaps.append('oasdiff warning, not confirmed here: '+change['text'])
                continue
            source = change.get('baseSource') or change.get('source') or {}
            if not isinstance(source, dict):
                raise ValueError('Malformed oasdiff source location')
            line = source.get('line')
            location = str(base)+(f':{line}' if isinstance(line, int) and line > 0 else '')
            findings.append({
                'endpoint': f"{change.get('operation', '?')} {change.get('path', '?')}",
                'severity': 'high', 'basis': 'published_contract', 'summary': change['text'],
                'evidence': [location+' - '+change['text']],
                'recommendation': 'Preserve the old published contract or explicitly version its replacement; inspect supported consumers.',
            })
        if result.returncode == 1 and not findings:
            return incomplete(scope, 'oasdiff failed without an error-level change; inspect the input/tool separately.')
        return validate_report({'verdict': 'breaking' if findings else 'no_confirmed_break',
                                'scope': scope, 'findings': findings,
                                'checks': [{'name': 'oasdiff schema comparison', 'status': 'passed'}], 'gaps': gaps})
    except (OSError, ValueError, TypeError, subprocess.TimeoutExpired) as error:
        return incomplete(scope, f'Comparison unavailable: {type(error).__name__}. Check local files and oasdiff 1.38+; external references are disabled.')


def write_repro(client, export_name, base, revision, output):
    # shortcut: generated tests check acceptance; add project-specific output assertions for semantic regressions.
    client, base, revision = [Path(path).resolve(strict=True) for path in [client, base, revision]]
    output = Path(output).resolve()
    if not client.is_file() or client.suffix not in ['.mjs', '.js'] or output.suffix != '.mjs' or not export_name.strip():
        raise ValueError('Reproduction needs a JS module, an exported consumer function, and a new .mjs output')
    for path in [base, revision]:
        json.loads(path.read_text(encoding='utf-8'))
    def relative_url(path):
        return json.dumps(quote(Path(os.path.relpath(path, output.parent)).as_posix(), safe='/'))
    text = f'''import test from "node:test";
import assert from "node:assert/strict";
import {{ readFileSync }} from "node:fs";

const consumer = (await import(new URL({relative_url(client)}, import.meta.url)))[{json.dumps(export_name)}];
assert.equal(typeof consumer, "function", "Consumer export must be a function");
for (const [name, file] of [["baseline", {relative_url(base)}], ["revision", {relative_url(revision)}]]) {{
  test(`existing consumer accepts ${{name}} payload`, async () => {{
    const payload = JSON.parse(readFileSync(new URL(file, import.meta.url), "utf8"));
    await consumer(payload);
  }});
}}
'''
    with output.open('x', encoding='utf-8', newline='\n') as stream:
        stream.write(text)
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    diff = commands.add_parser('diff', help='Compare local JSON/YAML OpenAPI files offline')
    diff.add_argument('base', type=Path)
    diff.add_argument('revision', type=Path)
    diff.add_argument('--oasdiff', default='oasdiff')
    diff.add_argument('--output', type=Path)
    check = commands.add_parser('check', help='Validate and gate an agent or tool JSON report')
    check.add_argument('report', type=Path)
    check.add_argument('--output', type=Path)
    repro = commands.add_parser('repro', help='Generate a Node test; never execute client code')
    for field in ['client', 'base', 'revision', 'output']:
        repro.add_argument('--'+field, type=Path, required=True)
    repro.add_argument('--export', dest='export_name', required=True)
    args = parser.parse_args()
    if args.command == 'repro':
        try:
            print(write_repro(args.client, args.export_name, args.base, args.revision, args.output))
        except (OSError, ValueError) as error:
            parser.error(str(error))
        return 0
    protected = [args.base, args.revision] if args.command == 'diff' else [args.report]
    if args.output and args.output.resolve() in [path.resolve() for path in protected]:
        parser.error('Output must not overwrite an input specification or report')
    if args.command == 'diff':
        report = diff_specs(args.base, args.revision, args.oasdiff)
    else:
        try:
            report = validate_report(json.loads(args.report.read_text(encoding='utf-8')))
        except (OSError, ValueError, TypeError) as error:
            report = incomplete('JSON report validation', str(error))
    text = json.dumps(report, indent=2)+'\n'
    if args.output:
        try:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(text, encoding='utf-8')
        except OSError as error:
            parser.error(str(error))
    else:
        print(text, end='')
    return VERDICTS[report['verdict']]


if __name__ == '__main__':
    raise SystemExit(main())
