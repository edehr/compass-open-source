---
description: >-
  The privacy and security position of Compass, the hosted edition and the
  open-source edition.
---

# Privacy & security

## Three different privacy profiles

Privacy questions arise at three levels, and they are quite different: Compass itself, the hosted edition of EdEHR, and the open-source edition when your institution runs it.

### EdEHR Compass (this guide)

EdEHR Compass is a public documentation site. It contains no student data, no patient data and no sensitive personal information. Reading or contributing to Compass does not involve sharing student or patient information.

Compass is published on GitBook, which collects basic browser and account information needed for access. See GitBook's own privacy policy for details.

**Bottom line:** Compass holds no personal data about students or patients.

### EdEHR in the classroom (either edition)

EdEHR handles some personal information, but it was designed to need very little. Students and instructors reach it through the LMS using the LTI standard, so EdEHR does not manage passwords. The LMS passes EdEHR what it needs to identify each person and their role. Typically that is:

* the student's or instructor's name;
* their LMS user ID;
* their LMS role and course; and
* the work they submit in EdEHR.

What an LMS sends can vary with its LTI settings, so check what yours shares (for example, whether it sends email addresses).

**Bottom line:** institutions adopting EdEHR will usually need to complete a Privacy Impact Assessment (PIA). Your privacy office will confirm what is needed.

***

## If you use the hosted edition

The provider operates the service. Your institution's privacy office leads the PIA: the provider's [privacy policy](https://edehr.org/privacy) is the starting point, and your privacy office will ask the provider for anything else it needs.

***

## If you run the open-source edition

Your institution becomes the operator. Data residency, security and the PIA are yours.

* **Where the data lives** is wherever you put the server. Choose a location that meets your privacy rules.
* **Security** is yours to provide: patching, firewalls, limited administrative access, HTTPS, strong secrets, monitoring and tested backups. See the operator checklist in [Running the open-source edition](https://edehr.gitbook.io/edehr-compass/running-edehr/open-source/running-the-open-source-edition).
* **Data handling** follows your institution's retention and deletion rules, which you will need to put into practice yourself.
* **The code is public** on [GitHub](https://github.com/edehr/edehr), so your security team can review exactly what it does with data.

***

## Privacy Impact Assessments

In British Columbia, public bodies, including public post-secondary institutions, are generally expected to complete a PIA when adopting technology that involves personal information. Elsewhere, check your own legislation with your privacy office. A PIA for EdEHR typically covers:

* what data is collected;
* how data flows between the LMS and EdEHR;
* where data is stored and how it is secured;
* risks and how they are reduced; and
* the collection notice given to students.

Each institution handles its PIA in its own way and on its own timeline, so start early. See [Privacy regulations & compliance (FOIPPA)](privacy-regulations-and-compliance.md) for the B.C. example and questions to take to your privacy office. This is general information, not legal advice.

***

## Key takeaways

* **Compass:** holds no student or patient data.
* **EdEHR in the classroom:** a PIA is likely to be needed; your privacy office decides.
* **Hosted edition:** start from the provider's privacy policy; your privacy office leads the PIA.
* **Open-source edition:** your institution is the operator and owns the security and privacy work.
* **Little data:** EdEHR is designed to need little personal information, and no separate logins.
