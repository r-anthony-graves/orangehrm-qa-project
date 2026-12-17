# Testing Process Page

A public web page that shows how OrangeHRM was tested, from user story to defect: <https://r-anthony-graves.github.io/orangehrm-qa-project/>

[![The testing process page, following one user story to a test result that found a defect](images/testing-process-page.png)](https://r-anthony-graves.github.io/orangehrm-qa-project/)

## What it shows

| Section | What you can do |
|---|---|
| Overview | Follow one story through its requirement, the test plan, a test case, the result and the defect |
| User stories, Requirements, Test cases, Defects | Open any item and move between linked ones |
| Test plan | Read the whole plan |
| Traceability | See every test case with its story, requirement, result and defect, and filter for those that didn't pass |

Every item has its own address, such as `#TC-SITE-019`, so you can link straight to it.

## Where it comes from

The page is built from the documents in this repository, so there is nothing to update twice:

| On the page | Document |
|---|---|
| User stories and requirements | [Requirements](../requirements/orangehrm-requirements.md) |
| Test scenarios | [Test scenarios](../test-scenarios/test-scenarios.md) |
| Test plan | [Test plan](../test-plan/orangehrm-test-plan.md) |
| Test cases and results | [Test cases](../test-cases/orangehrm-test-cases.md), [traceability matrix](../traceability/requirements-traceability-matrix.md) and [execution summary](test-execution-summary.md) |
| What each automated test checks, and its limits | [Test knowledge base](../knowledge-base/README.md) |
| Defects | [Bug reports](../bug-reports/README.md) |

## Update it

After changing any of these documents, or a test file, run this from the repository root:

```powershell
python -m process_page
```

It writes `docs/index.html`. Commit that file with your change, and don't edit it by hand. To see whether the page is out of date without changing it:

```powershell
python -m process_page --check
```

If something doesn't add up, the build stops, names the problem and keeps the old page. Examples:

- A requirement has no user story, or a test case names a requirement that doesn't exist.
- A total in the execution summary doesn't match the test cases.
- A test case is marked as passed, but names a test that doesn't exist.
- A document uses formatting that the page can't show.

## Publish it

GitHub Pages serves the `docs/` folder of the `master` branch, so a merge publishes the new page within a few minutes. It doesn't use the GitHub Actions workflow in this repository.

## Limits

- The results are from the last recorded full run, not live.
- Nothing rebuilds the page automatically.
- The links to test code open the `master` branch, so they can be a few lines out until the page is rebuilt.

## Test the page

The page has its own tests, which need Playwright's Chromium but not OrangeHRM. They aren't part of the OrangeHRM suite, so they don't change its totals:

```powershell
python -m pytest process_page -o addopts=
```
