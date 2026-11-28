# Medication Verification

In clinical practice, a nurse verifies each medication order every 24 hours. In EdEHR, the course designer pre-populates these verifications as part of the case study. A medication order can have multiple 24-hour verification records, each representing one verification cycle. When a student opens the MAR, the system displays the verification record that is current for the student's simulation time.

***

## How Verification Works

Each record captures:

* The medication order reference as recorded by the verifying provider (faculty building the case study or nurse student in more advanced courses)
* A **Verification status** (see below)
* **Notes** — free text
* **Actions taken** — free text

### Verification Status Options

| Icon                                                             | Status                | Description                                                                                                          |
| ---------------------------------------------------------------- | --------------------- | -------------------------------------------------------------------------------------------------------------------- |
| ![verified](../../.gitbook/assets/med-verify-verified.png)       | **Verified**          | The medication was confirmed correct.                                                                                |
| ![discrepancy](../../.gitbook/assets/med-verify-discrepency.png) | **Discrepancy found** | A problem was identified during verification. The MAR displays a red "Verification status: Discrepancy found" alert. |
| ![unable](../../.gitbook/assets/med-verify-unable.png)           | **Unable to verify**  | Verification could not be completed.                                                                                 |
| ![expired](../../.gitbook/assets/med-verify-expired.png)         | **Expired**           | The verification record is older than 24 hours of simulation time and is no longer valid.                            |

![Medication administration records grid showing the hourglass icon on two expired medication orders and a green checkmark on a verified order](../../.gitbook/assets/med-verify-mar-status.png)

### Verification Expiry

A 24-hour verification record is valid for 24 hours of **simulation time**. If the student's current simulation time is more than 24 hours after the verification was recorded, the status indicator changes to the hourglass icon shown above.

![Medication administration record detail showing a "Medication verification: Verified. Expires Day 8 (2026-09-11) 0830" banner above the medication order](../../.gitbook/assets/med-verify-mar-banner.png)

***

## Adding a Verification Record to a Medication Order

![Medication orders table in Course Designer Mode, with a Verify button on each row and status icons showing an hourglass for expired verifications and a green checkmark for a verified order](../../.gitbook/assets/med-verify-order-list.png)

1. Open the case study in Course Designer Mode and navigate to the **Medication orders** section of the patient chart.
2. Locate the medication order you want to add a verification to.
3. Click the **Verify** button on that medication order row.

![Medication Verification dialog](../../.gitbook/assets/med-verify-dialog.png)

4. The **Medication Verification** dialog opens, showing the full medication order details at the top for reference.
5. In the **Med name** field, enter the medication name as the verifying provider recorded it.
6. Select a **Verification status** from the dropdown: Verified, Discrepancy found, or Unable to verify.
7. Optionally add **Notes** and **Actions taken**.
8. Click **Save**.

The medication order row updates to reflect the verification status icon as described in the table above.

***

{% hint style="info" %}
The verification status shown to students reflects simulation time, not real time. Plan your case study dates and times accordingly so that verifications are still valid when students are expected to interact with them.
{% endhint %}
