![EdEHR Compass](compass.png)

# EdEHR Compass

EdEHR Compass is the open, community-maintained documentation for EdEHR, an educational electronic health record used in nursing and allied health education. It helps post-secondary institutions evaluate, adopt, integrate, and sustain EdEHR. It includes user guides for students, instructors, course designers, and LMS administrators, along with educational implementation, planning, and governance resources.

Read it at [edehr.gitbook.io/edehr-compass](https://edehr.gitbook.io/edehr-compass).

## License

EdEHR Compass content is licensed under the [Creative Commons Attribution-ShareAlike 4.0 International License (CC BY-SA 4.0)](https://creativecommons.org/licenses/by-sa/4.0/). See [LICENSE](LICENSE) for the full text.

You may share and adapt the content for any purpose, including commercially, as long as you give credit and share your adaptations under the same license. Use this attribution line:

> EdEHR Compass, by the EdEHR Compass contributors. Licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

Third-party content referenced or linked from Compass pages remains under its original license. The contributors are listed in [Legal-Compliance/CONTRIBUTORS.md](Legal-Compliance/CONTRIBUTORS.md).

This license covers the documentation only. It does not cover the EdEHR software.

## Contributing

Contributions from educators, administrators, and institutions are welcome. All contributions are reviewed by the Compass governance team.

- **Through GitBook:** see [Get Involved with Compass](https://edehr.gitbook.io/edehr-compass/community/get-involved-with-compass) for how to request contributor access.
- **Through GitHub:** open a pull request against this repository. To be listed as a contributor, add yourself to [Legal-Compliance/CONTRIBUTORS.md](Legal-Compliance/CONTRIBUTORS.md) in the same pull request.

## How this repository is organized

This repository is the source for the published site and stays in sync with GitBook.

- Each top-level folder is a separate GitBook space, for example `User Guides/` or `Getting Started/`. `gitbook-docs.yaml` describes the site's sections and maps each space to its folder. GitBook maintains it.
- Each space's `SUMMARY.md` defines its navigation. Only pages listed in a `SUMMARY.md` are published.
- A page's published URL comes from its place in `SUMMARY.md`, not from its path on disk. If you move a page to a different section or rename its file, add a redirect in that space's `.gitbook.yaml`, mapping the old URL path to the new file path (ending in `.md`).
- Links between spaces must use the published site URL (`https://edehr.gitbook.io/edehr-compass/...`). GitBook can't resolve a relative link into another space and turns it into a GitHub URL.
- Images live in each space's `.gitbook/assets/` folder. Use standard markdown for images and links.
- A link check runs on every push and pull request (`.github/scripts/check_internal_links.py`).
