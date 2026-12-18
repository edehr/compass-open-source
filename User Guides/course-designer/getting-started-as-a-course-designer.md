---
hidden: true
icon: flag-checkered
---

# Getting Started as a course designer

{% hint style="warning" %}
**Important**: It will help if you start by reviewing both the Student and Instructor Guides.
{% endhint %}

## Getting Started as a Course Designer

EdEHR is built around two core components: **Case Studies** and **Learning Objects**. As a Course Designer, creating and managing these two things is the heart of your work. Everything else — activities, student assignments, grading — flows from them.

### Why It Matters

![A better learning experience for students, and less work for you: consistent setup, focused practice, better learning, less prep and more impact](../.gitbook/assets/why-it-matters.png)

Building a Case Study and a Learning Object takes real effort. EdEHR is built so that effort pays off more than once:

* **Consistent setup** — A Learning Object and the Case Study it links to are reused every term, so an activity doesn't need to be rebuilt each time a course runs again.
* **Focused practice** — A Learning Object controls which parts of its linked Case Study are visible, so an activity can bring a student's attention to part of a chart rather than the whole record.
* **Progressive delivery** — Paired with SimTiming™, a Case Study can be released to students in stages over the course of a term instead of appearing all at once.
* **Less rework** — Case Studies and Learning Objects exist independently of any one class or term, so content built once stays ready to assign again immediately.

***

### The Big Picture

![The main elements of every EdEHR learning experience: a course library built once, your school's LMS, EdEHR, and a reused lesson plan made of a Learning Object and a Case Study](../.gitbook/assets/the-big-picture.png)

Every EdEHR learning experience connects four layers: your LMS course, the EdEHR activity inside it, a Learning Object, and a Case Study.

| Layer               | Where it lives                                              | How often you build it                                           |
| ------------------- | ----------------------------------------------------------- | ---------------------------------------------------------------- |
| **Course**          | Your school's LMS (Canvas, Moodle, Brightspace, and others) | Typically copied fresh at the start of every term                |
| **Activity**        | Inside that LMS course, linked to EdEHR over LTI            | Created in each course copy and connected to a Learning Object   |
| **Learning Object** | EdEHR                                                       | Built once, reused across every term and course that assigns it  |
| **Case Study**      | EdEHR                                                       | Built once, reused across every Learning Object that links to it |

```
LMS course (copied each term)
  └─ LMS Activity ──LTI──▶ EdEHR Activity ──▶ Learning Object ──▶ Case Study
                                               (built once, reused)  (built once, reused)
```

**Big idea:** only the Activity needs to be recreated when your LMS course is copied for a new term. The Learning Object and Case Study behind it stay exactly as you built them.

***

### One Case Study, Multiple Learning Experiences

![One case study, multiple learning experiences: different activities and different learning objects can all use the same patient chart](../.gitbook/assets/one-case-study-multiple-learning-experiences.png)

Because Learning Objects and Case Studies are independent, one Case Study can support several different activities at once. Each activity has its own EdEHR Activity and Learning Object, and all of them can link back to the same Case Study.

```
LMS Activity 1 ──▶ EdEHR Activity 1 ──▶ Learning Object 1 ─┐
LMS Activity 2 ──▶ EdEHR Activity 2 ──▶ Learning Object 2 ─┼──▶ Same Case Study (the patient chart)
LMS Activity 3 ──▶ EdEHR Activity 3 ──▶ Learning Object 3 ─┘
```

Each Learning Object sets its own student instructions and controls which part of the linked Case Study is visible, so the same patient chart can support a respiratory assessment in one activity, a medication administration activity in another, and a full assessment in a third — all from one set of chart data.

{% hint style="info" %}
This is the same relationship described in [Understanding Learning Objects](../instructor-guides/instructor-dashboard/understanding-learning-objects.md): a Case Study is not tied to a single Learning Object, so it only needs to be built and maintained once.
{% endhint %}

***

### The Case Study: Telling a Clinical Story

![The Case Study tells a clinical story: the right details matter, consistency matters, and more isn't always better](../.gitbook/assets/case-study-clinical-story.png)

A Case Study is not a historical record of everything that could happen to a patient — it's a clinical story, assembled to support a specific learning goal.

* **Include what supports the goal.** Findings, history, medications, labs, notes, and other chart entries earn a place in the chart because they support the learning objective, not because a real chart would happen to contain them.
* **Keep it consistent.** Dates, findings, medications, orders, and notes need to agree with each other so the chart reads as one coherent patient course rather than a collection of unrelated entries.
* **Leave out what doesn't serve the story.** Detail that doesn't support the objective adds noise for a student trying to interpret the chart.

For the fields, tabs, and actions available when building a Case Study, see [Case Study Page: Overview for Course Designers](working-with-case-studies/case-study-overview.md).

***

### The Learning Object: The Control Center

![The Learning Object is the control center: it pre-sets instructions, controls what's visible, unfolds the case over time, and is reusable and consistent](../.gitbook/assets/learning-object-control-center.png)

If the Case Study is the patient chart, the Learning Object is the instructional layer that sits on top of it. It connects an EdEHR Activity to a Case Study and shapes what students and faculty experience:

* **Sets instructions** — student instructions and faculty notes are written once, on the Learning Object, and carry into every activity that uses it.
* **Controls what's visible** — the Learning Object determines which parts of the linked Case Study students can see, and when.
* **Unfolds over time** — paired with SimTiming™, a Learning Object can release chart content in stages instead of showing the full Case Study at once.
* **Reused and consistent** — the same Learning Object can be assigned again in a later term, or by another activity, without rebuilding it.

For the fields, tabs, and actions available when configuring a Learning Object, see [Learning Objects: Overview for Course Designers](working-with-learning-objects/learning-object-overview.md).

***

### Before You Start: Enable Course Designer Mode

To create and manage Case Studies and Learning Objects, you must enable **Course Designer Mode**. By default you are in Instructor View, which lets you manage classes and review student work but does not give you editing access to content.

{% stepper %}
{% step %}
Inside EdEHR, find the menu on the left side of the screen. Check the box labeled **"Course Designer Mode."**

<div align="left"><figure><img src="../.gitbook/assets/Creating Learning Objects in EHR System - Step 2.png" alt=""><figcaption></figcaption></figure></div>
{% endstep %}

{% step %}
You will now see additional editing options throughout the application.

If you don’t see the option to enable Course Designer Mode, contact your EdEHR administrator for access.
{% endstep %}
{% endstepper %}

{% hint style="warning" %}
**Edits are live immediately.** Changes made to a case study or the student instructions in the learning object will appear to all students who are actively using that Case Study or Learning Object. Always confirm you are editing the correct version before saving, and coordinate with your team if others are using the same content.
{% endhint %}

***

### The Case Study Page

Clicking on a Case Study opens its dedicated page, organized into five tabs.

#### Content

<figure><img src="../.gitbook/assets/case-study-content.png" alt=""><figcaption><p>The Content tab — starting point for most editing tasks</p></figcaption></figure>

The default tab. Shows the patient summary (name, MRN, gender, date of birth), description, application type, and tags. Five action buttons are available here:

* **Edit in EHR** — opens the EHR/LIS editor so you can add or change the clinical data students will see
* **Configure** — opens the properties dialog to update the name, description, patient data, version, type, tags, creator notes, contributors, and import options
* **Download** — exports a copy of the case study for sharing or backup
* **Duplicate** — creates a copy to use as the basis for a new scenario
* **Convert Units** — converts measurement units within the case study data

#### Patient Chart

<figure><img src="../.gitbook/assets/case-study-chart-table-view.png" alt=""><figcaption><p>Patient Chart tab — table view, all EHR content grouped by day and time</p></figcaption></figure>

<figure><img src="../.gitbook/assets/case-study-chart-time-view.png" alt=""><figcaption><p>Patient Chart tab — time slice view, navigate by day and time with cumulative or point-in-time display</p></figcaption></figure>

A read-only overview of all EHR content in the case study. Switch between **table view** (all entries in a sortable list grouped by day and time) and **time slice view** (navigate by day and individual time slice, with cumulative or point-in-time display modes). Use **Edit in EHR/LIS** here to jump directly into the editor.

#### Learning Objects

<figure><img src="../.gitbook/assets/case-study-learning-object.png" alt=""><figcaption><p>Learning Objects tab — linked learning objects and the option to create new ones</p></figcaption></figure>

Lists every Learning Object that uses this Case Study. Use **Create Learning Object** to wrap this case in a new assignment.

#### Creators

<figure><img src="../.gitbook/assets/case-study-creators.png" alt=""><figcaption><p>Creators tab — internal notes for content creators</p></figcaption></figure>

Shows creator notes and the contributors list. Use **Configure** to update those fields. Students never see this content.

#### Details

<figure><img src="../.gitbook/assets/case-study-details.png" alt=""><figcaption><p>Details tab — version, statistics, and delete</p></figcaption></figure>

Shows the version number, EHR page count, and created/modified dates. **Delete** is available here only when the case study is not linked to any Learning Object.

***

For step-by-step editing instructions, see [Editing Case Studies](working-with-case-studies/editing-case-studies.md).

***

### What You Can Do with Learning Objects

<div align="left"><figure><img src="../.gitbook/assets/lobj.png" alt=""><figcaption></figcaption></figure></div>

In Course Designer Mode, each Learning Object exposes the following actions:

* <img src="../.gitbook/assets/Learning Objectives.png" alt="" data-size="line"> **Go to Assessment & Documentation with EdEHR** — open the activity as an instructor
* <img src="../.gitbook/assets/Case Studies.png" alt="" data-size="line"> **View the linked Case Study**
* <img src="../.gitbook/assets/Settings.png" alt="" data-size="line"> **Edit the Properties** — update the name, description, and assignment settings
* <img src="../.gitbook/assets/duplicate icon.png" alt="" data-size="line"> **Duplicate** — create a copy to reuse or adapt
* <img src="../.gitbook/assets/Download Icon.png" alt="" data-size="line"> **Download** — export for sharing or backup
* <img src="../.gitbook/assets/trash bin icon.png" alt="" data-size="line"> **Delete**

***

### Files

Course Designer Mode also gives you access to a shared **Files** repository for your institution. Images and resource files uploaded here can be used inside the EHR/LIS charting area — for example, medical imaging reports or a patient profile image on the demographics page.

<div align="left"><figure><img src="../.gitbook/assets/files.png" alt=""><figcaption></figcaption></figure></div>

* ![](../.gitbook/assets/fileButton.png) **Add files**

<div><figure><img src="../.gitbook/assets/files2.png" alt=""><figcaption></figcaption></figure> <figure><img src="../.gitbook/assets/files3.png" alt=""><figcaption></figcaption></figure></div>

***

Ready to put this into practice? [Create your first EdEHR activity](creating-your-first-edehr-activity/).

For institution-wide configuration — Formulary, Constants, and Feature Flags — see [The Account Page](the-account-page.md).
