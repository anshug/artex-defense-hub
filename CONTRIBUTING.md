# Contributing

Corrections, detections and links to new advisories are welcome. Open an issue or a pull request.

**Please do**
- Link a public primary source for every fact, date and indicator.
- Defang addresses and domains, for example `203.0.113[.]5`.
- Say how you tested a detection rule, and list its likely false positives.
- Say "targeted" when a source says targeted, and "breached" only when it says breached.

**Please do not**
- Add ARTEX code, forks, installers, prompts or attack instructions, or links to them.
- Name victims that have not been identified publicly.
- Include customer data, internal logs or live credentials.
- Add product promotion.

The website pages are built from the Markdown files. After editing a guide, run `pip install markdown && python3 tools/build_site.py`, or leave that to the maintainer.

By contributing, you agree that your work is shared under [CC BY 4.0](LICENSE).

Maintained by [Anshu Gupta](https://www.linkedin.com/in/fromanshu/).
