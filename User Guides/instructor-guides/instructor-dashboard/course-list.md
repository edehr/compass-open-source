---
description: >-
  Reference for the Courses List page — shows every LMS course the current user
  has accessed that contains EdEHR content, with links to each course and access
  to course properties.
icon: books
---

# Courses List

The Courses page lists every LMS course the current user has interacted with that contains EdEHR content. From here, instructors navigate to a specific course to manage its activities.

<figure><img src="../../.gitbook/assets/course-list-instructor.png" alt="Courses list — instructor view showing name, description, and gear icon actions column"><figcaption><p>Courses list — instructor view</p></figcaption></figure>

***

## Page Content

The page displays a table with the following columns:

| Column          | Notes                                                                                               |
| --------------- | --------------------------------------------------------------------------------------------------- |
| **Name**        | A clickable link to the Course page for that course. Names longer than 40 characters are truncated. |
| **Description** | The course description. Truncated to 240 characters. Read-only.                                     |
| **Actions**     | A gear icon button to open the Course Properties dialog.                                            |

The currently selected course row is highlighted.

***

## Course Properties Dialog

Open the Course Properties dialog from the gear icon on any row. Course designers can edit the course name and description. Instructors who are not course designers see the dialog in view-only mode.

**Editable fields (course designers only):**

* Course name
* Course description

**Read-only LMS metadata:**

| Field                  | Description                                                           |
| ---------------------- | --------------------------------------------------------------------- |
| LMS course name        | The name the LMS provided when the link was first activated.          |
| LMS course description | The description from the LMS.                                         |
| LMS course ID          | The internal ID from the LMS. Useful for support and troubleshooting. |
| LMS type               | The LMS course type as reported by the LMS.                           |

***

## Key Behaviours

* Courses appear in the order the user accessed them. There is no user-controlled sort on this page.
* Clicking a course name navigates to the Course page for that course.
