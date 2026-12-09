"""Run the original practice exercises with Python 3.10+ (standard library only)."""
import argparse
import copy
import importlib.util
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent

def run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--id', help='Question ID, e.g. PYDSA-001; omit for all questions')
    parser.add_argument('--student', action='store_true', help='Test starter_files instead of solutions')
    parser.add_argument('--report', type=Path, help='Write the complete validation result as JSON')
    args = parser.parse_args()
    bank = json.loads((ROOT/'originals/questions.json').read_text(encoding='utf-8'))
    if args.id:
        bank = [q for q in bank if q['id'].upper() == args.id.upper()]
        if not bank: parser.error('Unknown question ID')
    total, failures, question_results = 0, [], []
    for question in bank:
        path = ROOT/question['starter_file' if args.student else 'solution_file']
        before = len(failures)
        try:
            spec = importlib.util.spec_from_file_location(question['id'],path)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            for index, test in enumerate(question['tests'],1):
                total += 1
                try:
                    actual = module.solve(*copy.deepcopy(test['args']))
                    # Compare JSON forms so True and 1 are not accidentally interchangeable.
                    if json.dumps(actual,sort_keys=True) != json.dumps(test['expected'],sort_keys=True):
                        failures.append(dict(id=question['id'],test=index,args=test['args'],expected=test['expected'],actual=actual))
                except Exception as error:
                    failures.append(dict(id=question['id'],test=index,error=f'{type(error).__name__}: {error}'))
        except Exception as error:
            failures.append(dict(id=question['id'],error=f'Could not load solution: {type(error).__name__}: {error}'))
        question_results.append(dict(id=question['id'],title=question['title'],passed=len(failures)==before))
    report = dict(questions=len(bank),tests_run=total,failed_tests_or_loads=len(failures),
                  mode='student' if args.student else 'reference_solutions',passed=not failures,
                  question_results=question_results,failures=failures)
    print(f"{len(bank)} questions | {total} tests | {len(failures)} failures")
    for failure in failures[:20]: print(json.dumps(failure,ensure_ascii=True))
    if args.report:
        args.report.parent.mkdir(parents=True,exist_ok=True)
        args.report.write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding='utf-8')
    return 1 if failures else 0

if __name__ == '__main__':
    raise SystemExit(run())
