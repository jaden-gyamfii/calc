# Coursework evidence

Use these headings to organise your own results and explanations. Replace
bracketed prompts and remove unused prompts. Supplied headings are permitted
reuse; the evidence and explanation must be your own. Refer to short saved
logs rather than pasting entire CI logs.

Staff will not open your private GitHub repository. Save PR pages and CI
runs as PDFs or screenshots, with short log excerpts, in `evidence/` and
give their paths below alongside the URLs.

Complete and commit this file with your other documentation before the final
release checks. Record the final release hash, CI run and fresh-checkout outcome
in the separately submitted `SUBMISSION.txt`, outside the repository, and
submit the final CI run as a separate PDF or screenshot.

## 1. Starting point and Git review

- Starting commit: [9ee42ff6a93aad2d85eb905e40d7a6aab6e3edfe]
- Reused lab files, tests and examples: [identify and acknowledge]
- Feature branch and PR: [name, URL and saved PR file in evidence/]
- Self-review: [what you checked in the diff and the outcome]

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: [R2(error handling) test_calculator.pt - test_unknown]
- Expected result and actual failure: [Expected ("Error", ,"UNKOWN_OPerations) Failed: NotImplementedError: Complete process_calculation for the coursework]
- Before/fix commits: [1573e989339c9fe2d308152a8599ea68a5db3278
]
- Failing/passing local runs: [commands, outcomes and saved log paths]
- Failing/passing CI runs: [https://github.com/jaden-gyamfii/calc/actions/runs/50140658572/job/154611917326?pr=5]
- CI diagnosis: [event - pull request, runner - linux, job - tests, failed step - Run the tests, useful log message - test_unknown() Failed error was FAILED test_calculator.py::test_unknown - NotImplementedError: Complete process_calculation for the coursework]
- Cause and implementation fix: [Cause: process_calculation is a placeholder and it raised NotImplementations Error instead of validating inputs]

## 3. Repeatable checks and local hook

- Common check script: [path and invocation used locally and in CI]
- Prerequisites and hook installation: [commands or README reference]
- Blocked commit attempt: [short transcript, base commit and working-tree state]
- Permitted commit after the fix: [short transcript and resulting hash]
- Hook limitations and independent CI checks: [your explanation]

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: [python3 batch_runner.py data/normal.csv evidence/normal_out.csv, python3 batch_runner.py data/mixed.csv evidnece/mixed_out.csv > mixed_out.txt]
- Container build/run commands and image tag: [README reference or commands]
- Input/output transfer: [how files enter and leave the container]
- Mixed-run interpretation: [summary- 8 records 4 succeeded 4 failed, one error- Record 2: DIVISION_BY_ZERO]
- Python version and Docker environment: [Python 3.12.3]

## 5. Container checks in CI during development

- Checked-out source commit and CI run: [hash, URL and saved file in evidence/]
- Test gate, image build and smoke-test outcomes: [steps and results]
- Smoke fixture and expected-output check: [paths and what is asserted]
- Failure handling: [why failed tests stop the build and wrong output fails CI]

## 6. Reproduction notes

- Checkout tested during development: [commit]
- Documented setup and commands tried: [README reference]
- Outcome and any limitations: [your results]

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
