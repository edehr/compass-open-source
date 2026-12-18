---
description: >-
  How EdEHR connects to a learning management system through LTI, for both
  editions.
---

# Connecting EdEHR to your LMS

Students and instructors never log in to EdEHR directly. They open it from an activity in your learning management system (LMS), which passes their name, role and course to EdEHR. This connection uses the **Learning Tools Interoperability (LTI)** standard. This page is for LMS administrators and for whoever runs EdEHR.

{% hint style="warning" %}
**Check your LTI version first.** The open-source edition supports **LTI 1.1** only. LMS providers are moving to LTI 1.3. Before you plan a rollout, confirm which LTI versions your LMS will accept for the life of your plans. For the hosted edition, ask the provider which versions it supports.
{% endhint %}

## What you need

| Value                                            | What it is                              | Hosted edition    | Open-source edition                                         |
| ------------------------------------------------ | --------------------------------------- | ----------------- | ----------------------------------------------------------- |
| **Launch URL** (also called the tool or API URL) | The address the LMS sends users to      | From the provider | Your server's domain followed by `/api/launch_lti`          |
| **Consumer key**                                 | Identifies your LMS to EdEHR            | From the provider | Created by your EdEHR administrator in the EdEHR admin area |
| **Shared secret**                                | Signs each launch so EdEHR can trust it | From the provider | Created with the consumer key                               |

Keep the shared secret private, as you would a password.

## The general steps

Most LMSs follow the same pattern:

{% stepper %}
{% step %}
### Register EdEHR as an external tool

In the LMS administration area, add a new LTI 1.1 external tool. Enter the launch URL, consumer key and shared secret, and give it a name course designers will recognise, such as "EdEHR".
{% endstep %}

{% step %}
### Open it in a full window

Set the tool to open in a **new window** or the **existing window**, not embedded in a frame or pop-up. EdEHR needs the full browser window.
{% endstep %}

{% step %}
### Make it available to courses

Make the tool visible to the courses or departments that will use it, so instructors can add it without handling the key or secret.
{% endstep %}

{% step %}
### Test as an instructor and a student

Create a test activity in a test course. Open it first as an instructor, then as a student. Check that EdEHR opens in a full window, and that names, roles and the course come through correctly.
{% endstep %}
{% endstepper %}

## Notes for common LMSs

| LMS                 | Where to register the tool                                                  | Watch for                                                                                             |
| ------------------- | --------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| **D2L Brightspace** | Admin Tools, External Learning Tools, then a new LTI 1.x link               | Sign messages with key and secret; set "Open As" to new window; edit visibility so courses can see it |
| **Moodle**          | Site administration, Plugins, Activity modules, External tool, Manage tools | Set the default launch container to existing or new window, not embedded                              |
| **Canvas**          | Settings, Apps, add an app by URL or manual entry                           | Check your Canvas administrator's policy on LTI 1.1 tools                                             |
| **Blackboard**      | LTI tool provider registration in the administrator panel                   | Check Blackboard's own LTI 1.1 retirement schedule                                                    |

Menu names change between LMS versions. Use your LMS vendor's documentation for the exact current steps.

## Who to contact

* **Hosted edition:** the provider supplies the launch URL, key and secret. See [EdEHR Technologies](https://edehr.org).
* **Open-source edition:** your own EdEHR administrator. See [the open-source code on GitHub](https://github.com/edehr/edehr).

Once the tool is set up, instructors can add EdEHR activities to their courses: see [An instructor sets it up and runs it](2-an-instructor-sets-it-up-and-runs-it.md).
