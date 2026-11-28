# Brightspace/D2L

## Adding EdEHR as an External Tool (LTI 1.1) in Brightspace/D2L

Before you begin, obtain the **API URL**, **consumer key**, and **shared secret** from your EdEHR admin. See [Setting Up EdEHR in Your LMS](setting-up-edehr-in-your-lms.md) for prerequisites.

In Brightspace, external LTI tools are registered at the organization level, then made available to courses as **External Learning Tool Links**. Once registered, instructors can add EdEHR to any course without handling credentials themselves.

***

### Step 1 – Navigate to External Learning Tools

1. Log in to Brightspace as an administrator.
2. Go to **Admin Tools** (gear icon, top right) → **External Learning Tools**.
3. Select the **LTI Advantage / LTI 1.x** tab, then click **New Link** (for LTI 1.1).

***

### Step 2 – Register the Tool

Fill in the following fields:

* **Title**: Choose a name your course designers will recognize (e.g., "EdEHR").
* **URL**: Enter the EdEHR launch URL provided by your EdEHR admin. If you don't have this, contact [support@edehr.org](mailto:support@edehr.org).
* **Key**: Enter the consumer key provided by your EdEHR admin.
* **Secret**: Enter the shared secret provided by your EdEHR admin.
* **Sign messages with**: select **Key/Secret** (LTI 1.1).
* **Open As**: select **New Window**. _(EdEHR must open full-window, not inside a frame or popup.)_

Click **Save**.

***

### Step 3 – Make the Tool Available to Courses

1. Still in **External Learning Tools**, find the EdEHR link you just created.
2. Click the dropdown arrow next to it and select **Edit Visibility**.
3. Set it to **Visible to all org units** (or to the specific departments or course offerings that need it).
4. Save.

***

### Step 4 – Instructor Use in Courses

1. Instructors go into a course and navigate to the module or content area where they want to add EdEHR.
2. Select **Add Existing Activities** → **External Learning Tools**.
3. They will see _EdEHR_ listed and can select it to add a link to the course.

***

### Step 5 – Verify

Test as both instructor and student:

* The tool opens in a new browser window.
* User name and course context are passed correctly.
* Grades or launch data flow back to Brightspace if grade passback is configured.

***

### Need Help?

Contact the EdEHR support team: [support@edehr.org](mailto:support@edehr.org)
