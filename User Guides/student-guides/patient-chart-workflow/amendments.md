# Amendments: Editing Existing Records

When you edit a completed entry, EdEHR asks you to document the reason. This simulates the amendment process in real electronic health records, where every change to a signed entry must be justified and preserved in the audit trail.

Real EHR systems never allow a user to silently overwrite a prior entry. Any modification creates a new version while keeping the original intact, along with the reason for the change. EdEHR follows the same principle so you practice this standard from the start.

***

## When the Amendment Dialog Appears

The **Reason for Change** dialog appears when you save changes to an entry that has already been saved — not when creating a new entry.

It can appear in two places:

* **Page forms** (e.g. Demographics, Allergies) — after clicking **Save** on a form you have previously saved
* **Table row dialogs** (e.g. Patient Location, Vital Signs) — after editing and saving an existing row

***

## Completing the Reason for Change Dialog

![Reason for Change dialog showing Type of change radio buttons and Reason for correction text area](../../.gitbook/assets/amendment-reason-for-change-dialog.png)

The dialog has two required fields and three action buttons.

### Type of Change

Select one:

| Option                  | When to use                                                                                      |
| ----------------------- | ------------------------------------------------------------------------------------------------ |
| **Correction**          | The previous entry contained an error — wrong value, typo, or data entered for the wrong patient |
| **Change in condition** | The patient's status or information has genuinely changed since the original entry               |

### Reason for Change

Enter a free-text explanation describing what changed and why. Be specific enough that someone reviewing the record later can understand the context.

You can confirm the dialog with **Ctrl+Enter** (Windows/Linux) or **Cmd+Enter** (Mac) without clicking a button.

### Buttons

| Button              | What it does                                                                                         |
| ------------------- | ---------------------------------------------------------------------------------------------------- |
| **Save and verify** | Commits the amendment. Both fields must be filled in before this is available.                       |
| **Return to edit**  | Closes the dialog and returns you to the form with your edits still in place — nothing is saved yet. |
| **Cancel changes**  | Discards all edits and closes, returning the record to its previous state.                           |

***

## Viewing Amendment History

After an amendment is saved, the prior version of the entry is preserved and can be reviewed.

### Table Rows

![Table row with expand button in the row controls](../../.gitbook/assets/amendment-table-row-collapsed.png)

![Table row expanded to show prior entries with timestamps and reasons](../../.gitbook/assets/amendment-table-row-expanded.png)

Click the expand control (chevron) on a row to reveal its history. Each prior entry shows:

* Simulation timestamp
* Author (name and role)
* The values from that version
* The reason recorded at the time of the amendment

### Page Forms

![Change History table below a page form showing prior versions with Timestamp, Author, and field columns](../../.gitbook/assets/amendment-change-history-table.png)

Below amended page forms, a **Change History** table shows all prior versions. Columns include:

* **Timestamp** — simulation day and time of the change
* **Author** — who made the change and their role
* One column per form field — showing the value from that version, or **-** if the field was unchanged

***

## Related Topics

* [Navigating the EdEHR Interface](../navigating-the-edehr-interface/)
* [Submitting Work and Closing the Chart](../navigating-the-edehr-interface/submitting-work-and-closing-the-chart.md)
