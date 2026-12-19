"""Shared runtime validation for fixed company analysis. No model or network calls."""
from pathlib import Path
from html.parser import HTMLParser
import hashlib
import importlib.util
import itertools
import math
from datetime import date
import re
import yaml

ROOT = Path(__file__).resolve().parents[2]

class UniqueLoader(yaml.SafeLoader):
    pass

def mapping(loader, node, deep=False):
    result = {}
    for key, value in node.value:
        key = loader.construct_object(key, deep=deep)
        if key in result:
            raise ValueError(f'Duplicate mapping key: {key}')
        result[key] = loader.construct_object(value, deep=deep)
    return result
UniqueLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, mapping)

def load(path):
    return yaml.load(Path(path).read_text(), Loader=UniqueLoader) or {}

def dump(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(yaml.safe_dump(value, sort_keys=False, allow_unicode=True, width=120))

def local_path(name):
    path = (ROOT / str(name)).resolve()
    if not path.is_relative_to(ROOT):
        raise ValueError('Evidence path leaves workspace')
    return path

def object_hash(value):
    return hashlib.sha256(yaml.safe_dump(value, sort_keys=True, allow_unicode=True).encode()).hexdigest()

def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

class PageText(HTMLParser):
    def __init__(self):
        super().__init__(); self.parts = []; self.skip = 0
    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style'): self.skip += 1
    def handle_endtag(self, tag):
        if tag in ('script', 'style'): self.skip = max(0, self.skip - 1)
    def handle_data(self, text):
        if not self.skip: self.parts.append(text)

def normalize(text):
    return ' '.join(str(text).split())

def source_text(path):
    text = Path(path).read_text()
    if Path(path).suffix.lower() in ('.html', '.htm'):
        parser = PageText(); parser.feed(text); text = ' '.join(parser.parts)
    return normalize(text)

def imported(name):
    spec = importlib.util.spec_from_file_location(name.replace('-', '_'), ROOT / 'tools/checks' / f'{name}.py')
    module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    return module

def contracts():
    return (load(ROOT / '.claude/checklists/analysis-jobs.yaml'),
            load(ROOT / '.claude/checklists/analysis-prompts.yaml'),
            load(ROOT / '.claude/checklists/analysis-runtime.yaml'))

def research_check(path):
    module = imported('check-research-queries')
    return module.check(load(module.LIBRARY), load(path))[0]

def scope_compatible(left, right):
    if not isinstance(left, dict) or not isinstance(right, dict) or any(not left.get(key) or not right.get(key) for key in ('entity','business_model')):
        return False
    for group, member in ((left, right), (right, left)):
        candidates = group.get('candidate_pair', group.get('candidate_members'))
        if candidates is not None and member.get('candidate_segment') is not None and member['candidate_segment'] not in candidates:
            return False
    return all(left[key] == right[key] for key in set(left) & set(right)
               if key not in ('checked_at', 'date'))

def claim_errors(document):
    errors = []
    for field in ('company', 'study_version', 'scope', 'research_log', 'claims'):
        if field not in document: errors.append(f'Claims document missing {field}')
    try:
        log = load(local_path(document['research_log']))
    except (OSError, KeyError, ValueError) as exc:
        return errors + [f'Research log unavailable: {exc}']
    rows = log.get('links', [])
    seen = set()
    for claim in document.get('claims', []):
        number = claim.get('number')
        if not isinstance(number, int) or isinstance(number, bool) or number in seen:
            errors.append(f'Invalid or duplicate claim number: {number}')
        seen.add(number)
        for field in ('statement', 'url', 'date', 'kind', 'speaker', 'quotation', 'source_path', 'source_sha256', 'retrieval', 'scope'):
            if field not in claim or claim[field] in ('', None): errors.append(f'Claim {number}: missing {field}')
        dates = claim.get('date', {})
        if not isinstance(dates, dict) or not dates.get('checked') or 'published' not in dates:
            errors.append(f'Claim {number}: checked and published dates required')
        if not claim.get('quotation') or not claim.get('statement'):
            errors.append(f'Claim {number}: empty proposition or quotation')
        if claim.get('retrieval') != 'opened and read':
            errors.append(f'Claim {number}: usable source must have been opened and read')
        if not any(row.get('url') == claim.get('url') and row.get('retrieval') == 'opened and read' for row in rows):
            errors.append(f'Claim {number}: no matching opened research source')
        if 'numeric_value' in claim:
            metric = claim.get('metric', {})
            raw = str(claim.get('numeric_text', ''))
            multiplier = claim.get('numeric_multiplier', 1)
            try:
                parsed = float(raw.replace(',', '').strip()) * multiplier
                if not raw or raw not in claim.get('quotation', '') or not numeric(multiplier) or not numeric(claim['numeric_value']) or not math.isclose(parsed, claim['numeric_value'], rel_tol=1e-12):
                    errors.append(f'Claim {number}: numeric extraction does not match quoted text')
            except (ValueError, TypeError): errors.append(f'Claim {number}: invalid numeric extraction')
            if any(not metric.get(field) for field in ('unit','period','definition','currency')): errors.append(f'Claim {number}: numeric metric definition incomplete')
        if not isinstance(claim.get('scope'), dict) or not scope_compatible(document.get('scope', {}), claim.get('scope', {})):
            errors.append(f'Claim {number}: incompatible scope')
        try:
            path = local_path(claim['source_path'])
            if digest(path) != claim.get('source_sha256'):
                errors.append(f'Claim {number}: source hash changed')
            if normalize(claim.get('quotation', '')) not in source_text(path):
                errors.append(f'Claim {number}: quotation not in saved source')
        except (OSError, KeyError, ValueError) as exc:
            errors.append(f'Claim {number}: source unavailable: {exc}')
    return errors

def item_records(outcome):
    result = outcome.get('result', {})
    return result.get('items', []) + result.get('ranked_items', []) + result.get('unscored_items', [])

def run_key(record):
    return record.get('job'), record.get('run_item_key')

def reference_key(record):
    return record.get('job'), record.get('run_item_key')


def expected_domain(job, bundle, runtime):
    repeat = job.get('repeat_for')
    base = bundle['scope']
    if not repeat:
        return {'company': dict(base)}
    source = runtime['repeat_sources'][repeat]
    sources = [outcome for outcome in bundle.get('outcomes', []) if outcome['job'] == source]
    entries = [(item, outcome) for outcome in sources for item in item_records(outcome)]
    if repeat == 'pair of candidate segments':
        return {' | '.join(sorted((left[0]['item_key'], right[0]['item_key']))):
                {**base, 'candidate_pair': sorted((left[0]['item_key'], right[0]['item_key']))}
                for left, right in itertools.combinations(entries, 2)
                if scope_compatible(left[1]['scope'], right[1]['scope'])}
    field = {'candidate segment':'candidate_segment', 'final segment':'final_segment',
             'candidate segment and buyer role':'buyer_role', 'revenue stream':'revenue_stream',
             'channel':'channel', 'competitor':'competitor', 'pain':'pain', 'gain':'gain',
             'belief':'belief', 'problem':'problem', 'build':'build', 'role':'role',
             'responsibility':'responsibility', 'role requirement':'role_requirement',
             'priority':'priority', 'leader':'leader'}[repeat]
    result = {}
    for item, outcome in entries:
        key = item['item_key']
        if key in result:
            raise ValueError(f'{source}: duplicate source item names across parents; use parent-qualified item keys')
        value = {**outcome['scope'], field:key}
        if repeat == 'final segment': value['candidate_members'] = item.get('candidate_members', [])
        result[key] = value
    return result

def selected_inputs(run, by_run, jobs, assemblies, study_version):
    errors = []
    inputs = []
    def expand(name):
        if name in jobs: return {name}
        return set().union(*(expand(part) for part in assemblies[name]['made_of'])) if name in assemblies else set()
    required = set().union(*(expand(name) for name in jobs[run['job']]['needs'])) if jobs[run['job']]['needs'] else set()
    named = set()
    for ref in run.get('dependencies', []):
        target = by_run.get(reference_key(ref))
        if ref.get('study_version') != study_version or target is None:
            errors.append(f'{run_key(run)}: missing or stale dependency {reference_key(ref)}'); continue
        if target['job'] not in required:
            errors.append(f'{run_key(run)}: undeclared dependency {target["job"]}')
        if not scope_compatible(run.get('scope', {}), target.get('scope', {})):
            errors.append(f'{run_key(run)}: dependency crosses item scope')
        named.add(target['job']); inputs.append(target)
    # Jobs with no source domain have no run. Their explicit coverage is checked separately.
    available = {key[0] for key in by_run}
    expected_keys = {key for key, target in by_run.items() if key[0] in required and scope_compatible(run.get('scope', {}), target.get('scope', {}))}
    selected_keys = {run_key(target) for target in inputs}
    if expected_keys - selected_keys:
        errors.append(f'{run_key(run)}: required scoped child outcomes omitted')
    if (required & available) - named:
        errors.append(f'{run_key(run)}: missing required inputs {sorted((required & available) - named)}')
    return errors, inputs, required

def numeric(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)

def calculation_errors(result, claim_numbers):
    calc = result.get('calculation')
    if not calc: return []
    errors = []
    inputs = calc.get('inputs', [])
    if not inputs or any(not numeric(x.get('value')) or x.get('claim_number') not in claim_numbers for x in inputs):
        return ['Calculation needs numeric cited inputs']
    for operand in inputs:
        claim = claim_numbers[operand['claim_number']]
        metric = claim.get('metric', {})
        if not numeric(claim.get('numeric_value')) or not math.isclose(operand['value'], claim['numeric_value'], rel_tol=1e-12, abs_tol=1e-12):
            errors.append('Calculation input value differs from cited numeric claim')
        for field in ('unit', 'period', 'definition', 'currency', 'cohort', 'period_start', 'period_end'):
            if operand.get(field) != metric.get(field): errors.append(f'Calculation input {field} differs from cited claim')
        if operand.get('entity') != claim.get('scope', {}).get('entity'): errors.append('Calculation entity differs from cited claim')
    units = [x.get('unit') for x in inputs]
    for field in ('entity', 'period', 'definition', 'currency'):
        if any(not x.get(field) for x in inputs): errors.append(f'Calculation input missing {field}')
    if len({x.get('entity') for x in inputs}) > 1: errors.append('Calculation mixes entities')
    op = calc.get('operation'); values = [x['value'] for x in inputs]
    try:
        if op == 'growth percent':
            if len(values) != 2 or values[0] <= 0: raise ValueError('Growth needs two inputs and positive baseline')
            if inputs[0]['definition'] != inputs[1]['definition'] or inputs[0]['currency'] != inputs[1]['currency'] or units[0] != units[1]:
                raise ValueError('Growth inputs are not comparable')
            expected = 100 * (values[1] - values[0]) / values[0]
        elif op == 'gross margin percent':
            if len(values) != 2 or values[0] <= 0: raise ValueError('Margin needs positive revenue')
            if inputs[0]['period'] != inputs[1]['period'] or inputs[0]['currency'] != inputs[1]['currency']: raise ValueError('Margin periods or currencies differ')
            expected = 100 * (values[0] - values[1]) / values[0]
        elif op == 'revenue per employee':
            if len(values) != 2 or values[1] <= 0: raise ValueError('Revenue per employee needs positive average employee count')
            if units != ['currency', 'people'] or result.get('unit') != 'currency per employee': raise ValueError('Revenue per employee dimensions are invalid')
            if inputs[0]['definition'] != 'accounting revenue' or inputs[1]['definition'] != 'average employees': raise ValueError('Use accounting revenue and period-average employees')
            if inputs[0]['period'] != inputs[1]['period']: raise ValueError('Revenue and average employee periods differ')
            if inputs[1]['currency'] != 'not applicable' or result.get('currency') != inputs[0]['currency']: raise ValueError('Revenue per employee currency is invalid')
            expected = values[0] / values[1]
        elif op == 'runway months':
            if len(values) != 2 or values[0] < 0 or values[1] <= 0: raise ValueError('Runway needs nonnegative available cash and positive monthly net cash use')
            if units != ['currency', 'currency per month'] or result.get('unit') != 'months': raise ValueError('Runway dimensions are invalid')
            if inputs[0]['definition'] != 'available cash' or inputs[1]['definition'] != 'monthly net cash use': raise ValueError('Funding and gross expenses cannot substitute for runway inputs')
            if inputs[0]['currency'] != inputs[1]['currency']: raise ValueError('Runway input currencies differ')
            cash_date = date.fromisoformat(inputs[0]['period'])
            burn_end = date.fromisoformat(inputs[1].get('period_end', ''))
            burn_start = date.fromisoformat(inputs[1].get('period_start', ''))
            if burn_start > burn_end or burn_end != cash_date: raise ValueError('Runway cash date must align with the measured burn interval end')
            if calc.get('assumed_constant_rate') is not True or not calc.get('assumptions'): raise ValueError('Runway needs explicit future constant-burn assumption')
            expected = values[0] / values[1]
        elif op == 'acquisition payback months':
            if len(values) != 2 or values[0] < 0 or values[1] <= 0: raise ValueError('Payback needs nonnegative acquisition cost and positive monthly gross profit')
            if units != ['currency per customer', 'currency per customer per month'] or result.get('unit') != 'months': raise ValueError('Payback dimensions are invalid')
            if inputs[0]['definition'] != 'customer acquisition cost' or inputs[1]['definition'] != 'monthly gross profit per customer': raise ValueError('Payback metric definitions are invalid')
            if inputs[0]['currency'] != inputs[1]['currency'] or inputs[0]['period'] != inputs[1]['period']: raise ValueError('Payback input currency or measurement period differs')
            if not inputs[0].get('cohort') or inputs[0]['cohort'] != inputs[1].get('cohort'): raise ValueError('Payback inputs must identify the same customer cohort')
            expected = values[0] / values[1]
        elif op == 'divide':
            if len(values) != 2 or values[1] <= 0: raise ValueError('Division requires positive denominator')
            if inputs[0]['period'] != inputs[1]['period'] or inputs[0]['currency'] != inputs[1]['currency']: raise ValueError('Division periods or currencies differ; use a separately defined operation for conversion')
            if not units[0] or not units[1] or not result.get('unit'): raise ValueError('Division needs explicit input and output units')
            expected = values[0] / values[1]
        elif op == 'sum percentage points':
            if any(unit != 'percent' for unit in units): raise ValueError('Score inputs must be percentage values')
            if len({x['period'] for x in inputs}) != 1 or len({x['currency'] for x in inputs}) != 1: raise ValueError('Percentage-point inputs mix periods or currencies')
            expected = sum(values)
        else: raise ValueError('Unsupported calculation operation')
        precision = calc.get('decimal_places', 4)
        if not isinstance(precision, int) or not 0 <= precision <= 10: raise ValueError('Invalid calculation precision')
        if not numeric(result.get('value')) or not math.isclose(result['value'], round(expected, precision), abs_tol=10 ** (-precision), rel_tol=1e-9):
            errors.append('Calculated result differs from recomputation')
    except (ValueError, KeyError, ZeroDivisionError) as exc: errors.append(str(exc))
    return errors

def validate_outcomes(bundle, claims, require_complete=True):
    data, shared, runtime = contracts()
    jobs = {j['id']: j for j in data['jobs']}; assemblies = {a['id']: a for a in data['assemblies']}
    prompts = {p['id']: p for p in shared['prompts']}
    errors = []
    for field in ('company', 'study_version', 'scope', 'mode', 'runs', 'outcomes', 'coverage'):
        if field not in bundle: errors.append(f'Outcomes document missing {field}')
    for field in ('company', 'study_version', 'scope'):
        if bundle.get(field) != claims.get(field): errors.append(f'Outcome and claim {field} disagree')
    if bundle.get('mode') not in ('diagnostic', 'production'): errors.append('Unknown outcome mode')
    if not scope_compatible(bundle.get('scope', {}), claims.get('scope', {})): errors.append('Required entity and business model scope missing or incompatible')
    outcomes = bundle.get('outcomes', []); runs = bundle.get('runs', [])
    by_run = {}; registry = {}
    for run in runs:
        key = run_key(run)
        if key in registry: errors.append(f'Duplicate registered run {key}')
        registry[key] = run
        if key[0] not in jobs: errors.append(f'Unknown registered job {key[0]}')
        if not key[1] or not isinstance(run.get('scope'), dict) or not scope_compatible(bundle.get('scope', {}), run.get('scope', {})):
            errors.append(f'Invalid registered scope or item {key}')
    for outcome in outcomes:
        key = run_key(outcome)
        if key in by_run: errors.append(f'Duplicate outcome run {key}')
        by_run[key] = outcome
    if set(by_run) - set(registry): errors.append('Unregistered outcomes present')
    if require_complete and set(registry) - set(by_run): errors.append('Registered runs have no outcomes')
    claim_by_number = {c['number']: c for c in claims.get('claims', [])}
    allowed_status = shared['outcome_contract']['status_values']
    for key, outcome in by_run.items():
        if key[0] not in jobs: errors.append(f'Unknown outcome job {key[0]}'); continue
        job = jobs[key[0]]; run = registry.get(key, {})
        for field in shared['outcome_contract']['required_fields']:
            if field not in outcome: errors.append(f'{key}: missing {field}')
        if outcome.get('company') != bundle.get('company') or outcome.get('study_version') != bundle.get('study_version'):
            errors.append(f'{key}: company or study version mismatch')
        if outcome.get('scope') != run.get('scope'): errors.append(f'{key}: outcome scope differs from registry')
        if outcome.get('status') not in allowed_status: errors.append(f'{key}: invalid status')
        if not str(outcome.get('reasoning', '')).strip(): errors.append(f'{key}: missing reasoning')
        if not isinstance(outcome.get('limits'), list) or not isinstance(outcome.get('research_requests'), list): errors.append(f'{key}: limits and research requests must be lists')
        if outcome.get('status') in ('not enough evidence', 'blocked', 'not applicable', 'sources conflict') and not outcome.get('limits'):
            errors.append(f'{key}: bounded status needs explicit reason')
        dependency_errors, selected, allowed_jobs = selected_inputs(run, by_run, jobs, assemblies, bundle.get('study_version'))
        errors.extend(dependency_errors)
        for number in outcome.get('claim_numbers', []):
            if number not in claim_by_number: errors.append(f'{key}: unknown claim {number}')
            elif not scope_compatible(outcome.get('scope', {}), claim_by_number[number].get('scope', {})): errors.append(f'{key}: claim crosses scope')
        result = outcome.get('result', {})
        if not isinstance(result, dict): errors.append(f'{key}: result must be mapping'); continue
        traces = result.get('proposition_trace', []) if job['shape'] == 'one_sentence' else []
        if not isinstance(traces, list) or any(not isinstance(trace, dict) for trace in traces):
            errors.append(f'{key}: proposition trace must contain reference mappings')
            traces = []
        for trace in traces:
            if not trace.get('claim_numbers') and not trace.get('outcome_references'):
                errors.append(f'{key}: proposition trace has no provenance')
            if any(number not in outcome.get('claim_numbers', []) for number in trace.get('claim_numbers', [])):
                errors.append(f'{key}: proposition trace claim omitted from outcome provenance')
            if any(ref not in outcome.get('outcome_references', []) for ref in trace.get('outcome_references', [])):
                errors.append(f'{key}: proposition trace outcome omitted from outcome provenance')
        material = [outcome] + item_records(outcome) + traces
        for record in material:
            numbers = record.get('claim_numbers', [])
            if not isinstance(numbers, list): errors.append(f'{key}: claim numbers must be a list'); continue
            if any(n not in claim_by_number for n in numbers): errors.append(f'{key}: item uses unknown claim')
            for ref in record.get('outcome_references', []):
                target = by_run.get(reference_key(ref))
                if target is None or ref.get('study_version') != bundle.get('study_version'):
                    errors.append(f'{key}: missing or stale cited outcome'); continue
                if (reference_key(ref) not in {run_key(value) for value in selected}) and target['job'] != 'claim-answer-types': errors.append(f'{key}: cited outcome not a direct declared input')
                if not scope_compatible(outcome.get('scope', {}), target.get('scope', {})): errors.append(f'{key}: cited outcome crosses scope')
                item_key = ref.get('result_item_key')
                if item_key is not None and item_key not in {x.get('item_key') for x in item_records(target)}: errors.append(f'{key}: cited result item absent')
        for field in prompts[key[0]].get('extra_fields', []):
            if field not in result and not (item_records(outcome) and all(field in item for item in item_records(outcome))):
                errors.append(f'{key}: declared job field missing {field}')
        records = item_records(outcome); item_keys = [x.get('item_key') for x in records]
        if any(not x for x in item_keys) or len(item_keys) != len(set(item_keys)): errors.append(f'{key}: invalid or duplicate result item keys')
        for item in records:
            for field in ('text', 'answer_type', 'claim_numbers', 'outcome_references'):
                if field not in item: errors.append(f'{key}: result item missing {field}')
            if item.get('answer_type') not in shared['answer_types']: errors.append(f'{key}: invalid item evidence type')
            if not item.get('claim_numbers') and not item.get('outcome_references'): errors.append(f'{key}: unsupported result item')
        status = outcome.get('status'); shape = job['shape']
        result_value = result.get('answer', result.get('choice', result.get('rating', result.get('value', result.get('sentence')))))
        affirmative = result_value not in (None, 'unknown', 'not enough evidence', 'not public', 'none')
        if (status == 'supported' or (status == 'partial' and affirmative)) and not outcome.get('claim_numbers') and not outcome.get('outcome_references'):

            errors.append(f'{key}: supported answer has no provenance')
        if shape == 'labelled_list' and not isinstance(result.get('items'), list): errors.append(f'{key}: items list required')
        if shape == 'ordered_list':
            if any(field not in result for field in ('ranked_items', 'unscored_items', 'ranking_rule')): errors.append(f'{key}: ranking fields missing')
        if shape == 'one_sentence':
            sentence = result.get('sentence')
            if sentence is not None and (not isinstance(sentence, str) or len(sentence.split()) > 30): errors.append(f'{key}: invalid sentence or more than thirty words')
            if sentence and not result.get('proposition_trace'): errors.append(f'{key}: sentence lacks proposition trace')
            if sentence and not outcome.get('claim_numbers') and not outcome.get('outcome_references'):
                errors.append(f'{key}: sentence lacks outcome provenance')
        if shape in ('one_choice', 'rating', 'yes_no_unknown'):
            field = {'one_choice':'choice', 'rating':'rating', 'yes_no_unknown':'answer'}[shape]
            value = result.get(field)
            allowed = ['yes','no','unknown'] if shape == 'yes_no_unknown' else job.get('closed_set', ['low','medium','high','not enough evidence'])
            if isinstance(allowed, dict):
                allowed = allowed['plus'] + [item['item_key'] for source in selected if source['job'] == allowed['from_outcome'] for item in item_records(source)]
            if value is None:
                if status not in ('blocked', 'not enough evidence', 'not applicable', 'sources conflict'): errors.append(f'{key}: null affirmative classification')
            elif type(value) is bool or value not in allowed: errors.append(f'{key}: value outside closed set')
            if shape == 'yes_no_unknown' and value in ('yes','no') and status not in ('supported','partial'): errors.append(f'{key}: affirmative answer with missing evidence status')
        if shape == 'figure':
            for field in shared['shapes']['figure']['output_fields']:
                if field not in result: errors.append(f'{key}: figure missing {field}')
            if result.get('value') is not None and not numeric(result['value']): errors.append(f'{key}: invalid figure')
            if result.get('value') is not None and result.get('answer_type') not in shared['answer_types']: errors.append(f'{key}: invalid figure evidence type')
            if result.get('formula') and result.get('value') is not None and not result.get('calculation'): errors.append(f'{key}: calculation audit missing')
            errors.extend(f'{key}: {message}' for message in calculation_errors(result, claim_by_number))
    if require_complete:
        coverage = bundle.get('coverage', {})
        for name, job in jobs.items():
            if name not in coverage: errors.append(f'{name}: no coverage entry'); continue
            actual = {key[1] for key in registry if key[0] == name}
            repeat = job.get('repeat_for')
            if not repeat:
                if actual != {'company'}: errors.append(f'{name}: one company run required')
                continue
            source = runtime['repeat_sources'].get(repeat)
            source_outcomes = [o for o in outcomes if o['job'] == source]
            expected_scopes = expected_domain(job, bundle, runtime)
            expected = set(expected_scopes)
            if actual != expected: errors.append(f'{name}: repeated domain differs from {source}')
            for item_key in actual & expected:
                if registry[(name,item_key)].get('scope') != expected_scopes[item_key]: errors.append(f'{name}: repeated item rebound to wrong parent scope')
            if not actual and not coverage[name].get('reason'): errors.append(f'{name}: empty domain lacks reason')
        # Every applicable source-derived run must be represented, not just a declared subset.
    return errors

def execution_errors(bundle, claims):
    """Check accepted production outcomes against immutable per-attempt records."""
    errors = []
    root_name = bundle.get('execution_log')
    if not root_name: return ['Production outcomes have no execution log']
    try:
        log = imported('analysis-execution-log')
        root = local_path(root_name)
        integrity = log.verify(root)
        errors.extend(integrity['errors'])
        prompt_by_name = {p['id']:p for p in contracts()[1]['prompts']}
        for outcome in bundle.get('outcomes', []):
            attempt_name = outcome.get('execution_attempt')
            if not isinstance(attempt_name, str) or not re.fullmatch(r'attempt-[0-9]{6,}', attempt_name):
                errors.append(f'{run_key(outcome)}: missing execution attempt'); continue
            directory = root / attempt_name
            request = load_json(directory / 'request.json')
            result = load_json(directory / 'result.json')
            if request.get('kind') != 'analysis' or request.get('name') != outcome['job']+' for '+outcome['run_item_key']:
                errors.append(f'{run_key(outcome)}: execution attempt belongs to another job')
            if result.get('status') != 'accepted': errors.append(f'{run_key(outcome)}: attempt not accepted')
            response = load(directory / result['response']['snapshot'])
            if response != outcome: errors.append(f'{run_key(outcome)}: saved response differs from current outcome')
            packet = load(directory / request['prompt']['snapshot'])
            if packet.get('fixed_prompt') != prompt_by_name[outcome['job']]: errors.append(f'{run_key(outcome)}: executed prompt differs from current fixed prompt')
            if packet.get('company') != bundle['company'] or packet.get('study_version') != bundle['study_version'] or run_key(packet.get('run', {})) != run_key(outcome):
                errors.append(f'{run_key(outcome)}: executed packet identity differs')
            captured = [load(directory / record['snapshot']) for record in request.get('inputs', [])]
            if claims not in captured: errors.append(f'{run_key(outcome)}: captured claim input differs from current evidence')
            checks = load_json(directory / result['checks']['snapshot'])
            if checks.get('verdict') != 'pass': errors.append(f'{run_key(outcome)}: accepted attempt has failed checks')
    except (OSError, KeyError, ValueError, TypeError) as exc:
        errors.append(f'Execution ledger unavailable or malformed: {exc}')
    return errors


def load_json(path):
    import json
    return json.loads(Path(path).read_text())

def gate_report(bundle, claims, complete=True):
    errors = claim_errors(claims) + validate_outcomes(bundle, claims, complete)
    try: research_errors = research_check(local_path(claims['research_log']))
    except (OSError, ValueError, KeyError) as exc: research_errors = [str(exc)]
    production = bundle.get('mode') == 'production'
    if production and complete: errors.extend(execution_errors(bundle, claims))
    return {'structural_verdict':'fail' if errors else 'pass', 'errors':errors,
            'research_verdict':'fail' if research_errors else 'pass', 'research_errors':research_errors,
            'mode':bundle.get('mode'), 'publication_ready':False,
            'execution_admitted':not errors and (not research_errors or not production),
            'limits':['Structural checks do not certify causal truth, evidence relevance or customer motivation.',
                      'Publication additionally requires complete story validation and independent semantic review.']}
