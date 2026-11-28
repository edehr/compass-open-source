---
description: >-
  Reference for the Case Studies list page — browsing, filtering, per-row
  actions, patient labels, and course designer controls.
icon: list
---

# Case Studies List

The Case Studies page lists all Case Studies available in your EdEHR instance. From here you can browse, search, and filter Case Studies, view or download patient records, and — if you have Course Designer mode enabled — create, import, and edit them.

***

## Table Columns

| Column          | Notes                                         |
| --------------- | --------------------------------------------- |
| **Name**        | Clickable link to the Case Study detail page. |
| **MRN**         | The patient's Medical Record Number.          |
| **Tags**        | Tag badges assigned to this Case Study.       |
| **Type**        | App type: EHR (clinical) or LIS (laboratory). |
| **Updated**     | Date the Case Study was last modified.        |
| **Description** | Truncated description text.                   |

***

## Finding What You Need

| Control         | How it works                                                                |
| --------------- | --------------------------------------------------------------------------- |
| **Search box**  | Filters by text in the name or description fields.                          |
| **Type radio**  | Switches the list between EHR (clinical) and LIS (laboratory) Case Studies. |
| **Tag filter**  | Narrows the list to Case Studies carrying a specific tag.                   |
| **Column sort** | Click any column header to toggle ascending/descending sort.                |
| **Pagination**  | Navigate through pages when the list is long.                               |

***

## Per-Row Actions

These actions appear on every row for all users.

| Button                       | What it does                                                                                                                                                  |
| ---------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **View** (eye icon)          | Opens a condensed, read-only view of all the patient's EHR records. Useful for quickly reviewing what data is in the case study without opening the full EHR. |
| **Download** (download icon) | Saves the Case Study as a `.json` file. Use this for backup or to share with colleagues.                                                                      |

***

## Course Designer Actions

These controls appear only when Course Designer mode is enabled.

### Creating or importing a Case Study

Click the **New** button in the top banner. A dialog opens where you enter a name, description, tags, and app type. After saving, EdEHR navigates to the new Case Study's detail page. The same dialog also lets you import a previously exported `.json` file.

### Editing case study metadata

Click the **Edit** (pencil icon) on a row to update the Case Study's name, description, and tags without opening the EHR.

### Editing EHR content

Click the **EHR Edit** (edit icon) on a row to open the Case Study inside the full EHR or LIS application. The pink banner confirms you are in case study edit mode. Use this to add or modify the simulated patient records — admissions, vitals, medications, lab results, nursing notes, and so on.

{% hint style="info" %}
**Edit (pencil)** updates metadata only. **EHR Edit** opens the clinical charting interface to modify the patient records. They are two different workflows.
{% endhint %}

***

## Patient Labels

Click the **Patient labels** (barcode icon) button in the banner to open a printable barcode label sheet in a new browser tab. The sheet includes labels for every patient currently visible in the filtered list. This is useful for distributing patient ID labels to students before a simulation lab.

The filter state affects which patients appear on the label sheet — use the Type, Tag, or search filters first to narrow the list to the patients you need labels for.

***

## Related Topics

* [Case Study Page: Overview for Course Designers](case-study-overview.md)
* [Creating Case Studies](creating-case-studies.md)
* [Editing Case Studies](editing-case-studies.md)
* [Editing EHR/LIS Content](../editing-ehr-lis-content/)
* [Case Study Management](case-study-management.md)
* [Understanding Case Studies](../../instructor-guides/instructor-dashboard/understanding-case-studies.md) — instructor-facing introduction
