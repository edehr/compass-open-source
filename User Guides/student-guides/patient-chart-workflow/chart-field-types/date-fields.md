---
description: >-
  How to enter and read chart fields that record a date, either during the
  simulation (such as a medication order's start day) or before admission (such
  as the last day a home medication was taken).
---

# Date Fields

Date fields record a date in the patient's story. There are two kinds:

* **Simulation dates** record something that happens during the stay, such as **Start day** on Medication orders. Day 0 is admission day.
* **Past dates** record something that happened before admission, such as **Last taken day** on the Best Possible Medication History (BPMH) page.

Both kinds use the same editor, for students and course designers alike.

![Two date fields and their editors. Day of event shows 2026-09-26 (Day 2); its dialog has Today, Tomorrow, Yesterday, and Unknown buttons, a Day number box, and Year, Month, Day boxes under Enter date. Last taken day shows 2026-09-22 (2 days before admission); its dialog has Admission day and Unknown buttons, Amount and Unit boxes under Time before admission, and Year, Month, Day boxes under Enter date.](../../../.gitbook/assets/date-field-editor.png)

***

## Where Date Fields Appear

Date fields appear on many EHR pages, including:

| Page                                    | Field                                               | Kind            |
| --------------------------------------- | --------------------------------------------------- | --------------- |
| Admission, diagnosis, location          | Admission day                                       | Simulation date |
| Medication orders                       | Start day, End day                                  | Simulation date |
| Lines and Devices                       | Day of insertion (for example, for a peripheral IV) | Simulation date |
| Genitourinary assessment                | Last voided day                                     | Simulation date |
| Gastrointestinal assessment             | NPO since day                                       | Simulation date |
| Requisitions                            | Date required                                       | Simulation date |
| Discharge summary                       | Discharge day                                       | Simulation date |
| Best Possible Medication History (BPMH) | Last taken day                                      | Past date       |
| Surgical History (Past Surgery table)   | Time since                                          | Past date       |

***

## How the Value Displays

The field shows its date and how that date relates to the stay:

| Kind            | Example                              |
| --------------- | ------------------------------------ |
| Simulation date | 2026-09-26 (Day 2)                   |
| Past date       | 2026-09-22 (2 days before admission) |

EdEHR works out the calendar date from the simulation clock. The day number, or the time before admission, stays the same.

***

## Entering a Date

Click **Edit** next to the field. A dialog opens, titled with the field's name.

### Quick Buttons

A quick button saves the value and closes the dialog in one click.

| Kind            | Buttons                                             |
| --------------- | --------------------------------------------------- |
| Simulation date | **Today**, **Tomorrow**, **Yesterday**, **Unknown** |
| Past date       | **Admission day**, **Unknown**                      |

**Unknown** clears the field. A button that doesn't apply is greyed out — for example, **Yesterday** on admission day.

### Relative Entry

| Kind            | What you enter                                                                                                       |
| --------------- | -------------------------------------------------------------------------------------------------------------------- |
| Simulation date | A **Day number**, where Day 0 is admission day.                                                                      |
| Past date       | An **Amount** and a **Unit** (years, months, weeks, or days) under **Time before admission** — for example, 2 years. |

### Enter Date

Type the **Year**, **Month**, and **Day**.

The relative entry and the date fill each other in as you type. Click **Save** to record the value, or **Cancel** to close the dialog without changes.

If the date is out of range, the dialog shows a message explaining why and **Save** stays disabled.

***

## Older Entries

Some past date fields held free text in earlier versions of EdEHR. Where a case study has older text such as "48 years", the field keeps showing that text until a date is entered.
