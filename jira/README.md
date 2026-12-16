# Jira and Xray import

| File | What it is |
|---|---|
| `01-epics-and-stories.csv` | 11 epics and 31 user stories with acceptance criteria |
| `02-xray-tests.csv` | 48 Xray tests (25 manual with steps, 23 automated API tests) |
| `user-stories.md` | The same content, readable, plus the coverage gaps |

All three are generated from `docs/` by `scripts/build_jira_export.py`. Edit the documents, then re-run it.

The import is two steps because a test can only be linked to a story that already has a Jira key.

## 1. Import epics and stories

You need Jira administrator rights. Use a test project first.

1. **Settings > System > External System Import > CSV**, and choose `01-epics-and-stories.csv` (comma delimiter, UTF-8).
2. Map the columns: `Issue Id` to Issue Id, `Issue Type` to the work type field, `Summary`, `Description`, `Priority`,
   `Parent` to Parent, and both `Labels` columns to Labels.
3. Check that the stories appear under their epics.

## 2. Link and import the tests

1. In Jira, search `project = YOURKEY AND issuetype = Story` and export the results as CSV.
2. Build the linked file:

   ```powershell
   python scripts/build_jira_export.py --jira-export C:\path\to\export.csv
   ```

   It writes `jira/03-xray-tests-linked.csv`, and stops with a message if any story is missing from the export.
3. Install the Xray add-on, then open its **Test Case Importer** and choose that file.
4. Map the columns:

   | CSV column | Xray field |
   |---|---|
   | `Issue Id` | Issue Id (groups the step rows of one test) |
   | `Summary`, `Test Type`, `Priority`, `Labels`, `Description` | the same names |
   | `Test Repository Folder` | Test Repository Folder (tick the option to create missing folders) |
   | `Action`, `Data`, `Result` | Xray Test Step Fields |
   | `Unstructured Definition` | Unstructured Definition |
   | `Link Tests` | the "Link tests" requirement link |
   | `Story ID` | leave unmapped |

You need the **Make Bulk Changes** and **Create Issues** permissions. See the
[Xray Test Case Importer documentation](https://docs.getxray.app/display/XRAYCLOUD/Importing+Tests+using+Test+Case+Importer).

## Matching Postman tests

The `OrangeHRM - User Stories` Postman collection has one folder per story, using the same `US-...` ids.
See `docs/test-execution/postman-collections.md`.

## Not verified

These files have been checked against the source documents, but **not imported into a real Jira or Xray**. Screen and field
names differ between Jira versions, and the Xray documentation does not spell out the step column names. Import two or three
tests first (copy the header and a few groups into a small file) before importing all of them.

Test run results (Pass, Deferred and so on) are not imported; in Xray they belong to test executions.
