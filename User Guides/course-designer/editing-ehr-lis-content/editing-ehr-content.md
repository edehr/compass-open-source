# Editing EHR Content

From the Case Study page **Content** tab, click **Edit in EHR**. You can also click **Edit in EHR/LIS** from the **Patient Chart** tab.

Once you are in the EHR interface, notice the pink-colored case study bar — this confirms you are in Case Study edit mode. Click any specific form you would like to add or edit details on.

{% hint style="info" %}
As a course designer, you use the same charting screens and form controls students do — see [Patient Chart](../../student-guides/patient-chart-workflow/) for how those controls work. You're using them here to build out the story the case study tells, rather than to chart as a provider.
{% endhint %}

![](https://ajeuwbhvhr.cloudimg.io/https://colony-recorder.s3.amazonaws.com/files/2025-06-23/cd52314a-4414-46ce-80c9-994642237312/ascreenshot.jpeg?tl_px=0,4\&br_px=1376,773\&force_format=jpeg\&q=100\&width=1120.0\&wat=1\&wat_opacity=0.7\&wat_gravity=northwest\&wat_url=https://colony-recorder.s3.us-west-1.amazonaws.com/images/watermarks/FB923C_standard.png\&wat_pad=52,276)

Click the **Edit Form** button on the right side of the form.

![](https://ajeuwbhvhr.cloudimg.io/https://colony-recorder.s3.amazonaws.com/files/2025-06-23/0a7cd95c-01a3-44c1-b346-4838c67f9bc6/ascreenshot.jpeg?tl_px=0,0\&br_px=2156,1237\&force_format=jpeg\&q=100\&width=1120.0\&wat=1\&wat_opacity=0.7\&wat_gravity=northwest\&wat_url=https://colony-recorder.s3.us-west-1.amazonaws.com/images/watermarks/FB923C_standard.png\&wat_pad=1046,97)

Make any edits or changes you need on the form.

![](https://ajeuwbhvhr.cloudimg.io/https://colony-recorder.s3.amazonaws.com/files/2025-06-23/b543f2bb-fa30-4c84-9c07-b26d605b55e8/ascreenshot.jpeg?tl_px=290,81\&br_px=1666,850\&force_format=jpeg\&q=100\&width=1120.0\&wat=1\&wat_opacity=0.7\&wat_gravity=northwest\&wat_url=https://colony-recorder.s3.us-west-1.amazonaws.com/images/watermarks/FB923C_standard.png\&wat_pad=524,277)

Click **Save** to save your changes.

![](https://ajeuwbhvhr.cloudimg.io/https://colony-recorder.s3.amazonaws.com/files/2025-06-23/8af55c5b-30e1-47a9-a32f-9b3e4ebaee07/ascreenshot.jpeg?tl_px=780,0\&br_px=2156,769\&force_format=jpeg\&q=100\&width=1120.0\&wat=1\&wat_opacity=0.7\&wat_gravity=northwest\&wat_url=https://colony-recorder.s3.us-west-1.amazonaws.com/images/watermarks/FB923C_standard.png\&wat_pad=926,180)

When you are done editing, click the <img src="../../.gitbook/assets/Case Studies.png" alt="" data-size="line"> icon to return to the Case Study page.

![](https://ajeuwbhvhr.cloudimg.io/https://colony-recorder.s3.amazonaws.com/files/2025-06-23/aa2a7464-f0b9-41b7-82f8-55164de82016/ascreenshot.jpeg?tl_px=780,0\&br_px=2156,769\&force_format=jpeg\&q=100\&width=1120.0\&wat=1\&wat_opacity=0.7\&wat_gravity=northwest\&wat_url=https://colony-recorder.s3.us-west-1.amazonaws.com/images/watermarks/FB923C_standard.png\&wat_pad=966,32)

***

## Editing the Record Header (When and Who)

Every entry you create or edit in the EHR carries a **record header**: the simulated day and time it was recorded, and the provider who recorded it. You set both of these directly on the entry itself — there's no need to set a simulation clock first, or sign out and sign back in as a different role.

On page forms, the record header and its **Edit** affordance appear at the bottom of the form.

![Record header showing Day, Time, and an Edit button, above an empty Past encounters form](../../.gitbook/assets/record-header-edit-affordance.png)

Click **Edit** to open the **Edit record header** dialog:

![Edit record header dialog with Day, Time, and stepper buttons under When, and a Provider autocomplete under Who](../../.gitbook/assets/edit-record-header-dialog.png)

**When**

* **Day**: Day 0 is the day of admission; use Day 1, 2, and so on to move the story forward. The **+1 Day** button steps the day forward by one.
* **Time**: Type a time directly, or use the -60/-5/-1/+1/+5/+60 buttons to adjust it in minute increments.

**Who**

* **Provider**: Select an existing member of the case study's care team, or type a new name and role to add someone. Saving adds them to the Care Team automatically — as though they had signed in themselves to make that entry.
* **Role**: The provider's role (e.g., RN, Family Medicine Physician). The EHR uses role-based documentation — doctor's orders must be entered as a doctor, nursing notes as a nurse, and so on — so set this to match who should appear as having made the entry.

Click **Save** to apply your changes to that entry's record header. If you cancel the entry itself, the record header editor closes too.

Date fields on the form, such as a medication order's start day, have their own editor. See [Date Fields](../../student-guides/patient-chart-workflow/chart-field-types/date-fields.md), and [Chart Field Types](../../student-guides/patient-chart-workflow/chart-field-types/) for the other kinds of fields you can enter.

![Record header updated to show Day: 0, 1030 - Aaliyah Khan, RN](../../.gitbook/assets/record-header-updated.png)

You can also click the clock icon in the EHR banner at any time for a reminder of how this works:

![Managing When and Who explainer, reachable from the clock icon in the EHR banner](../../.gitbook/assets/managing-when-and-who-tooltip.png)

{% hint style="info" %}
As you create this case study, you are telling a story, not running a live simulation. There's no need to set a clock or sign in as a persona — when you edit any table or form, you can set the when and the who right there.
{% endhint %}
