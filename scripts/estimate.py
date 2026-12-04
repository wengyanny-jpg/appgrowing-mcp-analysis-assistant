#!/usr/bin/env python3
"""Offline arithmetic for runtime-verified AppGrowing prices and usage plans.

No network, MCP calls or credentials. Prices are supplied by the caller, not
bundled. Usage: estimate.py --prices CACHE --plan PLAN [--lang zh|en]
                           [--budget POINTS] [--now ISO_TIMESTAMP]
Budget sizing: --prices CACHE --plan PLAN --budget POINTS --fit-budget --json
PLAN.items is fixed usage; PLAN.repeatable contains label, items, optional max_units.
Request check: --plan APPROVED --check-request REQUEST --step ZERO_BASED_INDEX --json
APPROVED.status = confirmed; APPROVED.requests = [{tool, args}, ...].
This compares a proposed request locally; it does not intercept MCP or prove consent.
"""
import argparse
import json
from datetime import datetime, timedelta, timezone
from decimal import Decimal, InvalidOperation


SOURCE = 'https://docs.appgrowing.net/mcp/installation/'


def number(value, label, integer=False):
    if isinstance(value, bool) or value is None:
        raise ValueError(label + ': expected a nonnegative number')
    try:
        result = Decimal(str(value))
    except InvalidOperation:
        raise ValueError(label + ': invalid number') from None
    if not result.is_finite() or result < 0:
        raise ValueError(label + ': expected a finite nonnegative number')
    if integer and result != result.to_integral_value():
        raise ValueError(label + ': expected an integer')
    return result


def stamp(value):
    if not isinstance(value, str):
        raise ValueError('verified_at / now: expected an ISO timestamp')
    dt = datetime.fromisoformat(value.replace('Z', '+00:00'))
    if dt.tzinfo is None:
        raise ValueError('verified_at / now: timezone is required')
    return dt


def calculate(prices, plan, budget=None, now=None):
    now = now or datetime.now(timezone.utc)
    kind = prices.get('source_kind', 'website')
    if kind == 'tool':
        for field in ('source_tool', 'connection_context', 'response_ref'):
            if not isinstance(prices.get(field), str) or not prices[field].strip():
                raise ValueError('Tool pricing requires ' + field)
    elif kind != 'website' or prices.get('source_url') != SOURCE:
        raise ValueError('Use verified account tool pricing or the official pricing source')
    checked = stamp(prices['verified_at'])
    age = now - checked
    if age < timedelta(0) or age > timedelta(days=7):
        raise ValueError('Pricing cache expired or future-dated; verify official prices')
    items = plan.get('items')
    if not isinstance(items, list) or not items:
        raise ValueError('plan.items must be a nonempty list')
    total, bound, lines = Decimal(0), Decimal(0), []
    for item in items:
        tool = item['tool']
        if not isinstance(tool, str) or not tool.strip():
            raise ValueError('Expected a nonempty tool name')
        spec = prices['tools'].get(tool)
        if not spec:
            raise ValueError('Missing verified price: ' + tool)
        unit = spec['unit']
        rate = number(spec['price'], tool + '.price')
        mode = spec.get('billing_mode', 'byLimit' if unit == 'item' else 'byCall')
        if mode not in ('free', 'byCall', 'byLimit'):
            raise ValueError(tool + ': unknown billing mode')
        if (mode == 'byLimit' and unit != 'item') or (mode != 'byLimit' and unit != 'call'):
            raise ValueError(tool + ': billing mode and unit disagree')
        if mode == 'free' and rate != 0:
            raise ValueError(tool + ': free mode requires zero price')
        calls = number(item['calls'], tool + '.calls', integer=True)
        if calls < 1:
            raise ValueError(tool + ': calls must be positive')
        if unit == 'item':
            # Total effective requested billing quantity, already summed over calls.
            maximum = number(item['max_rows'], tool + '.max_rows', integer=True)
            if maximum < 1:
                raise ValueError(tool + ': requested billable quantity must be positive')
            if 'expected_rows' in item and number(item['expected_rows'], tool + '.expected_rows', integer=True) != maximum:
                raise ValueError(tool + ': byLimit charges requests, not expected returns; remove expected_rows')
            quantity = maximum
            basis = 'requested_limit'
        else:
            if 'expected_rows' in item or 'max_rows' in item:
                raise ValueError(tool + ': per-call line must not include row counts')
            quantity = maximum = calls
            basis = 'planned_calls'
        cost, cost_bound = quantity * rate, maximum * rate
        total += cost
        bound += cost_bound
        lines.append({'tool': tool, 'calls': int(calls), 'unit': unit,
                      'quantity': int(quantity), 'maximum': int(maximum),
                      'price': str(rate), 'cost': str(cost),
                      'planned_cost_bound': str(cost_bound), 'basis': basis, 'billing_mode': mode})
    result = {'lines': lines, 'estimated_points': str(total),
              'planned_cost_bound': str(bound),
              'source_url': prices.get('source_url') if kind == 'website' else None,
              'source_kind': kind, 'source_tool': prices.get('source_tool') if kind == 'tool' else None,
              'verified_at': prices['verified_at']}
    if budget is not None:
        cap = number(budget, 'budget')
        # Budget feasibility uses the declared maximum, not a lower assumption.
        result['budget'] = {'points': str(cap), 'fits_planned_bound': bound <= cap,
                            'remaining': str(max(Decimal(0), cap - bound)),
                            'shortfall': str(max(Decimal(0), bound - cap))}
    return result


def fit_budget(prices, plan, budget, now=None):
    """Size a caller-defined, executable bundle; this does not select a strategy."""
    import copy

    if budget is None:
        raise ValueError('--fit-budget requires --budget')
    cap = number(budget, 'budget')
    fixed_items = plan.get('items')
    if not isinstance(fixed_items, list):
        raise ValueError('plan.items must be a list (may be empty for budget sizing)')
    repeatable = plan['repeatable']
    label = repeatable['label']
    if not isinstance(label, str) or not label.strip():
        raise ValueError('repeatable.label must be a nonempty string')
    # calculate validates current price provenance, freshness, scope and units.
    unit = calculate(prices, {'items': repeatable['items']}, now=now)
    base = calculate(prices, {'items': fixed_items}, now=now) if fixed_items else None
    fixed_cost = Decimal(base['planned_cost_bound']) if base else Decimal(0)
    unit_cost = Decimal(unit['planned_cost_bound'])
    limit = repeatable.get('max_units')
    if limit is not None:
        limit = int(number(limit, 'repeatable.max_units', integer=True))
    if unit_cost == 0 and limit is None:
        raise ValueError('A zero-cost bundle requires an explicit max_units')
    fixed_fits = fixed_cost <= cap
    units = (int((cap - fixed_cost) // unit_cost) if unit_cost else limit) if fixed_fits else 0
    if limit is not None:
        units = min(units, limit)
    items = copy.deepcopy(fixed_items)
    if units:
        for item in copy.deepcopy(repeatable['items']):
            item['calls'] = int(number(item['calls'], 'calls', integer=True)) * units
            for key in ('max_rows', 'expected_rows'):
                if key in item:
                    item[key] = int(number(item[key], key, integer=True)) * units
            items.append(item)
    fitted = calculate(prices, {'items': items}, budget=cap, now=now) if items else None
    cost = fixed_cost + units * unit_cost
    return {'mode': 'budget_sizing', 'label': label, 'units': units,
            'fixed_cost_bound': str(fixed_cost), 'unit_cost_bound': str(unit_cost),
            'budget_points': str(cap), 'fixed_plan_fits': fixed_fits,
            'planned_cost_bound': str(cost),
            'remaining': str(max(Decimal(0), cap - cost)),
            'shortfall': str(max(Decimal(0), fixed_cost - cap)),
            'fitted_plan': {'items': items}, 'calculation': fitted,
            'source_url': unit['source_url'], 'source_kind': unit['source_kind'],
            'source_tool': unit['source_tool'], 'verified_at': prices['verified_at']}


def check_request(plan, request, step):
    """Compare proposed args with the recorded confirmed plan, without calling MCP."""
    if plan.get('status') != 'confirmed':
        raise ValueError('Request plan is not recorded as confirmed')
    steps = plan.get('requests')
    if not isinstance(steps, list) or not steps:
        raise ValueError('plan.requests must be a nonempty list')
    if isinstance(step, bool) or not isinstance(step, int) or not 0 <= step < len(steps):
        raise ValueError('step is outside the recorded plan')
    expected = steps[step]
    for entry in (expected, request):
        if not isinstance(entry.get('tool'), str) or not entry['tool'].strip():
            raise ValueError('Expected a nonempty tool name')
        if not isinstance(entry.get('args'), dict):
            raise ValueError('Each request requires an args object')
    # Compare JSON representations: bool and number are different parameter types.
    def same(a, b):
        return json.dumps(a, sort_keys=True, ensure_ascii=False) == json.dumps(
            b, sort_keys=True, ensure_ascii=False)
    differences = []
    if expected['tool'] != request['tool']:
        differences.append('tool')
    for key in sorted(set(expected['args']) | set(request['args'])):
        if key not in expected['args'] or key not in request['args'] or not same(
                expected['args'][key], request['args'][key]):
            differences.append('args.' + key)
    return {'mode': 'request_check', 'step': step,
            'matches': not differences, 'differences': differences}


def render_fit(result, lang):
    if lang == 'zh':
        out = [f"预算：{result['budget_points']} AI 分析点数；固定成本按计划最多 {result['fixed_cost_bound']} AI 分析点数。",
               f"每个研究单元（{result['label']}）按计划最多 {result['unit_cost_bound']} AI 分析点数；可增加 {result['units']} 个。"]
        out.append((f"剩余 {result['remaining']} AI 分析点数。" if result['fixed_plan_fits'] else
                    f"必要固定成本超预算，差额 {result['shortfall']} AI 分析点数；当前组合不可行。"))
        out.append('仅测算指定组合，不代表实际返回数量或执行授权；实际扣点以账户账单为准。')
    else:
        out = [f"Budget: {result['budget_points']} AI Points; fixed planned cost up to {result['fixed_cost_bound']} AI Points.",
               f"Each unit ({result['label']}) has a planned cost up to {result['unit_cost_bound']} AI Points; {result['units']} additional unit(s) fit."]
        out.append((f"Remaining: {result['remaining']} AI Points." if result['fixed_plan_fits'] else
                    f"Required fixed usage exceeds the budget by {result['shortfall']} AI Points; this combination is infeasible."))
        out.append('Sizes only the supplied combination, not actual returned records or execution permission. Actual charges follow the account bill.')
    return '\n'.join(out)


def render(result, lang):
    zh = lang == 'zh'
    out = ['| 调用工具 | 用途与用量 | 预计 AI 分析点数 |' if zh else
           '| Tool | Purpose and usage | Estimated AI Points |',
           '| --- | --- | ---: |']
    for row in result['lines']:
        if row['unit'] == 'call':
            usage = (f"{row['calls']}次 × {row['price']} AI 分析点数/次 = {row['cost']} AI 分析点数" if zh else
                     f"{row['calls']} call(s) × {row['price']} AI Points/call = {row['cost']} AI Points")
        else:
            usage = (f"{row['calls']}次；合计{row['quantity']}条 × {row['price']} AI 分析点数/条 = {row['cost']} AI 分析点数" if zh else
                     f"{row['calls']} call(s); {row['quantity']} total records × {row['price']} AI Points/record = {row['cost']} AI Points")
        if row['basis'] == 'requested_limit':
            usage += ('（按请求量计费，非实际返回量）' if zh else ' (billed by requested quantity, not actual returns)')
        out.append(f"| `{row['tool']}` | {usage} | {row['cost']} |")
    label = '合计' if zh else 'Total'
    out.append(f"| **{label}** | | **{result['estimated_points']}** |")
    out.append(('费用依据：' if zh else 'Pricing source: ') +
               (result['source_tool'] if result.get('source_kind') == 'tool' else SOURCE) +
               ' (' + result['verified_at'] + ')')
    out.append('预计消耗，实际扣点以账户账单为准；本表不代表执行授权。' if zh else
               'Estimated usage; actual charges follow the account bill. This table does not authorize execution.')
    if 'budget' in result:
        b = result['budget']
        label = ('计划费用边界在预算内；剩余 ' if b['fits_planned_bound'] else '预算不足；差额 ') if zh else (
                 'Declared plan fits the budget; remaining ' if b['fits_planned_bound'] else 'Budget shortfall: ')
        amount = b['remaining'] if b['fits_planned_bound'] else b['shortfall']
        out.append(label + amount + (' AI 分析点数。' if zh else ' AI Points.'))
    return '\n'.join(out)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--prices')
    p.add_argument('--plan')
    p.add_argument('--check-request', help='JSON file containing the proposed {tool, args}')
    p.add_argument('--step', type=int, help='Zero-based index in plan.requests')
    p.add_argument('--lang', choices=['zh', 'en'], default='zh')
    p.add_argument('--budget')
    p.add_argument('--fit-budget', action='store_true',
                   help='Size plan.repeatable within the budget after fixed plan.items')
    p.add_argument('--now', help='Explicit as-of timestamp with timezone, for reproducible checks')
    p.add_argument('--json', action='store_true', help='Return calculation details')
    a = p.parse_args()
    if a.check_request:
        if not a.plan or a.step is None or a.fit_budget:
            p.error('--check-request requires --plan and --step; cannot combine with --fit-budget')
        try:
            with open(a.plan, encoding='utf-8') as f:
                plan = json.load(f)
            with open(a.check_request, encoding='utf-8') as f:
                request = json.load(f)
            result = check_request(plan, request, a.step)
        except (ValueError, KeyError, TypeError, AttributeError, OSError) as e:
            p.error('Cannot check request: ' + str(e))
        label = ('参数一致' if result['matches'] else '参数不一致，停止调用并核对计划') if a.lang == 'zh' else (
                 'Parameters match' if result['matches'] else 'Mismatch: stop and review the plan')
        print(json.dumps(result, ensure_ascii=False) if a.json else
              label + (': ' + ', '.join(result['differences']) if result['differences'] else ''))
        return 0 if result['matches'] else 1
    if not a.prices or not a.plan:
        p.error('--prices and --plan are required')
    try:
        with open(a.prices, encoding='utf-8') as f:
            prices = json.load(f)
        with open(a.plan, encoding='utf-8') as f:
            plan = json.load(f)
        now = stamp(a.now) if a.now else None
        result = (fit_budget(prices, plan, a.budget, now) if a.fit_budget else
                  calculate(prices, plan, a.budget, now))
    except (ValueError, KeyError, TypeError, OSError) as e:
        p.error('Cannot calculate: ' + str(e))
    rendered = render_fit(result, a.lang) if a.fit_budget else render(result, a.lang)
    print(json.dumps(result, ensure_ascii=False, indent=2) if a.json else rendered)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
