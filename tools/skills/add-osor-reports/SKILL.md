---
name: add-osor-reports
description: Add and restructure OSOR country intelligence reports as separate source summaries, country indexes, organization indexes, and international shared-entity indexes, including OSPO roles. Use when integrating OSOR reports, refactoring country folders, moving formal multi-country entities, or validating README-based structure.
compatibility: Agent Skills-compatible agents. OpenCode V2 discovery is configured in this repository. The bundled validator requires Python 3.9 or later.
metadata:
  version: "1.1"
---

# Add OSOR reports

Use this skill for the [OSOR country intelligence reports](https://interoperable-europe.ec.europa.eu/collection/open-source-observatory-osor/open-source-software-country-intelligence). Read `README.md`, `AGENTS.md`, `CONTRIBUTING.md` from the repository root before editing.

## Required structure

An OSOR report is source material, not a country index. Each processed country folder contains:

* `osor-country-report.md`: the separate, attributed OSOR report.
* `index.md`: country-level answers to the README questions, links to qualifying organization indexes, and a link to the OSOR report.
* `<organization>/index.md`: organization-level answers for each public administration, public-owned body, or organization/formal collaboration working with public administrations that has at least one explicit answer in the report.

Formal entities jointly established or governed by multiple countries belong in `organizations/international/<organization>/index.md`, linked from `organizations/international/index.md`. Consolidate duplicate country indexes and preserve every source and country-specific caveat. Do not move an entity merely because it has foreign partners; country-specific cooperation indexes remain in their country folders.

Country, organization, and international indexes use these exact sections:

1. `## Develops software`
2. `## Open source policy and stance`
3. `## Where it develops its software`
4. `## Has an OSPO, and what does it do`

Use `Not known.` when the source does not answer a field. Do not substitute `Not stated in the report.` in these README fields.

Use the [country index template](../templates/country-index-template.md), [organization index template](../templates/organization-index-template.md), [OSOR report template](../templates/osor-country-report-template.md), [international index template](../templates/international-index-template.md), and [international organization template](../templates/international-organization-template.md).

## Field rules

* **Develops software:** record explicit development, building, or maintenance of software. Using open source, publishing data, or coordinating ICT does not by itself prove in-house development.
* **Open source policy and stance:** record explicit policies, strategies, mandates, recommendations, procurement positions, or an explicitly reported absence. An explicit adoption strategy can answer this field; mere use of open source cannot. Distinguish broad digital policy from an open-source position.
* **Where it develops its software:** record explicitly identified development platforms, repositories, and forges. Distinguish a code repository from a catalogue, open-data portal, or software-adoption inventory.
* **Has an OSPO, and what does it do:** record an explicitly identified Open Source Programme Office or Open Source Program Office and its role. Do not infer an OSPO from a team, network, competence centre, or planned office. Distinguish operating, mandated, planned, and historical offices.
* Apply these fields at country level only when the report supports a country-level answer. Do not aggregate organization activity into a claim that the country itself develops software. Link to organization indexes for organization-level facts.
* Mere use of open source or a general actor description alone does not qualify an organization for a new index. Government programmes and individual software products are not organizations. Only formal multi-organization collaborations may be indexed as collaborations; product-only and programme-only entries remain in the report. Create organization indexes only when at least one README field has an explicit answer; use `Not known.` for the other fields.
* Keep canonical report metadata in frontmatter only on imported OSOR report files and translations of those files. Synthesized index pages should not use `document-source-url` or `document-source-title`; link the report and original policy, organization, and repository sources in the page body instead. Preserve historical-source limitations and source contradictions instead of silently resolving them.

## Workflow

1. Parse the collection into a temporary manifest with country, lowercase-dash slug, canonical report URL, and source date. Apply the European scope in `README.md`. Generate prompts from the manifest rather than copying URLs manually.
2. Download reports to temporary storage and record hashes. Do not commit PDFs or full report copies by default; check licences before copying substantial text.
3. Preserve each report summary as `organizations/<country>/osor-country-report.md`. When refactoring an existing folder, move the old report-style `index.md` to this filename before creating the new index.
4. Populate the country index from its template. Answer only supported country-level fields, use `Not known.` for gaps, and link the separate report and every created organization index.
5. Create organization indexes from their template for every qualifying organization. Use lowercase-dash folder names and `Not known.` for unanswered fields. Omit `official-website` when it is not reliably available. Do not create empty indexes for organizations mentioned only in an actor inventory.
6. Move formal multi-country entities to `organizations/international`, consolidate duplicate indexes, and preserve all sources and country-specific caveats. Update country, organization, and navigation links. Keep country-specific cooperation indexes in their country folders and link them to the shared entity where useful.
7. Update `organizations/index.md` so its country links match the country folders and its international link matches `organizations/international/index.md`. Do not add separate OSOR report files to this navigation.
8. Review facts against the report and follow the [review checklist](references/review-checklist.md). Run the validator from the repository root:

   ```sh
   python3 tools/skills/add-osor-reports/scripts/validate-osor-reports.py
   ```

For parallel work, freeze shared instructions, assign one writer per country with a disjoint country directory, and perform shared documentation edits and final validation only after all writers finish.

## Definition of done

* The OSOR summary is separate from the country index.
* Country, organization, and international indexes have the four README sections and use `Not known.` for unanswered fields.
* Every created organization index has at least one explicitly answered field.
* Country indexes link to their OSOR report and all created organization indexes.
* Formal multi-country entities are consolidated in `organizations/international`, with working links and all collected sources preserved.
* Canonical URLs on imported report files match the manifest, relative links resolve, and the bundled validator passes after all writers finish.
