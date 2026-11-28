---
icon: gear
---

# The Account Page

With Course Designer Mode enabled, a new **Account** page appears in your EdEHR navigation. This page gives you control over institution-wide configuration settings that apply across all courses and activities in your EdEHR instance.

{% hint style="warning" %}
Changes made on the Account Page take effect immediately for all users in your EdEHR instance. Coordinate with your team before making changes that affect shared content or simulation settings.
{% endhint %}

<figure><img src="../.gitbook/assets/Screenshot 2025-07-07 at 11.48.43 AM.png" alt=""><figcaption></figcaption></figure>

***

## Formulary (Medications)

The Formulary lets you manage the medication database for your entire EdEHR instance. Any changes you make here apply instantly across every course and scenario — use this when you need to standardize or update the medication options available to students program-wide.

<figure><img src="../.gitbook/assets/Screenshot 2025-07-07 at 11.53.28 AM.png" alt=""><figcaption></figcaption></figure>

***

## Constants

Constants let you fine-tune key simulation values that apply across your EdEHR instance:

* **wbcFieldFactor** — Sets the default white blood cell (WBC) field factor for hematology peripheral blood film (PBF) reports. Adjusting this value impacts how WBC counts are calculated in lab simulations.
* **pltFieldFactor** — Sets the default platelet (PLT) field factor for hematology PBF reports. This controls how platelet counts are reported in simulated lab results.
* **tubeSuction** — Establishes the default suction setting for chest tube profiles (e.g., 20 cm H2O). This is the standard value used when simulating chest tube management scenarios.

Before saving any changes, you will be asked to acknowledge that all modifications are logged for tracking purposes.

<figure><img src="../.gitbook/assets/Screenshot 2025-07-07 at 11.52.38 AM.png" alt=""><figcaption></figcaption></figure>

***

## Feature Flags

Feature Flags show which new or experimental features are available in your EdEHR instance but not yet enabled by default. Each flag is opt-in, so you can choose which features to activate for your environment. To enable a feature, select **Enable** next to the option you want to turn on.

If you are unsure whether a feature is right for your program, contact [support@edehr.org](mailto:support@edehr.org) before enabling it.

***

## Other Account Sections

The Account Page also includes the following informational sections:

* **LMS** — Displays connection settings and integration keys for linking EdEHR with your institution's learning management system.
* **Active Counts** — Shows the number of monthly active students in your instance. This figure is used for billing purposes.
* **Statistics** — A snapshot of overall usage, including total visits, number of learning objects and case studies, and active user counts.

These sections are read-only for most course designers. Contact your EdEHR administrator if you need to make changes related to LMS integration or billing.
