---
description: >-
  Privacy law and Privacy Impact Assessments for EdEHR, with B.C.'s FOIPPA as
  the example.
icon: fingerprint
---

# Privacy regulations & compliance (FOIPPA)

## Guidance for institutions

When adopting EdEHR, each institution is responsible for its own privacy compliance under the legislation that applies to it. In British Columbia, that is the **Freedom of Information and Protection of Privacy Act (FOIPPA)**. Institutions in other provinces or countries should follow their own privacy legislation and their own privacy office.

This page uses FOIPPA as the example because many EdEHR users are B.C. public post-secondary institutions. The questions it raises (what data is collected, how it flows, where it is stored and what the risks are) apply wherever you are.

{% hint style="warning" %}
**This page is general information, not legal advice.** Your institution's privacy office decides what your legislation requires, which provisions apply and what your assessment must contain.
{% endhint %}

### Why a Privacy Impact Assessment (PIA)?

B.C. public bodies are generally expected to complete a PIA before adopting a system that handles personal information. Your privacy office will confirm what is needed for EdEHR and how much of the assessment applies. A PIA helps with:

* meeting your privacy obligations;
* being clear about what data is collected and why;
* putting risk controls in place; and
* involving your privacy office, and the Office of the Information and Privacy Commissioner (OIPC) where needed.

***

## What data is collected?

EdEHR is designed to work with a small amount of personal information. Check what your LMS's LTI settings send, since some LMSs can be set to send more. Typically:

* **Students:** name, LMS role, LMS user ID and submitted work.
* **Instructors:** name, LMS role, LMS user ID and comments on student work.

**Hosted edition:** see the provider's [privacy policy](https://edehr.org/privacy) for what it stores. **Open-source edition:** confirm what your LMS sends and what your server keeps.

***

## Data storage, transmission and security

Each edition handles this differently, and your institution is responsible for what it chooses to use.

**Hosted edition.** The provider runs the servers and sets its own storage, encryption and security practices. For how it addresses these, see its [privacy policy](https://edehr.org/privacy). Your privacy office will ask the provider for anything else your PIA needs.

**Open-source edition.** Storage location, encryption, access control and firewalls are whatever your institution puts in place. Document them in your PIA. The public code is on [GitHub](https://github.com/edehr/edehr) for your security team to review. See [Running the open-source edition](https://edehr.gitbook.io/edehr-compass/running-edehr/open-source/running-the-open-source-edition).

### Keeping data in Canada

If you run the open-source edition and want student data to stay in Canada, choose a hosting provider with Canadian data centres. Options to look into include:

* **DigitalOcean** (Toronto)
* **Amazon Web Services** (Canada regions)
* **Microsoft Azure** (Canada Central and Canada East)
* **Google Cloud** (Montréal and Toronto)
* **OVHcloud** (Canadian data centres)

Compass does not recommend one over another. Check each provider's current regions and terms, and confirm the choice with your privacy office. Your institution's own data centre is also an option.

***

## Questions for your privacy office

Your privacy office will work through questions like these. Compass does not answer them for you:

* Under which authority does the institution collect and use this information?
* Does the planned use, including instructor review of student work, fit the purpose it was collected for?
* Do any special categories under your legislation apply, such as programs shared with other public bodies or data-linking?
* What notice should students receive, and when?

***

## Data lifecycle & retention

* Decide how long student work is kept after a course ends, and who deletes it.
* Decide whether any records need to be downloaded and kept, following your institution's records policy.
* EdEHR refreshes user details from the LMS each time someone opens it.

***

## Risk mitigation summary

Describe the controls that apply to your edition. For the hosted edition, base this on the provider's documentation. For the open-source edition, describe your own controls. Typical risks to cover are a data breach, a server compromise and unauthorized administrative access.

***

## Student privacy notice

Your privacy office will decide what students need to be told. Points institutions often include:

* what information is collected, and where it is stored (say where, for your edition);
* that EdEHR is a learning tool reached through the LMS (for the hosted edition, that it is a third-party service; for the open-source edition, who runs it);
* that EdEHR will not contact students directly; and
* why the tool is used in the course.

***

## Next steps for institutions

1. Contact your privacy office early, before you commit to an edition.
2. Ask what assessment is required and complete it with them.
3. Agree the student notice with your privacy office.
4. Check your LMS's data and security settings with your LMS administrator.
5. Revisit the assessment if the way you use or connect EdEHR changes.
