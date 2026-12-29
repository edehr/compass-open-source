---
description: >-
  The 2025 WCAG 2.2 AA audit of EdEHR, what it found, and where each edition
  stands.
---

# Accessibility

## Why it matters

Health programs teach students with a wide range of abilities, and the tools they use must work for all of them. An educational EHR is used for long periods, under time pressure, often with scanners and keyboards rather than a mouse, so accessibility gaps affect learning directly.

## Compass and EdEHR are different

* **EdEHR Compass** is published on GitBook, whose platform includes standard accessibility features. Compass's own commitment is in the [Accessibility statement](accessibility-statement.md).
* **EdEHR** itself was audited in 2025, as described below. Where each edition stands today differs.

***

## The 2025 accessibility audit

|                       |                                                                                                                                                                                                                                     |
| --------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Standard**          | WCAG 2.2 Level AA                                                                                                                                                                                                                   |
| **Auditors**          | Untapped Accessibility and Easy Surf                                                                                                                                                                                                |
| **Results delivered** | September 2025                                                                                                                                                                                                                      |
| **What was tested**   | 21 views of the hosted edition's demonstration site, including demographics, allergies, history, assessments, vital signs, lab requisitions and medication administration                                                           |
| **Methods**           | Automated testing (such as axe DevTools and Lighthouse), manual testing (keyboard-only use, NVDA and VoiceOver screen readers, colour contrast, zoom to 200% and 400%) and guided testing (such as ANDI and Accessibility Insights) |

### What it found

**76 findings**: 65 WCAG issues and 11 expert observations.

| Severity | Findings |
| -------- | -------- |
| Critical | 17       |
| Serious  | 24       |
| Moderate | 21       |
| Minor    | 14       |

The main areas were navigation menus, missing labels on interactive elements, form field associations, heading structure and keyboard navigation. The auditors also noted strengths, including a consistent visual hierarchy and good behaviour on mobile screens.

The audit produced three documents: an audit report, a findings spreadsheet mapping each finding to WCAG success criteria, impact and recommended fix, and developer guidelines for ongoing work.

***

## Where each edition stands

The audit was completed on the hosted edition in partnership with its core developer, EdEHR Technologies. For the hosted edition today, see the provider's [accessibility statement](https://edehr.org/accessibility).

The audited views were then checked against the open-source code (the last public release, October 2024, commit e1948ed) on a running build in December 2026:

* **63 of the 76 findings are present** in the open-source edition, including **14 of the 17 critical findings**.
* 6 findings did not reproduce.
* 7 findings concern features that are not in the open-source code.

These findings have been logged as a single detailed issue in the project's public repository on GitHub ([issue 1191](https://github.com/edehr/edehr/issues/1191), with the findings grouped into 12 sections), so that any institution running or improving the open-source edition can work through them. The repository is at [github.com/edehr/edehr](https://github.com/edehr/edehr).

**If you run the open-source edition,** plan to fix the critical findings before students rely on it, and tell students and disability services about any gaps that remain.

***

## Keeping it accessible

Accessibility is not a one-time task. The audit recommended an **Accessibility Working Group** with three roles:

* an **executive sponsor**, who allocates resources;
* a **technical lead**, who oversees fixes; and
* an **accessibility manager**, who tracks progress.

If your institution runs the open-source edition, alone or with other institutions, this group is yours to set up.

The longer-term practices it recommended apply to either edition:

* build the developer guidelines into everyday development;
* track accessibility issues in one place;
* measure and report progress regularly;
* publish an accessibility statement; and
* re-audit after significant updates.

## What to ask, whichever edition you choose

* When was the version we will use last tested against WCAG 2.2 AA, and by whom?
* How are accessibility issues reported, prioritised and fixed?
* How will we tell students about any known gaps?

## Key takeaways

* EdEHR was audited against **WCAG 2.2 Level AA** in 2025: **76 findings**, 17 of them critical.
* The audit was completed on the hosted edition in partnership with EdEHR Technologies.
* **63** of the findings, including 14 criticals, apply to the open-source code, and they have been logged as an issue on GitHub ([issue 1191](https://github.com/edehr/edehr/issues/1191)).
* Accessibility needs an owner, whoever runs the software.
