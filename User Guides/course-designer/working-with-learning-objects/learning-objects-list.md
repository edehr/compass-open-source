---
description: >-
  Reference for the Learning Objects list page — browsing, filtering, and
  searching all Learning Objects, plus creating and importing (course
  designers).
icon: list
---

# Learning Objects List

The Learning Objects page lists all Learning Objects available in your EdEHR instance. From here you can browse, search, and filter Learning Objects, navigate to a detail page, and — if you have Course Designer mode enabled — create or import new ones.

***

## Table Columns

| Column          | Notes                                                                    |
| --------------- | ------------------------------------------------------------------------ |
| **Name**        | Clickable link to the Learning Object detail page.                       |
| **Case Study**  | Clickable link to the Case Study linked to this Learning Object, if any. |
| **Tags**        | Tag badges drawn from the linked Case Study's tag list.                  |
| **Type**        | App type: EHR (clinical) or LIS (laboratory).                            |
| **Usage**       | Number of activities currently using this Learning Object.               |
| **Updated**     | Date the Learning Object was last modified.                              |
| **Description** | Truncated description text.                                              |

***

## Finding What You Need

| Control         | How it works                                                                         |
| --------------- | ------------------------------------------------------------------------------------ |
| **Search box**  | Filters by text in the name or description fields.                                   |
| **Type radio**  | Switches the list between EHR (clinical) and LIS (laboratory) Learning Objects.      |
| **Tag filter**  | Narrows the list to Learning Objects whose linked Case Study carries a specific tag. |
| **Column sort** | Click the **Name** or **Updated** column header to toggle ascending/descending sort. |
| **Pagination**  | Navigate through pages when the list is long.                                        |

***

## Course Designer Actions

These controls appear only when Course Designer mode is enabled.

### Creating a Learning Object

Click the **+** button in the top banner. A dialog asks for a name, description, and app type. After saving, EdEHR navigates directly to the new Learning Object's detail page where you can configure it further, write student instructions, and link a Case Study.

### Importing a Learning Object

Click the **Import** (upload icon) button. Select a `.json` file that was previously exported from EdEHR — either from your own instance or shared by a colleague. The imported Learning Object appears in the list and can be edited immediately. If the file includes resource files, the import dialog lists them and they are added to the new Learning Object. See [Learning Object Resources](learning-object-resources.md).

{% hint style="info" %}
If a Learning Object has no Case Study linked, students must search for their patient manually. Include a hint in the student instructions or tell students the patient name before class.
{% endhint %}

***

## Related Topics

* [Learning Objects: Overview for Course Designers](learning-object-overview.md)
* [Creating Learning Objects](creating-learning-objects.md)
* [Editing Learning Objects](editing-learning-objects.md)
* [Understanding Learning Objects](../../instructor-guides/instructor-dashboard/understanding-learning-objects.md) — instructor-facing introduction
