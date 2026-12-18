---
hidden: true
---

# Setting Up EdEHR in Your LMS

## Setting Up EdEHR in Your LMS (Admin Guide)

This guide walks LMS administrators through connecting EdEHR to your LMS using LTI. The process is quick, but you'll need to coordinate with your EdEHR admin for a couple of details.

***

### What is LTI and Why Use It?

LTI (Learning Tools Interoperability) lets EdEHR integrate directly into your LMS, so instructors and students can access EdEHR activities from within their courses, no extra logins needed.

EdEHR currently supports **LTI 1.1**. **LTI 1.3** support is in development. Existing LTI 1.1 connections will continue to work after LTI 1.3 becomes available.

***

### Prerequisites

Before you start, make sure you have:

* Access to your institution's EdEHR instance.
* The API URL, consumer key, and shared secret from your EdEHR admin.\
  _(If you don't have these, reach out to EdEHR support—see below.)_

***

### LMS-Specific Instructions

Select your LMS for step-by-step configuration instructions:

* [Moodle](moodle.md)
* [Brightspace/D2L](brightspace-d2l.md)
* [Blackboard Ultra](blackboard.md)
* [Canvas](canvas.md)
* [Schoology](schoology.md)

Most LMS platforms follow the same general pattern: register EdEHR as an LTI 1.1 external tool using the API URL, consumer key, and shared secret, then create a placement or link so instructors can add it to their courses.

***

### Need Help or Missing Information?

If you need the API URL, key, or secret—or if you have questions—please contact the EdEHR support team:

**Email:** [support@edehr.org](mailto:support@edehr.org)

***

Once the tool is set up, course designers can add EdEHR activities to their courses using the new external tool.
