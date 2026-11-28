# Blackboard Ultra

## Adding EdEHR as an External Tool (LTI 1.1) in Blackboard Ultra

Before you begin, obtain the **consumer key** and **shared secret** from your EdEHR admin. See [Setting Up EdEHR in Your LMS](setting-up-edehr-in-your-lms.md) for prerequisites.

In Blackboard Ultra, an **LTI Placement** is what makes an external tool reusable by instructors. Once the placement is created, instructors will see _EdEHR_ listed in their **Content Market / Books & Tools**. They can then add it to any course without needing to configure keys or URLs themselves.

***

### Step 1 – Admin Panel

1. Log in to Blackboard as an administrator.
2. Go to **Admin Panel → Integrations → LTI Tool Providers**.
3. Click **Register LTI 1.1 Tool Provider**.

***

### Step 2 – Register the Tool Provider

Fill in the following fields:

* **Tool Provider Domain**: enter `edehr.org`
  * Blackboard uses this domain to decide when to send the EdEHR key and secret along with a launch.
* **Status**: set to **Approved**
  * _Status_ determines whether Blackboard will allow outgoing launches to this domain. If not approved, launches will be blocked or prompt for confirmation.
* **Key** and **Secret**: use the values provided by EdEHR.
* **User Fields to Send**: enable **Name** only (do **not** select email).

Click **Save**.

***

### Step 3 – Create a Placement

1. After saving, click the EdEHR tool → **Manage Placements** → **Create Placement**.
2. Enter:
   * **Label**: _EdEHR_
   * **Handle**: _edehr_
   * **Tool Provider URL (Launch URL)**: the EdEHR launch URL provided by your EdEHR admin. If you don't have this, contact [support@edehr.org](mailto:support@edehr.org).
3. **Placement Type**: select **Course content tool**.
4. **Launch in New Window**: set to **Yes** (EdEHR must open full-window, not inside a frame).

Click **Save**.

***

### Step 4 – Instructor Use in Courses

1. Instructors go into an Ultra course and open **+ Add Content → Content Market** or **Books & Tools**.
2. They will see _EdEHR_ as an option.
3. Selecting it adds the tool link into the course content.

***

### Step 5 – Verify

Test as both instructor and student:

* The tool opens in a new browser window.
* User name and course context are passed correctly.
* No email addresses are sent.

***

### Need Help?

Contact the EdEHR support team: [support@edehr.org](mailto:support@edehr.org)
