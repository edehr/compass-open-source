---
hidden: true
icon: flag-checkered
---

# Getting Started as an Instructor

In plain terms: **your students practice real clinical documentation on a simulated patient chart, and you can review and evaluate exactly what they entered** — all without any risk to a real patient's record, nor any risk to the case study, nor to other students work. How you use that for teaching is entirely up to you; EdEHR doesn't tell you how to run your course.

This page is your first-contact orientation: what's already done for you, what you'll see the first time you open an Activity, and the handful of behaviours worth knowing before you're in front of a class.

***

## What's Already Set Up for You

You can expect that your Course Designer has already set up the link in your LMS to open the correct EdEHR content.

* A **Course Designer** typically builds the EdEHR content (in EdEHR lingo, the Learning Object and Case Study), and the links in your LMS are all set up ahead of time.
* If the activity uses **SimTiming™** — EdEHR's feature for releasing a Case Study's content in stages over simulated time — you'll find it in one of three modes: **Not configured** (no stages defined; nothing for you to do), **Self-paced** (students move through stages on their own; no instructor action needed), or **Instructor-controlled** (you activate and advance the stages for the whole class — the SimTiming tab prompts you with an **Activate SimTiming™** button, so there's nothing to set up in advance). See [SimTiming™](instructor-dashboard/simtiming.md) for the full picture.
* A Course Designer may also leave **faculty notes** that you can easily see on the Activity page.

***

## Terms You'll See

| Term                | What it means                                                                                                                                                  |
| ------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **LMS**             | Your school's Learning Management System (Canvas, Moodle, Brightspace, and others) — where students and instructors click the link into EdEHR.                 |
| **Activity**        | One EdEHR assignment, linked to a single LMS item. This is what you land on when you click the LMS link.                                                       |
| **Learning Object** | The instructional layer connecting an Activity to a Case Study — sets student instructions, faculty notes, and which parts of the case are visible.            |
| **Case Study**      | The patient chart itself — built once, reused across terms and activities. (You may occasionally hear this called a "seed" — same thing, older/internal name.) |
| **Class List**      | The tab on your Activity page listing every student who has accessed it, with their submission and evaluation status.                                          |
| **SimTiming™**      | A feature that releases a Case Study's content to students in stages over simulated time, instead of all at once.                                              |

***

## Your First Click

Clicking the EdEHR link from your LMS takes you directly to your **Activity page** — your class roster and case name, one page per LMS assignment link. For a full walkthrough of everything on that page, see [Activity Page](instructor-dashboard/lms-instructor-activity.md) and [Managing Activities](instructor-dashboard/managing-activities.md).

If you are the first instructor to open a newly created activity, you may land on a screen asking you to choose a Learning Object yourself, instead of your class list. That's expected — the link hasn't been connected yet, not a sign that something is broken. See [Managing Activities](instructor-dashboard/managing-activities.md) for what to do there.

***

## Try It Yourself First: Student View

Before you're in front of a class, the **Student View** button lets you see and use the exact student experience yourself. It's useful for three reasons:

* **Previewing** exactly what your students will see.
* **Rehearsing a live walkthrough** in front of the class before releasing students to work independently.
* **Low-stakes self-training** if you're new to digital charting yourself.

Whichever reason brings you there, it's safe to play, practice, or experiment in the same Activity your students will use: using Student View, then resetting your own preview data, only ever affects your own activity data — never any student's.

***

## Student Work Is Completely Isolated

A common worry on first contact: _will one student's mistake ruin the case for everyone else?_ No. Every student works in their own private workspace layered on top of the Case Study. No student can see, affect, or corrupt another student's chart entries, and nothing a student does ever changes the reusable Case Study template.

One related, positive detail: if a Case Study is corrected or updated after students have started — for example, a Course Designer fixes a mistake — that update reaches students immediately. They don't need to restart or reload to see the correction. This only ever affects the shared, read-only Case Study content; it never touches or overwrites anything a student has personally entered.

***

## Watching Your Class Work

You don't need to keep refreshing the page to see progress:

* The **Class List** updates live as students work and submit.
* Opening an individual student's work (**Evaluate in EHR**) shows it updating live as they save records.

See [Managing Class Lists](instructor-dashboard/managing-class-lists.md) for everything the Class List shows. One limit worth knowing up front: the Class List only lists students who have actually accessed the activity through the LMS at least once — EdEHR has no way to know about a student who's never opened it. To find who has not yet submitted, simply scan the list.

***

## Feedback Visibility: Useful for Multi-Section Courses

![Class List tab showing the Feedback viewable toggle set to Viewable, and the Apply to whole class row with unlock, lock, and download icon buttons](../.gitbook/assets/feedback-viewable-toggle.png)

The **Feedback viewable** toggle on the Class List tab (Hidden / Viewable) controls whether students can see your feedback and grading. It's a live, instantly-reversible gate: any feedback you've already written becomes visible to that student the moment you switch it to Viewable, and hides again the moment you switch it back. There's no separate "release" step.

This matters most if your course runs **multiple sections on the same Activity**. For example, a morning class and an afternoon class. You can grade the morning section with feedback switched to Hidden, and only switch it to Viewable for everyone once you have graded both sections. This keeps morning students from tipping off the afternoon section about what was flagged, before the afternoon section has even submitted.

***

## Evaluating and Grading

Full walkthrough: [Evaluating Student Work](instructor-dashboard/evaluating-student-work.md). A few things worth knowing before your first evaluation:

* The Class List gets you into evaluation, and the evaluate page lets you navigate through the list with Prev/Next.
* **Evaluate** opens a condensed view focused on the student's work. **Evaluate in EHR** opens the student's actual chart in the full charting interface, for when you need to see an entry in context.
* Most institutions develop a grading rubric in a separate document and copy/paste the relevant lines into EdEHR's evaluation notes.
* Evaluation notes are editable at any time, not one-shot.
* All the major LMS applications allow instructors to import grading via CSV file.
* When a student's work is submitted the student is blocked from making further edits. Instructors can unlock (or send back) one student at a time or the whole class.
* Reopening a student's work with **Send back** will not erase your prior evaluation notes.

***

## If Something Doesn't Look Right

A few day-one issues, and what they usually mean:

* **A student says they can't edit or add to the chart anymore.** The only cause is an accidental submit — the student sees "Status: closed for edits" and no longer has Edit or Add buttons. Fix: use **Send back** on that student's row. It reopens just that one student without affecting the rest of the class.
* **"Activity is not connected to content."** The Course Designer needs to establish the connection — see [Creating your first EdEHR Activity](../course-designer/creating-your-first-edehr-activity/).
* **The session opens in a small iframe.** This is an LMS connection configuration issue — see the LMS Admin setup guide for your platform.
* **Students see no records, or fewer than expected.** This can happen if SimTiming is configured but set to a simulation time earlier than the records in question — for example, records at patient time 3pm won't show until SimTiming reaches 3pm.

For anything else, see [Troubleshooting Common Issues](troubleshooting-common-issues.md), or contact [support@edehr.org](mailto:support@edehr.org) — or your institution's own designated EdEHR specialist, if one exists.

***

## Wrapping Up a Term

EdEHR provides the means to archive (download) all course data on the Course page, or all class data on the Class List page — see [Downloading a Course Archive](instructor-dashboard/download-course-archive.md) and [Evaluating Student Work](instructor-dashboard/evaluating-student-work.md#downloading-evaluation-data). The Course page download includes every activity in the course along with its linked Learning Object and Case Study, plus the full class list for each activity — student work, evaluation notes, and student names included. Because it contains student names, handle the downloaded file the way you would any other student record. Contact EdEHR if your school requires the removal of older data.

***

## Where to Go From Here

* [Navigating the Instructor Workspace](instructor-dashboard/) — the full layout of every page you'll use.
* [Managing Class Lists](instructor-dashboard/managing-class-lists.md) and [Evaluating Student Work](instructor-dashboard/evaluating-student-work.md) — the complete grading workflow.
* [Skills Assessment Mode](instructor-dashboard/skills-assessment-mode.md) — restrict students to selected activities during a timed assessment.
* [SimTiming™](instructor-dashboard/simtiming.md) — how progressive case releases work from the instructor side.
* [Understanding Learning Objects](instructor-dashboard/understanding-learning-objects.md) and [Understanding Case Studies](instructor-dashboard/understanding-case-studies.md) — the content model behind every activity.
* [Best Practices for Instructors](best-practices-for-instructors.md) — a quick-reference checklist once you're up and running.
