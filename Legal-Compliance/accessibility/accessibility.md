# Accessibility

## Our Commitment to Accessible Design

Ensuring equitable access for all users, including those with disabilities, is a core priority for the EdEHR project. As a platform used by health sciences learners across British Columbia, EdEHR has a responsibility to be usable by everyone.

## Two Layers of Accessibility

Like privacy, accessibility in the EdEHR ecosystem operates at two levels:

### EdEHR Compass (This Knowledge Base)

EdEHR Compass is hosted on GitBook and GitHub, both of which incorporate accessibility standards into their core infrastructure. As a result, Compass benefits from built-in accessibility features provided by these established platforms.

### The EdEHR Platform

The EdEHR platform itself — the simulated EHR environment used by students and instructors — underwent a comprehensive, independent accessibility audit as part of the SERT-funded project.

## The Accessibility Audit

The project commissioned a professional accessibility audit targeting **WCAG 2.2 Level AA** conformance, the internationally recognized standard for web accessibility. This was a significant investment — the kind of specialized work that is typically beyond the reach of small open-source projects.

### How the Audit Was Conducted

Two accessibility consulting firms — **Untapped Accessibility** and **Easy Surf** — collaborated on the audit, bringing complementary expertise and diverse perspectives. The audit covered **21 unique views** across the EdEHR Demo platform, including pages for Demographics, Allergies, History, Assessments, Vital Signs, Lab Requisitions, Medical Admin Records, and Discharge Summary.

The methodology combined three approaches:

* **Automated testing** using tools like axe DevTools, Chrome Lighthouse, and Accessibility Cloud
* **Manual testing** including keyboard-only navigation, screen reader testing with NVDA and VoiceOver, colour contrast analysis, and zoom testing at 200% and 400%
* **Guided testing** using ANDI and Microsoft's Web Accessibility Insights

### What the Audit Found

The audit identified **76 total findings**, including 65 WCAG-specific issues and 11 expert observations. These broke down as:

* 17 Critical findings
* 24 Serious findings
* 21 Moderate findings
* 14 Minor findings

Key areas for improvement included navigation menu accessibility, missing labels on interactive elements, form element associations, heading structure, and keyboard navigation patterns.

The auditors also identified strengths, including consistent visual hierarchy and robust mobile responsiveness.

### Remediation

The EdEHR development team addressed all 76 identified issues, following the priority order recommended by the auditors. Key fixes included:

* Restructuring navigation menus with proper ARIA markup and keyboard accessibility
* Adding accessible labels to all interactive elements
* Implementing proper heading hierarchy across all pages
* Improving form element associations in both read and edit modes
* Enhancing focus indicators and keyboard navigation patterns

All fixes were verified against the original findings and recommended solutions.

## Ongoing Accessibility Strategy

Accessibility is not a one-time activity. The audit recommended establishing an **Accessibility Working Group** with three roles:

* **Executive Sponsor** to allocate resources
* **Technical Lead** to oversee implementation
* **Accessibility Manager** to track progress

The long-term strategy includes:

* Incorporating accessibility developer guidelines into the development workflow
* Using a single tracking system for accessibility issues
* Measuring and reporting on progress at a regular cadence
* Publishing a publicly available Accessibility Statement
* Establishing a re-audit cadence, particularly after significant platform updates

## Deliverables

The accessibility work produced three key documents:

* **Audit Report**: An executive summary of findings and recommendations
* **Audit Findings Spreadsheet**: Detailed technical documentation of all 76 findings with WCAG success criteria mapping, impact levels, affected disability groups, and recommended solutions
* **Developer Guidelines**: A comprehensive reference document to support ongoing accessibility maintenance

## Key Takeaways

* EdEHR has been audited against **WCAG 2.2 Level AA**, the recognized international standard.
* **All 76 identified issues** have been remediated.
* The audit was conducted by **two independent accessibility firms** using automated, manual, and guided testing methods.
* **Ongoing accessibility** is supported through developer guidelines and a planned working group structure.
* This level of accessibility investment was made possible through **SERT funding** and represents a significant contribution to the broader open-source educational technology ecosystem.
