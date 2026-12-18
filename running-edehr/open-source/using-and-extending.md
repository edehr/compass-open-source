---
description: >-
  Which Compass guidance applies to the open-source edition, where its own docs
  are, and what the AGPL means when you change it.
---

# Using & extending the open-source edition

## Using it

Most of Compass applies to the open-source edition as it is:

* **Teaching and planning:** everything in [Planning & Governance](https://edehr.gitbook.io/edehr-compass/planning-and-governance) and [Educational Implementation](https://edehr.gitbook.io/edehr-compass/educational-implementation).
* **Day-to-day use:** [Using EdEHR: the basics](https://edehr.gitbook.io/edehr-compass/user-guides) follows one simulation from start to finish and says, at each step, what differs in the open-source edition.

For screen-level detail, use the code's own documentation at [edehr.github.io/edehr](https://edehr.github.io/edehr), which has sections for students, instructors, course designers, LMS administrators and developers. It was written for the open-source code, so it matches V2.4.23 more closely than the hosted edition's documentation does.

{% hint style="info" %}
The hosted edition's product documentation describes features added after 2024. If a screen you read about is not in your build, it is probably a hosted-only feature: see [Open-source EdEHR](./).
{% endhint %}

***

## Extending it

The code can be changed like any open-source project. Common starting points:

* **Record screens and forms** are generated from a spreadsheet that defines each form. The spreadsheet is not in the repository. The repository's README explains how to request it. The generator is in the `makeEhrV2` directory.
* **LMS connection:** the code supports LTI 1.1 only. Adding LTI 1.3 is development work.
* **Dependencies** date from 2024, and Vue 2 reached end of life at the end of 2023.
* **Accessibility:** see [Accessibility](https://edehr.gitbook.io/edehr-compass/legal-and-compliance/accessibility/accessibility).

***

## What the licence means when you change it

The code is licensed under the GNU Affero General Public License v3 (AGPL-3.0). You may use, change and share it. If you change it and let people use it over a network, which is how students use EdEHR, you must offer them the source of your changed version under the same licence. Your teaching content is yours: the licence covers the software, not the cases, lessons and student work you create.

This is a summary, not legal advice. See [Understanding AGPL-3.0](https://edehr.gitbook.io/edehr-compass/legal-and-compliance/licensing/understanding-the-open-source-licensing-agpl-3.0).

## Next

[Contributing & stewardship](contributing-and-stewardship.md)
