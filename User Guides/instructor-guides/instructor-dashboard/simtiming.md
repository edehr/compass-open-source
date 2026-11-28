---
icon: clock
---

# SimTiming™

SimTiming™ is EdEHR's simulation time feature. It allows a case study to evolve over the course of a clinical scenario by dividing the case into defined stages, each with its own EHR data, student instructions, and faculty notes. As stages advance, students see new information appear in the chart — mirroring how a real patient's condition and record change over time.

SimTiming operates in **simulated time**, not real time. Dates and timestamps visible to students reflect the simulation clock, not the wall clock.

***

## Simulation Modes

A Learning Object's SimTiming mode is set by the course designer when configuring the case study. There are three possible modes:

| Mode                      | Description                                                                                                                        |
| ------------------------- | ---------------------------------------------------------------------------------------------------------------------------------- |
| **Not configured**        | The Learning Object has no simulation stages defined. SimTiming is unavailable for this activity.                                  |
| **Self-paced**            | Students advance through stages independently at their own pace. No instructor action is required or possible during the activity. |
| **Instructor-controlled** | The instructor activates and manages stage progression for the whole class simultaneously.                                         |

The current mode is always shown in the **Simulation Mode** card at the top of the SimTiming tab.

***

## Accessing SimTiming Controls

SimTiming controls are on the **SimTiming™** tab of the Activity page. This tab appears only when the linked Learning Object has a case study (seed data) attached. If no case study is linked, the tab shows no content.

A read-only timeline of EHR data broken down by simulation stage is always available on this tab for instructor reference, regardless of mode.

***

## Self-Paced Mode

In self-paced mode, the stage list is shown for reference. Students move through stages on their own; there are no instructor controls to activate or manage. No action is needed from the instructor on this tab.

The **Class List** tab shows each student's current simulation stage in the Status column, giving a real-time view of where each student is in the scenario.

***

## Instructor-Controlled Mode

### Before Activation

Before SimTiming is started, an **Activate SimTiming™** button is shown along with the full stage list for reference. The simulation does not begin until the instructor clicks this button.

{% hint style="info" %}
Until SimTiming is activated, students who open the activity see the full patient chart with all records visible. Activate SimTiming before students open the activity if you want stage-controlled visibility from the start.
{% endhint %}

Clicking **Activate SimTiming™** initialises the simulation at the first defined stage. All students in the class immediately see the EHR data and instructions for that stage.

### After Activation

Once active, two panels appear:

**SimTime Status** — shows the current simulation time, the active stage name, and whether the countdown is running or paused.

**SimTimer Controls** — four tabs for managing the active simulation:

| Tab        | What it does                                                                                                                                                                                                                 |
| ---------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Stages** | Lists all defined stages. Click any stage to activate it immediately. You can jump to any stage — forward or back — not just the next one in sequence. Student charts and instructions update the moment you select a stage. |
| **Clock**  | Set the simulation time to a specific day and time, bypassing the stage sequence. Useful for fine-tuning the time shown to students without changing the active stage.                                                       |
| **Timer**  | Set a countdown in minutes. When it expires, the simulation advances automatically to the next stage. The countdown can be paused and resumed.                                                                               |
| **Reset**  | Clears the active simulation and returns all students to freeform mode — the full patient chart becomes visible and students regain manual time controls. Use this to end or restart the simulation.                         |

***

## SimTiming Status on the Content Tab

A summary of the current SimTiming state is also shown on the **Content** tab of the Activity page, so instructors can check the simulation status at a glance without switching tabs. See the [Activity Page](lms-instructor-activity.md#content) for details.

***

## Not Configured

If the Learning Object does not define simulation stages, the SimTiming tab displays an informational message. To add SimTiming stages, the course designer must update the Learning Object. See [Configuring SimTiming™ Stages](../../course-designer/working-with-learning-objects/simtiming-stages.md) or contact your course designer.

***

## Related Topics

* [Activity Page (Instructor View)](lms-instructor-activity.md)
* [Managing Activities](managing-activities.md)
* [Configuring SimTiming™ Stages](../../course-designer/working-with-learning-objects/simtiming-stages.md) — course designer authoring guide
