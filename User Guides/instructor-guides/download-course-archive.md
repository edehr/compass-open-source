---
description: >-
  How to download an archive of an entire course from the Course page — every
  activity, its Learning Object and Case Study, and each class list with
  student work and evaluation notes.
icon: file-arrow-down
---

# Downloading a Course Archive

The Course page has a **Download** button that saves an archive of the entire course to your computer as a single file. EdEHR does not have an in-app archive or delete feature for courses, so this download is how you keep a complete record of a course, for example at the end of a term.

## What the archive includes

* Every activity in the course.
* The Learning Object and Case Study linked to each activity.
* The class list for each activity, including each student's work and the instructor's evaluation notes.
* Student names.

{% hint style="warning" %}
The archive contains student names. Store and share the file the way you would any other student record.
{% endhint %}

## Downloading the archive

1. Open the Course page for the course you want to archive.
2. Click the **Download** (download icon) button in the course banner, between **Configure** (gear icon) and **Help** (? icon).
3. Your browser saves a `.json` file named `Extract-Course__<course name>.json`, for example `Extract-Course__Intro_to_EHR.json`.

![Course page banner with the Download button highlighted and the downloaded Extract-Course__Intro_to_EHR.json file shown in the browser's download panel](../.gitbook/assets/course-page-download-button.png)

Hovering over the **Download** button shows a tooltip that describes what the archive contains:

![Download button tooltip describing the course archive contents and noting that the file contains student names](../.gitbook/assets/course-page-download-tooltip.png)

## Other downloads

The course archive covers every activity at once. To download data for a single activity instead, use **Export notes** on that activity's class list. It downloads a CSV of evaluation notes and can optionally also download a full JSON file of the activity's data. See [Activity Page (Instructor View)](../page-reference/lms-instructor-activity.md) and [Downloading Evaluation Data](../evaluating-student-work.md#downloading-evaluation-data).

If your school requires older course data to be removed from EdEHR, contact [support@edehr.org](mailto:support@edehr.org).

## Related Topics

* [Course Page (Instructor View)](../page-reference/course.md)
* [Getting Started as an Instructor](getting-started-as-an-instructor.md#wrapping-up-a-term)
* [Evaluating Student Work](../evaluating-student-work.md)
