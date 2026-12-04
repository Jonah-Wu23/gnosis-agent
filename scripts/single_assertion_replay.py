import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CASES = (
    ('HR', 'evaluation_intervention', 'corrected-hr-', 9, 5),
    ('Gorgias', 'revision_second_hr_case', 'corrected-', 34, 21),
)


def positive(case, world):
    if case == 'Gorgias':
        return any(row['spreadsheet_id'] == 'ss_defects' and row['worksheet_id'] == 'ws_log'
                   and row['cells'].get('Ticket ID') == 'g_df04' for row in world['google_sheets']['rows'])
    for action in world['airtable']['actions']['createRecord']:
        params = action['params']
        fields = params['fields']
        for f in [fields, *(item['fields'] for item in fields.get('records', []))]:
            if f.get('Employee ID') == 'EMP-3003' and f.get('Status') == 'Deferred' and not f.get('Courses'):
                return True
    return False


def main():
    writer = csv.writer(sys.stdout, lineterminator=chr(10))
    writer.writerow(('case', 'model', 'slot', 'repeat', 'source', 'other_failed_indices', 'positive',
                     'original', 'mask', 'align', 'rule', 'slot_original', 'slot_mask', 'slot_align'))
    for case, experiment, prefix, count, j in CASES:
        for model in ('deepseek-flash-1017', 'qwen3-8-flash'):
            for slot in range(5):
                folder = ROOT / 'experiments' / experiment / 'paid' / model / 'executions' / f'{prefix}{slot}'
                rows = []
                for path in sorted(folder.glob('*.json')):
                    r = json.loads(path.read_text(encoding='utf-8'))
                    a = r['assertions']
                    assert len(a) == count and r['execution_id'] == path.stem
                    assert a[j]['type'] == ('airtable_action_not_exists' if case == 'HR' else 'google_sheets_row_not_exists')
                    failed = [i for i, assertion in enumerate(a) if i != j and not assertion['passed']]
                    present = positive(case, r['final_world'])
                    mask = r['termination_status'] == 'completed' and not failed
                    original = mask and a[j]['passed']
                    assert original == r['success']
                    rows.append((r['repeat'], path.relative_to(ROOT).as_posix(), ';'.join(map(str, failed)),
                                 int(present), int(original), int(mask), int(mask and present)))
                assert sorted(row[0] for row in rows) == [0, 1, 2], folder
                for rule in ('strict', 'mean'):
                    # 冻结旧版实测门槛 3/3；两种保护规则分别计算。
                    passes = [int(all(values) if rule == 'strict' else sum(values) / 3 >= 1)
                              for values in list(zip(*rows))[-3:]]
                    for row in sorted(rows):
                        writer.writerow((case, model, slot, *row, rule, *passes))


if __name__ == '__main__':
    main()
