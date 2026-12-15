<div align="center">

<img src="./assets/portrait-rund.webp" alt="Frank Wichert" width="180" />

# Frank Wichert

**Interim Manager · CIO/CAIO · KI-Architekt · Autor**

*DARC Management UG · Gevelsberg · 48h einsatzbereit*

<a href="https://wichert.ai"><img src="https://img.shields.io/badge/wichert.ai-161513?style=flat-square" alt="wichert.ai"></a> <a href="https://darc-transform.de"><img src="https://img.shields.io/badge/darc--transform.de-161513?style=flat-square" alt="darc-transform.de"></a> <a href="https://darion-ai.de"><img src="https://img.shields.io/badge/darion--ai.de-161513?style=flat-square" alt="darion-ai.de"></a> <a href="https://www.linkedin.com/in/frank-wichert-5b0017294/"><img src="https://img.shields.io/badge/LinkedIn-161513?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn"></a>

<a href="https://book.darion-ai.de"><img src="https://img.shields.io/badge/Termin_buchen-7D6129?style=flat-square" alt="Termin buchen"></a> <a href="mailto:frank.wichert@darc-mgt.de?subject=Keynote-Anfrage"><img src="https://img.shields.io/badge/Keynote_anfragen-7D6129?style=flat-square" alt="Keynote anfragen"></a> <a href="./projekte/"><img src="https://img.shields.io/badge/Projekte_%26_Referenzen-7D6129?style=flat-square" alt="Projekte & Referenzen"></a> <a href="https://frank-wichert.github.io/frank-wichert/"><img src="https://img.shields.io/badge/Profil--Website-7D6129?style=flat-square" alt="Profil-Website"></a>

📘 Neues Buch: **[Führung, Verantwortung und der KI-Dschungel](https://wichert.ai/#buch)** · erscheint 01/2027

<img src="https://komarev.com/ghpvc/?username=frank-wichert&style=flat-square&color=7D6129&label=Profil-Aufrufe" alt="Profil-Aufrufe" />

</div>

---

## Über mich

Erfahrener Manager mit **20-jähriger Führungspraxis**, Interim- und Projektmanager mit über **80 Mandaten in 15+ Branchen**. Sparringspartner und Mentor, Keynote Speaker — zielgerichtet, transparent und durchsetzungsstark. Erfahrung im nationalen und internationalen Umfeld (DACH, Spanien, Dubai), in KMU, Konzernen und Familienunternehmen.

Als ehemaliger Soldat auf Zeit (12 Jahre) verbinde ich operative Klarheit mit strategischer Tiefe. Schwerpunkte: **Sanierung, Stabilisierung, Vakanzüberbrückung** sowie **Digitalisierung, AI/KI, Cyber-Security, KRITIS/NIS 2.0** und **M&A für IT**.

<div align="center">

| 80+ | 20+ | 15+ | 120+ |
|:---:|:---:|:---:|:---:|
| **Mandate** | **Jahre Führung** | **Branchen** | **Mitarbeiter als CIO** |

</div>

---

## Schwerpunkt jetzt

> *Souveräne KI auf eigener Hardware: eigene Plattform, eigene Koordination, eigenes Modell.*

<table>
<tr>
<td width="33%" valign="top">

**🏛️ DARION-AI-Core**

Souveräne KI-Plattform auf eigenen dedizierten Servern und eigenem GPU-Pool. Offene Modelle laufen lokal, ohne Cloud-Fallback.

</td>
<td width="33%" valign="top">

**🧭 TINA**

KI-Koordinatorin per Chat. Verteilt Entwicklungsaufträge an Modelle, lässt jedes Ergebnis unabhängig prüfen und übernimmt nur per Pull-Request.

</td>
<td width="33%" valign="top">

**🧠 WYPS79**

Eigenes Sprachmodell von DARC, von Grund auf selbst trainiert, ohne fremde Gewichte. Die erste Stufe ist im Training, dazu eine Sicherheits-Spezialisierung mit harten Abnahmegrenzen.

</td>
</tr>
</table>

---

## Architektur im Überblick

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/diagramme/architektur-dunkel.svg">
  <img src="./assets/diagramme/architektur-hell.svg" alt="Architektur DARION-AI-Core: Zugang, DARION-AI_v2, vier eigene Server, GPU-Pool mit WYPS79, Sicherheit und Betrieb" width="100%">
</picture>

<details>
<summary><b>TINA und WYPS79 im Detail</b></summary>
<br/>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/diagramme/tina-dunkel.svg">
  <img src="./assets/diagramme/tina-hell.svg" alt="TINA: Auftrag im Chat, Planung, Umsetzung, unabhängige Prüfung, Freigabe durch den Menschen, Pull-Request" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/diagramme/wyps79-dunkel.svg">
  <img src="./assets/diagramme/wyps79-hell.svg" alt="WYPS79: eigener Korpus, Training von Grund auf, Prüfung, Einsatz; Ergebnisse fließen zurück" width="100%">
</picture>

</details>

> 📐 **Vertiefung:** [**darion-architecture**](https://github.com/frank-wichert/darion-architecture) — öffentliche Architektur-Vitrine mit Diagramm, Bausteinen und Sicherheits-Prinzipien.

---

## Aktuelle DARC-Eigenentwicklungen (seit 08/2024)

> *Seit Q3 2024 baue ich als Lead Architect mit einem Kernteam (zwei Entwickler plus AI-Pair-Programming) produktive Plattformen und Infrastruktur-Bausteine auf. Eigenentwicklung mit Pilotkunden, Multi-Tenancy als Fundament, IT-Sicherheit und Compliance von Beginn an mitgedacht.*

| # | Projekt | Beschreibung | Status | Tech-Stack |
|---|---------|--------------|--------|------------|
| 1 | **DARION-AI-Core: souveräne KI-Plattform auf eigener Hardware** | Fundament aller aktuellen Entwicklungen: eigene dedizierte Server für Kern, Kommunikation, Coding und Test, dazu ein GPU-Pool für Inferenz, Feintuning, Evaluation und Training. Offene Modelle laufen lokal ohne Cloud-Fallback, verschlüsselte Datenträger, Mesh-VPN, Totmannschalter für jeden Automaten; löst den bisherigen VPS-Cluster ab | Im Aufbau, Kern und GPU-Inferenz laufen | Bare-Metal · LUKS · nftables · WireGuard · vLLM · LiteLLM · Forgejo |
| 2 | **TINA: KI-Koordinatorin per Chat** | Nimmt Entwicklungsaufträge im Chat an und koordiniert die passenden Modelle für die Umsetzung. Gewaltenteilung: ein unabhängiges Modell prüft jedes Ergebnis, eine Freigabe-Schranke trennt Werkbank und Code, übernommen wird nur als Pull-Request, nie per Auto-Merge. Nachfolgerin der ersten Coding-Plattform (Pilot-Loop 2026) | Oberfläche und Freigabe-Schranke live, erster Produktivauftrag in Vorbereitung | Python · FastAPI · Temporal · PostgreSQL · PWA · MCP |
| 3 | **WYPS79: eigenes Sprachmodell von DARC** | Eigenes Sprachmodell, von Grund auf selbst trainiert auf eigener GPU-Infrastruktur: ohne fremde Gewichte und ohne Basismodell eines Drittanbieters. Zweiteilig angelegt (kleines deutsches Steuermodell, größeres zweisprachiges Modell). Die erste Stufe mit 125 M Parametern ist im Training, auf einem eigenen, geprüften Korpus aus 15 deutschsprachigen Quellen (u. a. Recht, Politik, Wissenschaft), Checkpoints gesichert; Stufenplan bis 1 B Parameter mit eigenem Tokenizer (64 k). Soll zusätzlich aus eigenen, geprüften Projekten lernen, nie aus Ausgaben fremder Modelle. Spezialisierung WYPS79-SEC für Sicherheitsprüfung mit harten Abnahmegrenzen (0 kritische Fehler) und getrennt verwahrtem Prüfsatz; Prüfpaket gebaut (74 Tests, 65/65 Mutanten getötet) | Im Training (Stufe 1, 125 M) | GPU-Training · eigener Datenkorpus · eigener Tokenizer · Holdout-Trennung · Mutationstests |
| 4 | **DARION-AI_v2: Business OS im Neuaufbau** | CRM, Projekte, Wissen und Abrechnung in einem Arbeitsraum; Mandantentrennung per erzwungener Row-Level-Security, alle Funktionen auch über MCP erreichbar, eigene KI auf eigener GPU-Infrastruktur, öffentliche Klickdemo auf [darion-ai.de](https://darion-ai.de) | Im Neuaufbau (Entwicklungspilot) | Fastify 5 · React 19 · Vite · PostgreSQL 17 FORCE RLS · MCP SDK · OAuth |
| 5 | **[WICONU](https://wiconu.com): sichere Kommunikation** | Ende-zu-Ende-verschlüsselte Kommunikation mit Projekträumen, gemeinsamen Aufgaben und bewusster Unterstützung durch Tina; native iOS-App und Web-Zugang, entwickelt in Deutschland. Nachfolger der bisherigen self-hosted Matrix-Umgebung | Interner Pilot, iOS-App in Entwicklung | E2EE · iOS (nativ) · Web-Client · Passkeys (geplant) |
| 6 | **DARC-HUB: lokale Unternehmenszentrale mit KI-Assistenz** | Unternehmenszentrale für Selbstständige und kleine Firmen auf dem eigenen Mac: Aufgaben, Mails, Kunden, Projekte, Finanzen und Wissen in 15 Modulen, bis auf das Cockpit einzeln abschaltbar. Die Sprachmodelle laufen lokal, Inhalte gehen nicht an Cloud-Dienste. Freigaben statt Blackbox: Senden, Verschieben und Löschen nur auf Klick oder nach Freigabe, jede Handlung im Protokoll, „Löschen“ verschiebt nur. Signierte Updates mit Rücknahme, Einzelplatz-Lizenz, Team-Paket geplant | Live (Beta 0.9.49), im täglichen Eigeneinsatz | Python · FastAPI · React · SQLite · LanceDB · Ollama · macOS |
| 7 | **DARION-AI v1 (2024 bis 2026): abgelöst durch v2** | Erste Generation der Business-Suite mit 24 Fachmodulen, davon 21 freigeschaltet (u. a. Finanzen, Buchhaltung mit DATEV-Export, Berichte, Shop, Newsletter-Automation, PWA mit Web-Push, ISMS, DSGVO); Meetings, sicherer Datenaustausch und KI-Schulung nach EU AI Act Art. 4 im Ausbau. Postfach, Personal und Sprach-KI gehen in v2 über | Abgelöst (12/2026) | Next.js · PostgreSQL RLS · K3s · CloudNativePG · RAG · OpenTelemetry |
| 8 | **Eigene CI und Code-Hosting** | Self-hosted Forgejo mit eigenen Runner-VMs auf dediziertem Server; Builds, Tests und Sicherheitsprüfungen laufen auf eigener Hardware statt in fremden CI-Diensten | In Betrieb (12/2026) | Forgejo · Forgejo Actions · VMs · Totmannschalter |

<details>
<summary><b>Weitere 15 Eigenentwicklungen</b> (Infrastruktur, Wissen, KI-Assistenten, Konzepte)</summary>
<br/>

| # | Projekt | Beschreibung | Status | Tech-Stack |
|---|---------|--------------|--------|------------|
| 9 | **Wissens-Architektur & Self-Hosted-Wiki** | Souveräner Knowledge-Hub auf Outline (docs.darion-ai.tech) mit SSO und Federation zum Agenten-Wissensspeicher | Produktiv | Outline · Keycloak · Cloudflare Access · PostgreSQL · MinIO |
| 10 | **KI-Governance — Supporter ⇄ Assistenz** | Hart getrennte interne KI-Rollen nach Least-Privilege (ERP-Supporter ohne Dokumente vs. need-to-know-RAG-Assistenz), durchgesetzt in der DB statt im Prompt, EU-AI-Act-konform | Konzept build-ready | PostgreSQL RLS · JWT · RAG · EU AI Act Art. 50 · Redact-before-Embed |
| 11 | **Identity-, Geheimnis- & Schlüssel-Management** | Dualer Vault-Ansatz mit zweiter Vertrauenslinie, dokumentiertem Schlüssel-Lebenszyklus, Service-Accounts und scoped-Token-Minting | In Betrieb | Vaultwarden · 1Password · OIDC · MFA · TLS · Append-Only |
| 12 | **Configuration-Management & Provisionierung** | Zentrales Inventory aller Mesh-Knoten, idempotente Playbooks (Hardening, SSH, Fail2Ban, Backup), Dry-Run-Workflow mit grüner Verifikation | Phase 5 | Ansible · YAML · Jinja2 · Vault-Lookup · Git |
| 13 | **Backup-, Monitoring- & Observability-Stack** | Append-Only-Backup mit Restore-Verifikation und Offsite-Kopie; Live-Cockpit (SSE) für Fleet-Health, LLM-Spend, Backup-Status, Heartbeat; node_exporter-Flottenabdeckung | In Betrieb | restic · SFTP · PostgreSQL · OpenTelemetry · Prometheus · SSE |
| 14 | **Job-Discovery- & Lead-Enrichment-Pipeline** | Mehrquellige Pipeline (Apollo, SerpAPI, BA) mit RAG-Sync, Cross-Host-Review-Oberfläche, regelbasierter Auto-Klassifikation (>85 %) plus LLM-Restmenge | In Betrieb | FastAPI · PostgreSQL · Apollo · SerpAPI · BA-API · AnythingLLM |
| 15 | **DARC-Funnel & Marketing-Properties** | Eigenständige Marketing-Sites (darc-transform.de, darion-ai.de/.tech, wichert.ai, wiconu.com) plus Lead-Funnel mit Selbstcheck-Logik und CRM-Anbindung | Live | Next.js · Static Sites · Cloudflare · Docker Swarm · CRM-Intake |
| 16 | **[DARC System](https://darc-system.de) — Reifegrad-Check & Strategie-Workshop** | Geführtes Self-Assessment für Digitalisierung, KI und Compliance: 8 Module über 3 Ebenen (inkl. „Führung mit KI"), Reifegrade 0–4, optionaler NIS-2/KRITIS-Betroffenheits-Check, automatisch erzeugter PDF-Report mit RACI- und Schichtenmodell; begleitender Strategie-Workshop zur Ergebnis-Einordnung und Maßnahmen-Roadmap | Live | Python · WeasyPrint · YAML · GPG · PDF |
| 17 | **Wissens-gestützte KI-Assistenten — RAG ohne Halluzination** | Chat- und Assistenz-Bots, die ausschließlich aus dem souveränen Wissensspeicher antworten (RAG über pgvector/BGE-M3 + Knowledge-Graph statt Modell-Wissen); Grounding mit „Weiß-ich-nicht"-Fallback statt Raten, plus Dual-LLM/CaMeL-Leitplanken gegen Prompt-Injection und Daten-Poisoning | In Betrieb | RAG · pgvector · BGE-M3 · Neo4j · Dual-LLM/CaMeL · LiteLLM |
| 18 | **DARION-AI — Souveräne Cloud-Migration & HA-Betrieb** | Verlagerung der kompletten DARION-AI-Umgebung auf eine souveräne, deutsche Cloud: Konsolidierung auf 3 hochverfügbare Kubernetes-Cluster (keine Single-Server), GitOps, verschlüsselte WORM-Backups (Object-Lock, dual-region), gesicherter und **verlustfreier** Cutover je Domäne. Gesichert und nachhaltig von Tag 1. → **[Planung, Durchführung & Tests](./projekte/darion-ai-cloud-migration.md)** | Konzept, Zielbild auf eigene dedizierte Server umgestellt (11/2026) | RKE2 · Cilium · ArgoCD · CloudNativePG · Terraform · Velero · OpenTelemetry · Kyverno |
| 19 | **KIHelpDesk — KI-gestützter IT-Service-Desk für KMU** | IT-Hilfe für Betriebe ohne eigene IT-Abteilung, als Ausbau der DARION-AI-Module Tickets, IT-Management und Wissen: Mitarbeitende stellen ihre Frage, Antworten kommen aus einer gepflegten Wissensbasis mit Quellenangabe, ungelöste Fälle werden mit Zusammenfassung an die zuständige Person übergeben; mandantengetrennt in der Datenbank, KI-Logik als eigener Dienst hinter versioniertem Vertrag; Rechtsrahmen (EU AI Act Art. 50, DSGVO) recherchiert und als Konstruktionsanforderung aufgenommen; Telefonie und Automation als spätere Ausbaustufen | Konzept, Grundentscheidungen getroffen | Next.js · PostgreSQL RLS · FastAPI · RAG · MCP · LLM-API |
| 20 | **Control4you — Plattform für weltweit verteilte Wasseraufbereitungscontainer** | Zentrale Steuer- und Überwachungsplattform nach dem Grundsatz „die Zentrale beantragt, der Container entscheidet, Safety bleibt in der SPS": serverseitiger Kommandokatalog mit Risikoklassen, Vier-Augen-Freigabe, Passkey-Pflicht mit Step-up für riskante Befehle, Mandantentrennung in der Datenbank (FORCE RLS), Geräte-Gateway nur im Mesh mit mTLS; 13-stufige Sicherheitskette (SAST, Geheimnisse, Schwachstellen, SBOM, Abbildprüfung) mit versiegelten Belegen je Lauf, Totmannschalter für jeden Automaten, CRA-Meldeweg vorbereitet | Pausiert (10/2026), Fundament und Slices 1–2 gebaut | Go · NATS · PostgreSQL RLS · Keycloak/Passkeys · mTLS · NetBird · Forgejo Actions · trivy/gosec/govulncheck · CycloneDX |
| 21 | **Clentaro — Koordinationsschicht für MVZ und Praxen** | Produktthese „CareLoop": Versorgung als Strom aus Erwartungen, Verantwortlichkeiten, Übergaben und Abschlüssen („Wer hat gerade den Ball?"). Arbeitet neben dem bestehenden Praxisverwaltungssystem und ersetzt es nicht: keine Abrechnung, kein eRezept, keine medizinische Ersteinschätzung. Architektur: kanonisches Domänenmodell mit austauschbaren Adaptern am Rand (GDT als Einstieg, FHIR R4 als Projektion), Mandantentrennung per FORCE RLS und eigener Datenbank-Cluster je Kunde. Betrieb als Dienst im Inland, eigener Sicherheitsnachweis als Ziel (ISO 27001, danach BSI C5). Jede Lieferung wird unabhängig mit Messungen und Negativproben geprüft, bevor Fachfunktionen entstehen | Pausiert (10/2026) | Kotlin · Spring Boot · PostgreSQL RLS · Flyway · FHIR R4 · GDT |
| 22 | **Aquakultur-KI — Kamera- und Sensor-Intelligenz für Kreislaufanlagen** | Gemeinsamer Ereignis-Stack für Wasser-Container und Garnelenzucht: Kamera-Ereignisse über Frigate mit MQTT, Über-Wasser-Kamera zur Zählung und Längenmessung, lizenzsichere Detektoren (Apache-2.0) und eigene Modelle mit Messbank; zentrale KI für Zeitreihen, Prognosen und Berichte ausschließlich beobachtend und empfehlend, nie als Aktor; Sicherheit über harte Interlocks ohne Rechner; Rechtsrahmen (EU AI Act, CRA, Tierschutz) recherchiert und entschieden | Konzept, Entscheidungen getroffen | Frigate · MQTT · ONVIF Profile T · RT-DETR/RF-DETR · VictoriaMetrics · CloudNativePG · Chronos-2 |
| 23 | **Betriebs-Wächter — Totmannschalter für jeden Automaten** | Bauprinzip für Skripte, Cronjobs und Dienste: sicher, nachhaltig, modular, flexibel, gemonitored, reviewt. Jeder Automat schreibt einen Zeitstempel, ein Wächter alarmiert bei Überalterung über Push und meldet die Entwarnung; Flotten-Audit deckte stille Ausfälle auf, die ein Erfolgslog jahrelang verdeckt hätte („ein grüner Lauf ist kein Ergebnis") | In Betrieb | healthchecks · ntfy · Bash · cron/systemd · Prometheus |

</details>

---

## 🧩 DARC-Produktfamilie

> Neben DARION-AI betreibt die DARC Management UG weitere Produkte.

| Produkt | Zusammenfassung | Mehrwert | Status |
|---------|-----------------|----------|--------|
| **[DARC One](https://darc-transform.de/darc-one/)** | Souveräner, self-hosted KI-Assistent für den regulierten Mittelstand (Kanzleien, Praxen, Versicherungsvermittler), erreichbar per Telefon und Web-Chat | Compliance als technische Eigenschaft statt Dokumentation: Governance-Gate vor jeder Aktion, belegte Auskünfte statt Halluzination, signiertes Audit-Log, Read-only-Konnektoren (z. B. DATEV), Human-in-the-Loop, EU-AI-Act-konform ab Tag 1 | Live |
| **[DARC Suite](https://darc-suite.de)** | Self-hosted Business-Suite für KMU mit CRM, Projekten, HR, Recruiting und Rechnungsstellung, betrieben und gehärtet auf eigener Infrastruktur in Deutschland | Deckt die operativen Kernprozesse vom Vertrieb bis zur Faktura in einer souveränen Umgebung ohne US-Cloud ab, mit gehärtetem Betrieb (Least-Privilege, Backups, Monitoring) | In Betrieb |
| **[DARC System](https://darc-system.de)** | Geführter Reifegrad-Check für Digitalisierung, KI und Compliance (8 Module über 3 Ebenen) mit automatischem PDF-Report und begleitendem Strategie-Workshop | Objektive Standortbestimmung inkl. NIS-2/KRITIS-Betroffenheit und konkreter Maßnahmen-Roadmap statt Bauchgefühl | Live |

---

## 📂 Alle Projekte & Referenzen

> **Über 80 Projekte in mehr als 20 Jahren.** Der vollständige, durchsuchbare Katalog bündelt die DARC-Eigenentwicklungen und rund 30 Interim-Referenzmandate (Gesundheitswesen, Öffentlicher Sektor, Automotive, Logistik, Pharma, Energie u. v. m.) sowie Bundeswehr und UAV. Nach **Jahr, Branche und Technologie** durchsuchbar.
>
> ### → [**Zum Projekt- & Referenz-Katalog**](./projekte/)

---

## Tech-Stack

<details>
<summary><b>Sprachen, Plattform, KI, Infrastruktur und Sicherheit</b> (aufklappen)</summary>
<br/>

**Sprachen & Runtime**

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat&logo=typescript&logoColor=white)
![Node.js](https://img.shields.io/badge/Node.js-5FA04E?style=flat&logo=nodedotjs&logoColor=white)
![Bash](https://img.shields.io/badge/Bash-4EAA25?style=flat&logo=gnubash&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-336791?style=flat&logo=postgresql&logoColor=white)
![YAML](https://img.shields.io/badge/YAML-CB171E?style=flat&logo=yaml&logoColor=white)

**Backend & Frontend**

![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat&logo=fastapi&logoColor=white)
![Next.js](https://img.shields.io/badge/Next.js-000000?style=flat&logo=nextdotjs&logoColor=white)
![Celery](https://img.shields.io/badge/Celery-37814A?style=flat&logo=celery&logoColor=white)
![Caddy](https://img.shields.io/badge/Caddy-1F88C0?style=flat&logo=caddy&logoColor=white)

**Daten & Vektor-Stores**

![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat&logo=postgresql&logoColor=white)
![CloudNativePG](https://img.shields.io/badge/CloudNativePG-4169E1?style=flat&logo=cloudfoundry&logoColor=white)
![pgvector](https://img.shields.io/badge/pgvector-4169E1?style=flat)
![Neo4j](https://img.shields.io/badge/Neo4j-008CC1?style=flat&logo=neo4j&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-DC382D?style=flat&logo=redis&logoColor=white)
![ClickHouse](https://img.shields.io/badge/ClickHouse-FFCC01?style=flat&logo=clickhouse&logoColor=black)
![Supabase](https://img.shields.io/badge/Supabase-3FCF8E?style=flat&logo=supabase&logoColor=white)
![MinIO / S3](https://img.shields.io/badge/MinIO_%2F_S3-C72E49?style=flat&logo=minio&logoColor=white)

**KI & LLM-Ops**

![LiteLLM](https://img.shields.io/badge/LiteLLM-7C3AED?style=flat)
![vLLM](https://img.shields.io/badge/vLLM-7C3AED?style=flat)
![Temporal](https://img.shields.io/badge/Temporal-7C3AED?style=flat)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=flat&logo=langchain&logoColor=white)
![RAG](https://img.shields.io/badge/RAG-7C3AED?style=flat)
![MCP](https://img.shields.io/badge/MCP-7C3AED?style=flat)
![Langfuse](https://img.shields.io/badge/Langfuse-7C3AED?style=flat)
![BGE-M3 Embeddings](https://img.shields.io/badge/BGE--M3_Embeddings-7C3AED?style=flat)
![WYPS79 eigenes Modell](https://img.shields.io/badge/WYPS79_eigenes_Modell-7C3AED?style=flat)

**Cloud · Kubernetes · IaC**

![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat&logo=docker&logoColor=white)
![K3s](https://img.shields.io/badge/K3s-FFC61C?style=flat&logo=k3s&logoColor=black)
![RKE2](https://img.shields.io/badge/RKE2-0075A8?style=flat&logo=rancher&logoColor=white)
![ArgoCD](https://img.shields.io/badge/ArgoCD-EF7B4D?style=flat&logo=argo&logoColor=white)
![Helm](https://img.shields.io/badge/Helm-0F1689?style=flat&logo=helm&logoColor=white)
![Terraform](https://img.shields.io/badge/Terraform-7B42BC?style=flat&logo=terraform&logoColor=white)
![Ansible](https://img.shields.io/badge/Ansible-EE0000?style=flat&logo=ansible&logoColor=white)
![Cilium](https://img.shields.io/badge/Cilium-F8C517?style=flat&logo=cilium&logoColor=black)
![Kyverno](https://img.shields.io/badge/Kyverno-326CE5?style=flat)
![Velero](https://img.shields.io/badge/Velero-2496ED?style=flat)
![Bare-Metal & VPS](https://img.shields.io/badge/Bare--Metal_%26_VPS-555555?style=flat)

**Observability**

![OpenTelemetry](https://img.shields.io/badge/OpenTelemetry-425CC7?style=flat&logo=opentelemetry&logoColor=white)
![Prometheus](https://img.shields.io/badge/Prometheus-E6522C?style=flat&logo=prometheus&logoColor=white)
![Grafana](https://img.shields.io/badge/Grafana-F46800?style=flat&logo=grafana&logoColor=white)
![Loki](https://img.shields.io/badge/Loki-F46800?style=flat&logo=grafana&logoColor=white)

**Security & Identity**

![Keycloak](https://img.shields.io/badge/Keycloak-4D4D4D?style=flat&logo=keycloak&logoColor=white)
![OIDC / MFA](https://img.shields.io/badge/OIDC_%2F_MFA-F78C40?style=flat&logo=openid&logoColor=white)
![1Password](https://img.shields.io/badge/1Password-3B66BC?style=flat&logo=1password&logoColor=white)
![Vaultwarden](https://img.shields.io/badge/Vaultwarden-175DDC?style=flat&logo=bitwarden&logoColor=white)
![Teleport](https://img.shields.io/badge/Teleport-512FC9?style=flat)
![Trivy](https://img.shields.io/badge/Trivy-1904DA?style=flat&logo=aqua&logoColor=white)
![WireGuard](https://img.shields.io/badge/WireGuard-88171A?style=flat&logo=wireguard&logoColor=white)
![NetBird](https://img.shields.io/badge/NetBird-222222?style=flat)
![Cloudflare](https://img.shields.io/badge/Cloudflare-F38020?style=flat&logo=cloudflare&logoColor=white)

**Kommunikation & Tooling**

![Forgejo](https://img.shields.io/badge/Forgejo-FB923C?style=flat&logo=forgejo&logoColor=white)
![WICONU E2EE](https://img.shields.io/badge/WICONU_E2EE-1F2937?style=flat)
![Outline](https://img.shields.io/badge/Outline-0E1318?style=flat)
![Git](https://img.shields.io/badge/Git-F05032?style=flat&logo=git&logoColor=white)

</details>

---

## IT-Sicherheit & Compliance

> *Querschnitt über alle Projekte — von Beginn an mitgedacht.*

![DSGVO](https://img.shields.io/badge/DSGVO-161513?style=flat-square)
![EU AI Act](https://img.shields.io/badge/EU_AI_Act_Art._50-161513?style=flat-square)
![NIS2](https://img.shields.io/badge/NIS_2.0-161513?style=flat-square)
![ISO 27001](https://img.shields.io/badge/ISO_27001%3A2022-161513?style=flat-square)
![BSI Grundschutz](https://img.shields.io/badge/BSI_Grundschutz-161513?style=flat-square)
![BSI C5](https://img.shields.io/badge/BSI_C5%3A2026-161513?style=flat-square)

**Operative Säulen:** Vault & Schlüssel-Lifecycle · Append-Only-Backup · Mesh-VPN-Default · E2EE-Kommunikation

---

## 🎤 Keynote Speaker

Vorträge und Keynotes zu KI, Digitalisierung und Führung — u. a. bei den **AI Days 2026 Frankfurt** („Warum KI nicht ohne den Menschen funktioniert").

**Themenfelder:** KI im Mittelstand · Digitale Transformation · Führung in der Krise · Souveräne KI & NIS 2.0

[![Keynote anfragen](https://img.shields.io/badge/🎤_Keynote_anfragen-7D6129?style=flat-square)](mailto:frank.wichert@darc-mgt.de?subject=Keynote-Anfrage)

---

## Branchen-Erfahrung

Automotive & Zulieferer · Gesundheit, Kliniken, Versicherungen · Logistik & Schienenverkehr · Behörden & Rüstung · E-Commerce · Hotel & Gastgewerbe · Pharmaindustrie & Chemie · Öffentlicher Sektor · Telekommunikation

---

## Kontakt

| | |
|---|---|
| **DARC Management UG** | Gewerbestr. 37a · 58285 Gevelsberg |
| **Telefon** | 02332 9994020 |
| **E-Mail** | [frank.wichert@darc-mgt.de](mailto:frank.wichert@darc-mgt.de) |
| **Web** | [darc-transform.de](https://darc-transform.de) · [darion-ai.de](https://darion-ai.de) |
| **LinkedIn** | [linkedin.com/in/frank-wichert-5b0017294](https://www.linkedin.com/in/frank-wichert-5b0017294/) |
| **Verfügbarkeit** | 48h einsatzbereit |

---

<div align="center">

*DARC · Digital. Agile. Results. Consulting.*

</div>
