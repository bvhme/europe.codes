# Agents

* See [README](README.md) for the project overview.
* Follow [CONTRIBUTING](CONTRIBUTING.md).
* Information should be evergreen and not require regular maintenance,
  it displays the current state of things but forgoes specifics
  like amounts of projects and when they are last updated.
* Be brief, concise and clear.
  Limit prose.
  Only add factual information.
  Always link to sources and include their content as context.
* When adding files for context, preserve the original as `title-of-document.md`.
  If it is not in English, add an English translation as `title-of-document.en.md`;
  an English original does not need a duplicate translation file.
* Templates are in `tools/templates/`.
* For OSOR country report additions, load the `add-osor-reports` skill.
  Use the README sections, including the OSPO field, and `Not known.` for unanswered index fields.
  Consolidate formal multi-country entities in `organizations/international`
  and run the bundled validator before finishing.

## Organization guide

Browse the [European country indexes](index.md) and [shared international organizations](international/index.md). Coverage is limited to Europe as defined in the [project README](../README.md).

### Files in a country folder

* `index.md` contains country-level answers, links to organization indexes, and links to sources.
* `osor-country-report.md` contains the separate, attributed OSOR source summary when one is used. It is not the country index.
* `<organization>/index.md` contains organization-specific answers.

Formal entities jointly established or governed by multiple countries are consolidated in `organizations/international/<organization>/index.md` and linked from `organizations/international/index.md`. Foreign partnerships alone do not qualify. Country-specific cooperation indexes remain in their country folders.

### Index fields

Country, organization, and international indexes use these exact sections:

* `Develops software`
* `Open source policy and stance`
* `Where it develops its software`
* `Has an OSPO, and what does it do`

Use `Not known.` when the available sources do not answer a field. Do not infer software development from open-source adoption, coordination, or data publication. Distinguish development repositories and forges from catalogues and adoption portals. For the OSPO field, require an explicitly identified office and distinguish operating, mandated, planned, and historical offices; do not infer one from a team, network, or competence centre.

Country fields require country-level evidence; do not aggregate organization activity into a claim about the whole country. Organization indexes are created only when the source explicitly answers at least one field. Mere inclusion in an actor inventory is not enough. Eligible entities are public administrations, public-owned bodies, and organizations or formal collaborations working with them. Government programmes and individual software products are not organizations; only formal multi-organization collaborations qualify as collaborations.

### Sources and licensing

Indexes and report summaries are attributed summaries, not replacements for canonical reports or independent verification of current policy and activity. Source licences and attribution requirements continue to apply; check the source before copying substantial text.

## Adding country intelligence (OSOR country reports)

Load the `add-osor-reports` skill from `tools/skills/add-osor-reports/SKILL.md`. OpenCode discovers `tools/skills` through `opencode.jsonc`. The skill bundles the workflow, review checklist, and validator, including the international structure and OSPO field.

Run the validator from the repository root:

```sh
python3 tools/skills/add-osor-reports/scripts/validate-osor-reports.py
```

See [CONTRIBUTING](../CONTRIBUTING.md) for source and translation conventions.

* Keep the OSOR summary at `organizations/<country>/osor-country-report.md`, separate from the country index.
* Use `organizations/<country>/index.md` for country-level answers and links, and `organizations/<country>/<organization>/index.md` for organization-specific answers. See [the organizations guide](organizations/guide.md).
* Consolidate formal entities jointly established or governed by multiple countries in `organizations/international/<organization>/index.md`, linked from `organizations/international/index.md`. Foreign partnerships alone do not qualify; preserve all sources and country-specific caveats.
* Use the exact sections `Develops software`, `Open source policy and stance`, `Where it develops its software`, and `Has an OSPO, and what does it do` in country, organization, and international indexes.
* Keep policy, open-source adoption, software development, software forges, and OSPO roles as distinct facts. Do not infer one from another or infer an OSPO from a team, network, or competence centre.
* Write `Not known.` when the available sources do not answer a README field. Do not fill gaps with prior knowledge. Create an organization index only when at least one field has an explicit answer.
* Use canonical source metadata in frontmatter only on imported documents and translations of those documents; synthesized indexes should link sources in the page body instead.
* Preserve historical-source limitations and source contradictions. Prefer stable facts and short attributed context over transient counts and full copied reports. Check the source licence before copying substantial text.
* When adding a non-English source document for context, preserve the original and add an English translation with the `.en.md` suffix. An English source does not need a duplicate translation file.
* Review extracted facts against the source and run `python3 tools/skills/add-osor-reports/scripts/validate-osor-reports.py` after all writers finish.
