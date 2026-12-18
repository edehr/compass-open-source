---
description: >-
  Trying the open-source edition locally, deploying it for production, and
  connecting it to your LMS.
---

# Running the open-source edition

This page summarises how to run the public EdEHR code, from a first look on a test machine to a production service connected to your LMS. It is written for IT staff and developers. The repository's own [README](https://github.com/edehr/edehr/tree/V2.4.23) and [developer documentation](https://edehr.github.io/edehr) are the authoritative source for commands; this page puts them in order and adds what an institution needs around them.

{% hint style="warning" %}
**Before you start.** Running the open-source edition makes your institution the operator of a web application that holds student work. Plan for hosting, security patching, backups, monitoring, LMS connection and support for as long as classes depend on it. See [What the open-source edition is](./).
{% endhint %}

***

## What you need

* A server or virtual machine you control (Linux is assumed), with a domain name
* Docker, Git, Node.js and npm
* A TLS (SSL) certificate for your domain, for example from Let's Encrypt
* Somewhere separate to keep database backups
* An LMS that accepts LTI 1.1 tools, and an LMS administrator to register EdEHR

***

## 1. Try it on a test machine

Use the release tag, not the main branch.

```bash
git clone https://github.com/edehr/edehr.git
cd edehr
git checkout V2.4.23
npm run install
```

Then start everything in Docker containers:

```bash
cd deployment
npm run dev:build
```

`npm run dev:run` starts the built containers in the background and `npm run dev:stop` stops them. Developers who want to work on one part at a time can instead start the database, API server and client separately (`npm run start:db`, `npm run start:server`, `npm run start:client`, from the project root).

The code includes a demonstration LMS, so you can try the student and instructor experience on a test server before connecting a real LMS.

***

## 2. Deploy for production

The repository README sets out the production steps. In outline:

* copy `deployment/sample.env.site` to `.env.site` and set the domain, long random secrets and the database password;
* build the client, then start the production containers (`npm run prod:build` in `deployment`);
* put nginx and a TLS certificate in front, and serve EdEHR over HTTPS only;
* schedule database backups, keep them off the server, and test a restore before the first class.

***

## 3. Connect your LMS

1. Sign in to EdEHR as an administrator and create an LTI consumer key and shared secret for your LMS.
2. Give your LMS administrator the launch URL (your domain followed by `/api/launch_lti`), the key and the secret.
3. Register EdEHR as an LTI 1.1 external tool that opens in a new or existing window, not embedded.

See [Connecting EdEHR to your LMS](https://edehr.gitbook.io/edehr-compass/user-guides/connecting-edehr-to-your-lms).

{% hint style="warning" %}
**LTI 1.1 only.** The open-source edition does not support LTI 1.3. LMS providers are moving to LTI 1.3, so check which versions yours accepts. Adding LTI 1.3 is development work to plan and budget for.
{% endhint %}

***

## 4. Before students use it: a checklist for operators

* [ ] Dependencies have been updated and scanned for known vulnerabilities (the 2024 packages are out of date, and Vue 2 reached end of life at the end of 2023)
* [ ] The server is patched, firewalled and monitored, and admin access is limited
* [ ] HTTPS is enforced and the certificate renews automatically
* [ ] Secrets in `.env.site` are strong and stored safely
* [ ] Backups run on a schedule, are kept off the server, and a restore has been tested
* [ ] Your Privacy Impact Assessment covers where the server is hosted and what data it holds (see [Privacy & security](https://edehr.gitbook.io/edehr-compass/legal-and-compliance/privacy/privacy-and-security))
* [ ] Accessibility gaps you will live with are known and communicated (see [Accessibility](https://edehr.gitbook.io/edehr-compass/legal-and-compliance/accessibility/accessibility))
* [ ] The LMS connection has been tested as an instructor and as a student

***

## Getting help

Start with Compass, the [developer documentation](https://edehr.github.io/edehr) and the repository's [issues](https://github.com/edehr/edehr/issues). See [Contributing & stewardship](contributing-and-stewardship.md).
