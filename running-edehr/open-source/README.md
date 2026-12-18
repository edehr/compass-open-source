---
description: What the public EdEHR code is, where it is, and what it includes.
---

# Open-source EdEHR

The open-source edition is the public EdEHR code. Anyone can download it, run it and change it under its open-source licence. EdEHR was first built in British Columbia as an open-source project funded through BCcampus, and this is that code. It is freely available today and can be used within the limits set out below.

{% hint style="info" %}
**In short.** The open-source edition is free to use and change. An institution that runs it hosts it and looks after it. Read [Running the open-source edition](running-the-open-source-edition.md) before you start.
{% endhint %}

<figure><img src="../.gitbook/assets/open-source-patient-record.png" alt="The open-source edition of EdEHR showing a sample patient record: the left navigation with the Current visit sections open, and the discharge summary page with medication administration records"><figcaption><p>The open-source edition (V2.4.23) running a sample case, December 2026.</p></figcaption></figure>

***

## The facts

|                             |                                                                                                                                                                                                                                                                                                                                          |
| --------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Where it is**             | [github.com/edehr/edehr](https://github.com/edehr/edehr)                                                                                                                                                                                                                                                                                 |
| **Latest public release**   | V2.4.23, tagged 26 October 2024. Use the release tag rather than the main branch.                                                                                                                                                                                                                                                        |
| **Licence**                 | GNU Affero General Public License v3 (AGPL-3.0). Work funded by BCcampus (September 2018 to January 2020) is also available under the MIT licence on the `master-bccampus` branch. See [Understanding AGPL-3.0](https://edehr.gitbook.io/edehr-compass/legal-and-compliance/licensing/understanding-the-open-source-licensing-agpl-3.0). |
| **Developer documentation** | [edehr.github.io/edehr](https://edehr.github.io/edehr)                                                                                                                                                                                                                                                                                   |
| **Technology**              | A Vue 2 web client, a Node.js and Express server, a MongoDB database, packaged with Docker and served through nginx                                                                                                                                                                                                                      |
| **LMS connection**          | LTI 1.1 only                                                                                                                                                                                                                                                                                                                             |

***

## What it includes

The V2.4.23 code includes the core of EdEHR as described throughout Compass:

* **LMS launch** through LTI 1.1, with student, instructor and course designer roles
* **Activities, Learning Objects and Case Studies**, with sample cases to copy
* **Simulation stages**, for releasing a case in steps
* **Student submission, instructor evaluation notes**, unlocking work and blocking a class
* **A skills assessment mode**
* **Barcode scanning** of patient armbands and medications, with printable codes
* **A built-in demonstration LMS** for trying EdEHR on a test server

**The patient record** covers:

| Area               | Screens                                                                                                                                                                                                                                                                                         |
| ------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Patient profile    | Demographics, allergies, medical, psychosocial, surgical, immunization and family history, care team, past appointments, advanced care plans                                                                                                                                                    |
| Current visit      | Admission and diagnosis, special indicators, consents, checklists, vital signs, fluid balance, eleven assessment screens (neurological to risk assessments), orders and order sets, lab requisitions, medication orders, medication administration records, discharge plan and summary, billing |
| Patient chart      | Progress notes, interprofessional plan of care, consults, laboratory reports, medical imaging, operative and anaesthesia records                                                                                                                                                                |
| External resources | Standardized assessment tools, code lookup, diagnostic (ICD-10) and intervention codes, case mix groups                                                                                                                                                                                         |
| Medical laboratory | A laboratory information system with accessioning, hematology, chemistry, urinalysis, body fluids, phone log and Levey-Jennings charts                                                                                                                                                          |

The record screens are generated from a spreadsheet that defines each form. The spreadsheet is not in the repository. The repository's README explains how to request it.

***

## The open-source and hosted editions

In late 2024, a hosted edition was split off from the open-source code as a separate, managed service from EdEHR Technologies. It includes features that are not part of the public code. For what the hosted edition offers, see [Hosted EdEHR](../hosted-edehr.md).

***

## Before you start

* The latest public release is from October 2024.
* It supports LTI 1.1 only. Check which LTI versions your LMS accepts.
* Its dependencies date from 2024. Vue 2 reached [end of life](https://v2.vuejs.org/eol/) at the end of 2023.
* Your institution becomes the operator: hosting, security, updates, support and the privacy review are yours.
* Features added to the hosted edition are not included.

Questions? Contact Justin Woodman, Digital Health, BCIT, at [justin\_woodman@bcit.ca](mailto:justin_woodman@bcit.ca), or see [Get involved](https://edehr.gitbook.io/edehr-compass/community/get-involved-with-compass).

## Next

* [Running the open-source edition](running-the-open-source-edition.md)
* [Using & extending the open-source edition](using-and-extending.md)
* [Contributing & stewardship](contributing-and-stewardship.md)
