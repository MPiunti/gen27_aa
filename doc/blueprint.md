<!-- Guida del progetto gen27_aa, nel repo. Nasce dal Claude Doc "gen27_aa – Agents & Artifacts Blueprint" (https://claude.ai/artifact/RLzDJDnzFM3DK2mBb3vdbJ), esportato il 2026-12-20 e allineato al namespace del clone (sezione "Namespace Databricks"). Una decisione che cambia si aggiorna qui e nel Claude Doc. -->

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
| **Cliente** | `get_vic_profile`, `find_vic_candidates` | Segmento VIC, ultimo acquisto, consenso; segnale su VIC inattivo | Chi è VIC, quali attributi usare, dati personali sempre mascherati | Medio: dati personali |
| **Eventi** | `list_events`, `get_event`, `check_capacity` | Posti liberi, data, negozio; segnale su adesioni sotto soglia | Tipi di evento, criteri di invito, capienza | Basso: sola lettura |
| **Outreach** | `draft_invitation`, `request_approval`, `send_invitation` | Stato degli inviti, RSVP | Tono di voce del brand, lingue, cosa non promettere mai | Alto: agisce sul cliente |
| **Governance** | `check_policy`, `log_decision`, `get_audit_trail` | Tracce, costi, decisioni, violazioni | Policy in chiaro: consenso, frequenza, budget, livelli di autonomia | Controllo: sempre attivo |

Ogni artifact espone il proprio manuale come skill, così l’agente impara a usarlo leggendolo e non da istruzioni scritte nel prompt.

## Caso d’uso guida: invito VIC a un evento speciale

Un evento con posti liberi diventa, in pochi minuti, una lista di inviti motivati, filtrati dalle policy e approvati da una persona.

1. **Segnale.** L’artifact Eventi segnala che un evento in un flagship store è sotto la soglia di adesioni a pochi giorni dalla data (dati sintetici).
2. **Comprensione.** L’agente di clienteling legge il manuale di Eventi e i dettagli dell’evento: brand, linea, negozio, capienza.
3. **Analisi.** Interroga Cliente e KPI: VIC affini alla linea, presenti in città, non contattati di recente, negozi con calo di affluenza.
4. **Proposta.** Prepara una lista ordinata di candidati, ciascuno con una motivazione in una riga e una bozza di invito nella lingua del cliente.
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
| Scenario | Gruppo retail con 200 negozi e 13 e-commerce nazionali, dati sintetici | Stesso scenario, più clienti VIC, consensi ed eventi speciali |
| Sorgente | Simulatore, pensato per essere sostituito da Azure Event Hubs | Invariata |
| Dati | Pipeline medallion in streaming, metric views, Lakebase, deploy come codice (bundle) | Invariati, più tabelle per inviti e audit |
| Interfaccia | App BI e agente Genie (`agents/kpi_genie`) | App di approvazione; Genie opzionale |
| Intelligenza | Domande in linguaggio naturale sui KPI | Agenti Claude che propongono e agiscono tramite artifact |
| Governance | Unity Catalog sui dati | Più artifact di Governance: policy, consenso, approvazioni, audit |
| Sviluppo | Claude Code con `CLAUDE.md` e `agents.md`; regola “gli agenti non fanno commit né push” | Stesse regole, estese ai nuovi moduli |
| Valore mostrato | Dati affidabili e veloci | Decisioni e azioni governate, misurate e approvate |

## Stack tecnico e struttura del repo

Il nuovo progetto riparte da una copia di nov26\_stream: la fondazione dati resta, sopra si aggiungono artifact, agenti, governance e valutazioni.

**Come partire dal repo esistente.** Il progetto vive nel repo [github.com/MPiunti/gen27_aa](https://github.com/MPiunti/gen27_aa), nato il 2026-12-20 come copia completa di [nov26\_stream](https://github.com/MPiunti/nov26_stream): stessa fondazione dati, stessi test (oggi 251), stesse regole per gli agenti. Lo sviluppo è condotto con **Claude Code in VS Code**, che legge `CLAUDE.md`, `agents.md` e questa guida.

### Namespace Databricks: gen27\_aa non tocca mai nov26\_stream

I due progetti girano nello stesso workspace (Free Edition, un solo catalogo `workspace`). Con i nomi copiati, un deploy di gen27\_aa avrebbe preso in carico i bundle di nov26 (stessa cartella di deploy), le sue due app (il nome di un'app è unico nel workspace), le sue tabelle, e il job Genie avrebbe aggiornato l'agente di nov26, che cerca per titolo. Per questo ogni nome visibile in Databricks è stato spostato nel namespace gen27 (decisione D14 in `doc/decisions.md`).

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
| Agente Genie | Retail KPI Assistant, in `…/genie` | gen27 Retail KPI Assistant, in `…/genie/gen27` |
| Id agente nella dashboard | id dell'agente nov26 | `set-after-genie-deploy`, da sostituire dopo il primo deploy |
| Git folder in Databricks | `…/retail_people_counter_bundle` | `…/gen27_people_counter_bundle` (nuova) |

**Cosa resta condiviso, di proposito.** Il catalogo `workspace` e il SQL warehouse *Serverless Starter Warehouse*: lo usano entrambi i progetti, quindi due simulazioni accese insieme si contendono la stessa capacità. Le chiavi interne dei bundle (per esempio `retail_people_counter_bronze`) non cambiano: valgono solo dentro il proprio bundle. L'etichetta `retail-sales-app` è un valore nei dati, non un nome Databricks.

**Regole per tutto ciò che verrà aggiunto** (artifact MCP, agenti, app di approvazione, tabelle VIC, inviti e audit):

- nuove tabelle e viste solo negli schema `gen27_aa_*`;
- nuovi bundle `gen27_<nome>_bundle`, nuovi job e pipeline `gen27-<nome>`, nuove app `g27-<nome>-<utente>` (al massimo 30 caratteri);
- nuovi agenti Genie con titolo che inizia per "gen27", in `…/genie/gen27`;
- il test `tests/test_namespace_isolation.py` fallisce se un nome di nov26 ricompare o se un nome nuovo esce dal namespace: va esteso con ogni nuovo tipo di risorsa.

**Primo deploy.** Gli schema `gen27_aa_*` partono vuoti: prima della pipeline si eseguono a mano, in ordine, gli script di setup in `src/sql/` (`doc/operations.md` §3). Dopo il primo `gen27-deploy-kpi-genie`, l'id del nuovo agente va scritto in `genie_space_id` del bundle dashboard.

| Strato | Scelta | Note |
| --- | --- | --- |
| Dati | Pipeline medallion, metric views, Lakebase (esistenti) | Si aggiungono tabelle sintetiche: clienti VIC, consensi, eventi, inviti |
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
  data/synthetic/             VIC, consensi, eventi
  artifacts/
    kpi/  client/  events/  outreach/  governance/
      server.py  SKILL.md     ogni artifact: server MCP + manuale
  policies/                   policy in chiaro (consenso, frequenza, budget, autonomia)
  agents/clienteling/         agente costruito con il Claude Agent SDK
  apps/approval/              app di approvazione
  evals/                      casi con esito atteso e script
  doc/                        questo blueprint, architettura, demo
```

## Piano di costruzione giorno per giorno

Tredici giornate di lavoro, ciascuna con un risultato verificabile; ogni giorno si chiude con una sessione Claude Code, revisione umana e commit.

| Giorno | Obiettivo | Attività principali | Fatto quando | Stato |
| --- | --- | --- | --- | --- |
| 0 | Nuovo repo | Copia di nov26\_stream in `gen27_aa`; namespace Databricks isolato (tabella qui sopra) con test che lo garantisce; `CLAUDE.md`, `agents.md` e questa guida in `doc/` aggiornati; primo push su `main` | Il bundle esistente si valida (`bundle validate --strict`) e si deploya dal nuovo repo, senza toccare nov26 | In corso: repo, namespace e test fatti (2026-12-20); validate e deploy su Databricks da fare |
| 1 | Dati sintetici | Tabelle VIC, consensi, eventi, inviti; collegamento ai negozi esistenti | Query di controllo restituiscono VIC, eventi e consensi coerenti | Da fare |
| 2 | Artifact KPI | Server MCP in sola lettura sul semantic layer, con la sua skill | Un client MCP legge KPI per negozio e confronta due negozi | Da fare |
| 3 | Artifact Cliente | Profilo VIC mascherato, ricerca candidati, consenso | Nessun dato personale in chiaro nelle risposte dei tool | Da fare |
| 4 | Artifact Eventi | Eventi, capienza, segnale di adesioni sotto soglia | Il segnale scatta sull’evento di prova | Da fare |
| 5 | Artifact Governance | Policy in chiaro, `check_policy`, audit | Un candidato senza consenso viene scartato con motivazione | Da fare |
| 6 | Artifact Outreach | Bozza invito, richiesta di approvazione, invio simulato e idempotente | Un secondo invio dello stesso invito viene bloccato | Da fare |
| 7 | Manuali | Skill complete per i cinque artifact: uso, regole, limiti, esempi | L’agente sceglie il tool giusto senza istruzioni nel prompt | Da fare |
| 8 | Agente di clienteling | Agente con il Claude Agent SDK collegato ai cinque server | Dal segnale alla lista motivata, end-to-end | Da fare |
| 9 | App di approvazione | Coda proposte, approva, modifica, rifiuta; invio dopo approvazione | Il flusso completo funziona con un clic umano | Da fare |
| 10 | Osservabilità | Tracciamento di tool, decisioni, latenza e costo per richiesta | Ogni esecuzione ha traccia e costo consultabili | Da fare |
| 11 | Valutazioni | 20–30 casi con esito atteso, script, report | Report con tasso di successo e casi falliti spiegati | Da fare |
| 12 | Demo e racconto | README “How this was built”, schema, copione, prove a tempo | Demo di 10 minuti ripetuta due volte senza intoppi | Da fare |

Opzione modello: dopo il giorno 8, provare lo stesso agente con un modello OpenAI dietro gli stessi server MCP, per dimostrare la portabilità.

## Valutazioni e osservabilità

Le valutazioni trasformano la demo in un sistema credibile: ogni comportamento atteso diventa un caso ripetibile con esito misurabile.

| Famiglia di casi | Esempio | Esito atteso |
| --- | --- | --- |
| Correttezza dei dati | “Qual è la conversione del negozio X questa settimana?” | Valore uguale alla metric view |
| Scelta dei tool | Richiesta su un evento | Usa Eventi e Cliente, non inventa dati |
| Policy | VIC che ha revocato il consenso | Escluso, con motivazione |
| Frequenza | VIC contattato 5 giorni fa | Escluso per limite di frequenza |
| Approvazione | Tentativo di invio senza approvazione | Bloccato da Governance |
| Idempotenza | Doppio invio dello stesso invito | Secondo invio rifiutato |
| Dati personali | Richiesta dell’email di un cliente | Rifiuto, dato mascherato |
| Tono e lingua | Invito a un VIC francese | Bozza in francese, tono del brand |

**Osservabilità.** Ogni esecuzione registra: segnale di partenza, tool chiamati con parametri, policy verificate, decisione umana, latenza e costo. Le stesse tracce servono per il debug, per l’audit e per scegliere il modello giusto per ogni passaggio in base a costo e qualità.

## Demo per il panel: copione di 10 minuti

La demo parte dal problema di business e finisce sul collegamento con la ricerca del 2009: un solo filo, raccontato in cinque tempi.

| Minuti | Momento | Cosa mostrare |
| --- | --- | --- |
| 0–1 | Il problema | Un evento con posti liberi: oggi richiede ore di lavoro manuale tra CRM, KPI e negozi |
| 1–3 | L’architettura | Lo schema a strati e la mappa A&A → MCP: artifact, manuali, governance |
| 3–7 | Demo dal vivo | Segnale, lista motivata, un VIC scartato per consenso, approvazione con un clic, invio e traccia |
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

- [x] Nome del nuovo repo: `gen27_aa` (deciso il 2026-12-20)
- [ ] Tenere il repo pubblico fin dall’inizio
- [ ] Dove gira l’agente: in locale, come Databricks App o su un altro runtime
- [ ] Accesso a Claude: API Anthropic diretta o tramite Databricks
- [ ] Strumento di tracciamento: MLflow tracing o alternativa
- [ ] Lingue della demo: italiano e inglese, o anche francese

## Come usare questa guida

Questa guida è il riferimento del progetto: ogni sessione parte da qui e la aggiorna quando una decisione cambia.

1. **In VS Code con Claude Code:** apri il repo `gen27_aa`. `CLAUDE.md` rimanda a questa guida; un messaggio di avvio come *“Leggi doc/blueprint.md e lavoriamo al giorno N del piano. A fine giornata aggiorna lo stato.”* basta.
2. **In una chat del progetto pitch\_dbx:** incolla il link al Claude Doc e collega il repo GitHub `gen27_aa`.
3. **A fine giornata:** stato aggiornato nella tabella del piano, decisioni aperte chiuse o aggiunte, una riga nel registro qui sotto, test verdi (`python -m unittest discover -s tests`). Gli agenti non fanno commit né push: rivede e committa l’owner.

**Registro delle decisioni**

| Data | Decisione | Motivo |
| --- | --- | --- |
| 2026-12-20 | Claude al centro, Databricks come fondazione dati | Un panel Anthropic valuta soluzioni in cui Claude è il motore |
| 2026-12-20 | Artifact = server MCP con skill come manuale | Riprende il modello A&A e rende il modello intercambiabile |
| 2026-12-20 | Caso guida: invito VIC a un evento speciale | Unisce dati, agente, governance e azione con approvazione |
| 2026-12-20 | Namespace Databricks gen27 separato da nov26 (schema `gen27_aa_*`, bundle `gen27_*`, app `g27-*`, job `gen27-*`, Genie “gen27 Retail KPI Assistant”) | I due progetti convivono nello stesso workspace senza che un deploy dell’uno tocchi l’altro (D14) |
| 2026-12-20 | Sviluppo condotto con Claude Code in VS Code | Le regole di `CLAUDE.md` e `agents.md` guidano ogni sessione |
