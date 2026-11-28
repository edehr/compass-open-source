---
icon: timer
---

# Configuring SimTiming™ Stages

In simulation environments built on production EHR systems — Epic, Cerner, Meditech — a progressive patient scenario requires someone to make chart edits live during the session: adding records, updating values, removing information as the scenario unfolds. That work typically falls to a simulation technician. It is manual, it is time-sensitive, and it is difficult to reproduce consistently across multiple sections or repeat runs.

EdEHR takes a different approach. The case study is authored once, with records timestamped across the full span of the scenario. SimTiming™ then controls which records are visible by filtering the chart to show only those dated at or before a designated simulation time. As the simulation advances through stages, more of the chart becomes visible — without anyone editing the underlying data during the session.

The case study's underlying data does not change during a simulation. SimTiming stages control a window into that data, not the data itself.

EdEHR does also support live chart editing during a simulation. A course designer operating in content creator mode can add or remove records and edit individual fields while students are working, with changes immediately visible to the class. This capability exists alongside SimTiming — it is not required by it.

***

## Prerequisites

The Learning Object must have a Case Study linked before the SimTiming tab becomes active. If no Case Study is attached, the tab shows a placeholder message. Link a Case Study from the **Content** tab first.

***

## The SimTiming Tab

On the Learning Object page, the **SimTiming™** tab has two areas:

| Area                | What it does                                                                                      |
| ------------------- | ------------------------------------------------------------------------------------------------- |
| **Simulation Mode** | Sets how stages are advanced during a live activity — self-paced or instructor-controlled.        |
| **Stages**          | Lists all stages defined for this Learning Object. Each stage is a named point in simulated time. |

***

## Simulation Time Format

Each stage is anchored to a simulation time: a day number and a 24-hour clock time.

* **Day** — an integer starting at 0. Day 0 is conventionally the patient's admission day. Day 1 is the following day, and so on.
* **Time** — a 24-hour clock time (e.g. 09:00, 14:30).

These values must correspond to timestamps already present in the Case Study data. If your case study contains records entered on Day 0 at 09:00 and Day 3 at 08:00, your stages should match those timestamps so the correct records become visible at each stage.

Use the **Case Study Time Slices** panel on the SimTiming tab to preview which EHR records fall within each stage window. This is the primary tool for verifying that your stages align with the case data before publishing.

***

## Creating a Stage

1. On the Learning Object page, open the **SimTiming™** tab.
2. Click **Create a simulation stage**.
3. Fill in the stage dialog:

| Field                    | Description                                                                                                                                       |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Name**                 | A short label shown to students and instructors (e.g. "Admission", "Post-op Day 1", "Discharge").                                                 |
| **Day**                  | The simulation day for this stage (0 = admission).                                                                                                |
| **Time**                 | The simulation clock time for this stage, in 24-hour format.                                                                                      |
| **Student Instructions** | Instructions displayed to students when this stage is active. Stage instructions appear first, followed by the base Learning Object instructions. |
| **Faculty Notes**        | Notes visible only to instructors during this stage. Appear above the base faculty notes on the Activity page.                                    |

4. Save the stage. It appears in the stages list, ordered by day and time.
5. Repeat for each stage in the scenario.

A typical three-stage sequence:

| Stage name    | Day | Time  |
| ------------- | --- | ----- |
| Admission     | 0   | 09:00 |
| Post-op Day 1 | 1   | 08:00 |
| Discharge     | 5   | 10:00 |

***

## Setting the Simulation Mode

If you do not define any stages, SimTiming is inactive for this Learning Object. Students and instructors can manually adjust the simulation time within the EHR banner, but no content filtering by stage occurs — the full case study is visible from the start. This is appropriate for open-ended activities where the course designer does not want to control what records are visible at any given point.

Once stages are defined, set how they are advanced during live activities.

| Mode                      | How it works                                                                                                                                                            |
| ------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Self-paced**            | Each student navigates stages independently using arrow controls in the EHR banner. No instructor action is required during the activity.                               |
| **Instructor-controlled** | The instructor activates SimTiming and advances stages for the whole class simultaneously from the Activity page. All students move to the next stage at the same time. |

The mode is set on the SimTiming tab of the Learning Object and applies to every activity using this Learning Object.

***

## One Case Study, Multiple Learning Objects

A single Case Study can be shared across many Learning Objects, each with its own independent stage configuration. The same patient chart can power a two-stage introductory activity and a five-stage advanced activity, with different instructions and faculty notes at each stage.

***

## Known Limitations

{% hint style="info" %}
**No student preview from the Learning Object page.** The stage stepper and per-stage content as students see it can only be verified through an active, LMS-linked activity. Use the Case Study Time Slices panel on the SimTiming tab to confirm which records fall in each stage window before testing with a live activity.
{% endhint %}

{% hint style="warning" %}
**Importing a Learning Object creates a duplicate Case Study.** If you import a Learning Object that already has a Case Study linked, the import creates a new copy of that Case Study rather than linking to the existing one. Review the linked Case Study after any import and consolidate if needed.
{% endhint %}

***

## Related Topics

* [Learning Objects: Overview](learning-object-overview.md)
* [Editing Learning Objects](editing-learning-objects.md)
* [SimTiming™ (Instructor Guide)](../../instructor-guides/instructor-dashboard/simtiming.md)
