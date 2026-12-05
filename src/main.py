import argparse
import json
import random
import time
from collections import Counter
from src.audit import audit, read_calls

def sample(n):
    rng = random.Random(42)
    for i in range(n):
        bad = rng.random() < 0.1
        yield {'id': i, 'expected_bad': bad, 'events': [
            {'action': 'greet'}, {'action': 'verify', 'success': not bad},
            {'action': 'consent', 'granted': True}, {'action': 'record'},
            {'action': 'disclose'}, {'action': 'end'}]}

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--input'); p.add_argument('--count', type=int, default=100000)
    p.add_argument('--alerts', help='Optional JSONL findings output')
    args = p.parse_args()
    counts = Counter(); reasons = Counter(); start = time.perf_counter()
    out = open(args.alerts, 'w', encoding='utf-8') if args.alerts else None
    try:
        for call in read_calls(args.input) if args.input else sample(args.count):
            findings = audit(call); counts['calls'] += 1
            counts['flagged'] += bool(findings)
            reasons.update(x.split(':')[-1] for x in findings)
            if findings and out:
                out.write(json.dumps({'id': call.get('id'), 'findings': findings})+'\n')
            if 'expected_bad' in call:
                counts['correct'] += bool(findings) == call['expected_bad']
                counts['labeled'] += 1
    finally:
        if out: out.close()
    elapsed = time.perf_counter()-start
    print(json.dumps({'counts': dict(counts), 'reasons': dict(reasons), 'seconds': round(elapsed, 4), 'calls_per_second': round(counts['calls']/max(elapsed, 1e-9))}, indent=2))

if __name__ == '__main__': main()
