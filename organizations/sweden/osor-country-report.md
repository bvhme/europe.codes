---
title: Sweden
document-source-url: https://interoperable-europe.ec.europa.eu/sites/default/files/inline-files/2026-sweden-osor-country-report.v2.docx.pdf
document-source-title: Open Source Software Country Intelligence Report – Sweden
---

# Sweden

## Open source policy and legal framework

* **National policy:** The [country report][report] states that Sweden has no standalone national strategy or policy dedicated specifically to open source software in public administration. Its decentralised governance leaves software and digital policies to individual administrative bodies and agencies. The [Digitalisation Strategy 2025–2030](https://www.regeringen.se/rapporter/2025/05/sveriges-digitaliseringsstrategi-20252030/) includes open source software but provides voluntary guidance and asks Digg to update the open-source software and standards guidelines. Its broader openness-by-default framework is not an explicit open-source mandate.
* **Digg's agency policy:** Digg's *Policy on the procurement and development of software* requires open source to be chosen and made available under an open-source licence when Digg procures or develops software it finances, unless specific reasons justify otherwise. This is an agency-level open-source-first policy, not a nationwide legal requirement. Digg's accompanying guidelines cover open development, management practices, decommissioning and archiving ([country report][report]).
* **Procurement:** [Kammarkollegiet](https://www.kammarkollegiet.se/om-oss/kammarkollegiets-uppgifter), the national central purchasing centre, provides framework agreements for public-sector IT. The report states that its information-provision agreement allows software to be either proprietary or open source and does not actively promote open source; this is distinct from Digg's own policy ([country report][report]).
* **AI guidance:** The national guidelines for generative AI in public administration mention open source software only in the context of certain exemptions. The report does not present them as a general public-sector open-source requirement ([country report][report]).

## Public-sector actors and software development

* **[Agency for Digital Government (Digg)](https://www.digg.se/om-oss/vart-uppdrag):** Coordinates and supports public-sector digitalisation and is responsible for the Ena digital infrastructure. It applies the agency policy above and shares software it developed through its [GitHub organization](https://github.com/diggsweden), including [Sweden Connect](https://github.com/swedenconnect), [interoperability specifications](https://github.com/diggsweden/interoperable-specifications) and an [open-source project template](https://github.com/diggsweden/open-source-project-template).
* **[Swedish Public Employment Service (Arbetsförmedlingen)](https://arbetsformedlingen.se/):** Shares components and systems focused on open data and human-centric data infrastructure, and has created an open-source platform for labour-market collaboration. The report links its [GitLab documentation](https://gitlab.com/arbetsformedlingen/documentation) and [design system](https://designsystem.arbetsformedlingen.se/). It also operates NOSAD and co-manages the DCAT-AP Processor below.
* **[Swedish Social Insurance Agency (Försäkringskassan)](https://www.forsakringskassan.se/):** Has an agency-wide [Open Source Code Policy](https://github.com/Forsakringskassan/riktlinje-copenkallkod) covering use and sharing of code and staff participation in open collaborations. It maintains a [GitHub organization](https://github.com/Forsakringskassan) and released the FK Design System for accessible, reusable components. Its switch to Linux is an adoption measure, not evidence of in-house development of Linux.
* **Swedish Board of Agriculture (Jordbruksverket):** Maintains an [open-source repository on Codeberg](https://jordbruksverket.codeberg.page/), mainly containing customer-event-catalogue solutions used to gather feedback on user interactions and improve processes.
* **Alingsås Municipality:** Its local policy favours open-source software development, and its digital vision makes open source and open standards core principles. The municipality uses Mule and Apache Solr (adoption) and shares code for projects it developed through GitHub. It developed the [Arena för Lärande](https://www.arenaforlarande.se/) school portal; its WeKan deployment followed additional functionality created by the [WeKan team](https://wekan.fi/), rather than solely by the municipality ([country report][report]).
* **Sundsvall Municipality:** Maintains a [GitHub organization](https://github.com/Sundsvallskommun) for its open-source work and participates in Sambruk. Together with Ånge Municipality, it developed the Eneo platform described below ([Eneo](https://utveckling.sundsvall.se/digital-infrastruktur/ai-plattformen-eneo)).
* **Helsingborg City:** Maintains a [GitHub account](https://github.com/helsingborg-stad) with web and app project repositories and allows citizens to contribute. It also operates the [Öppna Helsingborg](https://helsingborg.io/) open-data portal.
* **[Network for Open Source and Data (NOSAD)](https://nosad.se/):** A collaboration founded by Arbetsförmedlingen, Digg, the Internet Foundation, Trafiklab, Lund University, RISE and SKR to exchange knowledge and coordinate open-data and open-source work. Arbetsförmedlingen operates the network; its [website source code is on GitLab](https://gitlab.com/open-data-knowledge-sharing/open-data-knowledge-sharing.gitlab.io), and NOSAD maintains Offentligkod.se.
* **[Sambruk](https://sambruk.se/):** A non-profit association whose members include municipalities, regions and other organizations. It supports local digitalisation and develops digital services with its members. The report states that Sambruk maintains a GitHub repository ([country report][report]).
* **Swedish Association of Local Authorities and Regions (SKR):** Supports municipalities and regions and represents local government. It co-developed DelaDigitalt and supports Open ePlatform; the report does not attribute a separate software forge to SKR ([country report][report]).

National public-sector software forge: **Not stated in the report.** The repositories above are organization-, collaboration- or project-specific.

## Open source initiatives

### Public-sector initiatives

* **[Eneo](https://utveckling.sundsvall.se/digital-infrastruktur/ai-plattformen-eneo):** An open-source AI platform developed by Sundsvall and Ånge municipalities so public-sector organizations can deploy and manage AI assistants while retaining control over data, security and algorithms. Its [source code is on GitHub](https://github.com/eneo-ai/eneo).
* **[DCAT-AP Processor](https://github.com/DIGGSweden/DCAT-AP-SE-Processor):** Created by the European Commission and managed by Arbetsförmedlingen and Digg, it automatically produces metadata from existing API definitions to help public-sector organizations publish data.
* **[DelaDigitalt](https://deladigitalt.se/omoss):** Developed by SKR with the Gothenburg Region Municipal Association, it enables municipalities and regions to share knowledge and collaborate on joint solutions.
* **[Open ePlatform](https://www.oeforening.se/):** Developed and used by municipalities including Härnösand, Sundsvall, Timrå, Kramfors and Örnsköldsvik to simplify citizen e-services. The report says it is built using open-source software and supported by SKR; this should not be read as a claim that every component was developed in-house.
* **[Decidim](https://decidim.org/usedby/):** A Swedish public housing company and municipalities have adopted this existing open-source platform for participatory budgeting and democratic processes. This is reuse of a platform originally developed in Barcelona, not Swedish development of Decidim itself.
* **[SVT Encore](https://github.com/svt/encore):** A scalable video-transcoding tool developed by the Swedish public-service broadcaster's Videocore team using open-source components including FFmpeg and Spring Boot.
* **[Swedish KOHA network](https://koha.se/koha-bibliotek-i-sverige/):** Swedish libraries formed this network to develop features for the [KOHA library system](https://koha-community.org/about/) for public-library needs; the report does not say that they developed KOHA itself.

### Community and cross-sector collaborations

* **[Offentligkod.se](https://offentligkod.se/):** A NOSAD-maintained catalogue of open-source software used by the Swedish public sector. It guides administrations towards open-source alternatives and marks solutions developed by public administrations themselves.
* **[Open Up!](https://openup.okfn.se/):** A dashboard for visualising, analysing and automatically publishing public-procurement data. It was funded through [Vinnova](https://www.vinnova.se/en/)'s Civic Tech call, with source code shared by [Open Knowledge Foundation Sweden](https://github.com/okfse); the report does not attribute development solely to government.
* **[Open School Platform](https://github.com/kolplattformen/skolplattformen?tab=readme-ov-file):** An unofficial, open-source alternative to an official school application, subsequently accepted by Stockholm and Gothenburg. The report presents an unofficial initiative followed by public-sector acceptance and does not attribute its original development to the municipalities ([OSOR summary](https://interoperable-europe.ec.europa.eu/collection/open-source-observatory-osor/news/open-school-platform)).
* **[SUDO](https://www.his.se/en/research/informatics/software-systems-research-group/sudo/#research-page-about):** A University of Skövde-initiated research collaboration on effective work practices for engaging with open-source projects implementing IT standards.
* **[OSPO Sweden](https://ospo.se/doc/trunk/html/home.html):** A project aiming to establish a Swedish Open Source Program Office and support public and private organizations in adopting open-source technology stacks and standards. The report describes objectives rather than completed public outcomes and does not identify it as government-led.
* **Preparedness for sustainable digitalisation:** A [Vinnova](https://www.vinnova.se/en/)-led collaboration on sustainable acquisition, development and use of digital products and services, data portability and avoidance of lock-in. Open source is included as a way to prevent vendor lock-in but is not the project's main focus ([country report][report]).

## Source context

The [Open Source Software Country Intelligence Report – Sweden][report], researched by OpenForum Europe for the European Commission's Interoperable Europe initiative, describes a bottom-up pattern: no standalone national public-sector open-source strategy, but voluntary national guidance alongside agency and municipal policies, software repositories, catalogues and collaborations. It distinguishes Digg's open-source-first rule for software it finances from broader digitalisation and procurement policies.

[report]: https://interoperable-europe.ec.europa.eu/sites/default/files/inline-files/2026-sweden-osor-country-report.v2.docx.pdf
