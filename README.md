<div align="center">

# Awesome Craft UFO [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of open-source tools for sky observation and UAP-related data work, including all-sky cameras, meteor and fireball detection, aircraft and satellite identification, and planetarium software.

<img src="assets/craft-ufo.svg" alt="Pixel-art night sky with stars, a meteor streak, a rooftop all-sky camera dome and a small antenna, labelled CRAFT UFO" width="100%">

![Tools](https://img.shields.io/badge/tools-12-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-4-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-57.7k-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/Awesome-Craft-UFO?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/Awesome-Craft-UFO/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/Awesome-Craft-UFO?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/Awesome-Craft-UFO/commits/main)

</div>

This list is about observing the sky and identifying ordinary sources, not about proving that unidentified sightings are extraterrestrial. It covers open-source all-sky cameras, meteor and fireball pipelines, local camera NVRs, ADS-B aircraft decoders, and planetarium or satellite-tracking tools that can explain many lights in the sky. Nothing in this list claims that UFOs or UAP are alien spacecraft. An unidentified report is an unidentified report until a named source supports a specific identification. The National UFO Reporting Center's terms of service, last updated 19 August 2026, prohibit scraping and redistributing its sighting-report database without written permission, so NUFORC scrapers and republished NUFORC datasets are not listed. Descriptions come from each project's own README. Every GitHub entry below was checked on 2026-11-22.

## Contents

- [Dashboard](#dashboard)
- [All-sky cameras and meteor detection](#all-sky-cameras-and-meteor-detection)
- [Camera NVRs](#camera-nvrs)
- [Aircraft identification](#aircraft-identification)
- [Satellite and sky identification](#satellite-and-sky-identification)
- [Related lists](#related-lists)
- [Star history](#star-history)

## Dashboard

<style>
.ev-fact{border-bottom:3px solid #0f172a;padding-bottom:1px}
.ev-goal{border-bottom:3px dashed #0f172a;padding-bottom:1px}
.ev-est{border-bottom:3px dotted #0f172a;padding-bottom:1px}
</style>

<table>
<tr>
<td align="center"><h2><span class="ev-fact">12</span></h2>listed projects</td>
<td align="center"><h2><span class="ev-fact">4</span></h2>categories</td>
<td align="center"><h2><span class="ev-est">57.7k</span></h2>combined GitHub stars</td>
<td align="center"><h2><span class="ev-est">6.8k</span></h2>combined forks</td>
<td align="center"><h2><span class="ev-est">9/12</span></h2>pushed in the last 30 days</td>
<td align="center"><h2><span class="ev-fact">6</span></h2>languages</td>
</tr>
</table>

**Evidence tags**

<table>
<tr><th>Tag</th><th>Style</th><th>Meaning</th></tr>
<tr><td><span class="ev-fact">FACT</span></td><td>solid underline</td><td>A measured figure, with the source named.</td></tr>
<tr><td><span class="ev-goal">GOAL</span></td><td>dashed underline</td><td>A stated roadmap, price, ship date or plan, not a result.</td></tr>
<tr><td><span class="ev-est">ESTIMATE</span></td><td>dotted underline</td><td>A sum or count we computed from the facts.</td></tr>
</table>

This snapshot's dashboard has no GOAL figures. None of the dashboard numbers come from project roadmaps.

**Sources and method**

- Star counts, fork counts, licences and archived flags are <span class="ev-fact">FACT</span> values from each project's public GitHub repository page on 2026-11-22. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are <span class="ev-fact">FACT</span> values from each repository's commits Atom feed on 2026-11-22. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are <span class="ev-fact">FACT</span> values from the shields.io GitHub linguist language badge on 2026-11-22. Repositories with no detectable language are omitted from the language count.
- Combined stars (<span class="ev-est">57.7k</span>) and combined forks (<span class="ev-est">6.8k</span>) are <span class="ev-est">ESTIMATE</span>s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted (12 of 12 entries for stars, 12 of 12 for forks).
- Pushed in the last 30 days (<span class="ev-est">9/12</span>) is an <span class="ev-est">ESTIMATE</span>: the number of listed entries whose FACT last-push date is on or after 2026-10-23. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are <span class="ev-est">ESTIMATE</span>s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.

### 🏆 Leaderboard

Star counts in this table are FACT values from the snapshot. The bars are only a visual scale.

<table>
<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>
<tr><td align="center">🥇</td><td><b>Frigate</b></td><td>Camera NVRs</td><td align="right"><span class="ev-fact">37.8k</span></td><td><code>████████████████████</code></td></tr>
<tr><td align="center">🥈</td><td><b>Stellarium</b></td><td>Satellite and sky identification</td><td align="right"><span class="ev-fact">10.2k</span></td><td><code>█████</code></td></tr>
<tr><td align="center">🥉</td><td><b>tar1090</b></td><td>Aircraft identification</td><td align="right"><span class="ev-fact">2.0k</span></td><td><code>█</code></td></tr>
<tr><td align="center">4</td><td><b>Skyfield</b></td><td>Satellite and sky identification</td><td align="right"><span class="ev-fact">1.8k</span></td><td><code>█</code></td></tr>
<tr><td align="center">5</td><td><b>Allsky</b></td><td>All-sky cameras and meteor detection</td><td align="right"><span class="ev-fact">1.6k</span></td><td><code>█</code></td></tr>
<tr><td align="center">6</td><td><b>Gpredict</b></td><td>Satellite and sky identification</td><td align="right"><span class="ev-fact">1.2k</span></td><td><code>█</code></td></tr>
<tr><td align="center">7</td><td><b>dump1090-fa</b></td><td>Aircraft identification</td><td align="right"><span class="ev-fact">1.2k</span></td><td><code>█</code></td></tr>
<tr><td align="center">8</td><td><b>readsb</b></td><td>Aircraft identification</td><td align="right"><span class="ev-fact">707</span></td><td><code>█</code></td></tr>
<tr><td align="center">9</td><td><b>indi-allsky</b></td><td>All-sky cameras and meteor detection</td><td align="right"><span class="ev-fact">489</span></td><td><code>█</code></td></tr>
<tr><td align="center">10</td><td><b>python-sgp4</b></td><td>Satellite and sky identification</td><td align="right"><span class="ev-fact">482</span></td><td><code>█</code></td></tr>
</table>


### Stars by category

These category totals are ESTIMATE sums of the per-repository FACT star counts.

```mermaid
pie showData
    title Combined GitHub stars by category
    "All-sky cameras and meteor detection" : 2363
    "Camera NVRs" : 37808
    "Aircraft identification" : 3837
    "Satellite and sky identification" : 13727
```

### Licences

![MIT](https://img.shields.io/badge/MIT-5-64748b?style=flat-square) ![Custom](https://img.shields.io/badge/Custom-3-64748b?style=flat-square) ![GPL-3.0](https://img.shields.io/badge/GPL--3.0-2-64748b?style=flat-square) ![GPL-2.0](https://img.shields.io/badge/GPL--2.0-2-64748b?style=flat-square)

These badge counts are ESTIMATE tallies of the SPDX identifier recorded for each repository. "Custom" or "None" means GitHub could not match a standard SPDX licence. Where a licence file in the tree could be read, the entry text names it. Read each project licence before you use it. Cases where GitHub could not match a standard SPDX licence are flagged in the entry text, with the licence file named when it could be read.

## All-sky cameras and meteor detection

Open software for continuously recording the sky and detecting meteors or fireballs. These tools record whatever is above the camera; they do not classify an event as extraterrestrial.

- [Allsky](https://github.com/AllskyTeam/allsky) - Raspberry Pi software that turns a camera into an automated all-sky observer, capturing and processing images of meteors, satellites, aurora and clouds. ![Stars](https://img.shields.io/github/stars/AllskyTeam/allsky?style=flat-square&label=%E2%AD%90)
- [indi-allsky](https://github.com/aaronwmorris/indi-allsky) - Software for managing a Linux-based all-sky camera using the INDI framework, intended to work with INDI-supported CCD and CMOS cameras. ![Stars](https://img.shields.io/github/stars/aaronwmorris/indi-allsky?style=flat-square&label=%E2%AD%90)
- [RMS](https://github.com/CroatianMeteorNetwork/RMS) - Raspberry Pi Meteor Station, the core open-source software library of the Global Meteor Network, providing an automated pipeline for meteor capture, calibration, trajectories and orbits. ![Stars](https://img.shields.io/github/stars/CroatianMeteorNetwork/RMS?style=flat-square&label=%E2%AD%90)

## Camera NVRs

General local camera software that can record a sky-facing camera. Frigate is not a UFO detector.

- [Frigate](https://github.com/blakeblackshear/frigate) - A complete and local NVR designed for Home Assistant, using OpenCV and TensorFlow to perform realtime object detection locally for IP cameras. This is general camera software, not a UFO detector. ![Stars](https://img.shields.io/github/stars/blakeblackshear/frigate?style=flat-square&label=%E2%AD%90)

## Aircraft identification

ADS-B decoders and map interfaces for identifying ordinary aircraft, which can explain many lights in the sky.

- [dump1090-fa](https://github.com/flightaware/dump1090) - ADS-B, Mode S and Mode 3A/3C demodulator and decoder for messages from aircraft transponders, maintained by FlightAware as the successor to dump1090-mutability. GitHub marks this repository as a fork. GitHub could not match a standard SPDX licence; the licence file is GPL-2.0-or-later. ![Stars](https://img.shields.io/github/stars/flightaware/dump1090?style=flat-square&label=%E2%AD%90)
- [readsb](https://github.com/wiedehopf/readsb) - ADS-B decoder, described by its README as a detached fork of Mictronics/readsb. GitHub could not match a standard SPDX licence; the licence file is GPL-3.0-or-later. ![Stars](https://img.shields.io/github/stars/wiedehopf/readsb?style=flat-square&label=%E2%AD%90)
- [tar1090](https://github.com/wiedehopf/tar1090) - Improved web interface for use with the ADS-B decoders readsb and dump1090-fa, including map history, multiple maps and selectable aircraft. GitHub could not match a standard SPDX licence; the licence file is GPL-2.0-or-later. ![Stars](https://img.shields.io/github/stars/wiedehopf/tar1090?style=flat-square&label=%E2%AD%90)

## Satellite and sky identification

Planetarium, orbit-propagation and constellation-tracking tools that can identify satellites, including Starlink trains. Several of these are also listed in Awesome Craft Space and Awesome Craft Starlink.

- [Gpredict](https://github.com/csete/gpredict) - Real-time satellite tracking and orbit prediction application. Also listed in Awesome Craft Space and Awesome Craft Starlink. ![Stars](https://img.shields.io/github/stars/csete/gpredict?style=flat-square&label=%E2%AD%90)
- [python-sgp4](https://github.com/brandon-rhodes/python-sgp4) - Python implementation of the SGP4/SDP4 satellite propagator used with CelesTrak-style TLEs. Also listed in Awesome Craft Space and Awesome Craft Starlink. ![Stars](https://img.shields.io/github/stars/brandon-rhodes/python-sgp4?style=flat-square&label=%E2%AD%90)
- [Skyfield](https://github.com/skyfielders/python-skyfield) - Python astronomy library for computing positions of satellites, planets and stars from official almanac data. Also listed in Awesome Craft Space and Awesome Craft Starlink. ![Stars](https://img.shields.io/github/stars/skyfielders/python-skyfield?style=flat-square&label=%E2%AD%90)
- [starlink-viz](https://github.com/juliensimon/starlink-viz) - Real-time 3D Starlink tracker with space and sky views, live dish telemetry and SGP4 propagation. Also listed in Awesome Craft Starlink. ![Stars](https://img.shields.io/github/stars/juliensimon/starlink-viz?style=flat-square&label=%E2%AD%90)
- [Stellarium](https://github.com/Stellarium/stellarium) - Planetarium software that renders a realistic sky in real time. Also listed in Awesome Craft Space. ![Stars](https://img.shields.io/github/stars/Stellarium/stellarium?style=flat-square&label=%E2%AD%90)

## Related lists

Other lists in the Awesome Craft series:

- [Awesome Craft](https://github.com/EdisonTKPcom/Awesome-Craft) - A curated list of open-source, self-hostable alternatives to popular SaaS tools.
- [Awesome Craft 3DPrinting](https://github.com/EdisonTKPcom/Awesome-Craft-3DPrinting) - A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.
- [Awesome Craft Agents](https://github.com/EdisonTKPcom/Awesome-Craft-Agents) - A curated list of open-source chat apps, coding agents, code editors, self-hosted agent bots, multi-agent orchestration, agent tools for computer use and scraping, security agents, workflow automation and image-generation UIs.
- [Awesome Craft AI](https://github.com/EdisonTKPcom/Awesome-Craft-AI) - A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.
- [Awesome Craft AWS](https://github.com/EdisonTKPcom/Awesome-Craft-AWS) - A curated list of open-source tools for Amazon Web Services, including official SDKs and CLIs, infrastructure as code, local emulators, EKS and container tools, serverless frameworks, AI tooling, cost and FinOps utilities, security posture tools and learning material.
- [Awesome Craft Azure](https://github.com/EdisonTKPcom/Awesome-Craft-Azure) - A curated list of open-source tools for Microsoft Azure, including official SDKs and CLIs, Bicep and ARM tooling, Terraform and Pulumi providers, AKS and container tools, Functions and local emulators, cost and security tooling and learning material.
- [Awesome Craft Bitcoin](https://github.com/EdisonTKPcom/Awesome-Craft-Bitcoin) - A curated list of open-source Bitcoin tools, including full nodes, wallets, libraries, and related infrastructure.
- [Awesome Craft BSC](https://github.com/EdisonTKPcom/Awesome-Craft-BSC) - A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.
- [Awesome Craft Canva](https://github.com/EdisonTKPcom/Awesome-Craft-Canva) - A curated list of open-source tools in the Canva ecosystem, including official Apps SDK and Connect API starter kits, Canva CLI and n8n tooling, agent skills and MCP clients, community Connect API integrations, and open-source design editors, canvas libraries and programmatic graphics tools.
- [Awesome Craft ClickUp](https://github.com/EdisonTKPcom/Awesome-Craft-ClickUp) - A curated list of open-source ClickUp tools, including API clients, CLIs, MCP servers and self-hosted project-management alternatives.
- [Awesome Craft CodeGen](https://github.com/EdisonTKPcom/Awesome-Craft-CodeGen) - A curated list of open-source code-generation tools, including open code models, DeepSeek models and tooling, coding harnesses, app and UI generators, IDE assistants, review and test generators, local serving, benchmarks and prompt collections.
- [Awesome Craft Copilot](https://github.com/EdisonTKPcom/Awesome-Craft-Copilot) - A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.
- [Awesome Craft Creative](https://github.com/EdisonTKPcom/Awesome-Craft-Creative) - A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.
- [Awesome Craft CUDA](https://github.com/EdisonTKPcom/Awesome-Craft-CUDA) - A curated list of open-source CUDA and GPU-programming tools, including NVIDIA open libraries and samples, kernel DSLs and compilers, attention and LLM kernels, Python GPU computing, profiling and debugging, portability projects, containers and cluster tools, and learning material.
- [Awesome Craft Cybersecurity](https://github.com/EdisonTKPcom/Awesome-Craft-Cybersecurity) - A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.
- [Awesome Craft Databricks](https://github.com/EdisonTKPcom/Awesome-Craft-Databricks) - A curated list of open-source tools in the Databricks ecosystem, including Apache Spark and Delta Lake, Unity Catalog, MLflow, Mosaic training libraries, official SDKs and CLIs, SQL connectors, Terraform and dbt tooling, Databricks Labs utilities, and lakehouse interop projects.
- [Awesome Craft DeepSeek](https://github.com/EdisonTKPcom/Awesome-Craft-DeepSeek) - A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.
- [Awesome Craft DesignSystem](https://github.com/EdisonTKPcom/Awesome-Craft-DesignSystem) - A curated list of open-source design-system tools, including design editors and Figma alternatives, component libraries, company design systems, design tokens, documentation workshops, Figma API and MCP tools, AI design-to-code agents and accessibility linters.
- [Awesome Craft DevOps](https://github.com/EdisonTKPcom/Awesome-Craft-DevOps) - A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.
- [Awesome Craft DNA](https://github.com/EdisonTKPcom/Awesome-Craft-DNA) - A curated list of open-source tools for DNA, genomics and synthetic biology.
- [Awesome Craft Dynamics365](https://github.com/EdisonTKPcom/Awesome-Craft-Dynamics365) - A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.
- [Awesome Craft Ethereum](https://github.com/EdisonTKPcom/Awesome-Craft-Ethereum) - A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.
- [Awesome Craft EV](https://github.com/EdisonTKPcom/Awesome-Craft-EV) - A curated list of open-source software and hardware for electric vehicles and charging.
- [Awesome Craft GCP](https://github.com/EdisonTKPcom/Awesome-Craft-GCP) - A curated list of open-source tools for Google Cloud, including official client libraries, Terraform and Pulumi providers, the Cloud Foundation Toolkit, GKE and container tools, local emulators, Functions Framework and Cloud Run samples, data and BigQuery tools, Vertex AI and MCP tooling, security and FinOps utilities and learning material.
- [Awesome Craft Gemini](https://github.com/EdisonTKPcom/Awesome-Craft-Gemini) - A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.
- [Awesome Craft GitHub](https://github.com/EdisonTKPcom/Awesome-Craft-GitHub) - A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.
- [Awesome Craft GTA6](https://github.com/EdisonTKPcom/Awesome-Craft-GTA6) - A curated list of open-source tools around Grand Theft Auto, centred on the GTA V and RAGE-engine ecosystem that later GTA VI PC tooling may build on, including script hooks and SDKs, FiveM and roleplay frameworks, RAGE asset tools, map and data projects, loaders and learning material.
- [Awesome Craft Hardware](https://github.com/EdisonTKPcom/Awesome-Craft-Hardware) - A curated list of open-source tools for PCB, FPGA, ASIC and chip design.
- [Awesome Craft HomeRobot](https://github.com/EdisonTKPcom/Awesome-Craft-HomeRobot) - A curated list of open-source home robots, centred on robot vacuums, including open vacuum builds, cloud-free firmware and local control for vacuums you own, Home Assistant integrations and map cards, ROS 2 home navigation, mobile manipulators and lawn-mower robots.
- [Awesome Craft Hyperliquid](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperliquid) - A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.
- [Awesome Craft Hyperloop](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperloop) - A curated list of open-source hyperloop student-pod software, control and BMS firmware, levitation and propulsion models, and related simulation tools.
- [Awesome Craft ImageGen](https://github.com/EdisonTKPcom/Awesome-Craft-ImageGen) - A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.
- [Awesome Craft Jarvis](https://github.com/EdisonTKPcom/Awesome-Craft-Jarvis) - A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.
- [Awesome Craft macOS](https://github.com/EdisonTKPcom/Awesome-Craft-macOS) - A curated list of open-source macOS apps and tools, including window managers, menu bar utilities, launchers, package managers, terminals, system utilities, media tools, virtualization, Swift development and privacy tools.
- [Awesome Craft Malaysia](https://github.com/EdisonTKPcom/Awesome-Craft-Malaysia) - A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.
- [Awesome Craft Mars](https://github.com/EdisonTKPcom/Awesome-Craft-Mars) - A curated list of open-source tools and open data for Mars missions and settlement planning.
- [Awesome Craft Microsoft365](https://github.com/EdisonTKPcom/Awesome-Craft-Microsoft365) - A curated list of open-source tools for Microsoft 365, including Microsoft Graph SDKs and CLIs, PnP libraries, SharePoint Framework samples and tools, Office add-in tooling, Entra and Exchange admin utilities, and security-assessment projects.
- [Awesome Craft Monday](https://github.com/EdisonTKPcom/Awesome-Craft-Monday) - A curated list of open-source monday.com tools, including official SDKs and CLIs, the apps framework and examples, MCP servers, integrations, and self-hosted board and project-management alternatives.
- [Awesome Craft Neuralink](https://github.com/EdisonTKPcom/Awesome-Craft-Neuralink) - A curated list of open-source tools adjacent to intracortical brain-computer interfaces, including spike sorting, neural decoding, data standards and open recording hardware. Neuralink device firmware is not open source.
- [Awesome Craft Neuro](https://github.com/EdisonTKPcom/Awesome-Craft-Neuro) - A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.
- [Awesome Craft Notion](https://github.com/EdisonTKPcom/Awesome-Craft-Notion) - A curated list of open-source Notion tools, including official SDKs, MCP servers, exporters, renderers and self-hosted wiki and workspace alternatives.
- [Awesome Craft PersonalFinance](https://github.com/EdisonTKPcom/Awesome-Craft-PersonalFinance) - A curated list of open-source personal-finance tools, including budgeting and money trackers, plain-text and double-entry bookkeeping, investment and portfolio trackers, mortgage and housing calculators, shared expenses, tax helpers and rental management.
- [Awesome Craft QuantumComputing](https://github.com/EdisonTKPcom/Awesome-Craft-QuantumComputing) - A curated list of open-source quantum computing tools, including SDKs, simulators, compilers, error-correction libraries, quantum chemistry packages and learning repositories.
- [Awesome Craft Robotics](https://github.com/EdisonTKPcom/Awesome-Craft-Robotics) - A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.
- [Awesome Craft Salesforce](https://github.com/EdisonTKPcom/Awesome-Craft-Salesforce) - A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.
- [Awesome Craft SAP](https://github.com/EdisonTKPcom/Awesome-Craft-SAP) - A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.
- [Awesome Craft SecondBrain](https://github.com/EdisonTKPcom/Awesome-Craft-SecondBrain) - A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.
- [Awesome Craft Solana](https://github.com/EdisonTKPcom/Awesome-Craft-Solana) - A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.
- [Awesome Craft Space](https://github.com/EdisonTKPcom/Awesome-Craft-Space) - A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.
- [Awesome Craft Spark](https://github.com/EdisonTKPcom/Awesome-Craft-Spark) - A curated list of open-source natural-language prompt-to-app builders in the spirit of the retired GitHub Spark, including local and in-browser builders, self-hosted builder platforms, artifact and UI generators, archived legacy generators, and the sandboxes and runtimes they run on.
- [Awesome Craft Starlink](https://github.com/EdisonTKPcom/Awesome-Craft-Starlink) - A curated list of open-source tools for Starlink and other LEO satellite internet systems.
- [Awesome Craft Steam](https://github.com/EdisonTKPcom/Awesome-Craft-Steam) - A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.
- [Awesome Craft Video](https://github.com/EdisonTKPcom/Awesome-Craft-Video) - A curated list of open-source video-making tools, including programmatic video, short-video automation, captions, FFmpeg tooling, cutting and assembly, screen recording and motion-graphics runtimes.
- [Awesome Craft VideoGen](https://github.com/EdisonTKPcom/Awesome-Craft-VideoGen) - A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.
- [Awesome Craft Web3](https://github.com/EdisonTKPcom/Awesome-Craft-Web3) - A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.


## Star history

[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/Awesome-Craft-UFO&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/Awesome-Craft-UFO&Date)

## Contributing

Contributions welcome! Read the [contribution guidelines](contributing.md) first.

<div align="center">

If this list helped you find a tool, give it a ⭐ so others can find it.

</div>
