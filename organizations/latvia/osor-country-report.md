---
title: Latvia
document-source-url: https://interoperable-europe.ec.europa.eu/sites/default/files/inline-files/osor-country-intelligence-report-latvia-2025.pdf
document-source-title: Open Source Software Country Intelligence Report – Latvia
---

# Latvia

## Open source policy and legal framework

* **[Cabinet Regulation No. 367, “General Technical Requirements for Information Systems”](https://likumi.lv/ta/id/343549)** — Requires new public-sector information systems to use open-source solutions by default, including when systems are reconstructed or software code is replaced. Proprietary alternatives require documented justification; the report also describes an exception for standalone systems without an open-source solution ([country report][report]).
* **[Digital Transformation Guidelines 2021–2027, Cabinet Order No. 490](https://likumi.lv/ta/id/324715)** — Establishes “reuse and open source” as a core digital-government design principle. Action line 4.4.10 calls for public administrations to prioritise open-source technologies for interoperability and dissemination, and for a system-reconstruction plan prioritising open source. This is policy prioritisation, distinct from Regulation No. 367's default requirement ([country report][report]).
* **[Public Administration Modernisation Plan 2023–2027](https://www.mk.gov.lv/lv/valsts-parvaldes-modernizacijas-plans?utm_source=https%3A%2F%2Fmail.google.com%2F)** — Commits to increasing open-source reuse to reduce development costs and energy consumption, and presents open source as supporting modern information-system architecture and energy-efficient infrastructure ([country report][report]).
* **[Cabinet Regulation No. 402 on public-administration e-services](https://likumi.lv/ta/id/292261-valsts-parvaldes-e-pakalpojumu-noteikumi)** — Requires software for digital public services to be licensed as open source, while allowing vendors to build proprietary plug-ins and add-ons ([country report][report]).

## Public-sector actors and software development

* **Ministry of Smart Administration and Regional Development (VARAM)** — Responsible for government ICT and national digital-transformation policy. It integrates open-source adoption as a principle for new public-sector information systems and supervises the State Digital Development Agency. The report does not state that the ministry develops software itself or operates a forge ([country report][report]).
* **State Digital Development Agency (SDDA)** — Operates under VARAM and develops eGovernment through ICT solutions, including national eGovernment and electronic procurement. It maintains the Portal of State Administration Services. The report does not explicitly attribute in-house software development or a forge to the agency ([country report][report]).
* **State Construction Control Bureau** — Responsible for maintaining and developing the Building Information System (BIS). The report says BIS runs on open-source components, not that its entire codebase is open source ([BIS](https://bis.gov.lv/); [country report][report]).
* **[National Artificial Intelligence Centre](https://www.em.gov.lv/en/article/national-artificial-intelligence-center-innovative-solution-promote-research-and-development-foster-business-growth-and-attract-investment-field-artificial-intelligence)** — A public-private foundation with state, private-sector and higher-education representatives. The report says it planned to release reference implementations under permissive licences and develop a Latvian-language open-source model repository; these are stated intentions, not confirmed completed releases ([country report][report]).
* **Latvian Open Technology Association (LATA)** — A community actor, not a public administration. It advocates open source in policy discussions and promotes openness, interoperability, reusability and open standards through conferences, hackathons, awards, education and training ([country report][report]).

National public-sector software forge: **Not stated in the report.** The repositories below are project-specific.

## Open source initiatives

* **[Portal of State Administration Services](https://latvija.gov.lv/Home/)** — Maintained by SDDA and uses Drupal open-source components. Its user-authentication module is available in the [linked Drupal code repository](https://git.drupalcode.org/project/latvia_auth_saml); the report does not establish that SDDA developed the module itself ([country report][report]).
* **[Hugo.lv](https://hugo.lv/en) and the [National Language Technology Platform (NLTP)](https://www.nltp-info.eu/)** — Provide translation, speech and multilingual tools for public administration and e-services. NLTP tailored language services for public administration and made their source code available through its [GitHub organization](https://github.com/orgs/nltp-project/repositories) ([country report][report]).
* **Open Data Portal** — Uses the CKAN open-data catalogue platform, with developed add-ons made available as open source on GitHub. A company developed the portal according to ministry requirements; the report does not attribute development of CKAN itself to government ([country report][report]).
* **[Building Information System (BIS)](https://bis.gov.lv/)** — The national e-permitting platform uses open-source components including Ruby on Rails, PostgreSQL and CentOS. This records component adoption, not publication of the whole BIS codebase ([country report][report]).
* **[Central Statistical Bureau portal](https://www.csp.gov.lv/en)** — Built around open-source statistical and spatial-data tools including PxWeb and Stage2. Wunder developed a custom Drupal module for managing PxWeb data; the report attributes that development to the company, not the bureau ([country report][report]).
* **CareQueue** — An open-source map of preschool availability and waiting lists, built with Ruby on Rails, PostgreSQL, D3.js and OpenStreetMap. It won an Open Data Hackathon organised by LATA and the Investment and Development Agency of Latvia; the report does not identify a government maintainer ([country report][report]).
* **[Valmiera City Municipality](https://www.proxmox.com/en/about/about-us/stories/story/valmiera-city-council)** and **[Ventspils City Municipality](https://interoperable-europe.ec.europa.eu/collection/open-source-observatory-osor/news/latvian-ventspils-controls-co)** — Local adoption examples: Valmiera uses Proxmox VE for server virtualisation, while Ventspils uses Linux and open-source software across mail, groupware, telephony, building management and monitoring. The report does not present these as in-house development ([country report][report]).

## Source context

The [Open Source Software Country Intelligence Report – Latvia][report], researched by OpenForum Europe for the European Commission's Interoperable Europe initiative, says Cabinet Regulation No. 367 and Cabinet Order No. 490 marked a turning point in public-sector open-source promotion. It highlights VARAM and SDDA within government, LATA as an outside advocate, and national platforms and municipal adoption as practical initiatives.

[report]: https://interoperable-europe.ec.europa.eu/sites/default/files/inline-files/osor-country-intelligence-report-latvia-2025.pdf
