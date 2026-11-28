---
description: >-
  This page gives you the basics for building and updating patient cases in
  EdEHR. You’ll find quick guides for adding meds, lab results, and MRNs, plus
  tips for switching roles and staying organized.
---

# Case Entry & Editing

**What you’ll learn from this page:**

* [How to add a medication record to a case](case-entry-and-editing.md#adding-a-medication-record-to-a-case-study)
* [How to enter lab or imaging results](case-entry-and-editing.md#entering-lab-or-imaging-results)
* [How to assign or edit MRNs](case-entry-and-editing.md#assigning-or-editing-mrns)
* [How to set the provider and role on an entry](editing-ehr-content.md#editing-the-record-header-when-and-who)

Click any item to jump straight to the guide you need.

***

## Adding a Medication Record to a Case Study

### Step-by-Step Guide:

1. Enter EdEHR in Course Designer Mode.
2. Select the relevant case study (either via a linked activity or from the Case Studies menu).
3. Navigate to the medication orders section of the case.
4. Add a new medication:
   1. Use the standardized medication list/library if available.
   2. Copy and paste the medication name directly from the list to ensure barcode compatibility.
   3. Enter the dose, route, and any other required details.
5. Set the record header to the provider who should appear to have ordered it (e.g., a Doctor for the order, a Nurse for administration) — see [Editing the Record Header](editing-ehr-content.md#editing-the-record-header-when-and-who).
6. Save your changes. If you are editing a record that was already saved, EdEHR will prompt you with a **Reason for Change** dialog — select a change type and enter a reason before the change is committed. This is the same amendment process students experience. See [Amendments: Editing Existing Records](../../student-guides/patient-chart-workflow/amendments.md) for how the dialog works.
7. (Optional) If the medication isn’t in the library, document your process and notify your admin or support contact.

{% hint style="info" %}
Tip: For barcode scanning, always use the exact medication name and dose as in your institution’s drug library.
{% endhint %}

***

## Entering Lab or Imaging Results

Step-by-Step Guide:

1. Open the relevant case study in Course Designer Mode.
2. Navigate to the patient chart.
3. Go to Reports and Documents (or the equivalent section).
4. Add a new lab or imaging requisition:
   * Enter the order details (test type, date, etc.).
   * Add the corresponding results in the appropriate field.
5. Set the record header to the provider who should appear to have ordered or resulted it (e.g., a Doctor for orders) — see [Editing the Record Header](editing-ehr-content.md#editing-the-record-header-when-and-who).
6. Save your changes.

{% hint style="info" %}
Tip: Make sure each lab or imaging result has a matching requisition for realism and completeness.
{% endhint %}

***

## Assigning or Editing MRNs

Step-by-Step Guide:

1. When creating or editing a case study, locate the MRN (Medical Record Number) field.
2. Enter a unique identifier—for example, “12345T2W1” for Term 2, Week 1.
3. Stick to a consistent format across your cases for easy tracking.

{% hint style="info" %}
Tip: Use a format that makes sense for your team and is easy to search or filter.
{% endhint %}

***

## Setting the Provider and Role on an Entry

The EHR uses role-based documentation — doctor's orders must be entered as a doctor, nursing notes as a nurse, and so on. As a course designer you set this directly on each entry's record header rather than signing in as each role in turn. See [Editing the Record Header](editing-ehr-content.md#editing-the-record-header-when-and-who) for the full walkthrough of the **When** and **Who** fields.
