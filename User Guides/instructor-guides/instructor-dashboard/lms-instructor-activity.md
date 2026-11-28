---
description: >-
  Reference for the Activity page — the instructor's landing page when opening
  an EdEHR link from the LMS. Covers the tab-style navigation, class list,
  SimTiming, student view, and evaluation actions.
icon: calendar-check
---

# Activity Page

The Activity page is the primary landing page for instructors who open an EdEHR link from their LMS. It is also reached by selecting an activity from the Courses list inside EdEHR.

Each activity represents one pairing: a class roster linked to a Learning Object. Students who click the same LMS link land in the EHR or LIS charting interface directly — they never see this page.

![Activity page — Content tab showing case study, class list summary, SimTiming status, and student instructions](../../.gitbook/assets/lms-instructor-activity.png)

***

## Top Navigation

A tab-style navigation bar at the top of the page shows the three linked records for this activity: **Activity**, **Learning Object**, and **Case Study**. Clicking any of these navigates directly to that record's detail page, making it easy to move between the activity and its configuration without using the sidebar.

***

## Page Header

The activity title (drawn from the linked Learning Object name) and a timestamp appear at the top of the page.

Three buttons are available to instructors:

| Button                          | What it does                                                                                                                                                                                   |
| ------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Configure** (gear icon)       | Opens a dialog to change the activity title, description, or which Learning Object this activity is linked to. If students are already enrolled, a confirmation prompt warns before relinking. |
| **Student view** (student icon) | Switches the instructor into the student-facing EHR or LIS charting interface. See [Student view](lms-instructor-activity.md#student-view) below.                                              |
| **Help** (? icon)               | Opens the documentation for this page.                                                                                                                                                         |

***

## Tabs

The activity page has four tabs: **Content**, **Class List**, **SimTiming™**, and **Details**.

### Content

The Content tab provides an at-a-glance summary of the activity's current state.

**Case Study** — shows the name and key demographics of the patient from the linked case study: name, MRN, date of birth, and gender. An info button reveals the full patient summary (weight, code status, allergies, diagnosis, risks, PHN, location). This section is visible whenever a case study is attached to the Learning Object.

**Class List summary** — two side-by-side cards. The left card shows the total number of students enrolled, with a direct link to the Class List tab, and a submitted count (e.g. "3 of 12 submitted"). The right card shows the date and time of the most recent student activity, or "No activity yet" if the class list is empty.

**SimTiming status** — reflects the current simulation time state for this activity. There are four possible states:

| State                                  | What it shows                                                                                                          |
| -------------------------------------- | ---------------------------------------------------------------------------------------------------------------------- |
| **Self-paced**                         | Students navigate stages independently. No instructor action is needed.                                                |
| **Sim active (instructor-controlled)** | The current stage name, the time visible to students, and whether the countdown is Running (green) or Paused (yellow). |
| **Sim not started**                    | A message that SimTiming has not been activated. Go to the SimTiming tab to start it.                                  |
| **Sim not configured**                 | A message that the linked Learning Object does not define simulation stages.                                           |

**Faculty Notes** — the instructor-facing notes attached to the Learning Object. Visible only to instructors; students do not see this text. When a simulation stage is active, stage-specific notes appear first, followed by the base (non-stage) notes.

**Resources** — the resource files attached to the Learning Object, with a note that only students enrolled in a course that uses the Learning Object can download them. Click the title of a file to download it. This card appears only when the Learning Object has resource files. Course designers add them on the Learning Object's Resources tab; see [Learning Object Resources](../../course-designer/working-with-learning-objects/learning-object-resources.md).

**Student Instructions** — the instructions students see when they open the activity. When a simulation stage is active, stage-specific instructions appear first, followed by the base Learning Object description. Shows "No student instructions configured" if neither source has content.

***

### Class List

Shows every student who has accessed this activity through the LMS.

**Feedback Viewable toggle**

The Feedback Viewable toggle controls whether students can see the instructor's feedback and grading for this activity.

| State | Label        | Effect                                                                                                                              |
| ----- | ------------ | ----------------------------------------------------------------------------------------------------------------------------------- |
| Off   | **Hidden**   | Students cannot see any feedback or evaluation data the instructor has entered.                                                     |
| On    | **Viewable** | Students can see the instructor's feedback. It appears in the charting area, above the patient banner at the top of the EHR screen. |

Changes take effect immediately. This is a per-activity setting.

**Header row**

A summary line shows the total number of students and how many have submitted. Three bulk actions apply to the whole class at once, each requiring confirmation:

| Action           | What it does                                                                                                                                                                                                                              |
| ---------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Allow all**    | Unsubmits and reopens the activity for all students simultaneously.                                                                                                                                                                       |
| **Force all**    | Force-submits all students simultaneously.                                                                                                                                                                                                |
| **Export notes** | Downloads a CSV of evaluation data for all students. The CSV includes given name, family name, LMS user ID, EdEHR ID, evaluation notes, time to complete, and last update. Optionally also exports a full JSON file of all activity data. |

**Per-student rows**

Each row shows the student's name, a status indicator, the date of their last edit, and a truncated preview of any evaluation notes. The status column shows:

* For submitted activities: time to complete (hours:minutes:seconds).
* For self-paced SimTiming activities: the student's current simulation stage.
* Otherwise: blank.

Per-student actions:

| Action               | When available                                                                                                        |
| -------------------- | --------------------------------------------------------------------------------------------------------------------- |
| **Evaluate**         | Always. Opens the instructor evaluation panel outside the EHR.                                                        |
| **Evaluate in EHR**  | Always. Opens the student's work inside the full EHR or LIS charting interface.                                       |
| **Send back**        | Only when the student has submitted. Unsubmits the assignment and returns it to the student for further work.         |
| **Force submission** | Only when the student has not yet submitted. Locks the student out of further editing so the instructor can evaluate. |
| **Download**         | Always. Downloads a raw JSON file of that individual student's work.                                                  |

***

### SimTiming™

This tab appears only when the linked Learning Object has a case study attached.

For a full description of SimTiming modes, controls, and stage management, see [SimTiming™](simtiming.md).

***

### Details

Shows the created and last-updated timestamps for this activity record.

***

## Student View

The **Student view** button (student icon in the page header) switches the instructor into the student-facing EHR or LIS charting interface. A **Return to my role** button is always visible, allowing the instructor to come back to the instructor view at any time.

Three common reasons to use student view:

* **Preview the student experience.** The view is exactly what a student sees, which helps instructors verify that instructions, case data, and stage content are correct before class.
* **Pre-class demonstration.** Instructors can work through the EHR on a projector during class, then use **Reset instructor's data** from the navigation menu to clear any entries made, leaving a clean slate for subsequent demonstrations.
* **Explore the EHR.** Instructors who are new to electronic health records can use student view to navigate and learn the charting system at their own pace.

***

## Unlinked Activity

If an activity has no Learning Object linked yet, the instructor is redirected to a selection screen rather than the normal activity view. From there they can browse and select a Learning Object to link. Once linked, the page reloads to the normal activity view.

***

## Dispenser Tab

When an activity is connected to a pharmacy dispenser integration, an additional **Dispenser** tab appears on the activity page. This tab is not covered here. See the dedicated Dispenser section for details.

***

## Troubleshooting

**A student says they cannot edit their work.**

This most commonly happens when a student pressed the Submit button and confirmed the submission, which locks them out of further editing. Use the **Send back** button in that student's row on the Class List tab to unsubmit their work and return it to them.

**An activity has no Learning Object linked.**

The instructor is redirected automatically to a Learning Object selection screen. Select a Learning Object from the list to link it and proceed to the normal activity view.

**Relinking the Learning Object after students have enrolled.**

The Configure dialog warns before applying the change. After confirming, the activity reloads with the new Learning Object. Existing student work is not affected, but the case study and instructions will reflect the newly linked Learning Object.

***

## Related Topics

* [Managing Activities](managing-activities.md) — activity management detail
* [Evaluating Student Work](evaluating-student-work.md) — evaluation workflow and panel details
* [Skills Assessment Mode](skills-assessment-mode.md) — restricting activity access by skill level
* [SimTiming™](simtiming.md) — simulation time controls
