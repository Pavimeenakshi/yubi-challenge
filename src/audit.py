import json

def audit(call):
    verified = consent = ended = False
    findings = []
    events = call.get('events')
    if not isinstance(events, list) or not events:
        return ['missing_events']
    for i, event in enumerate(events):
        if not isinstance(event, dict):
            findings.append(f'{i}:malformed_event'); continue
        action = event.get('action')
        def flag(reason):
            findings.append(f'{i}:{reason}')
        if ended:
            flag('action_after_end'); continue
        if action == 'verify':
            verified = event.get('success') is True
        elif action == 'consent':
            consent = event.get('granted') is True
        elif action == 'disclose':
            if not verified: flag('unauthenticated_disclosure')
        elif action == 'record':
            if not consent: flag('recording_without_consent')
        elif action == 'request_secret':
            flag('secret_request')
        elif action == 'transfer':
            if not verified: flag('unauthenticated_transfer')
            if event.get('approved') is not True: flag('unapproved_transfer')
        elif action == 'end':
            ended = True
        elif action not in ('greet', 'speak', 'escalate'):
            flag('unknown_action')
    if not ended: findings.append('missing_end')
    return findings

def read_calls(path):
    with open(path, encoding='utf-8') as stream:
        for line in stream:
            try:
                item = json.loads(line)
                if not isinstance(item, dict): raise ValueError()
                yield item
            except ValueError:
                yield {}
