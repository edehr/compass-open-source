---
description: >-
  What a Learning Object is, how it relates to activities and case studies, and
  everything a course designer can configure on the Learning Object page.
icon: book-bookmark
---

# Learning Objects: Overview

If you are new to Learning Objects, start with the instructor-facing explanation first — it covers the core concepts (the lesson plan analogy, the relationship between activities, Learning Objects, and Case Studies) in plain language:

{% content-ref url="../../instructor-guides/instructor-dashboard/understanding-learning-objects.md" %}
[understanding-learning-objects.md](../../instructor-guides/instructor-dashboard/understanding-learning-objects.md)
{% endcontent-ref %}

This page picks up from there and covers what course designers can configure and manage.

***

## What a Course Designer Can Do

Course designers have full edit access to Learning Objects. The actions available are:

| Action                         | How to access                                                                                                                                                                              |
| ------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Edit**                       | Button in the page header. Opens a dialog to change the name, description, faculty notes, creator notes, and app type.                                                                     |
| **Duplicate**                  | Button in the page header. Creates a copy prefixed with "COPY OF", including any resource files. Useful when building a variation of an existing lesson plan.                              |
| **Download**                   | Button in the page header. Exports the Learning Object (with its linked Case Study, if any, and its resource files) as a JSON file. Use this for backup or migration.                      |
| **Delete**                     | Available on the Details tab, only when no activities are referencing this Learning Object.                                                                                                |
| **Change / Select Case Study** | Button on the Content tab. Opens a dialog to pick or replace the linked Case Study. If activities are already using this Learning Object, a warning is shown before the change is applied. |

***

## Tabs

| Tab                      | What to do here                                                                                                                                                |
| ------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Content**              | Set the name, app type, and link or change the Case Study.                                                                                                     |
| **Student Instructions** | Write the rich-text instructions students will read inside any activity using this Learning Object.                                                            |
| **Resources**            | Attach files, such as readings, forms or rubrics, that students can download. See [Learning Object Resources](learning-object-resources.md).                   |
| **Faculty Notes**        | Write notes for instructors who will run this lesson. Faculty can read these but cannot edit them.                                                             |
| **Creators**             | Write internal notes for other content creators. Not visible to faculty or students.                                                                           |
| **SimTiming™**           | Configure how simulation time progresses through stages. Only available when a Case Study is linked. See [Configuring SimTiming™ Stages](simtiming-stages.md). |
| **Details**              | See which activities are using this Learning Object. Also where you delete it when it is no longer in use.                                                     |

***

## Key Concepts

**App type** controls which EHR screens are available to students in this Learning Object.

**Case Study (optional):** Links to a Case Study record that supplies the patient's simulated health records. Without one, students must search for the correct patient themselves. A single Case Study can be shared across many Learning Objects.

**Shared across activities:** Because many activities can use the same Learning Object, changes to student instructions, faculty notes, or the linked Case Study affect every activity using it. Check the **Details** tab to see all affected activities before making changes.

**SimTiming™** is only active when a Case Study is linked. It lets you define simulation stages that control what students see and when. See [Configuring SimTiming™ Stages](simtiming-stages.md) for the full authoring workflow.

***

## Related Topics

* [Creating Learning Objects](creating-learning-objects.md)
* [Editing Learning Objects](editing-learning-objects.md)
* [Managing Learning Objects](managing-learning-objects.md)
* [Working with Case Studies](../working-with-case-studies/)
* [Configuring SimTiming™ Stages](simtiming-stages.md)
* [Learning Object Resources](learning-object-resources.md)
* [SimTiming™ (Instructor Guide)](../../instructor-guides/instructor-dashboard/simtiming.md)
