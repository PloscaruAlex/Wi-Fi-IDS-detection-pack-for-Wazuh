import csv
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
with (ROOT / 'evidence' / 'regression_results.csv').open() as file:
    results = list(csv.DictReader(file))
tp = tn = fp = fn = passed = errors = 0
for case in results:
    expected, actual = case['expected'], case['actual']
    passed += case['status'] == 'PASS'
    if actual == 'ERROR':
        errors += 1
        continue
    if expected != 'no alert' and actual != 'no alert':
        tp += 1
    elif expected == 'no alert' and actual == 'no alert':
        tn += 1
    elif expected == 'no alert':
        fp += 1
    else:
        fn += 1
def pct(a, b):
    return f'{100*a/b:.2f}%' if b else 'N/A'
print('========== DETECTION PERFORMANCE ==========')
print(f'Total test cases: {len(results)}')
print(f'Passed tests: {passed}')
print(f'Failed tests: {len(results)-passed}')
print(f'Execution errors: {errors}')
print(f'True positives: {tp}')
print(f'True negatives: {tn}')
print(f'False positives: {fp}')
print(f'False negatives: {fn}')
print(f'Regression pass rate: {pct(passed, len(results))}')
print(f'Detection accuracy: {pct(tp+tn, tp+tn+fp+fn)}')
print(f'Precision: {pct(tp, tp+fp)}')
print(f'Recall: {pct(tp, tp+fn)}')
print(f'False-positive rate: {pct(fp, fp+tn)}')
if errors:
    print('Warning: execution errors excluded from binary metrics.')
