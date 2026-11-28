---
description: >-
  A complete reference for the Case Study page — all tabs, all actions, and key
  concepts for course designers.
icon: notes-medical
---

# Case Study Page: Overview

If you are new to Case Studies, read the instructor-facing introduction first — it explains the core concepts (what a Case Study is, how it relates to Learning Objects and activities, and the two chart viewing modes) in plain language:

{% content-ref url="../../instructor-guides/instructor-dashboard/understanding-case-studies.md" %}
[understanding-case-studies.md](../../instructor-guides/instructor-dashboard/understanding-case-studies.md)
{% endcontent-ref %}

This page covers everything a course designer can configure and manage on the Case Study page.

***

## Tabs

| Tab                  | What to do here                                                                                                                       |
| -------------------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| **Content**          | Set the name, app type, and tags. Link or change the patient. View the case study description.                                        |
| **Patient Chart**    | Review the full simulated chart as an instructor or student would see it. Switch between timeline view and time-slice view.           |
| **Learning Objects** | See which Learning Objects are using this Case Study. Create a new Learning Object pre-linked to this Case Study.                     |
| **Creators**         | Write internal creator notes and view contributor credits. Not visible to faculty or students.                                        |
| **Details**          | Set the version number. View content statistics (which EHR pages contain data). Delete the Case Study when it is no longer in use.    |
| **Dispenser**        | (Conditional) Configure medication dispenser integration. Only appears when the dispenser feature is enabled for your EdEHR instance. |

***

## Actions

| Action                     | How to access                    | Notes                                                                                                                                                         |
| -------------------------- | -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Edit in EHR**            | Content tab or Patient Chart tab | Opens the full EHR in case study edit mode (pink banner confirms you are in edit mode). Use this to add or modify all clinical records.                       |
| **Configure**              | Page header                      | Opens a dialog to edit name, description, app type, tags, creator notes, contributors, and version. Also reachable from the Creators and Details tabs.        |
| **Duplicate**              | Page header                      | Creates a copy of the Case Study prefixed with "COPY OF". A new MRN is generated automatically. Use this to build a variation without modifying the original. |
| **Convert Units**          | Page header                      | Opens the unit conversion dialog to switch all measurements between imperial and metric.                                                                      |
| **Download**               | Page header                      | Exports the Case Study as a JSON file for backup or sharing.                                                                                                  |
| **Delete**                 | Details tab                      | Permanently removes the Case Study. Only available when no Learning Objects are linked to it.                                                                 |
| **Create Learning Object** | Learning Objects tab             | Creates a new Learning Object pre-linked to this Case Study.                                                                                                  |

***

## Key Concepts

### Description vs Faculty Notes

These two fields are easy to confuse but serve different purposes:

* **Description** (on this page, in the Configure dialog) — describes the **pedagogical goals** of the Case Study. This is for internal reference and is **not shown to students**.
* **Faculty Notes** (on the linked Learning Object) — notes for the instructors who will run the lesson. Faculty can read these; students cannot.

Use the Description to document what this patient scenario is designed to teach. Use Faculty Notes on the Learning Object to explain how to run it in class.

### Creator Notes

Use the Creator Notes field (in the Configure dialog, also shown on the Creators tab) to document the scenario timeline and authoring decisions for other content creators.

A useful approach is to write out the sequence of events: who entered which records and when. For example: _Admission at 0900 — Jane, RN does initial assessments. Doctor Perry sees the patient at 0915 and enters lab requisitions and medication orders. Lab results are prepared by Lenah, MLT at 1030._ This makes it much easier for collaborators to understand and maintain the case study over time.

### Tags

Tags categorize Case Studies for filtering in the Case Study list. Use them to group cases by course, year level, clinical focus, or any other category that helps your team find content quickly. Tags are set in the Configure dialog.

### Draft Warning

If a warning banner appears on the Case Study page, one or more EHR records were saved as drafts rather than completed entries. Students will encounter these as incomplete records. Open the Case Study in the EHR (Edit in EHR) and complete or remove the draft records before students access the activity.

### Version Number

The version field (in the Configure dialog, displayed on the Details tab) is a free-text field for signalling significant revisions to other content creators. Increment it manually when you make a meaningful change — for example, moving from `1.0` to `2.0` when a case study has changed substantially from its original form.

### Shared Across Learning Objects

A single Case Study can be linked to many Learning Objects. Before making changes to EHR content, check the **Learning Objects tab** to see all affected Learning Objects and activities. Changes to the patient chart take effect immediately for every activity using this Case Study.

***

## Related Topics

* [Understanding Case Studies](../../instructor-guides/instructor-dashboard/understanding-case-studies.md) — instructor-facing introduction
* [Creating Case Studies](creating-case-studies.md)
* [Editing Case Studies](editing-case-studies.md)
* [Editing EHR/LIS Content](../editing-ehr-lis-content/)
* [Case Study Management](case-study-management.md)
* [Linking a Case Study to a Learning Object](linking-case-study-to-a-learning-object.md)
* [Learning Objects: Overview for Course Designers](../working-with-learning-objects/learning-object-overview.md)
