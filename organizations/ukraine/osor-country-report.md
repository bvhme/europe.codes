---
title: Ukraine
document-source-url: https://interoperable-europe.ec.europa.eu/sites/default/files/inline-files/ukraine-2026-osor-country-report_1_0.pdf
document-source-title: Open Source Software Country Intelligence Report – Ukraine
---

# Ukraine

## Open source policy and legal framework

* The [country report][report] explicitly states that Ukraine has no national open-source strategy. It describes recent public-sector open-source growth as the outcome of individual projects rather than national frameworks, strategies or policies.
* The [2025 amendment to Cabinet of Ministers Resolution No. 893](https://www.kmu.gov.ua/npas/pro-vnesennia-zmin-do-oboviazkovykh-vymoh-do-stvorennia-modernizatsii-modyfikatsii-rozvytku-t150725) establishes rules for creating and developing state information systems. Contractors using open-source components as building blocks need not disclose their software's source code, but must present source code for software primarily based on open-source code. The report does not describe this as a general requirement to publish all public-sector software.
* [Cabinet of Ministers Resolution No. 162 (2024)](https://zakon.rada.gov.ua/laws/show/en/162-2024-%D0%BF/ed20240213#Text) creates the legal basis for releasing the Diia mobile application under an open-source licence and sets out its licensing and use procedure. The resulting [public licence](https://opensource.diia.gov.ua/documents/PUBLIC-LICENSE.pdf) permits copying, modification and redistribution, excluding use by countries that Ukraine's parliament considers aggressor states.
* [Cabinet of Ministers Resolution No. 1269 (2011)](https://zakon.rada.gov.ua/laws/show/1269-2011-%D0%BF/ed20210209#Text) approved the State Targeted Scientific and Technical Programme for the Use of Open Source Software in State Authorities for 2012–2015. It planned open-source introduction in state authorities, with proprietary software used “if necessary”; this is a historical programme, not a current national strategy.
* [Cabinet of Ministers Order No. 1588-r (2009)](https://zakon.rada.gov.ua/laws/show/1588-2009-%D1%80#Text) approved a concept to reduce unlicensed software use in public authorities, including conditions for open-source use based on a study of Ukraine and an analysis of the internal market for open-source services.

## Public-sector actors and software development

* **[Ministry of Digital Transformation](https://thedigital.gov.ua/ministry)** — The central government body for digitalising public administration and services. It promotes open-source adoption through its oversight of Diia, whose mobile-application code is public. In-house software development by the ministry and a ministry-operated forge: **Not stated in the report.**
* **[State Enterprise DIIA (SE DIIA)](https://se.diia.gov.ua/en/about-company)** — A state-owned enterprise under the Ministry of Digital Transformation. It is tasked with developing software products, creating and managing digital information resources, and supplying electronic services. It technically administers the [Diia portal](https://se.diia.gov.ua/en/unified-state-web-portal-of-electronic-services-diia), which the report says builds on the open-source version of Liquio. An SE DIIA-operated forge: **Not stated in the report.**
* **[Ministry of Economy and Environment](https://me.gov.ua/?lang=en-GB)** — Oversees the public-procurement framework and the open-source ProZorro system. ProZorro was developed by a partnership including the former Ministry of Economy, not by this ministry alone. Software development by the ministry itself and a ministry-operated forge: **Not stated in the report.**
* **National Health Service of Ukraine (NHSU)** — Its information system forms part of the [eHealth system](https://ehealth.gov.ua/). Software development by NHSU itself and an NHSU-operated forge: **Not stated in the report.**
* **WINWIN AI Centre** — The Ministry of Digital Transformation's AI centre develops the Siaivo language model with telecom provider Kyivstar. The report says Siaivo is expected to be open source, not that it has already been released as open source. A centre-operated forge: **Not stated in the report.**
* **[Ukrainian Open Source Community (OSSUA)](https://ossua.org/)** — A community actor, not a public administration. It encourages open-source collaboration and contribution, runs a programming mentoring platform and maintains a [GitHub organization](https://github.com/ossua).

A national public-sector software forge: **Not stated in the report.** The GitHub repositories below are project- or organization-specific.

## Open source initiatives

### Government and public-sector initiatives

* **[Diia](https://expo.diia.gov.ua/#about-diia)** — The Ministry of Digital Transformation's e-government initiative provides state services through a mobile application and web portal. The [mobile-application code](https://github.com/diia-open-source) is available under EUPL-1.2; the report describes the web portal as proprietary while identifying Kitsoft's Liquio as its technological foundation.
* **[Diia.Engine](https://digitalstate.gov.ua/projects/govtech/diia-engine)** — A low-code platform for public authorities to create registers and digitise state services. Most of its source code is available under Apache 2.0 in the [Diia.Engine GitHub organization](https://github.com/diia-engine).
* **[eHealth system](https://ehealth.gov.ua/)** — An electronic healthcare system comprising a central database, registers, software modules and the NHSU information system. Some central-database source code is available under Apache 2.0 and MIT through [eHealth Ukraine on GitHub](https://github.com/ehealth-ua); the report does not present the whole system as open source.
* **Siaivo** — A language model developed by the WINWIN AI Centre with Kyivstar for AI-powered public and business services. It builds on Google's open-weight Gemma model family and is [expected to become open source](https://digitalstate.gov.ua/news/govtech/ukraine-moves-toward-a-sovereign-ai-model-national-llm-to-enter-beta-in-2026); open-weight foundations and an expected release are not evidence of a completed open-source release.

### Collaborative initiatives

* **[Liquio Community Edition](https://github.com/liquio/liquio)** — Developed by Kitsoft as a low-code government-technology platform for national and local public bodies, and used as the technological foundation of the Diia portal. The Community Edition is AGPL-3.0 licensed on GitHub; the Enterprise Edition has a proprietary commercial licence. Kitsoft developed Diia's technical foundation under commission from the Ministry of Digital Transformation.
* **[ProZorro](https://prozorro.gov.ua/about)** — An open-source public e-procurement system developed through a partnership between Transparency International Ukraine, private marketplaces, Quintagroup and the former Ministry of Economy. Most source code is Apache 2.0 licensed and available in the [ProZorro GitHub organization](https://github.com/ProzorroUKR).
* **[ProZorro.Sale](https://prozorro.sale/en/about/)** — An open-source electronic trading system for state and communal property, with Quintagroup among its developers. Most source code is Apache 2.0 licensed and available on [GitHub](https://github.com/prozorro-sale).
* **[OpenProcurement toolkit](https://openprocurement.io/en)** — Developed by Quintagroup to support public-authority and commercial procurement; it supplies the technical basis for ProZorro and ProZorro.Sale. Most source code is Apache 2.0 licensed and available in the [OpenProcurement GitHub organization](https://github.com/openprocurement).
* **[Lapa LLM](https://huggingface.co/lapa-llm/lapa-12b-pt)** — An open-weight Ukrainian-language model developed by AGH University of Krakow, Igor Sikorsky Kyiv Polytechnic Institute, Lviv Polytechnic and Ukrainian Catholic University. Part of its training code is public, and [software source code](https://github.com/lapa-llm/lapa-llm) is available under MIT; the report does not describe the model itself as fully open source.
* **[Scientific Periodicals of Ukraine](https://journals.uran.ua/)** — The URAN Publishing Service's national academic e-publishing platform uses the open-source Open Journal Systems software adapted for local publishers. This is open-source adoption, not a statement that URAN develops Open Journal Systems.

## Source context

The [Open Source Software Country Intelligence Report – Ukraine][report], researched by OpenForum Europe for the European Commission's Interoperable Europe initiative, characterises Ukraine's public-sector open-source development as project-led rather than driven by a national strategy. It highlights Diia, Liquio and ProZorro alongside contributions from public bodies, universities, community organizations and technology suppliers.

[report]: https://interoperable-europe.ec.europa.eu/sites/default/files/inline-files/ukraine-2026-osor-country-report_1_0.pdf
