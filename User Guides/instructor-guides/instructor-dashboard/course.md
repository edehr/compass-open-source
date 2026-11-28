---
description: >-
  Reference for the Course page — lists all activities in a course, with
  controls for course properties, Skills Assessment mode, and navigation to
  individual activities.
icon: book-open
---

# Course Page

The Course page lists all activities in a course that the instructor has accessed. From here, instructors navigate to individual activities, manage course properties, and run Skills Assessments.

<figure><img src="../../.gitbook/assets/skill-assessment-instructor.png" alt="Course page — instructor view showing activity table with stopwatch Actions column and Skills Assessment active banner"><figcaption><p>Course page — instructor view (Skills Assessment active)</p></figcaption></figure>

***

## Page Header

The course title appears in the banner.

| Button                       | What it does                                                                                                                                                                                                 |
| ---------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Configure** (gear icon)    | Opens the Course Properties dialog. See [Courses List](course-list.md) for dialog details.                                                                                                                   |
| **Download** (download icon) | Downloads an archive of the entire course. See [How to download all student work for a course](https://edehr.gitbook.io/edehr-compass/user-guides/instructor-guides/instructor-dashboard/download-course-archive). |
| **Help** (? icon)            | Opens this documentation page.                                                                                                                                                                               |

The course description is shown below the banner. If no description has been entered, it displays as "(empty)".

***

## Skills Assessment Banner

Shown when a Skills Assessment is currently active. Displays a notice that Skills Assessment mode is active, with a tooltip describing what it restricts students to. The **END Skills Assessment** button (red) clears the assessment and restores normal access for all students.

***

## Activity Table

A sortable table listing every activity in the course that has a linked Learning Object. Activities without a Learning Object link are not shown.

| Column                | Notes                                                                          |
| --------------------- | ------------------------------------------------------------------------------ |
| **Name**              | A clickable link to the instructor activity page. Sortable A–Z / Z–A.          |
| **Instructions**      | The first 100 characters of the student instructions from the Learning Object. |
| **Feedback Viewable** | Whether students can see feedback for this activity ("Yes" or "No").           |
| **Updated**           | Last update timestamp. Sortable newest / oldest.                               |
| **Actions**           | Skills Assessment toggle. See below.                                           |

Sort state is persisted in the URL, so a page refresh or browser back navigation restores the current sort.

***

## Actions Column

The **Skills Assessment toggle** (stopwatch icon) enables or disables each activity for Skills Assessment mode. When no assessment is active, clicking the toggle shows a confirmation prompt. Activities included in an active assessment are highlighted green.

See [Skills Assessment Mode](skills-assessment-mode.md) for full details.

***

## Related Topics

* [Courses List](course-list.md)
* [Activity Page (Instructor View)](lms-instructor-activity.md)
* [Skills Assessment Mode](skills-assessment-mode.md)
