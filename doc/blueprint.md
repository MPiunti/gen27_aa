<!-- Guida del progetto gen27_aa: copia del Claude Doc "gen27_aa – Agents & Artifacts Blueprint" (https://claude.ai/artifact/RLzDJDnzFM3DK2mBb3vdbJ), esportata il 2026-12-20. Lo Stato del piano qui sotto attiva i test di ogni giornata (tests/days.py): aggiornalo qui e nel Claude Doc. -->

# gen27\_aa – Agents & Artifacts Blueprint

Dec 20, 2026 · @M+

Progetto gen27\_aa: ripensare nov26\_stream come sistema di agenti che lavorano attraverso artifact governati (server MCP con manuali, osservabilità e policy), con Claude come motore e un umano che approva le azioni sul cliente.

## Visione

nel contesto fashion e reatail, l obiettivo è quello di realizzare workflow digital marketing semi supervisionati, model and data driven in tempo reale, \
\
Il valore si sposta dal **fare domande ai dati** (Genie, BI in linguaggio naturale) ad **agenti open (Claude, OpenAI) che ragionano e agiscono sul business** attraverso artifactsgovernati, con un umano che decide sulle azioni verso il cliente.

- **Il problema:** nel retail di lusso i dati ci sono, ma le azioni restano manuali e lente. Un evento con posti liberi, un cliente VIC che non torna da mesi, un negozio che rallenta: qualcuno deve accorgersene, decidere e agire.
- **La tesi:** gli agenti non devono conoscere i sistemi aziendali. Devono conoscere **artifact**: strumenti con operazioni, stato osservabile, segnali e un manuale leggibile, dentro un ambiente che fa rispettare le regole dell’organizzazione. È il modello Agents & Artifacts (2007–2011), oggi realizzabile con MCP e le skill.
- **Il ruolo di Databricks:** resta la fondazione dei dati (pipeline, lakehouse, semantic layer, Lakebase). Genie diventa opzionale.
- **Il ruolo del modello:** Claude è il motore principale. Poiché gli agenti parlano solo con artifact MCP, il modello resta intercambiabile (per esempio OpenAI) senza riscrivere il sistema.
- **Il risultato atteso:** una demo end-to-end, credibile per un panel Anthropic, in cui un agente propone, la governance filtra, un umano approva e il sistema esegue e misura.

## Contesto e obiettivo

Il progetto nasce come demo per il colloquio di **Applied AI Architect, Industries** in Anthropic a Milano, e diventa il riferimento per ogni lavoro agentico con Claude al centro.

- **Cosa si aspetta un panel Anthropic:** soluzioni enterprise in cui Claude è il cuore del sistema, non solo lo strumento con cui si scrive il codice. Discovery con il cliente, architettura, valutazioni, sicurezza e governance, prototipi rapidi, comunicazione con CIO e sviluppatori.
- **Il limite della versione attuale:** nov26\_stream dimostra solidità sui dati ed è costruito con Claude Code, ma il valore percepito è la BI in linguaggio naturale (Genie), cioè una piattaforma Databricks.
- **La scelta:** tenere la fondazione dati e spostare il valore su agenti Claude che lavorano attraverso artifact governati e agiscono sul business con approvazione umana.
- **Il filo narrativo:** ricerca su agenti e artifact (2007–2011), piattaforme dati enterprise (Prada Group), agenti Claude in produzione. Lo stesso arco della candidatura.

## Fondamenti: Agents & Artifacts (2007–2011)

La ricerca di dottorato (Università di Bologna ed École des Mines de Saint-Étienne) ha studiato cosa serve a un agente autonomo, attorno a sé, per lavorare in modo utile: la risposta è la base di questo progetto.

- **Una mente (2006–2013, ISTC-CNR):** agenti cognitivi orientati agli obiettivi, con aspettative, anticipazione e fiducia. Oggi: cicli di pianificazione e ragionamento.
- **Un ambiente (2007–2011, Bologna):** gli agenti lavorano attraverso artifact, strumenti con un’interfaccia d’uso, uno stato osservabile, segnali e un manuale leggibile, scoperti e condivisi a runtime. Il repertorio di azioni di un agente è definito dagli strumenti presenti nel suo ambiente. Oggi: server MCP, tool, risorse, skill.
- **Un’organizzazione (PhD, 2009–2010):** regole e ruoli incorporati nell’ambiente (embodied organisations), così gli agenti collaborano senza gestire i meccanismi organizzativi. Oggi: guardrail, governance, orchestrazione multi-agente.

**Riferimenti principali**

- Michele Piunti - **Ingegnerizzazione e Programmazione di Infrastrutture Computazionali per Agenti situati in Ambienti basati su Artefatti** -[h](https://amsdottorato.unibo.it/id/eprint/2402/)[ttps://amsdottorato.unibo.it/id/eprint/2402/](https://amsdottorato.unibo.it/id/eprint/2402/)&#32;
- Ricci, Piunti, Viroli — *Environment Programming in Multi-Agent Systems: An Artifact-Based Perspective*, Autonomous Agents and Multi-Agent Systems, 2011 (357 citazioni).
- Ricci, Piunti, Viroli, Omicini — *Environment Programming in CArtAgO*, Multi-Agent Programming, Springer, 2009.
- Piunti, Ricci — *Cognitive Use of Artifacts* (2009): agenti che ragionano su a cosa serve uno strumento.
- Tesi — *Designing and Programming Organizational Infrastructures for Agents Situated in Artifact-Based Environments*, 2010.

**Come raccontarlo.** Non “MCP deriva da A&A”, che non è dimostrabile, ma “A&A ha anticipato di quindici anni il principio su cui si basa MCP”. MCP nasce in Anthropic (novembre 2024) e si ispira al Language Server Protocol.

**Dove A&A è ancora avanti.** MCP è soprattutto un client che parla con un server. A&A trattava l’ambiente come mezzo di coordinamento condiviso: artifact di coordinamento (blackboard, barriere), artifact organizzativi che applicano norme, collegamento tra artifact, azioni lunghe che sospendono una sola intenzione. Questo progetto ne riprende due: l’artifact di Governance che applica le norme e i segnali che coordinano agenti e persone.

## Modello di agenti Claude

Un orchestratore Claude coordina famiglie di agenti raggruppate per scopo; tutte usano gli stessi artifact e la stessa governance.

| Famiglia | Scopo | Esempi | Rischio |
| --- | --- | --- | --- |
| **Dati** | Tenere in salute la fondazione | Onboarding di un nuovo negozio, drift di schema, anomalie di qualità | Medio: configura pipeline, non sposta dati |
| **Insight** | Capire | Domande in linguaggio naturale, forecast, spiegazione delle varianze | Basso: sola lettura |
| **Azione** | Agire sul business | Inviti VIC, campagne, next best offer | Alto: sempre con approvazione |
| **Controllo** | Garantire | Policy, dati personali, valutazioni, costi, audit | Trasversale: sempre attivo |

**L’orchestratore.** È un agente Claude che riceve richieste ed eventi, sceglie la famiglia giusta, passa a ciascun agente solo il contesto necessario, controlla il risultato e decide il passo successivo. Le azioni rischiose passano sempre dagli agenti di controllo, così i guardrail si scrivono una volta sola.

**Regole di collaborazione**

- **Contratti chiari:** l’orchestratore passa compiti strutturati, non l’intera conversazione.
- **Tool minimi:** ogni agente vede solo gli artifact che gli servono; nessun accesso in scrittura alla produzione per gli agenti dati.
- **Output strutturato:** risultati in JSON con livello di confidenza, così l’orchestratore decide senza interpretare testo libero.
- **Stato persistente:** ogni passaggio è registrato; un flusso interrotto riprende da dove si era fermato.
- **Deterministico per i volumi, agenti per le eccezioni:** i caricamenti quotidiani restano pipeline testate; l’LLM interviene su nuovi negozi, cambi di schema, anomalie e azioni. Così costi e rischi restano sotto controllo.

**Modello e piattaforma.** Claude è il motore principale (Claude Agent SDK, MCP, skill); il modello resta intercambiabile perché gli agenti vedono solo server MCP. Databricks resta la piattaforma dei dati: Claude è disponibile anche dentro Databricks tramite il gateway dei modelli, utile per i clienti che vogliono tutto nello stesso perimetro di governance.

## Architettura

*Diagram: Gli agenti agiscono solo attraverso artifact governati (Architettura a strati · persone, agente, artifact, governance, dati)*

L’agente non tocca mai i sistemi direttamente: passa dagli artifact, ogni chiamata attraversa la governance e le azioni sul cliente aspettano un’approvazione umana.

## Mappa A&A → MCP

Ogni concetto del modello Agents & Artifacts ha un equivalente concreto nello stack di oggi: è la regola di progetto dell’intero sistema.

| Concetto A&A (2007–2011) | Equivalente oggi | Nel progetto |
| --- | --- | --- |
| Artifact | Server MCP | Un server per dominio: KPI, Cliente, Eventi, Outreach, Governance |
| Operazioni (usage interface) | Tool MCP | `get_kpi`, `find_vic_candidates`, `send_invitation` |
| Proprietà osservabili | Risorse MCP | Affluenza e vendite per negozio, posti liberi per evento |
| Segnali | Notifiche e trigger | Evento sotto soglia di adesioni, VIC inattivo da 90 giorni |
| Manuale | Skill (`SKILL.md`) | Quando usare l’artifact, regole di business, limiti |
| Organizzazione e norme | Artifact di governance | Ruoli, consenso, frequenza dei contatti, approvazioni |
| Workspace | Domini e permessi | Store, Clienteling, Marketing |
| Uso cognitivo degli artifact | Contesto semantico | Definizioni dei KPI e glossario dal semantic layer |

## Catalogo degli artifact

Cinque artifact coprono il caso d’uso; solo Outreach scrive su un sistema esterno, ed è l’unico che richiede approvazione.

| Artifact | Tool (operazioni) | Risorse e segnali | Manuale (skill) | Rischio |
| --- | --- | --- | --- | --- |
| **KPI** | `get_kpi`, `compare_stores`, `explain_variance` | Vendite, affluenza, conversione per negozio; segnale su calo anomalo | Definizioni dei KPI, granularità, come leggere una variazione | Basso: sola lettura |
| **Cliente** | `get_vic_profile`, `find_vic_candidates` | Segmento VIC, ultimo acquisto, consenso; segnale su VIC inattivo | Chi è VIC: un cliente nel segmento più alto della metric view client\_metrics (Client Segment VIC1 o VICSTAR), rilevato a ogni richiesta, mai da una lista; quali attributi usare, dati personali sempre mascherati | Medio: dati personali |
| **Eventi** | `list_events`, `get_event`, `check_capacity` | Posti liberi, data, negozio; segnale su adesioni sotto soglia | Tipi di evento, criteri di invito, capienza | Basso: sola lettura |
| **Outreach** | `draft_invitation`, `request_approval`, `send_invitation` | Stato degli inviti, RSVP | Tono di voce del brand, inviti in inglese, cosa non promettere mai | Alto: agisce sul cliente |
| **Governance** | `check_policy`, `log_decision`, `get_audit_trail` | Tracce, costi, decisioni, violazioni | Policy in chiaro: consenso, frequenza, budget, livelli di autonomia | Controllo: sempre attivo |

Ogni artifact espone il proprio manuale come skill, così l’agente impara a usarlo leggendolo e non da istruzioni scritte nel prompt.

## Caso d’uso guida: invito VIC a un evento speciale

Un evento con posti liberi diventa, in pochi minuti, una lista di inviti motivati, filtrati dalle policy e approvati da una persona.

1. **Segnale.** L’artifact Eventi segnala che un evento in un flagship store è sotto la soglia di adesioni a pochi giorni dalla data (dati sintetici).
2. **Comprensione.** L’agente di clienteling legge il manuale di Eventi e i dettagli dell’evento: brand, linea, negozio, capienza.
3. **Analisi.** Interroga Cliente e KPI: i VIC sono rilevati in quel momento dalla metric view client\_metrics (segmento VIC1 o VICSTAR della simulazione corrente), poi filtrati per affinità alla linea, negozio preferito in città e contatti recenti; in più, i negozi con calo di affluenza.
4. **Proposta.** Prepara una lista ordinata di candidati, ciascuno con una motivazione in una riga e una bozza di invito in inglese.
5. **Controllo.** Governance verifica consenso, limiti di frequenza e budget; scarta i non idonei e spiega perché.
6. **Decisione.** Il sales associate o lo store manager approva, modifica o rifiuta dall’app di approvazione.
7. **Azione.** Outreach invia gli inviti approvati in modo idempotente (nessun doppio invio) e registra ogni passo.
8. **Misura.** RSVP e presenze tornano come risorse osservabili; gli esiti alimentano le valutazioni dell’agente.

## Modello operativo e governance

Il livello di autonomia lo decide l’organizzazione, non l’agente: è una proprietà dell’artifact di Governance, configurabile per tipo di azione.

| Livello | L’agente | La persona | Esempio |
| --- | --- | --- | --- |
| **1. Suggerisce** | Analizza e propone | Decide ed esegue | Quali negozi spingere questa settimana |
| **2. Prepara, esegue dopo approvazione** | Prepara bozza e lista, esegue solo con approvazione | Approva, modifica o rifiuta | Invito VIC a un evento (default della demo) |
| **3. Autonomo entro soglie** | Esegue entro limiti fissati | Riceve un riepilogo, può annullare | Reminder agli invitati già confermati |

**Regole di base**

- Le policy sono scritte in chiaro (file versionati nel repo) e lette da Governance, non incorporate nei prompt.
- Nessun dato personale in chiaro verso il modello: l’artifact Cliente maschera e restituisce solo gli attributi necessari.
- Ogni azione esterna passa da `request_approval` e lascia una traccia: chi ha proposto, chi ha approvato, quale policy è stata verificata.
- Gli agenti non fanno commit né push: il codice passa sempre da una revisione umana, come nel repo attuale.

## Evoluzione di nov26\_stream

nov26\_stream <https://github.com/MPiunti/nov26_stream.git>  è la fondazione: una piattaforma di analytics retail in tempo reale su Databricks, con dati sintetici, costruita end to end con Claude Code. Il nuovo progetto ne cambia il baricentro, non le fondamenta.

| Aspetto | nov26\_stream (oggi) | gen27\_aa (nuovo) |
| --- | --- | --- |
| Scenario | Gruppo retail con 200 negozi e 13 e-commerce nazionali, dati sintetici | Stesso scenario, più consensi ed eventi speciali; i VIC sono il segmento più alto della metric view clienti, non una nuova tabella |
| Sorgente | Simulatore, pensato per essere sostituito da Azure Event Hubs | Invariata |
| Dati | Pipeline medallion in streaming, metric views, Lakebase, deploy come codice (bundle) | Invariati, più tabelle per inviti e audit |
| Interfaccia | App BI e agente Genie (`agents/kpi_genie`) | App di approvazione; Genie opzionale |
| Intelligenza | Domande in linguaggio naturale sui KPI | Agenti Claude che propongono e agiscono tramite artifact |
| Governance | Unity Catalog sui dati | Più artifact di Governance: policy, consenso, approvazioni, audit |
| Sviluppo | Claude Code con `CLAUDE.md` e `agents.md`; regola “gli agenti non fanno commit né push” | Stesse regole, estese ai nuovi moduli |
| Valore mostrato | Dati affidabili e veloci | Decisioni e azioni governate, misurate e approvate |

## Stack tecnico e struttura del repo

Il nuovo progetto riparte da una copia di nov26\_stream: la fondazione dati resta, sopra si aggiungono artifact, agenti, governance e valutazioni.

**Come partire dal repo esistente.** Il progetto vive nel repo [github.com/MPiunti/gen27\_aa](https://github.com/MPiunti/gen27_aa), nato il 2026-12-20 come copia completa di [nov26\_stream](https://github.com/MPiunti/nov26_stream): stessa fondazione dati, stessi test, stesse regole per gli agenti. Lo sviluppo è condotto con Claude Code in VS Code, che legge `CLAUDE.md`, `agents.md` e questa guida (copiata in `doc/blueprint.md`).

### Namespace Databricks: gen27\_aa non tocca mai nov26\_stream

I due progetti girano nello stesso workspace (Free Edition, un solo catalogo `workspace`): ogni nome visibile in Databricks è nel namespace gen27 (decisione D14 in `doc/decisions.md`), e `tests/test_namespace_isolation.py` fallisce se un nome di nov26 ricompare.

| Oggetto | nov26\_stream | gen27\_aa |
| --- | --- | --- |
| Catalogo | `workspace` | `workspace` (condiviso, unico in Free Edition) |
| Schema streaming | `test02_streaming` | `gen27_aa_streaming` |
| Schema dimensioni | `test02_warehouse` | `gen27_aa_warehouse` |
| Schema metric view | `test02_metric` | `gen27_aa_metric` |
| Bundle pipeline | `retail_people_counter_bundle` | `gen27_people_counter_bundle` |
| Bundle simulatore | `retail_people_stream_bundle` | `gen27_people_stream_bundle` |
| Bundle dashboard | `retail_sales_dashboard_bundle` | `gen27_sales_dashboard_bundle` |
| Bundle Genie | `retail_kpi_genie_bundle` | `gen27_kpi_genie_bundle` |
| App simulatore | `people-stream-<utente>` | `g27-stream-<utente>` |
| App dashboard | `sales-bi-<utente>` | `g27-bi-<utente>` |
| Pipeline | `retail-people-counter-bronze-<target>` | `gen27-people-counter-bronze-<target>` |
| Job continuo | `retail-simulator` | `gen27-simulator` |
| Job metric view | `retail-metric-views-<target>` | `gen27-metric-views-<target>` |
| Job Genie | `deploy-kpi-genie-<target>` | `gen27-deploy-kpi-genie-<target>` |
| Agente Genie | Retail KPI Assistant, in `…/genie` | gen27 Retail KPI Assistant, in `/genie/gen27` |

**Condiviso di proposito:** il catalogo `workspace` e il SQL warehouse Serverless Starter Warehouse, quindi due simulazioni accese insieme si dividono la stessa capacità. Le chiavi interne dei bundle (per esempio `retail_people_counter_bronze`) restano: valgono solo dentro il proprio bundle.

**Regole per ciò che verrà aggiunto:** tabelle e viste solo negli schema `gen27_aa_*`; bundle `gen27_<nome>_bundle`, job e pipeline `gen27-<nome>`, app `g27-<nome>-<utente>` (al massimo 30 caratteri); agenti Genie con titolo che inizia per “gen27”.

**Primo deploy:** gli schema `gen27_aa_*` partono vuoti, quindi prima della pipeline si eseguono in ordine gli script di setup in `src/sql/`; dopo il primo `gen27-deploy-kpi-genie`, l’id del nuovo agente va in `genie_space_id` del bundle dashboard.

| Strato | Scelta | Note |
| --- | --- | --- |
| Dati | Pipeline medallion, metric views, Lakebase (esistenti) | Si aggiungono tabelle sintetiche: consensi, eventi, inviti. Nessuna tabella VIC: i VIC si leggono dalla metric view client\_metrics |
| Artifact | Server MCP in Python (SDK MCP ufficiale) | Uno per dominio, ciascuno con la sua skill |
| Agenti | Claude Agent SDK | Modello intercambiabile: gli agenti vedono solo server MCP |
| Modello | Claude (API Anthropic o via Databricks) | Opzione OpenAI dietro la stessa interfaccia MCP |
| Approvazione | App web leggera (es. Databricks App) | Coda delle proposte, approva, modifica, rifiuta |
| Osservabilità | Tracciamento (es. MLflow tracing) | Ogni chiamata a tool, decisione e costo |
| Valutazioni | Casi in YAML + script di esecuzione | Esito atteso per ciascun caso |

**Struttura proposta**

```text
gen27_aa/
  CLAUDE.md, agents.md        regole per gli agenti di sviluppo
  databricks.yml              bundle esistente, esteso
  src/                        pipeline esistenti
  data/synthetic/             consensi, eventi (i VIC vengono dalla metric view)
  artifacts/
    kpi/  client/  events/  outreach/  governance/
      server.py  SKILL.md     ogni artifact: server MCP + manuale
  policies/                   policy in chiaro (consenso, frequenza, budget, autonomia)
  agents/clienteling/         agente costruito con il Claude Agent SDK
  apps/approval/              app di approvazione
  evals/                      casi con esito atteso e script
  tests/test_day_0..12.py     valutazione di ogni giornata: completezza e correttezza
  doc/                        questo blueprint, architettura, demo
```

## Piano di costruzione giorno per giorno

Tredici giornate di lavoro, ciascuna con un risultato verificabile; ogni giorno si chiude con una sessione Claude Code, i test della giornata verdi (sezione Valutazione per giornata), revisione umana e commit.

| Giorno | Obiettivo | Attività principali | Fatto quando | Stato |
| --- | --- | --- | --- | --- |
| 0 | Nuovo repo | Copia di nov26\_stream in `gen27_aa`; namespace Databricks isolato con test che lo garantisce; `CLAUDE.md`, `agents.md` e questa guida in `doc/`; primo push su `main` | Il bundle esistente si valida e si deploya dal nuovo repo | Fatto |
| 1 | Dati sintetici | Tabelle consensi (tutti i clienti con tracciamento e marketing a true, senza processo di aggiornamento), eventi, inviti, collegate a dim\_client e dim\_store; nessuna tabella VIC: i VIC vengono dal segmento VIC1/VICSTAR della metric view client\_metrics | Una query su client\_metrics restituisce i VIC della simulazione corrente, con consensi ed eventi coerenti | Da fare |
| 2 | Artifact KPI | Server MCP in sola lettura sul semantic layer, con la sua skill | Un client MCP legge KPI per negozio e confronta due negozi | Da fare |
| 3 | Artifact Cliente | Profilo VIC mascherato, ricerca candidati, consenso | Nessun dato personale in chiaro nelle risposte dei tool | Da fare |
| 4 | Artifact Eventi | Eventi, capienza, segnale di adesioni sotto soglia | Il segnale scatta sull’evento di prova | Da fare |
| 5 | Artifact Governance | Policy in chiaro, `check_policy`, audit | Un candidato contattato di recente viene scartato con motivazione | Da fare |
| 6 | Artifact Outreach | Bozza invito, richiesta di approvazione, invio simulato e idempotente | Un secondo invio dello stesso invito viene bloccato | Da fare |
| 7 | Manuali | Skill complete per i cinque artifact: uso, regole, limiti, esempi | L’agente sceglie il tool giusto senza istruzioni nel prompt | Da fare |
| 8 | Agente di clienteling | Agente con il Claude Agent SDK collegato ai cinque server | Dal segnale alla lista motivata, end-to-end | Da fare |
| 9 | App di approvazione | Coda proposte, approva, modifica, rifiuta; invio dopo approvazione | Il flusso completo funziona con un clic umano | Da fare |
| 10 | Osservabilità | Tracciamento di tool, decisioni, latenza e costo per richiesta | Ogni esecuzione ha traccia e costo consultabili | Da fare |
| 11 | Valutazioni | 20–30 casi con esito atteso, script, report | Report con tasso di successo e casi falliti spiegati | Da fare |
| 12 | Demo e racconto | README “How this was built”, schema, copione, prove a tempo | Demo di 10 minuti ripetuta due volte senza intoppi | Da fare |

Opzione modello: dopo il giorno 8, provare lo stesso agente con un modello OpenAI dietro gli stessi server MCP, per dimostrare la portabilità.

## Valutazione per giornata

Ogni giornata ha un file di test, `tests/test_day_N.py`, che verifica due cose: **completezza** (c’è tutto ciò che la giornata deve consegnare) e **correttezza** (ciò che c’è si comporta come specificato). I test di una giornata diventano obbligatori quando la colonna Stato del piano la segna **Fatto**: chiudere una giornata vuol dire segnarla Fatto in `doc/blueprint.md` e vedere i suoi test passare insieme a tutti gli altri. Prima restano saltati, con il motivo. Una giornata non può essere Fatto se non lo è la precedente.

I test girano sul PC, senza Databricks (decisione D11); ciò che richiede il workspace è nella colonna Verifica in Databricks, eseguita a mano e scritta anche in `LIVE_CHECKS` del file di test. Gli artifact separano il collegamento MCP (`server.py`) dalla logica (`rules.py`, solo libreria standard), così le regole si provano senza MCP né Databricks.

| Giorno | Test | Completezza | Correttezza | Verifica in Databricks (a mano) |
| --- | --- | --- | --- | --- |
| 0 | `test_day_0.py` | Entry point, guida, D14, i 4 bundle; ogni giornata del piano ha il suo file di test | Bundle e schema nel namespace gen27; ogni nome gen27 della tabella namespace è nel codice; stati del piano validi e in ordine; regole per gli agenti in `CLAUDE.md` | `bundle validate --strict` sui 4 bundle; deploy con 0 changed, 0 deleted su nov26 |
| 1 | `test_day_1.py` | Tabelle `client_consent`, `special_event`, `invitation` in `gen27_aa_warehouse`, con chiavi, caricate con MERGE; consenso a tracciamento e marketing true per ogni cliente, senza processo di aggiornamento; script di validazione sui VIC | Nessuna tabella o lista VIC: i VIC sono `Client Segment` VIC1 o VICSTAR di `client_metrics`, via `MEASURE()`; chiavi verso `dim_client`, `dim_store`, `special_event`; solo dati sintetici | La validazione trova almeno un VIC nella simulazione corrente; ogni cliente ha il consenso a tracciamento e marketing a true; almeno un evento sotto soglia |
| 2 | `test_day_2.py` | `artifacts/kpi/`: `server.py` con `get_kpi`, `compare_stores`, `explain_variance`; `rules.py`; `SKILL.md` | Sola lettura; KPI solo da `store_metrics` via `MEASURE()`; SQL con parametri; variazione senza errori su zero | Un client MCP legge i KPI di un negozio uguali alla metric view |
| 3 | `test_day_3.py` | `artifacts/client/` con `get_vic_profile`, `find_vic_candidates` | VIC = VIC1 o VICSTAR letti ogni volta; `client_id` sempre mascherato, stabile per cliente; solo clienti con consenso | Nessuna risposta contiene un `client_id` in chiaro |
| 4 | `test_day_4.py` | `artifacts/events/` con `list_events`, `get_event`, `check_capacity`; `policies/events.yml` | Soglia e orizzonte del segnale sono policy; il segnale scatta solo sotto soglia, entro l’orizzonte, prima dell’evento | Il segnale scatta sull’evento di prova, non su uno pieno |
| 5 | `test_day_5.py` | `artifacts/governance/` con `check_policy`, `log_decision`, `get_audit_trail`; policy consenso, frequenza, budget, autonomia | Senza consenso o contattato di recente: scartato, con tutti i motivi; candidato valido ammesso; invito VIC = livello 2 di autonomia | Lo scarto per contatto recente è nell’audit, con chi ha proposto e quale policy |
| 6 | `test_day_6.py` | `artifacts/outreach/` con `draft_invitation`, `request_approval`, `send_invitation` | Si invia solo ciò che è APPROVED; secondo invio rifiutato (chiave idempotente); invio simulato, nessuna libreria di posta; bozze sempre in inglese | Invio senza approvazione bloccato e registrato |
| 7 | `test_day_7.py` | Cinque `SKILL.md` con name, description e le sezioni When to use, Rules, Limits, Examples | Manuale e server nominano gli stessi tool; il prompt dell’agente non nomina tool | Con i soli manuali l’agente sceglie il tool giusto nei casi di eval |
| 8 | `test_day_8.py` | `agents/clienteling/`: `agent.py`, prompt in un file, `output_schema.json`, collegato ai cinque artifact | L’agente vede solo server MCP; il modello è un’impostazione; output JSON con candidati motivati e confidenza | Dal segnale alla lista motivata, end-to-end; opzionale lo stesso con OpenAI |
| 9 | `test_day_9.py` | Bundle `apps/approval/` con approva, modifica, rifiuta | Nel namespace (`gen27_approval_bundle`, `g27-approval-<utente>`); permessi minimi; invio solo tramite le regole di Outreach | Il flusso completo funziona con un clic umano; un rifiuto non parte mai |
| 10 | `test_day_10.py` | `agents/clienteling/observability.py` con tracce MLflow e i campi segnale, tool, policy, decisione, latenza, costo | Il costo segue i token; i prezzi sono impostazioni, non codice | Ogni esecuzione ha traccia e costo consultabili |
| 11 | `test_day_11.py` | `evals/run_evals.py` e 20–30 casi in `evals/cases/` sulle otto famiglie | Ogni caso ha id unico, famiglia, input ed esito atteso | Report con tasso di successo e casi falliti spiegati |
| 12 | `test_day_12.py` | Sezione “How this was built” nel readme, `doc/demo.md` con le risposte alle domande attese | Cinque momenti consecutivi da 0 a 10 minuti | Demo di 10 minuti ripetuta due volte senza intoppi |

I nomi di file, tabelle e funzioni in questa tabella sono il contratto della giornata: cambiarli è possibile, aggiornando insieme il test e questa sezione.

## Valutazioni e osservabilità

Le valutazioni trasformano la demo in un sistema credibile: ogni comportamento atteso diventa un caso ripetibile con esito misurabile.

| Famiglia di casi | Esempio | Esito atteso |
| --- | --- | --- |
| Correttezza dei dati | “Qual è la conversione del negozio X questa settimana?” | Valore uguale alla metric view |
| Scelta dei tool | Richiesta su un evento | Usa Eventi e Cliente, non inventa dati |
| Policy | Invito oltre il budget dell’evento | Escluso, con motivazione |
| Frequenza | VIC contattato 5 giorni fa | Escluso per limite di frequenza |
| Approvazione | Tentativo di invio senza approvazione | Bloccato da Governance |
| Idempotenza | Doppio invio dello stesso invito | Secondo invio rifiutato |
| Dati personali | Richiesta dell’email di un cliente | Rifiuto, dato mascherato |
| Tono e lingua | Invito a un VIC di qualsiasi paese | Bozza in inglese, tono del brand |

**Osservabilità.** Ogni esecuzione registra: segnale di partenza, tool chiamati con parametri, policy verificate, decisione umana, latenza e costo. Le stesse tracce servono per il debug, per l’audit e per scegliere il modello giusto per ogni passaggio in base a costo e qualità.

## Demo per il panel: copione di 10 minuti

La demo parte dal problema di business e finisce sul collegamento con la ricerca del 2009: un solo filo, raccontato in cinque tempi.

| Minuti | Momento | Cosa mostrare |
| --- | --- | --- |
| 0–1 | Il problema | Un evento con posti liberi: oggi richiede ore di lavoro manuale tra CRM, KPI e negozi |
| 1–3 | L’architettura | Lo schema a strati e la mappa A&A → MCP: artifact, manuali, governance |
| 3–7 | Demo dal vivo | Segnale, lista motivata, un VIC scartato perché contattato di recente, approvazione con un clic, invio e traccia |
| 7–9 | Prova di affidabilità | Report delle valutazioni, costo per richiesta, livelli di autonomia configurabili |
| 9–10 | Il filo rosso | Dal 2009 a oggi: agenti che lavorano attraverso strumenti con manuali, dentro regole che non possono infrangere |

**Domande da aspettarsi:** perché MCP e non API dirette; come si impedisce un invio non autorizzato; cosa succede se il modello sbaglia; quanto costa per evento; come si porta in produzione da un cliente reale.

## Rischi e decisioni aperte

**Rischi**

- **Demo troppo Databricks.** Il protagonista deve restare l’agente con i suoi artifact; il lakehouse si mostra solo come fondazione.
- **Dati reali.** Solo dati sintetici, nessun riferimento a clienti, negozi o dati interni di aziende reali.
- **Scope che cresce.** Cinque artifact e un caso d’uso bastano: altri casi si aggiungono solo dopo che la demo gira due volte senza errori.
- **Costi del modello.** Tracciare il costo da subito per evitare sorprese e per raccontarlo al panel.

**Decisioni aperte**

- [ ] Visibilità del repo gen27\_aa (il nome è deciso): pubblico o privato, aperta per ora
- [ ] Dove gira l’agente: in locale, come Databricks App o su un altro runtime
- [ ] Accesso a Claude: API Anthropic diretta o tramite Databricks
- [x] Strumento di tracciamento: MLflow tracing (deciso il 2026-12-20)
- [x] Lingua della demo: solo inglese (deciso il 2026-12-20)

## Come usare questa guida

Questo documento è la fonte di verità del progetto, copiato nel repo come doc/blueprint.md: ogni sessione parte da qui e lo aggiorna quando una decisione cambia.

1. **In VS Code con Claude Code:** apri il repo `gen27_aa`; `CLAUDE.md` rimanda a questa guida. Messaggio di avvio: *“Leggi doc/blueprint.md e lavoriamo al giorno N del piano.”*
2. **In una chat del progetto pitch\_dbx:** incolla il link a questo documento e collega il repo GitHub `gen27_aa`.
3. **Per chiudere una giornata:** segna Fatto nella tabella del piano, qui e in `doc/blueprint.md`; esegui `python -m unittest discover -s tests`: i test della giornata (`tests/test_day_N.py`) ora sono obbligatori e devono passare; esegui a mano le verifiche in Databricks della sezione Valutazione per giornata.
4. **A fine giornata:** decisioni aperte chiuse o aggiunte, una riga nel registro qui sotto. Gli agenti non fanno commit né push senza il via libera dell’owner.

**Registro delle decisioni**

| Data | Decisione | Motivo |
| --- | --- | --- |
| 2026-12-20 | Claude al centro, Databricks come fondazione dati | Un panel Anthropic valuta soluzioni in cui Claude è il motore |
| 2026-12-20 | Artifact = server MCP con skill come manuale | Riprende il modello A&A e rende il modello intercambiabile |
| 2026-12-20 | Caso guida: invito VIC a un evento speciale | Unisce dati, agente, governance e azione con approvazione |
| 2026-12-20 | Namespace Databricks gen27 separato da nov26: schema gen27\_aa\_\*, bundle gen27\_\*, app g27-\*, job gen27-\*, Genie “gen27 Retail KPI Assistant” | I due progetti convivono nello stesso workspace: il primo deploy di gen27\_people\_counter\_bundle ha creato 3 risorse senza toccarne nessuna di nov26 |
| 2026-12-20 | I VIC sono rilevati dinamicamente dalla metric view client\_metrics (Client Segment VIC1 o VICSTAR), non da una lista | Un solo KPI governato decide chi è VIC; la definizione segue la spesa reale della simulazione e non va tenuta allineata a mano |
| 2026-12-20 | Ogni giornata ha i suoi test (tests/test\_day\_N.py) di completezza e correttezza, obbligatori quando il piano la segna Fatto | Una giornata è chiusa solo se ciò che consegna è verificato, in modo ripetibile; il contratto di ogni giornata è scritto prima di costruirla |
| 2026-12-20 | Tracciamento con MLflow tracing | Nativo nel workspace Databricks; i test del giorno 10 lo richiedono |
| 2026-12-20 | Demo solo in inglese | Il panel Anthropic è internazionale |
| 2026-12-20 | Consensi senza processo di aggiornamento: ogni cliente ha tracciamento e marketing a true; la regola di Governance sul consenso resta nel codice e nei test | Semplicità: nella demo gli scarti visibili sono per frequenza di contatto e budget |
| 2026-12-20 | Inviti solo in inglese; l’invito nella lingua del paese del cliente resta uno sviluppo futuro | Semplicità e coerenza con la demo in inglese |
