# Simulation Time

In EdEHR, the patient's chart exists in **simulated time** — the dates and timestamps you see reflect the simulation clock, not today's real date. Depending on how your activity is set up, simulation time may be fixed, advance automatically, or be something you navigate yourself.

***

## Instructor-Controlled Activities

Some activities are run like a live clinical simulation: your instructor controls when time advances. When a new stage begins, previously hidden records appear in the chart and your instructions may update — much like how a real clinical shift unfolds as events occur. There are no time controls for you to manage.

Watch for changes in the chart as your instructor moves the class to each new stage. Each stage may have its own instructions — check the instructions panel whenever you notice the chart has updated.

***

## Self-Paced Activities

In a self-paced activity, you navigate through the stages yourself using a stage bar that appears in the EHR banner at the top of the screen.

### The Stage Bar

| Element             | What it shows                                                                |
| ------------------- | ---------------------------------------------------------------------------- |
| **← (left arrow)**  | Go to the previous stage                                                     |
| **→ (right arrow)** | Go to the next stage                                                         |
| **Stage label**     | The current stage name, simulation day, and time                             |
| **Progress dots**   | Completed stages (filled), current stage (highlighted), stages ahead (empty) |

When you move to a new stage, the chart immediately updates to show records up to that stage's simulation time.

### Starting a Self-Paced Activity

When you first open the activity, EdEHR places you at the first stage automatically. The chart opens there — no setup needed.

### Per-Stage Instructions

Each stage can have its own instructions from your course designer. Check the instructions panel each time you advance to a new stage.

### Adjusting Time Within a Stage

Within a stage, a clock icon in the banner lets you move the simulation time forward. This can reveal records that fall between the stage's start time and the next stage. The time dialog shows quick-increment buttons (−60, −5, −1, +1, +5, +60 minutes).

Two limits apply:

* **You cannot go below the stage's start time.** The clock floor is the simulation time at which the current stage begins. You can return to an earlier point in the scenario by navigating back to a previous stage using the left arrow.
* **You cannot skip ahead to the next stage.** The forward limit is capped to keep the next stage's records hidden until you advance the stage itself.

***

## Activities Without SimTiming

If your activity does not use simulation stages, no stage bar appears in the banner. All records in the case study are visible from the start — there is no stage-based filtering.

A clock icon in the banner lets you adjust the simulation time forward. One important constraint applies: once you advance the clock and save, that new time becomes your permanent minimum. You cannot return to an earlier time, even in a future session. If you move the clock to 14:00, records from earlier in the day remain visible, but you cannot wind the clock back to 09:00.

The simulation day is fixed and cannot be changed.

***

## Related Topics

* [Finding Student Instructions](../navigating-the-edehr-interface/finding-student-instructions.md)
* [Navigating the EdEHR Interface](../navigating-the-edehr-interface/)
