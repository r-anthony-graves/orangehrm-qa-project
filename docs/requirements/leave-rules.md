# Leave Rules

What OrangeHRM 5.9.1 does when someone books leave, and what it leaves for a company to decide.

**This is not a company policy.** The project has no written leave policy to test against. The rules below are what the local OrangeHRM does with its standard settings: the leave year is January 1 to December 31, Saturday and Sunday aren't working days, and there are no holidays unless one is added.

## What OrangeHRM enforces

| Rule | What happens | Test |
|---|---|---|
| Nobody can take more leave than they have | Asking for more shows "Leave Balance Exceeded". Using the last day is fine | `test_leave_balance_is_the_limit` |
| Weekends don't use leave | Friday to Monday uses 2 days | `test_weekends_do_not_use_leave` |
| Leave needs at least one working day | Saturday to Sunday is refused with "No Working Days Selected" | `test_weekend_only_leave_is_refused` |
| Holidays don't use leave | Tuesday to Thursday around a Wednesday holiday uses 2 days | `test_holidays_do_not_use_leave` |
| A day can be split | A morning and an afternoon are two requests and use up 1 day. The same half can't be booked twice | `test_two_half_days_make_one_day` |
| Leave can't overlap | A second request for the same day is refused | `test_overlapping_leave_is_refused` |
| Each leave year has its own balance | Leave across December 31 needs enough days in both years | `test_leave_across_the_year_end_needs_both_years` |
| Days already used can't be taken away | An entitlement can't be set below the days used | `test_entitlement_cannot_drop_below_the_days_used` |
| A decision needs a current request | A supervisor can't approve leave that was cancelled a moment ago | `test_cancelled_leave_cannot_be_approved_from_an_old_screen` |

The first one refuses the request. It isn't only a warning, so nobody can go into a negative balance by applying.

Also seen while trying things by hand, but not covered by a test: leave can be booked for dates that have passed, and as far ahead as December 31 of next year.

## For a company to decide

OrangeHRM doesn't answer these questions. They would need a policy, and then tests of their own:

- **Notice:** how many days ahead must leave be requested?
- **Backdating:** may someone book leave after taking it, and who agrees to it?
- **Carry-over:** what happens to unused days on December 31?
- **Cover:** how many people in one team may be away at once?
- **Evidence:** when does sick leave need a doctor's note?
- **Leavers:** what happens to booked or unused leave when someone leaves?

Related: [requirements](orangehrm-requirements.md), Epic 5 (Leave Management) and Epic 18 (Human Error).
