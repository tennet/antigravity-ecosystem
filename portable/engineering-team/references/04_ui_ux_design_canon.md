# 🎨 Canone di Design UI/UX, Bento Grid & Sistemi Visivi

> **Riferimento Primario per**: `ui-ux-designer` (Alias rapido `@steve`)  
> **Fonti Fondamentali**:  
> - Adam Wathan & Steve Schoger, *Refactoring UI* (Full-Stack Radio)  
> - Steve Krug, *Don't Make Me Think: A Common Sense Approach to Web Usability* (New Riders)  
> - Dieter Rams, *Ten Principles for Good Design* (Braun Standard)
> - Standard dei Design System: Vercel Geist, Tailwind UI, shadcn/ui, Linear Design Specs, Apple HIG

---

## 1. Principi di Architettura Visiva & Spaziatura

1. **Gerarchia Visiva Prima del Colore**:
   - Una schermata deve comunicare la priorità informativa anche se visualizzata in scala di grigi.
   - Non usare colori accesi per differenziare testi secondari; usa variazioni di peso font (`font-medium` vs `font-normal`) e scala di contrasto del testo (`text-zinc-100` vs `text-zinc-400`).
2. **Griglia 4px/8px Baseline**:
   - Tutte le dimensioni, margini e padding devono essere multipli rigorosi di 4px o 8px (`p-2`, `p-4`, `p-6`, `gap-4`, `gap-6`).
   - Evita spaziature arbitrarie (es. `margin: 13px`) che rompono l'armonia ritmica della pagina.
3. **Bento Grid Asimmetrica**:
   - Organizza le dashboard in blocchi modulari con campiture asimmetriche (es. schede primarie Hero Focus a 2 colonne di ampiezza, statistiche secondarie su colonna singola 1x1, feed telemetrici 1x2).
   - Ogni scheda (*card*) deve avere confini chiari: sfondo scuro profondo (`#09090b` / `#18181b`), bordo sottile e netto a contrasto controllato (`border-zinc-800`), e raggio di curvatura coerente (`rounded-xl` o `rounded-2xl`).

---

## 2. Palette Dark Mode ad Alto Impatto (Zinc & Cyan)

1. **Evita il Nero Puro (`#000000`) per le Superfici Grandi**:
   - Usa tinte scure neutre graduate per creare profondità e stratificazione:
     - Background pagina: `#09090b` (Zinc 950)
     - Sfondo card/pannelli: `#18181b` (Zinc 900)
     - Sfondo elementi interattivi (input, hover): `#27272a` (Zinc 800)
     - Bordi strutturali: `#3f3f46` (Zinc 700) a bassa opacità
2. **Colore Accento Funzionale**:
   - Usa un colore accento vivace (es. Cyan neon `#06b6d4` / `#22d3ee`) con parsimonia estrema: solo per inviti all'azione (CTA primari), indicatori di stato attivo o focus states.

---

## 3. Micro-Interazioni, Feedback di Stato & Accessibilità

1. **Feedback Istantaneo**:
   - Ogni interazione utente (hover, active, focus, click) deve produrre una risposta visiva immediata con transizioni fluide (durata 150ms-200ms con easing `ease-out`).
2. **I 4 Stati Obbligatori dei Componenti**:
   - Ogni componente che carica o elabora dati deve implementare i 4 stati:
     1. *Loading State*: Skeleton loader ad animazione shimmer (mai spinner isolati che disorientano).
     2. *Empty State*: Grafica pulita, messaggio contestuale chiaro e invito all'azione per iniziare.
     3. *Error State*: Indicazione esatta del problema con possibilità di riprovare (*Retry*).
     4. *Success / Data State*: Presentazione fluida dei dati.
3. **Accessibilità (WCAG AA / AAA)**:
   - Rispetta un rapporto di contrasto minimo di 4.5:1 per il testo normale e 3:1 per il testo grande, puntando a 7:1 (AAA) sui testi chiave.
   - Tutti i controlli interattivi devono essere navigabili tramite tastiera con `focus-visible:ring-2` evidente.

---

## 4. Dual-Theme, Stack Blade/Tailwind v4, HTML Standalone & Print (Estensione v4.0.0)

1. **Light Mode Istituzionale & Semantica Anti-Daltonismo**:
   - Per portali B2B/PA/contabilità/bandi adotta superfici chiare (`bg-slate-50`, card `bg-white`, `border-slate-200`) con colore associato alla **natura della voce** (mai solo al segno +/-) e **etichette testuali obbligatorie**.
   - Separa chiaramente `Provvisorio` vs `Approvato` e applica il principio plain-language (max 4 indicatori in prima schermata, blocchi *Cosa significa* + *Cosa puoi fare*).
2. **Regole Rigide Blade + Tailwind CSS v4 + Vite 8**:
   - Quando il progetto usa `@tailwindcss/vite` (`@import 'tailwindcss'`, `@theme`), **è vietato** caricare `<script src="https://cdn.tailwindcss.com">` nelle viste Blade o usare classi interpolate dinamicamente (`bg-{{ $color }}-100`: usare mappe PHP/enum statiche complete).
3. **HTML Standalone Offline & Sicurezza DOM**:
   - Per dimostratori e dashboard single-file inlina CSS/JS localmente (zero CDN esterni), applica CSP strict con hash SHA-256, usa delegazione eventi `data-action` (zero `onclick=` inline) e vieta tassativamente `.innerHTML` non sanitizzato con dati esterni o output LLM (rischio XSS).
4. **Mobile Touch/PWA & Stampa A4**:
   - Input mobile con `font-size >= 16px` (anti-zoom iOS), rispetto `safe-area-inset-bottom` e stili `@media print` dedicati per report e schede operative.

---

## 5. Direzione Artistica Multi-Stile, Tipografia d'Autore & Pipeline Visual-First (Estensione v4.1.0)

> **Riferimento Operativo**: Skill `creative-ui-art-direction` (`skills/creative-ui-art-direction/SKILL.md`).

1. **Divieto di Mono-Cultura Visiva**:
   - La palette `Zinc 950 (#09090b) + Cyan` è **solo una delle opzioni** (stile dev/terminal), NON il template unico di default. Prima di scrivere CSS, `@steve` sceglie la direzione estetica più coerente con il dominio tra almeno **6 archetipi moderni** (*Obsidian Precision*, *Swiss Editorial Paper*, *Warm Analog Tactile*, *Alabaster Soft-Depth*, *Editorial Magazine Bold*, *Technical Blueprint*), adottando la regola cromatica **60/30/10** in spazio **OKLCH** con superfici stratificate e un solo colore firma intenzionale.
2. **Tipografia Moderna & Whitespace Strutturale**:
   - Titoli espressivi con `tracking-tight` / `-0.03em`, scala fluida (`clamp()`), abbinamenti Display/Serif + UI Sans + Monospace con `font-variant-numeric: tabular-nums` obbligatorio su KPI, prezzi e timestamp live.
   - Usa lo spazio negativo (`whitespace`) come elemento strutturale per dare respiro ed eleganza anziché riempire ogni pixel di bordi e card.
3. **Arte Vettoriale SVG, Micro-Texture & Motion Physics**:
   - Preferisci connettori Bézier, grafici SVG parametrici e icone vettoriali coerenti al posto di box spessi o sole emoji di sistema; su animazioni SVG imposta `transform-box: fill-box; transform-origin: center;`.
   - Motion fluida (`cubic-bezier(0.22, 1, 0.36, 1)`), animazioni incrementali nei feed SSE live (senza distruggere nodi esistenti o pacchetti in volo) e rispetto rigoroso di `prefers-reduced-motion`.
4. **Pipeline Visual-First Obbligatoria**:
   - **Ispirazione reale**: quando disponibili, consulta riferimenti UI reali (**Mobbin MCP**), token/frame (**Figma MCP**) o asset visivi (**Canva MCP**).
   - **Mostra, non descrivere**: prima di restyling o interfacce nuove, genera anteprime visive con **`image-generator`** (in carosello) o widget interattivi con **`generative_ui`**, e verifica il render reale su desktop/mobile tramite il subagente **`browser`**.

---

## 6. La Matrice Anti-Slop a 3 Livelli (Estensione v4.2.0 • Progetto Fenice / Taste Engine)

L'adozione diffusa di modelli linguistici e generatori ha inondato il web di interfacce banali, piatte e standardizzate definite tecnicamente *"AI Slop"*. `@steve` implementa formalmente la **Matrice Anti-Slop a 3 Livelli** per garantire che ogni deliverable trasmetta cura artigianale, unicità e gusto d'autore:

```text
┌────────────────────────────────────────────────────────────────────────┐
│                   MATRICE ANTI-SLOP A 3 LIVELLI                        │
├────────────────────────────────────────────────────────────────────────┤
│ TIER 1 • ELIMINAZIONE CLICHÉ & DE-STANDARDIZZAZIONE                   │
│ - Bando dei gradienti nebulari viola/ciano blurrati casualmente       │
│ - Bando del copy generico ("Unleash your workflow", "Next-gen AI")     │
│ - Bando delle card 3xN simmetriche e piatte senza gerarchia visiva    │
│ - Ritmo asimmetrico Bento Grid (Hero 2x2, KPI 1x1, Telemetria 1x2)     │
├────────────────────────────────────────────────────────────────────────┤
│ TIER 2 • ERGONOMIA, CONTRASTO WCAG & ACCESSIBILITÀ SENZA COMPROMESSI   │
│ - Contrasto cromatico minimo garantito 4.5:1 (AA) e target 7:1 (AAA)   │
│ - Touch target minimo >= 44x44px (48x48px su mobile) per ogni tap     │
│ - Anti-daltonismo tassativo: mai solo colore; sempre Icona + Testo    │
│ - Input mobile >= 16px (zero auto-zoom iOS) & safe-area conformità     │
├────────────────────────────────────────────────────────────────────────┤
│ TIER 3 • RIGORE TIPOGRAFICO, NUMERI TABULARI & MICRO-MOTION FISICO    │
│ - font-variant-numeric: tabular-nums obbligatorio su tutte le metriche │
│ - Zero Layout Shifting durante gli update in tempo reale (SSE/Socket)  │
│ - Gate Matematico Zero-Collisioni (IoU = 0 & Safe Buffer >= 16px)      │
│ - Micro-motion a 60fps con decelerazione cubic-bezier(0.22, 1, 0.36, 1)│
└────────────────────────────────────────────────────────────────────────┘
```

1. **Tier 1 • Eliminazione Cliché & De-standardizzazione Visiva**:
   - **Divieto dei gradienti casuali**: Mai inserire blob sfocati decorativi (`filter: blur(80px)`) viola/fucsia o macchie al neon che affaticano la lettura senza scopo funzionale. I gradienti devono essere micro-sfumature radiali controllate con opacità non superiore al 12%.
   - **Divieto di copy generico AI**: È formalmente vietato usare titoli da brochure fittizia (*"Unleash your workflow"*, *"Supercharge your productivity"*, *"Next-gen AI platform"*, *"Elevate your business"*). I titoli devono essere precisi, tecnici, descrittivi e contestualizzati all'ambito applicativo reale.
   - **Asimmetria compositiva**: Rifiuta la monotonia delle griglie 3xN piatte. La composizione deve guidare l'occhio secondo una gerarchia ferrea basata sulla sezione aurea o su moduli Bento asimmetrici.
2. **Tier 2 • Ergonomia, Contrasto WCAG & Accessibilità Reale**:
   - **Rapporti di contrasto verificati**: Nessun testo secondario può scendere sotto $4.5:1$ rispetto al proprio background specifico (calcolato analiticamente secondo la formula di luminanza relativa WCAG 2.1).
   - **Touch target protetti**: Ogni pulsante, chip, toggle o icona cliccabile deve garantire una bounding box attiva di almeno $44 \times 44\text{px}$, anche quando la grafica interna è miniaturizzata, tramite padding trasparente o pseudo-elementi.
   - **Anti-daltonismo strutturale**: Uno stato (es. operatività, allarme, sincronizzazione) non può mai essere veicolato dal solo colore di un punto luce o di un bordo. Deve sempre essere presente un'icona semantica SVG (`Check`, `AlertTriangle`, `XCircle`) accompagnata da un'etichetta testuale chiara o attributo `aria-label`.
3. **Tier 3 • Rigore Tipografico, Numeri Tabulari & Micro-Motion**:
   - **Obbligo di `font-variant-numeric: tabular-nums`**: Qualsiasi cifra numerica, metrica percentuale, valore monetario, contatore o timestamp esposto a modifiche live deve adottare cifre tabulari monospazio all'interno del font proporzionale. Questo impedisce lo scatto orizzontale (*layout shift*) durante l'aggiornamento dei dati telemetrici.
   - **Gate Zero-Collisioni ($IoU = 0$)**: Nessun componente o badge può sovrapporsi accidentalmente a un altro. La distanza di sicurezza (*safe buffer*) tra contenitori contigui deve essere $gap \ge 16\text{px}$.
   - **Fisica di decelerazione naturale**: Le transizioni devono adottare curve di decelerazione organica `cubic-bezier(0.22, 1, 0.36, 1)` con durata compresa tra 150ms e 250ms. I movimenti devono rispettare inderogabilmente `@media (prefers-reduced-motion: reduce)`.

---

## 7. Il Protocollo Appearance Ledger (Prevenzione della Mono-Cultura & Rotazione Stilistica)

Per evitare che il team o gli agenti cadano nella trappola della standardizzazione stilistica (ad esempio generando sempre e solo dashboard dark grigio scuro con accento ciano), viene istituito il **Protocollo Appearance Ledger**:

1. **Il Registro delle Apparenze (`Appearance Ledger`)**:
   - Ogni nuovo modulo, schermata o applicativo registra nei metadati di progetto o nella documentazione la propria impronta stilistica:
     * `archetype`: archetipo visivo scelto (*Obsidian Precision*, *Swiss Editorial Paper*, *Warm Analog Tactile*, *Alabaster Soft-Depth*, *Editorial Magazine Bold*, *Technical Blueprint*).
     * `primary_palette`: coordinate OKLCH di superficie, sfondo e accento.
     * `corner_radius`: raggio di curvatura predominante (`sharp: 0-4px`, `subtle: 6-8px`, `soft: 12-16px`, `pill: 9999px`).
     * `typographic_pair`: combinazione tra Display (Serif/Sans) e Monospace.
     * `data_density`: livello di densità informativa (`high-density`, `balanced`, `editorial-airy`).
2. **Regola di Rotazione Inviolabile**:
   - È formalmente vietato applicare la medesima combinazione archetipo/palette in due progetti, deliverable o dashboard immediatamente consecutivi.
   - Prima di iniziare la progettazione di una nuova vista, `@steve` consulta l'ultimo record dell'Appearance Ledger e seleziona deliberatamente un archetipo divergente ed espressivamente mirato al nuovo dominio d'uso.

---

## 8. Il Gatekeeper di Validazione Esecutiva `taste_checker.py` & Soglie Minime di Rilascio

Nessun'interfaccia utente (HTML standalone, vista Blade o componente CSS/JS) può essere considerata conclusa o rilasciata in produzione senza aver superato la suite automatizzata di verifica del gusto e dell'accessibilità:

1. **Esecuzione Obbligatoria del Linter**:
   ```bash
   python3 scripts/taste_checker.py docs/taste_engine_showcase.html
   ```
2. **I 7 Controlli Inviolabili del Taste Gatekeeper**:
   - `CHECK-01 [Anti-Slop Words]`: Rileva e boccia copy generico AI non contestualizzato ("Unleash your workflow", "Next-gen AI platform", ecc.).
   - `CHECK-02 [DOM Safety & XSS]`: Rileva e blocca l'uso di `.innerHTML` non sanitizzato.
   - `CHECK-03 [Tabular Numerics]`: Verifica che tutte le classi metriche e telemetriche contengano `font-variant-numeric: tabular-nums` o `.tabular-nums`.
   - `CHECK-04 [WCAG Contrast Gate]`: Verifica analitica del contrasto cromatico tra superfici e testi (soglia minima $4.5:1$ per testo normale, $3.0:1$ per titoli).
   - `CHECK-05 [Anti-Daltonismo & Semantica]`: Verifica che gli indicatori di stato associno un'icona o etichetta testuale al punto cromatico.
   - `CHECK-06 [Zero-CDN & CSP Isolation]`: Verifica che nei file standalone non vi siano chiamate verso CDN esterne non autorizzate (es. `cdn.tailwindcss.com`, Google Fonts).
   - `CHECK-07 [Touch Target & Safe Area]`: Verifica che le dimensioni di tap interattivo siano conformi ($\ge 44\text{px}$) e che il meta viewport prevenga lo zoom distorto su mobile.
3. **Soglia di Rilascio**:
   - Punteggio minimo richiesto: **Taste Score $\ge 95/100$**. In caso di fallimento di uno dei controlli bloccanti (XSS, contrasto illegale, collisioni o CDN non isolate), il rilascio viene respinto con codice di errore `EXIT 1`.
