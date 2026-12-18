---
description: The four layers of every EdEHR simulation, and why they are kept separate.
---

# How EdEHR is organized

Every EdEHR simulation connects four layers: a course in your learning management system (LMS), an activity inside that course, a Learning Object, and a Case Study. Understanding these four layers explains almost everything else about how EdEHR works.

```
LMS course (copied each term)
  └─ LMS activity ──LTI──▶ EdEHR Activity ──▶ Learning Object ──▶ Case Study
                                              (built once,        (built once,
                                               reused)             reused)
```

| Layer               | What it is                                                                               | Where it lives                                                  | How often you build it         |
| ------------------- | ---------------------------------------------------------------------------------------- | --------------------------------------------------------------- | ------------------------------ |
| **Course**          | Your class in the LMS                                                                    | Your LMS (D2L Brightspace, Moodle, Canvas and others)           | Usually copied fresh each term |
| **Activity**        | One EdEHR assignment, linked to one item in the LMS course                               | Created in the LMS, connected to EdEHR through the LTI standard | Each time the course is copied |
| **Learning Object** | The lesson: student instructions, faculty notes and which parts of the case students see | EdEHR                                                           | Once, then reused              |
| **Case Study**      | The simulated patient record: history, orders, medications, results and notes            | EdEHR                                                           | Once, then reused              |

{% hint style="info" %}
**The big idea.** Only the Activity is recreated when your LMS course is copied for a new term. The Learning Object and Case Study behind it stay as you built them.
{% endhint %}

***

## One case, many lessons

Because Learning Objects and Case Studies are separate, one Case Study can support several lessons. The same patient might be used for a respiratory assessment in one activity, a medication pass in another and a full assessment in a third.

```
Activity 1 ──▶ Learning Object 1 ─┐
Activity 2 ──▶ Learning Object 2 ─┼──▶ Same Case Study
Activity 3 ──▶ Learning Object 3 ─┘
```

Building a good case takes real effort, so this reuse is where most of the value comes from.

***

## Each student works in their own copy

Every student works in a private workspace layered on top of the Case Study. Students cannot see or change one another's entries, and nothing a student does changes the Case Study itself. If a course designer corrects the case after students have started, students see the correction without losing their own work.

***

## Roles

| Role                | What they do                                                                                                                        |
| ------------------- | ----------------------------------------------------------------------------------------------------------------------------------- |
| **Student**         | Opens the activity from the LMS, reads the instructions, charts in the patient record and submits                                   |
| **Instructor**      | Opens the same activity, sees the class list, reviews each student's work and gives feedback                                        |
| **Course designer** | An instructor with extra permissions who builds and edits Learning Objects and Case Studies                                         |
| **Administrator**   | Connects EdEHR to the LMS and manages the service (the provider, for the hosted edition; your IT team, for the open-source edition) |

Roles come from the LMS. A person who is an instructor in the LMS course arrives in EdEHR as an instructor. Students only ever arrive as students.

***

## Key terms

* **LMS:** your school's learning management system. Many schools have their own name for it.
* **LTI (Learning Tools Interoperability):** the standard that lets the LMS open EdEHR and pass the user's role and course.
* **Activity, Learning Object, Case Study:** as above.

The [Glossary](https://edehr.gitbook.io/edehr-compass/glossary) has more.

## Next

[A course designer builds the case](1-a-course-designer-builds-the-case.md)
