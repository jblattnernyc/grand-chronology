# Explain AI Scholarly Communication

**User:** John Blattner  
**Created:** 2026/9/20 12:06:32  
**Updated:** 2026/9/20 13:25:30  
**Exported:** 2026/9/22 15:38:32  
**Link:** [https://chatgpt.com/c/6ab00488-26c8-83ea-a82e-a25b9a965ff8](https://chatgpt.com/c/6ab00488-26c8-83ea-a82e-a25b9a965ff8)  

## Prompt:
9/20/2026, 12:06:59 PM

What is the emergence of networked scholarly communication in artificial intelligence?

## Response:
9/20/2026, 12:07:05 PM

In artificial intelligence, “networked scholarly communication” refers to the shift from scholarship moving mainly through journals and conferences to a digitally connected ecosystem of preprints, peer review, code, datasets, models, and online discussion. I will distinguish the concept itself from the particular infrastructure that made it prominent in AI.

## Networked scholarly communication in artificial intelligence

The **emergence of networked scholarly communication in artificial intelligence (AI)** is the development of a research system in which scientific knowledge circulates through an interconnected digital network rather than primarily through isolated journal articles or printed conference proceedings.

In this system, the **paper remains important, but it is no longer the only unit of scholarly communication**. A contemporary AI paper may be connected to a preprint, source-code repository, dataset, trained model, benchmark results, peer reviews, author responses, citations, demonstrations, and subsequent versions. The result is better understood as a **network of scholarly objects and interactions**.

### How it emerged

A major precursor was the rise of Internet-based preprint distribution. **arXiv, created in 1991**, allowed researchers to distribute manuscripts electronically before formal journal publication. Its original purpose was to provide rapid and comparatively equal access to prepublication research; it subsequently became important in computer science as well as physics and mathematics. ([Cornell CS](https://www.cs.cornell.edu/~ginsparg/physics/blurb/pg02pr.html?utm_source=chatgpt.com))

AI and machine learning then developed an especially strong networked communication culture because the field is highly computational and conference-centered. Research could increasingly be communicated not merely as written conclusions but as **executable computational artifacts**.

This produced several interconnected layers:

| Layer | Traditional model | Networked AI model |
|---|---|---|
| Research manuscript | Final journal article | Preprint plus continuously updated versions |
| Dissemination | Publisher distributes article | Researchers circulate work directly through repositories |
| Peer review | Usually private | Sometimes digitally accessible and interactive |
| Evidence | Tables and descriptions in paper | Code, datasets, checkpoints, experiments, benchmarks |
| Evaluation | Reviewers and later citations | Reviews, benchmark comparisons, reproductions, citations, community use |
| Discussion | Correspondence and conferences | Persistent online discussion associated with research objects |
| Research product | Primarily a document | Paper + software + data + model + metadata + discussion |

For example, **OpenReview** explicitly integrates paper submission, peer review, author responses, publication, and continuing discussion in the same digital infrastructure. Its stated objectives include open peer review, open publishing, open access, and open discussion. ([OpenReview](https://openreview.net/about?utm_source=chatgpt.com))

A second development was the linking of papers to **reproducible computational artifacts**. Papers with Code was designed to connect machine-learning papers with implementations, datasets, methods, and evaluation tables. ([Papers with Code](https://paperswithcode.com/about?utm_source=chatgpt.com)) Research publishers have similarly emphasized that sharing software, data, and computational methods is important because other researchers need them to verify and build upon machine-learning results. ([Nature](https://www.nature.com/articles/s42256-024-00835-5?utm_source=chatgpt.com))

A third stage is the emergence of **model- and dataset-centered scholarly infrastructure**. Platforms such as Hugging Face connect papers with model repositories, datasets, demonstrations, evaluations, and documentation. Its paper pages, for example, explicitly associate papers with related models, datasets, and applications. ([Hugging Face](https://huggingface.co/docs/hub/index?utm_source=chatgpt.com))

### Why this is particularly significant in AI

AI research has characteristics that make networked scholarship unusually important.

First, **the written article alone often does not completely specify the scientific result**. Model architecture, training data, preprocessing, hyperparameters, random seeds, software versions, evaluation procedures, and implementation choices can materially affect results. This is why reproducibility debates in AI repeatedly emphasize access to computational artifacts. ([Nature](https://www.nature.com/articles/s41586-020-2766-y?utm_source=chatgpt.com))

Second, AI research moves rapidly. Preprints and digital conference systems allow findings to circulate considerably earlier than conventional publication cycles would permit.

Third, AI research is strongly **cumulative**. A researcher may take an existing model, fine-tune it on another dataset, compare it on a shared benchmark, publish the resulting code, and have still other researchers build upon that repository. Scholarly communication therefore increasingly resembles a technical dependency network rather than a sequence of independent papers.

Fourth, the boundary between **communication and experimentation** becomes less distinct. A reader may not merely read the description of a model; the reader can sometimes download it, execute it, inspect its code, reproduce an experiment, modify it, and publish the modification.

### A useful conceptual model

The development can be represented as:

**document-centered scholarship**

**paper → publication → reader**

becoming:

**network-centered scholarship**

**authors ↔ preprints ↔ papers ↔ reviews ↔ code ↔ datasets ↔ models ↔ benchmarks ↔ citations ↔ discussions ↔ subsequent research**

The important conceptual shift is therefore from **scholarly communication as transmission** to **scholarly communication as an interconnected research infrastructure**.

This has significant benefits-speed, accessibility, transparency, reuse, and potentially greater reproducibility-but it also creates problems. These include information overload, rapid dissemination of unreviewed claims, unstable versions, benchmark gaming, dependency on privately operated platforms, unequal access to computational resources, and difficulty assigning credit across papers, datasets, models, and software.

A further development is now appearing in which AI itself becomes part of the communication infrastructure. AI systems can assist with literature discovery, semantic search, synthesis, code interpretation, and interaction with scientific artifacts. Recent work has even explored transforming papers and associated code into interactive AI agents capable of executing aspects of the reported research, illustrating how scholarly communication may move beyond static documents toward **interactive computational knowledge objects**. ([Nature](https://www.nature.com/articles/s41586-026-11044-y?utm_source=chatgpt.com))

Thus, the **emergence of networked scholarly communication in AI** can be summarized as the transition from publishing discrete research papers to maintaining **interconnected, digitally accessible, computational, and increasingly interactive networks of scholarly knowledge**.

---

**Sources:**

- [Can Peer Review be better Focused?](https://www.cs.cornell.edu/~ginsparg/physics/blurb/pg02pr.html?utm_source=chatgpt.com)
- [About | OpenReview](https://openreview.net/about?utm_source=chatgpt.com)
- [About Papers With Code | Papers With Code](https://paperswithcode.com/about?utm_source=chatgpt.com)
- [The rewards of reusable machine learning code | Nature Machine Intelligence](https://www.nature.com/articles/s42256-024-00835-5?utm_source=chatgpt.com)
- [Hugging Face Hub documentation · Hugging Face](https://huggingface.co/docs/hub/index?utm_source=chatgpt.com)

## Prompt:
9/20/2026, 12:12:44 PM

Could you please explain the emergence of networked scholarly communication in artificial intelligence in depth?

## Response:
9/20/2026, 12:12:49 PM

I will treat the phrase in its scholarly-communication sense: not merely “researchers using the Internet,” but the formation of an interconnected publication system linking manuscripts, review, code, data, models, benchmarks, discussion, and reuse. I will trace its historical development, the technical and institutional mechanisms that produced it, and the consequences for knowledge production in AI.

The central historical point is that AI did not invent networked scholarship. It inherited developments in electronic communication and open science, then intensified them because AI research is unusually dependent on software, datasets, benchmarks, and reusable computational artifacts. By the late 2010s, the object being communicated was increasingly not just a paper but a linked research package.

# The Emergence of Networked Scholarly Communication in Artificial Intelligence

The **emergence of networked scholarly communication in artificial intelligence** is best understood as a transformation in the *architecture of scientific communication*. AI scholarship has moved from a system in which the principal scholarly object was a relatively self-contained paper toward a system in which papers, preprints, reviews, code, datasets, trained models, benchmarks, documentation, discussion, and subsequent derivatives are interconnected through digital networks.

The essential change is therefore not simply that scholarship became electronic. It is that **the relationships among scholarly objects became part of the scholarly record itself**.

A useful compressed representation is:

> **Print model:** researcher → manuscript → journal/conference → reader  
>
> **Networked model:** researchers ↔ papers ↔ reviews ↔ code ↔ datasets ↔ models ↔ benchmarks ↔ repositories ↔ discussions ↔ downstream research

This transformation is particularly pronounced in AI because contemporary AI knowledge frequently cannot be communicated adequately through prose and mathematical notation alone. Understanding, evaluating, reproducing, or extending an AI result may require access to software, data, parameters, checkpoints, evaluation procedures, documentation, and computational environments in addition to the paper itself.

---

## 1. What “networked scholarly communication” means

**Scholarly communication** is the system through which researchers create, evaluate, circulate, preserve, and receive credit for knowledge. Traditionally, this system centered on journals, books, conference proceedings, libraries, publishers, editors, and citation networks.

**Networked scholarly communication** is a broader socio-technical system in which those functions occur through interconnected digital infrastructures.

It has at least four dimensions.

### First, it is technologically networked

Research objects reside on different but interconnected systems:

- preprint servers;
- conference-management and peer-review systems;
- institutional repositories;
- source-code repositories;
- data repositories;
- model hubs;
- benchmark databases;
- bibliographic databases;
- digital libraries;
- discussion systems.

Links, identifiers, APIs, metadata, citations, version histories, and repository references connect these objects.

### Second, it is socially networked

Researchers do not merely transmit a finished result to passive readers. Authors, reviewers, software developers, dataset creators, benchmark designers, reproducing researchers, industry laboratories, and users may interact around the same research output.

### Third, it is epistemically networked

Scientific credibility increasingly depends on relationships among multiple objects.

For example:

**claim in paper → experimental result → code → dataset → model checkpoint → benchmark → independent reproduction**

The scientific claim can therefore be evaluated by traversing a network of evidence rather than by reading one document.

### Fourth, it is temporally networked

Publication increasingly becomes a **process rather than a single event**.

A work may exist as:

**working code → preprint v1 → conference submission → reviews → author rebuttal → revised preprint → accepted paper → released model → corrected repository → later versions → downstream adaptations**

The boundaries between “before publication” and “after publication” consequently become less sharp.

This conception fits the broader development of digital scholarship described by Christine Borgman: the Internet became an infrastructure for distributed, data-intensive, collaborative research rather than merely a delivery mechanism for electronic documents. ([JSTOR](https://www.jstor.org/stable/j.ctt5hhbk7?utm_source=chatgpt.com))

---

# 2. The intellectual origins: from publication as an event to publication as a continuum

The underlying idea predates modern AI.

In 1990, Stevan Harnad described electronic scholarly communication as **“scholarly skywriting.”** His important conceptual move was to describe scientific publication as a *continuum*: preprints, formal publications, revisions, commentary, and responses could all become parts of an electronic communication process rather than separate activities constrained by print. ([Sage Journals](https://journals.sagepub.com/doi/10.1111/j.1467-9280.1990.tb00234.x?utm_source=chatgpt.com))

This was significant because print technology imposed a particular architecture on scholarship.

Printed scholarship favored:

- discrete documents;
- periodic publication;
- relatively slow editorial cycles;
- fixed versions;
- one-to-many distribution;
- relatively clear distinctions between correspondence, manuscripts, and publications.

Digital networks weakened each of these constraints.

Electronic communication made possible:

- continuous dissemination;
- instantaneous copying;
- many-to-many interaction;
- versioning;
- hyperlinks;
- searchable archives;
- automated indexing;
- distributed collaboration.

Thus, the transition was not simply:

**paper journal → PDF journal**

It was potentially:

**document → evolving node in a knowledge network.**

Paul Ginsparg later described the possibility not merely as “electronic publishing” but as the creation of a global **knowledge network**. ([Cornell CS](https://www.cs.cornell.edu/~ginsparg/physics/blurb/pg01unesco.html?utm_source=chatgpt.com))

That distinction is fundamental to understanding what eventually occurred in AI.

---

# 3. The first major infrastructural turning point: preprint networks

A decisive development occurred with the creation of what became **arXiv** in 1991.

Paul Ginsparg originally established the electronic preprint system for high-energy physics. Instead of researchers privately mailing physical or electronic copies to selected colleagues, manuscripts could be deposited into a common electronic archive and retrieved by researchers elsewhere. ([arXiv](https://arxiv.org/abs/1108.2700?utm_source=chatgpt.com))

This altered several characteristics of scholarly communication.

### Speed

Research could circulate before completion of conventional journal publication.

### Reach

Distribution became less dependent on belonging to privileged correspondence networks or receiving physical preprints.

### Persistence

A preprint became an archived scholarly object rather than an ephemeral message.

### Discoverability

Researchers could search a collective repository instead of relying primarily on journal issues or personal networks.

### Versioning

Research could circulate in successive forms.

The importance of this change should not be underestimated. It separated two functions that traditional publishing had bundled together:

**dissemination** and **certification**.

Traditionally, a paper usually became widely available *after* editorial and peer-review procedures.

The preprint model allowed:

**dissemination first → formal certification later.**

ArXiv eventually became an important channel for computer science and machine learning as well as its original physics communities. Its development supplied much of the basic infrastructure and culture upon which rapid AI communication later depended. ([arXiv](https://arxiv.org/abs/1306.3261?utm_source=chatgpt.com))

---

# 4. Why AI became especially receptive to networked communication

The transformation occurred throughout science, but several properties of AI intensified it.

## 4.1 AI inherited computer science's conference culture

Computer science differs from many sciences because refereed conference papers frequently constitute major or terminal research publications rather than merely preliminary presentations of journal work. This is also characteristic of major machine-learning conferences. ([PubMed Central (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11006147/?utm_source=chatgpt.com))

Consequently, AI developed a communication system organized around relatively rapid cycles:

**research → submission deadline → peer review → conference → proceedings → next research cycle.**

This favors rapid dissemination infrastructures such as preprints.

Yoshua Bengio, writing about machine-learning publication practices in 2020, specifically identified arXiv as one of the factors that had greatly accelerated research dissemination while describing a field moving rapidly between major conference deadlines. ([Yoshua Bengio](https://yoshuabengio.org/en/blog/time-rethink-publication-process-machine-learning?utm_source=chatgpt.com))

---

## 4.2 AI research is computational

Many AI claims cannot be adequately evaluated from prose alone.

Suppose a paper reports:

> “Our model achieves 91.4% accuracy.”

To interpret that number rigorously, one may need to know:

- which dataset version was used;
- how training and test sets were constructed;
- preprocessing procedures;
- model architecture;
- initialization;
- hyperparameters;
- optimization procedure;
- random seeds;
- evaluation metric;
- software libraries;
- hardware configuration;
- checkpoint selection procedure;
- baseline implementations.

The **paper describes the experiment**, but the executable code may contain essential methodological information that the prose does not fully capture.

This is why computational reproducibility has become closely connected with open code, data, documentation, and environments. The National Academies' *Open Science by Design* explicitly treats code, algorithms, workflows, and data as research products that should be connected to publications rather than treated as incidental supplements. ([National Academies](https://www.nationalacademies.org/read/25116/chapter/2?utm_source=chatgpt.com))

Thus, AI provided unusually strong incentives to move beyond document-centered communication.

---

# 5. The second major transition: from papers to research artifacts

During the 2000s and especially the 2010s, software-development practices entered scholarly communication.

Version-control repositories made it possible for a research project to have:

- source code;
- issue tracking;
- revision histories;
- branches;
- releases;
- documentation;
- external contributions.

The National Academies noted by 2018 that GitHub, originally associated primarily with software development, had become increasingly important for researchers sharing scientific code and data. It also pointed to Jupyter notebooks and executable environments as mechanisms for publishing computational workflows rather than simply descriptions of them. ([National Academies](https://www.nationalacademies.org/read/25116/chapter/6?utm_source=chatgpt.com))

This produced an important conceptual change.

Under the older model:

> **The paper is the research output.**

Under the emerging computational model:

> **The paper is one representation of a larger research object.**

That research object might contain:

$$
R =
\{P,C,D,M,E,B,\mathcal{E}\}
$$

where:

- $P$ = paper,
- $C$ = code,
- $D$ = dataset,
- $M$ = trained model,
- $E$ = evaluation results,
- $B$ = benchmark relationships,
- $\mathcal{E}$ = execution environment.

Networked scholarly communication emerges when these components are not merely available separately but are **explicitly connected**.

---

# 6. Peer review itself becomes networked

A third major transformation concerns **evaluation**.

Traditional peer review generally produces private exchanges:

**author → editor → anonymous reviewers → editor → author**

Much of that communication historically disappears from the public scholarly record.

Platforms such as **OpenReview** alter this architecture.

OpenReview grew out of work presented at an ICML peer-review workshop in 2013 and was designed to support configurable forms of open peer review, open publishing, open access, and continuing discussion associated with scholarly papers. ([OpenReview](https://openreview.net/about?utm_source=chatgpt.com))

Depending on conference policy, a paper can therefore be associated with:

- reviewer reports;
- numerical evaluations;
- author responses;
- reviewer-author discussion;
- meta-reviews;
- revisions;
- subsequent public comments.

The result is important epistemically.

Instead of seeing only:

**final paper**

a reader may sometimes inspect:

**paper + objections + responses + evaluation history.**

This means that *the process by which a claim was scrutinized* can itself become part of the scholarly communication network.

The change is not universal. Conferences configure OpenReview differently; for example, NeurIPS 2021 used the platform while maintaining double-blind, closed reviewing, although it incorporated continuing reviewer-author discussion. ([OpenReview](https://docs.openreview.net/reports/conferences/openreview-neurips-2021-summary-report?utm_source=chatgpt.com))

So **networked communication should not be equated with complete openness**. A scholarly system can be digitally networked while some nodes or edges remain private.

---

# 7. Benchmarking creates another kind of scholarly network

AI also developed an unusually strong **benchmark culture**.

A benchmark normally connects:

**task → dataset → metric → models → papers → performance results**

Suppose three papers evaluate systems $A$, $B$, and $C$ on benchmark $D$. The benchmark makes the papers directly comparable:

$$
A(D)=84.2,\qquad B(D)=86.7,\qquad C(D)=87.1
$$

The literature is no longer connected only through citations. It is connected through **shared experimental objects**.

Research on AI benchmarking has emphasized that benchmarks have become central to AI development because they define tasks and metrics and organize recognition around improvements in performance. ([Nature](https://www.nature.com/articles/s41467-022-34591-0?utm_source=chatgpt.com))

This produced systems such as **Papers with Code**, whose stated purpose was explicitly to connect machine-learning:

- papers,
- code,
- datasets,
- methods,
- evaluation tables. ([Papers with Code](https://paperswithcode.com/about?utm_source=chatgpt.com))

That is almost a textbook instance of networked scholarly communication.

Instead of the paper being represented merely by:

> Smith et al. (2019)

it becomes represented by a structured set of relations:

$$
\text{Paper}
\rightarrow
\text{Method}
\rightarrow
\text{Code}
\rightarrow
\text{Dataset}
\rightarrow
\text{Task}
\rightarrow
\text{Metric}
\rightarrow
\text{Result}.
$$

The literature effectively becomes an **artifact graph** layered on top of the conventional citation graph.

---

# 8. The emergence of datasets and models as scholarly objects

The next important transformation was the recognition that **datasets and trained models themselves communicate knowledge**.

A dataset encodes:

- choices about what phenomena matter;
- categories and labels;
- sampling procedures;
- inclusion and exclusion decisions;
- assumptions about populations;
- measurement procedures.

A trained model encodes:

- architecture;
- learned statistical relationships;
- training history;
- design decisions;
- data dependencies;
- limitations and intended uses.

Consequently, these objects increasingly acquired their own documentation.

Two influential examples illustrate this development.

### Datasheets for datasets

Gebru and colleagues proposed that datasets should be accompanied by structured documentation describing such matters as their motivation, composition, collection process, and appropriate uses. The explicit purpose was to improve communication between dataset creators and dataset users while increasing transparency and accountability. ([Microsoft](https://www.microsoft.com/en-us/research/publication/datasheets-for-datasets/?utm_source=chatgpt.com))

### Model cards

Mitchell and colleagues proposed **model cards**, which accompany trained models with information about performance characteristics, intended uses, evaluation procedures, limitations, and related considerations. ([DOI](https://doi.org/10.1145/3287560.3287596?utm_source=chatgpt.com))

This means that scholarly communication begins to operate at several levels:

**paper documentation**  
**dataset documentation**  
**model documentation**  
**software documentation**

Knowledge is distributed among them.

---

# 9. Model hubs represent a mature form of networked AI scholarship

The development of model-sharing infrastructures pushes this logic still further.

The **Hugging Face Hub**, for example, uses version-controlled repositories for models and datasets and supports connections among models, datasets, documentation, applications, and papers. ([Hugging Face](https://huggingface.co/docs/hub/index?utm_source=chatgpt.com))

Its paper pages explicitly connect papers with related:

- models;
- datasets;
- interactive applications or demonstrations;
- community discussion. ([Hugging Face](https://huggingface.co/docs/hub/paper-pages?utm_source=chatgpt.com))

Model cards can contain metadata identifying training datasets and associated papers, meaning that the platform can represent relationships programmatically rather than merely through human-readable prose. ([Hugging Face](https://huggingface.co/docs/hub/model-cards?utm_source=chatgpt.com))

We can therefore describe a modern AI research object schematically as:

$$
\text{Paper}
\leftrightarrow
\text{Model repository}
\leftrightarrow
\text{Model card}
\leftrightarrow
\text{Dataset}
\leftrightarrow
\text{Dataset card}
\leftrightarrow
\text{Demo}
\leftrightarrow
\text{Evaluation}.
$$

At this point, scholarly communication has clearly exceeded the limits of conventional “publishing.”

---

# 10. A modern AI paper as a networked life cycle

Consider a hypothetical AI project.

Researchers develop a new language model called **Model X**.

### Stage 1: Research

They create:

- training code;
- configuration files;
- dataset-processing scripts;
- evaluation scripts;
- model checkpoints.

### Stage 2: Early dissemination

They upload:

**Model X v1 → arXiv**

Researchers around the world can read it before conference publication.

### Stage 3: Formal evaluation

They submit it through a conference platform:

**Model X → reviewers → reviews → rebuttal → revisions**

### Stage 4: Artifact publication

They release:

**paper → code repository**

**paper → model repository**

**paper → dataset**

### Stage 5: Benchmark integration

The model becomes connected to:

**Model X → benchmark A → score**

**Model X → benchmark B → score**

### Stage 6: Community reuse

Other researchers:

- fork the implementation;
- fine-tune the model;
- reproduce the experiments;
- identify errors;
- extend the architecture.

### Stage 7: New scholarship

Those downstream projects generate:

**Model Y → cites Model X**

**Dataset Z → evaluates Model X**

**Paper Q → reproduces Model X**

The scholarly system consequently resembles a graph:

$$
G=(V,E)
$$

where the vertices $V$ contain:

$$
V=\{
\text{researchers, papers, reviews, code, datasets, models, benchmarks}
\}
$$

and the edges $E$ contain relationships such as:

$$
E=\{
\text{authored, cites, reviews, uses, trains-on, reproduces, evaluates, forks}
\}.
$$

This graph model is much closer to contemporary AI scholarship than the traditional linear publishing model.

---

# 11. The deeper epistemological change

The emergence of this system changes not only *how quickly* scholarship circulates, but **what counts as communicating scientific knowledge**.

Traditionally, the dominant epistemic chain was approximately:

$$
\text{experiment}
\rightarrow
\text{interpretation}
\rightarrow
\text{paper}
\rightarrow
\text{peer review}.
$$

In computational AI, it increasingly becomes:

$$
\text{data}
\rightarrow
\text{code}
\rightarrow
\text{training}
\rightarrow
\text{model}
\rightarrow
\text{evaluation}
\rightarrow
\text{paper}
\rightarrow
\text{review}
\rightarrow
\text{reproduction}.
$$

The paper sits *inside* this chain rather than standing at its end.

That is the fundamental intellectual significance of networked scholarly communication.

---

# 12. Reproducibility becomes part of communication

This is especially important because communication in computational science should ideally permit another researcher to reconstruct how a result was obtained.

The NeurIPS 2019 reproducibility program illustrates the institutionalization of this principle. It combined:

1. a code-submission policy;
2. a reproducibility challenge;
3. a machine-learning reproducibility checklist.

The program explicitly connected reproducibility with open and accessible research and with the ability of other researchers to integrate new findings rapidly. ([Journal of Machine Learning Research](https://www.jmlr.org/papers/v22/20-303.html?utm_source=chatgpt.com))

Thus, an important shift occurred from:

> **“Tell me what you discovered.”**

toward:

> **“Give me enough of the scholarly network surrounding the discovery that I can inspect, rerun, criticize, and extend it.”**

This is much closer to **executable scholarship**.

---

# 13. Networked does not necessarily mean reproducible

There is, however, an important distinction.

A paper may have:

- a GitHub link;
- a dataset link;
- a model repository;
- a notebook;

and still be difficult or impossible to reproduce.

Problems include:

- undocumented dependencies;
- missing data;
- proprietary datasets;
- unavailable checkpoints;
- unspecified preprocessing;
- changing software libraries;
- deleted repositories;
- enormous compute requirements.

A 2026 analysis of **918 AI publications from 2022-2024** found substantial differences in the cost of reproduction and reported that **6.72% of implementation repository links were broken**. It also found that machine-learning conference papers in its sample were, on average, less costly to reproduce than journal papers and general-AI conference papers. ([ScienceDirect](https://www.sciencedirect.com/science/article/pii/S2666389926001492?utm_source=chatgpt.com))

Thus:

$$
\text{networked} \neq \text{reproducible}.
$$

Likewise:

$$
\text{open} \neq \text{reproducible}.
$$

Network connections are necessary infrastructure, but documentation, preservation, executable environments, and resource accessibility remain important.

---

# 14. Networked scholarship also changes scientific incentives

Once AI scholarship becomes networked, different forms of recognition become visible.

Traditional scholarly prestige is strongly associated with:

- publication venue;
- citations;
- authorship.

Networked AI research introduces additional signals:

- repository adoption;
- software reuse;
- dataset reuse;
- model downloads;
- benchmark performance;
- forks and derivatives;
- community contributions.

This creates opportunities because contributors to datasets, software, and models can receive greater visibility.

It also creates distortions.

A benchmark can become a target for optimization rather than a neutral measurement device. When many groups repeatedly optimize against the same dataset, incremental improvements may reflect increasingly specialized adaptation rather than proportionate advances in general capability.

Research analyzing thousands of AI benchmarks has found that many benchmarks rapidly approach saturation and that benchmark ecosystems vary considerably in adoption and longevity. ([Nature](https://www.nature.com/articles/s41467-022-34591-0?utm_source=chatgpt.com))

Thus, networked communication does not merely describe progress. Its infrastructure can help **shape what researchers define as progress**.

---

# 15. Network effects change the organization of knowledge

The network model has another consequence: popular artifacts can become disproportionately influential.

A widely adopted dataset attracts more papers.

More papers make the dataset more visible.

Greater visibility encourages further use.

Similarly:

$$
\text{popular model}
\rightarrow
\text{more implementations}
\rightarrow
\text{more evaluations}
\rightarrow
\text{greater visibility}
\rightarrow
\text{more downstream research}.
$$

This creates **positive feedback loops**.

Such effects can be beneficial because communities converge on shared reference points. Researchers can compare methods more effectively.

But they can also produce **epistemic concentration**: research agendas may become organized around a relatively small number of datasets, models, tasks, benchmark suites, or platforms.

Networked scholarly communication therefore has both democratizing and centralizing tendencies.

---

# 16. The apparent paradox: decentralization and platformization

This is one of the most important characteristics of the present system.

The Internet initially suggested a highly decentralized scholarly environment:

**any researcher → publish → anyone → access.**

In practice, networked scholarship has also produced major **platform intermediaries**.

Researchers increasingly depend on platforms for:

- discovery;
- peer review;
- code hosting;
- model hosting;
- dataset distribution;
- citation indexing;
- benchmark comparison.

The resulting structure is therefore not purely decentralized.

It is better represented as:

$$
\text{distributed researchers}
\rightarrow
\text{shared platforms}
\rightarrow
\text{distributed reuse}.
$$

This creates questions about:

- governance;
- preservation;
- moderation;
- interoperability;
- ownership;
- dependency on private infrastructure;
- persistence of scholarly records.

The technical network therefore has an institutional and political economy. Borgman's broader scholarship on digital infrastructure emphasizes precisely this point: transformations in scholarship involve social, legal, economic, and policy arrangements as well as technology. ([JSTOR](https://www.jstor.org/stable/j.ctt5hhbk7?utm_source=chatgpt.com))

---

# 17. Networked communication versus open science

These concepts overlap, but they are not identical.

### Networked scholarship describes an architecture

It asks:

> How are researchers and research objects connected?

### Open science describes norms concerning accessibility and reuse

It asks:

> Who can access, inspect, reproduce, and reuse those objects?

A completely open research ecosystem would attempt to make publications, data, software, methodologies, and related research objects available for examination and reuse. UNESCO's 2021 Recommendation on Open Science explicitly includes publications, data, metadata, software, source code, methodologies, and evaluation processes within this broader conception. ([UNESCO](https://www.unesco.org/en/legal-affairs/recommendation-open-science?utm_source=chatgpt.com))

But a network can contain:

- public nodes;
- private nodes;
- proprietary models;
- restricted datasets;
- paywalled articles;
- closed reviews.

Therefore:

$$
\boxed{\text{Networked scholarship is the architecture; openness is a property of that architecture.}}
$$

---

# 18. Large-scale AI introduces a new contradiction

The rise of foundation models and large language models has intensified networked communication while simultaneously making complete reproducibility more difficult.

Large models generate extensive networks of artifacts:

$$
\text{foundation model}
\rightarrow
\begin{cases}
\text{fine-tuned models}\\
\text{datasets}\\
\text{applications}\\
\text{evaluations}\\
\text{leaderboards}\\
\text{safety studies}\\
\text{interpretability studies}\\
\text{derivative papers}
\end{cases}
$$

But reproducing the original model may require:

- enormous datasets;
- specialized accelerator clusters;
- substantial financial resources;
- proprietary infrastructure;
- undisclosed training procedures.

Hence modern AI produces an important distinction between:

**communicative openness** and **practical reproducibility**.

A model may be extensively discussed and evaluated yet remain impossible for most researchers to reproduce from first principles.

This demonstrates that access to information and access to **computational capacity** are distinct dimensions of participation in networked science.

---

# 19. AI is now entering the communication process itself

A more recent development adds another layer: AI is no longer simply the *subject* of networked scholarly communication. AI systems increasingly participate in the scholarly communication process.

They can assist with:

- literature discovery;
- semantic search;
- summarization;
- manuscript drafting;
- code generation;
- data analysis;
- review assistance;
- research synthesis.

Evidence already shows that this is affecting peer review. A 2024 ICML study analyzing reviews from several major AI conferences estimated that approximately **6.5%-16.9% of review text**, depending on the conference studied, may have been substantially modified or generated using LLMs. These are statistical corpus-level estimates rather than proof about individual reviews, but they demonstrate the emergence of AI-mediated scholarly evaluation. ([Proceedings of Machine Learning Research](https://proceedings.mlr.press/v235/liang24b.html?utm_source=chatgpt.com))

This produces another transition:

$$
\text{human-networked scholarly communication}
$$

toward

$$
\text{human-AI-networked scholarly communication}.
$$

---

# 20. From machine-readable scholarship to executable scholarship

An especially significant frontier appeared in 2026.

Research published in *Nature* described **Paper2Agent**, a system intended to transform papers and associated resources-code, datasets, methods, and workflows-into interactive AI agents capable of answering questions and executing research procedures. ([Nature](https://www.nature.com/articles/s41586-026-11044-y?utm_source=chatgpt.com))

Conceptually, this represents another major step.

### First generation

**Printed paper**

Knowledge must be read.

### Second generation

**Digital paper**

Knowledge can be searched and linked.

### Third generation

**Networked research package**

Knowledge connects to code, data, models, and evaluations.

### Emerging fourth generation

**Interactive or agentic research object**

Knowledge can potentially be **queried and executed**.

Thus, scholarly communication may move progressively from:

$$
\text{human-readable}
$$

to

$$
\text{machine-readable}
$$

to

$$
\text{machine-actionable}.
$$

That development could prove as conceptually important as the original transition from print to electronic publication.

---

# 21. The major historical stages

The emergence can therefore be summarized as a sequence rather than a single invention.

| Period | Dominant development | Result |
|---|---|---|
| Before widespread networking | Journals, proceedings, correspondence | Document-centered scholarship |
| Late 1980s-1990s | Email networks and electronic discussion | Rapid scholarly interaction |
| From 1991 | arXiv and electronic preprints | Dissemination separated from formal certification |
| 1990s-2000s | Web, digital libraries, searchable repositories | Globally discoverable scholarship |
| 2000s-2010s | Version control, open-source repositories, notebooks | Code becomes a scholarly artifact |
| 2010s | OpenReview and related systems | Review and discussion become digitally connected |
| Late 2010s | Papers with Code, model cards, datasheets | Papers become linked to methods, data, and evaluation |
| 2020s | Large model and dataset hubs | Models themselves become major communication objects |
| Mid-2020s | LLM-assisted discovery, writing, review, and research agents | AI begins mediating the scholarly network itself |

These periods overlap; they are not clean historical boundaries.

---

# 22. What actually “emerged”?

The deepest answer is that **a new unit of scholarship emerged**.

The classical unit was approximately:

$$
\boxed{\text{article}}
$$

The emerging unit is better described as:

$$
\boxed{
\text{research object}
=
\text{paper}
+
\text{data}
+
\text{code}
+
\text{model}
+
\text{documentation}
+
\text{evaluation}
+
\text{review}
+
\text{provenance}
}
$$

And the meaning and credibility of that research object depend increasingly on its relationships to other objects.

So the transformation is:

### From documents to networks

A paper is no longer necessarily sufficient by itself.

### From final products to evolving versions

Research exists across multiple temporal states.

### From reading to interaction

Researchers can execute and modify computational artifacts.

### From citation networks to artifact networks

Papers are connected through datasets, code dependencies, models, and benchmarks as well as citations.

### From publication to continuous communication

Dissemination, criticism, revision, reproduction, and reuse increasingly overlap.

### From exclusively human communication to human-machine communication

AI systems are beginning to mediate discovery, interpretation, review, and execution of scholarship.

---

# 23. Why the emergence matters epistemologically

At its deepest level, networked scholarly communication changes the relationship between a **scientific claim and its evidence**.

In traditional textual scholarship:

$$
\text{claim} \longrightarrow \text{description of evidence}.
$$

In networked computational scholarship:

$$
\text{claim}
\longrightarrow
\text{data}
\longrightarrow
\text{code}
\longrightarrow
\text{model}
\longrightarrow
\text{evaluation}
\longrightarrow
\text{reproduction}.
$$

A reader may therefore move from merely assessing an author's account of an experiment toward **interrogating the objects that produced the claim**.

This does not eliminate problems of scientific reliability. It relocates them.

Questions that once centered on:

> Is the paper persuasive?

expand into:

> Is the dataset appropriate?  
> Is the code complete?  
> Is the model version identifiable?  
> Is the benchmark valid?  
> Can the environment be reconstructed?  
> Are the links persistent?  
> Can independent researchers afford to reproduce the work?  
> Who controls the platforms on which these scholarly objects depend?

That is why the emergence of networked scholarly communication in AI should not be understood merely as faster publishing. It constitutes a more fundamental transformation in the **infrastructure, objects, temporality, evaluation mechanisms, and epistemology of scientific knowledge**.

## In one sentence

**Networked scholarly communication in artificial intelligence is the historical transition from communicating AI research primarily through discrete publications to producing, evaluating, disseminating, and reusing knowledge through interconnected digital networks of papers, people, reviews, software, datasets, models, benchmarks, and increasingly AI agents themselves.**

---

**Sources:**

- [Scholarship in the Digital Age: Information, Infrastructure, and the Internet | JSTOR](https://www.jstor.org/stable/j.ctt5hhbk7?utm_source=chatgpt.com)
- [Scholarly Skywriting and the Prepublication Continuum of Scientific Inquiry - Stevan Harnad, 1990](https://journals.sagepub.com/doi/10.1111/j.1467-9280.1990.tb00234.x?utm_source=chatgpt.com)
- [Creating a global knowledge network](https://www.cs.cornell.edu/~ginsparg/physics/blurb/pg01unesco.html?utm_source=chatgpt.com)
- [It was twenty years ago today ...](https://arxiv.org/abs/1108.2700?utm_source=chatgpt.com)
- [How do authors’ perceptions of their papers compare with co-authors’ perceptions and peer-review decisions? - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11006147/?utm_source=chatgpt.com)
- [Time to rethink the publication process in machine learning | Yoshua Bengio](https://yoshuabengio.org/en/blog/time-rethink-publication-process-machine-learning?utm_source=chatgpt.com)
- [Read "Open Science by Design: Realizing a Vision for 21st Century Research" at NAP.edu](https://www.nationalacademies.org/read/25116/chapter/2?utm_source=chatgpt.com)
- [About | OpenReview](https://openreview.net/about?utm_source=chatgpt.com)
- [OpenReview NeurIPS 2021 Summary Report | OpenReview](https://docs.openreview.net/reports/conferences/openreview-neurips-2021-summary-report?utm_source=chatgpt.com)
- [Mapping global dynamics of benchmark creation and saturation in artificial intelligence | Nature Communications](https://www.nature.com/articles/s41467-022-34591-0?utm_source=chatgpt.com)
- [About Papers With Code | Papers With Code](https://paperswithcode.com/about?utm_source=chatgpt.com)
- [Datasheets for Datasets - Microsoft Research](https://www.microsoft.com/en-us/research/publication/datasheets-for-datasets/?utm_source=chatgpt.com)
- [Model Cards for Model Reporting | Proceedings of the Conference on Fairness, Accountability, and Transparency](https://doi.org/10.1145/3287560.3287596?utm_source=chatgpt.com)
- [Hugging Face Hub documentation · Hugging Face](https://huggingface.co/docs/hub/index?utm_source=chatgpt.com)
- [Improving Reproducibility in Machine Learning Research(A Report from the NeurIPS 2019 Reproducibility Program)](https://www.jmlr.org/papers/v22/20-303.html?utm_source=chatgpt.com)
- [The cost of reproducibility in artificial intelligence - ScienceDirect](https://www.sciencedirect.com/science/article/pii/S2666389926001492?utm_source=chatgpt.com)
- [Recommendation on Open Science - Legal Affairs](https://www.unesco.org/en/legal-affairs/recommendation-open-science?utm_source=chatgpt.com)
- [Monitoring AI-Modified Content at Scale: A Case Study on the Impact of ChatGPT on AI Conference Peer Reviews](https://proceedings.mlr.press/v235/liang24b.html?utm_source=chatgpt.com)

## Prompt:
9/20/2026, 12:16:17 PM

Are there any other terms for the emergence of networked scholarly communication in artificial intelligence?

## Response:
9/20/2026, 12:16:21 PM

Yes. There is **no single universally accepted synonym**, but several terms overlap with what you are calling the **emergence of networked scholarly communication in artificial intelligence**. They differ in emphasis.

| Term | What it emphasizes | How closely it matches |
|---|---|---|
| **Networked scholarship** | Scholarship conducted through interconnected digital networks of researchers, publications, data, and tools | Very close |
| **Digital scholarly communication** | The migration of scholarly communication into digital environments | Very close, but broader and less relational |
| **Networked science** | Scientific knowledge production through interconnected researchers, institutions, data, and infrastructures | Very close |
| **Digital scholarship** | Research, publication, and scholarly practices enabled by digital technologies | Broad umbrella term |
| **Computational scholarship** | Scholarship in which computation, software, datasets, and executable methods are integral | Especially relevant to AI |
| **Open scholarship** | Open access to publications, data, software, methods, and review processes | Related, but emphasizes openness rather than networking |
| **Open science** | Transparent and accessible scientific research, including publications, data, code, and methods | Related and widely established |
| **e-Science / e-Research** | Networked, computational, data-intensive scientific research | Important historical terminology |
| **Science 2.0** | Web-enabled, collaborative, interactive forms of scientific communication | Historically used, especially in the 2000s–2010s |
| **Cyberinfrastructure-enabled scholarship** | Scholarship enabled by distributed computing, repositories, networks, and digital infrastructure | More technical/infrastructural |
| **Platform-mediated scholarly communication** | Scholarship organized through platforms such as repositories, review systems, code hosts, and model hubs | Useful for contemporary AI |
| **Platformization of science** | Increasing dependence of research communication on digital platforms | More critical/sociological |
| **Data-intensive science** | Research organized around large datasets and computational analysis | Important to AI but narrower |
| **Executable scholarship** | Research in which code and computational workflows can be directly executed | Particularly relevant to reproducibility |
| **Reproducible computational research** | Communication designed so others can reproduce computational results | Narrower methodological concept |
| **Machine-readable scholarship** | Research objects structured so computers can identify and process their relationships | Increasingly relevant to AI |
| **Machine-actionable scholarship** | Research objects that software or AI agents can not only read but act upon | Emerging terminology |
| **Scholarly knowledge infrastructure** | The interconnected systems supporting production, validation, preservation, and dissemination of knowledge | Strong institutional framing |
| **Scholarly communication ecosystem** | The entire interconnected environment of researchers, publishers, repositories, platforms, data, and software | Very useful broad term |
| **Research-object ecosystem** | Papers, datasets, software, models, workflows, and related artifacts treated as linked scholarly objects | Particularly suitable for contemporary AI |
| **Scholarly knowledge graph** | Formal representation of relationships among papers, authors, datasets, models, concepts, and citations | More technical and specific |

### The most useful terms for AI

If your subject is specifically the historical change in **AI and machine learning**, I would regard the following as the strongest alternatives:

**1. Networked scholarship in AI**  
Probably the closest concise substitute. It encompasses both scholarly communication and collaborative knowledge production.

**2. Digital scholarly communication in AI**  
Useful when emphasizing the historical transition from print and conventional publication toward digital repositories, preprints, online review, and digital research artifacts.

**3. Computational scholarly communication**  
Especially useful when the argument concerns the distinctive character of AI scholarship: papers are linked to code, datasets, models, benchmarks, and executable workflows.

**4. Networked computational scholarship**  
This is particularly precise, although less standardized. It combines the two essential characteristics: **network connectivity** and **computational research objects**.

**5. Platform-mediated scholarly communication in AI**  
Useful if you are examining the role of arXiv, OpenReview, GitHub, model hubs, benchmark platforms, and similar infrastructures.

**6. AI scholarly communication ecosystem**  
A good systems-level term when discussing the interaction among authors, conferences, repositories, datasets, models, code, benchmarks, and institutions.

### Some terms are related but not interchangeable

For example, **open science** and **networked scholarly communication** should not be treated as exact synonyms.

A networked system can contain closed or proprietary components:

$$
\text{networked} \not\Rightarrow \text{open}.
$$

Likewise, open access to a paper does not necessarily mean that its code, training data, model weights, or review history are available:

$$
\text{open access} \not\Rightarrow \text{fully networked research object}.
$$

Similarly, **digital scholarship** is broader than networked scholarly communication. A PDF journal article is digital, but it may still reproduce the traditional document-centered publication model. Networked scholarship implies that the paper participates in a system of relationships with other scholarly objects.

### A useful conceptual hierarchy

You could organize the terminology as follows:

$$
\textbf{Digital Scholarship}
$$

$$
\downarrow
$$

$$
\textbf{Networked Scholarship}
$$

$$
\downarrow
$$

$$
\textbf{Networked Computational Scholarship}
$$

$$
\downarrow
$$

$$
\textbf{AI Research Ecosystem}
$$

where the final level includes relationships such as:

$$
\text{paper}
\leftrightarrow
\text{code}
\leftrightarrow
\text{dataset}
\leftrightarrow
\text{model}
\leftrightarrow
\text{benchmark}
\leftrightarrow
\text{review}
\leftrightarrow
\text{discussion}.
$$

If the objective is to name the phenomenon **precisely in an academic paper**, **“the emergence of networked computational scholarship in artificial intelligence”** is particularly effective. It conveys more than simple digitization: it captures the emergence of a scholarly system in which publications and computational artifacts form an interconnected research network.

## Prompt:
9/20/2026, 12:19:45 PM

Why is it known as the emergence of networked scholarly communication in artificial intelligence?

## Response:
9/20/2026, 12:19:50 PM

It is called the **“emergence of networked scholarly communication in artificial intelligence”** because the phrase describes a historical transition in how AI research is created, evaluated, circulated, and reused. Each part of the expression identifies a different aspect of that transition.

### “Emergence”

The word **emergence** indicates that this system developed gradually rather than appearing through a single invention or event. AI scholarship evolved from conventional journals and conference proceedings toward a more interconnected digital environment.

The development occurred through several overlapping changes:

- electronic communication among researchers;
- online preprint repositories such as arXiv;
- digital conference-management and peer-review systems;
- public code repositories;
- shared datasets and benchmarks;
- model repositories;
- online discussion and collaboration;
- machine-readable links among research artifacts.

Thus, “emergence” refers to the historical formation of a new scholarly communication structure.

### “Networked”

It is **networked** because research objects and research participants are increasingly connected to one another.

A conventional publication model can be represented approximately as:

$$
\text{Author} \rightarrow \text{Publisher} \rightarrow \text{Article} \rightarrow \text{Reader}
$$

The contemporary AI research environment is closer to:

$$
\text{Researchers}
\leftrightarrow
\text{Papers}
\leftrightarrow
\text{Code}
\leftrightarrow
\text{Datasets}
\leftrightarrow
\text{Models}
\leftrightarrow
\text{Benchmarks}
\leftrightarrow
\text{Reviews}
$$

The word **networked** therefore has a stronger meaning than simply “online.” A PDF placed on a website is digital, but it is not necessarily highly networked. Networked scholarship involves explicit relationships among many research objects.

For example, an AI paper may link to a code repository. The repository may link to a dataset. The dataset may be used to train a model. The model may appear on a benchmark. Other papers may evaluate or modify that model. All of these relationships form a scholarly network.

### “Scholarly”

It is called **scholarly** because the network concerns the production and validation of research knowledge.

The network is not simply social communication among AI enthusiasts. It performs recognized academic functions such as:

- reporting research;
- documenting methods;
- evaluating claims;
- peer reviewing work;
- reproducing experiments;
- assigning scholarly credit;
- citing previous research;
- preserving research outputs;
- enabling later researchers to build upon earlier work.

In other words, the network is part of the institutional process through which scientific knowledge is produced and evaluated.

### “Communication”

The term **communication** is important because science depends on more than making discoveries. Discoveries must be communicated so that other researchers can inspect, evaluate, reproduce, criticize, and extend them.

Historically, much of this communication was concentrated in the scholarly article.

In AI, however, communication increasingly includes much more than prose:

$$
\text{scientific communication}
=
\text{text}
+
\text{data}
+
\text{software}
+
\text{models}
+
\text{evaluation}
+
\text{documentation}.
$$

A source-code repository, for example, may communicate methodological details that are not completely specified in a paper. A dataset communicates choices about categories, examples, and measurement. A model checkpoint can embody the outcome of a computational experiment.

Thus, the meaning of “scholarly communication” has expanded from **communicating descriptions of research** toward **communicating research artifacts themselves**.

### “In artificial intelligence”

The phrase specifies AI because these developments are particularly pronounced in AI and machine learning.

AI research is unusually dependent on computational artifacts. A claim about the performance of a machine-learning system may depend on:

- training data;
- preprocessing;
- source code;
- model architecture;
- hyperparameters;
- software libraries;
- trained weights;
- evaluation datasets;
- benchmark metrics.

Consequently, the paper alone may not contain everything another researcher needs to understand or reproduce the result.

This makes AI particularly suitable for a networked scholarly system in which these artifacts are linked together.

### Why the complete phrase is useful

Taken together, the phrase describes a movement from **document-centered scholarship** toward **network-centered scholarship**.

The older model treats the article as the principal endpoint:

$$
\boxed{\text{Research} \rightarrow \text{Paper}}
$$

The networked model treats the paper as one node in a larger system:

$$
\boxed{
\text{Research}
\rightarrow
\{
\text{paper, data, code, model, reviews, benchmarks, documentation}
\}
}
$$

Those objects then connect with other research objects.

The term therefore emphasizes that the important historical development is **not simply the digitization of academic publishing**. It is the emergence of an interconnected infrastructure in which scholarly knowledge circulates through relationships among people, publications, software, data, models, and evaluation systems.

One qualification is important: **“the emergence of networked scholarly communication in artificial intelligence” is better understood as a descriptive scholarly phrase than as the universally established name of a single historical movement**. Related literature may instead use terms such as *networked scholarship*, *digital scholarly communication*, *computational scholarship*, *open science*, *e-science*, or *scholarly communication ecosystems*. The longer phrase is useful because it brings these related developments together under one conceptual description.

## Prompt:
9/20/2026, 12:21:26 PM

What is the history of the emergence of networked scholarly communication in artificial intelligence?

## Response:
9/20/2026, 12:21:30 PM

The history is best understood as a sequence of overlapping transitions: electronic communication, preprints, web-based publishing, code and data sharing, open peer review, benchmark platforms, model hubs, and finally AI-mediated scholarly systems. I will trace those stages chronologically and distinguish developments inherited from broader digital science from those that became distinctive in AI.

# History of the Emergence of Networked Scholarly Communication in Artificial Intelligence

The history of **networked scholarly communication in artificial intelligence** is not the history of a single technology or institution. It is the gradual transformation of AI scholarship from a system centered on **printed papers, conference proceedings, and relatively discrete publications** into one based on interconnected digital objects: preprints, papers, reviews, code, datasets, models, benchmarks, repositories, and increasingly AI-mediated research tools.

A useful way to understand the history is as a sequence of overlapping stages:

$$
\text{print scholarship}
\rightarrow
\text{electronic communication}
\rightarrow
\text{online publication}
\rightarrow
\text{preprint networks}
\rightarrow
\text{artifact-centered scholarship}
\rightarrow
\text{platform ecosystems}
\rightarrow
\text{AI-mediated scholarship}.
$$

Importantly, **“the emergence of networked scholarly communication in AI” is a descriptive historical framework rather than the official name of a single movement**. Its history brings together developments that are sometimes discussed separately under *electronic publishing*, *open access*, *networked scholarship*, *open science*, *computational reproducibility*, and *research infrastructure*.

---

## 1. Before networking: AI scholarship as conferences, journals, and technical reports

From the beginnings of AI in the 1950s through roughly the 1980s, scholarly communication followed conventional scientific and computer-science practices.

Researchers communicated through:

- journal articles;
- books;
- technical reports from universities and laboratories;
- professional correspondence;
- workshops;
- conferences;
- printed conference proceedings.

Conferences became especially important in AI. The first **International Joint Conference on Artificial Intelligence (IJCAI)** was held in Washington, D.C., in May 1969, establishing an international forum for presenting AI research. ([IJCAI](https://www.ijcai.org/node/46?utm_source=chatgpt.com))

The organization that became AAAI was founded in 1979, and the first AAAI national AI conference was held at Stanford University in August 1980. ([AAAI](https://aaai.org/about-aaai/?utm_source=chatgpt.com))

The conference now known as **NeurIPS** followed in 1987. ([NeurIPS](https://neurips.cc/About?utm_source=chatgpt.com))

These institutions created scholarly networks in the *social* sense-researchers knew one another, cited one another, attended meetings, and exchanged technical reports-but the communication infrastructure remained predominantly document-centered:

$$
\text{research}
\rightarrow
\text{paper}
\rightarrow
\text{conference/journal}
\rightarrow
\text{reader}.
$$

The network existed primarily among **people and institutions**, not yet among digitally interconnected research artifacts.

---

## 2. The 1980s and early 1990s: electronic communication changes the conceptual model

The growth of academic computer networks fundamentally changed what scholars could imagine scholarly communication becoming.

E-mail, FTP servers, electronic bulletin systems, and eventually the World Wide Web allowed researchers to circulate materials directly rather than relying entirely on publishers and postal distribution.

An important conceptual statement appeared in **1990**, when Stevan Harnad published *Scholarly Skywriting and the Prepublication Continuum of Scientific Inquiry*. Harnad argued that electronic networks could change scholarly communication from a sequence of discrete publication events into a more continuous process of intellectual exchange. ([Sage Journals](https://journals.sagepub.com/doi/10.1111/j.1467-9280.1990.tb00234.x?utm_source=chatgpt.com))

This introduced an important distinction.

Traditional scholarship tended toward:

$$
\text{private research}
\rightarrow
\text{submission}
\rightarrow
\text{review}
\rightarrow
\text{publication}.
$$

Electronic networking made something closer to this conceivable:

$$
\text{draft}
\leftrightarrow
\text{discussion}
\leftrightarrow
\text{revision}
\leftrightarrow
\text{formal publication}
\leftrightarrow
\text{later commentary}.
$$

The scholarly work was beginning to look less like a fixed object and more like part of a **communication continuum**.

---

## 3. 1991: arXiv demonstrates the preprint-network model

A decisive technological milestone came in **1991**, when Paul Ginsparg established the electronic preprint repository that became **arXiv**.

It began in physics rather than AI, but its organizational principle proved extremely important for computer science and later machine learning: researchers could deposit papers in a common electronic repository, and other researchers could immediately retrieve them.

The underlying innovation was not merely electronic storage. It separated two scholarly functions that traditional publication had largely combined:

$$
\boxed{\text{dissemination}}
\qquad\text{and}\qquad
\boxed{\text{certification}}.
$$

A manuscript could now circulate **before** formal peer review or publication.

That meant:

$$
\text{research}
\rightarrow
\text{preprint}
\rightarrow
\text{community access}
\rightarrow
\text{formal peer review later}.
$$

This is one of the foundations of contemporary AI scholarship.

---

## 4. 1993: AI develops an early web-native journal

One of the most significant specifically AI-related developments occurred in **1993** with the creation of the **Journal of Artificial Intelligence Research (JAIR)**.

JAIR's founders explicitly regarded it as an experiment in electronic publishing for the AI community. Its first manuscripts were submitted in May 1993, just as the World Wide Web was beginning to become widely accessible. ([JAIR](https://www.jair.org/public/resources/jairfive.pdf?utm_source=chatgpt.com))

The historical account by Steven Minton and Michael Wellman is particularly revealing. They explain that AI researchers had already been placing papers on FTP servers, and that this practice helped generate the idea of creating a systematic Internet-distributed scholarly journal. JAIR initially used FTP and Gopher before the Web became its principal distribution mechanism. ([JAIR](https://jair.org/public/resources/jairfive.pdf?utm_source=chatgpt.com))

This was historically important because JAIR demonstrated that the Internet could support not merely informal dissemination but also:

- editorial control;
- peer review;
- archival publication;
- rapid distribution;
- free access.

The distinction between a journal and a networked information service was beginning to weaken.

---

# 5. 1998: computer science acquires a common research repository

Another major development came in **September 1998** with the establishment of the **Computing Research Repository (CoRR)**.

CoRR was created through cooperation among ACM, the Los Alamos e-print archive, and the Networked Computer Science Technical Reference Library. Its explicit objectives included rapid dissemination, archiving, browsing, searching, and notification of new computer-science research. ([arXiv](https://arxiv.org/abs/cs/9812020?utm_source=chatgpt.com))

The historical problem was fragmentation. Computer scientists had already begun placing papers on personal websites, departmental servers, and FTP sites, but those materials were scattered across the Internet.

CoRR introduced aggregation:

$$
\text{many isolated websites}
\rightarrow
\boxed{\text{shared searchable repository}}.
$$

This is a crucial step toward *networked* scholarly communication because a common repository provides persistent identifiers, categories, searchability, notification, and aggregation.

AI and machine learning would eventually become among the computer-science communities most strongly associated with preprint culture.

---

## 6. 2000: JMLR strengthens open, web-based machine-learning publishing

The year **2000** brought another important milestone: the founding of the **Journal of Machine Learning Research (JMLR)**.

Its stated goal was to establish a machine-learning journal whose contents would be freely available to the research community through the Web. Its history explicitly identifies JAIR as an inspiration. ([Journal of Machine Learning Research](https://www.jmlr.org/history.html?utm_source=chatgpt.com))

JMLR is important historically because it demonstrated that a prestigious scholarly venue could combine:

$$
\text{peer review}
+
\text{rapid electronic publication}
+
\text{free online access}
+
\text{community governance}.
$$

The journal's creation was also connected to dissatisfaction within the machine-learning community with restrictive and expensive conventional publishing arrangements. JMLR emphasized immediate and broad dissemination instead. ([Journal of Machine Learning Research](https://jmlr.org/history.html?utm_source=chatgpt.com))

Thus, by approximately 2000, AI and machine learning already possessed several elements of the later networked system:

- electronic journals;
- open online papers;
- electronic archives;
- preprints;
- searchable repositories.

But scholarship was still primarily **paper-centered**.

The next transformation would be more fundamental.

---

# 7. The 2000s: from electronic papers to digital research infrastructure

During the 2000s, scholarly communication increasingly became embedded in broader digital infrastructure.

Research activities moved onto systems supporting:

- electronic submission;
- online reviewing;
- digital libraries;
- citation databases;
- personal academic websites;
- institutional repositories;
- mailing lists;
- collaborative software development.

An important distinction appeared during this period:

### Electronic publishing

$$
\text{paper} \rightarrow \text{digital paper}
$$

versus:

### Networked scholarship

$$
\text{paper}
\leftrightarrow
\text{other papers}
\leftrightarrow
\text{authors}
\leftrightarrow
\text{software}
\leftrightarrow
\text{data}.
$$

Merely converting printed articles into PDFs was not enough to create networked scholarship. Networking became significant when digital scholarly objects could be **linked, searched, versioned, reused, and computationally processed**.

---

# 8. The 2010s: machine learning makes preprints central

The rapid expansion of machine learning and deep learning during the 2010s greatly accelerated these developments.

The traditional publication cycle was often too slow relative to the pace of research. Researchers increasingly posted manuscripts to arXiv before conference review or formal publication.

By **2017**, one study found that arXiv adoption had risen dramatically across computer science: about 23% of papers from the selective computer-science conferences examined had arXiv versions, compared with about 1% ten years earlier. The prevalence was particularly high in machine learning and theoretical computer science, where the study found that more than 60% of published papers appeared on arXiv. ([arXiv](https://arxiv.org/abs/1710.05225?utm_source=chatgpt.com))

This altered the temporal structure of scientific communication.

Instead of:

$$
\text{research}
\rightarrow
\text{review}
\rightarrow
\text{publication}
\rightarrow
\text{community awareness},
$$

machine learning increasingly operated as:

$$
\text{research}
\rightarrow
\text{preprint}
\rightarrow
\text{community awareness}
\rightarrow
\text{review}
\rightarrow
\text{revisions}
\rightarrow
\text{formal publication}.
$$

Scientific priority, discussion, and dissemination increasingly occurred **before formal publication**.

---

# 9. The 2010s: code becomes part of the scholarly record

Another major change was the growing expectation that AI papers would be accompanied by software.

This was especially important because machine-learning results depend on implementation details that cannot always be adequately specified in conventional prose.

A contemporary experimental result can depend upon:

$$
R=f(D,C,H,S,E)
$$

where:

- $D$ = data,
- $C$ = code,
- $H$ = hyperparameters,
- $S$ = software environment,
- $E$ = evaluation procedure.

Consequently, communicating only the paper increasingly became insufficient.

Code-hosting and version-control systems made it possible to associate a publication with:

- source code;
- version history;
- documentation;
- bug reports;
- releases;
- community modifications.

The scholarly object therefore expanded from:

$$
\boxed{\text{paper}}
$$

to something more like:

$$
\boxed{\text{paper}+\text{code}+\text{data}+\text{environment}}.
$$

This is one of the major reasons networked scholarly communication became particularly important in AI.

---

# 10. 2013-2017: peer review itself becomes networked

Another major transformation involved **peer review**.

OpenReview traces its origins to work presented at the **ICML 2013 Peer Review Workshop**. The platform was designed around concepts including open peer review, open publishing, open access, and continuing discussion. ([OpenReview](https://openreview.net/about?utm_source=chatgpt.com))

The **International Conference on Learning Representations (ICLR)** became especially important in demonstrating this model. For ICLR 2017, submissions were hosted on OpenReview; reviews were publicly visible, authors could revise their papers and respond, and members of the community could participate in discussion. ([ICLR](https://iclr.cc/archive/www/doku.php%3Fid%3Diclr2017%3Acallforpapers.html?utm_source=chatgpt.com))

This changed the scholarly object again.

Instead of preserving only:

$$
\text{final paper},
$$

the system could preserve:

$$
\text{submission}
+
\text{reviews}
+
\text{author responses}
+
\text{revisions}
+
\text{decision}.
$$

Peer review ceased to be entirely invisible infrastructure and could become part of the **network surrounding the publication**.

---

# 11. Late 2010s: reproducibility becomes institutionalized

By the late 2010s, concerns about reproducibility were producing formal changes in machine-learning publishing.

In **2019**, NeurIPS introduced a reproducibility program combining:

- a reproducibility checklist;
- a code-submission policy;
- a community reproducibility challenge. ([NeurIPS](https://neurips.cc/Conferences/2019/CallForPapers?utm_source=chatgpt.com))

This development matters historically because it signals a change in the definition of adequate scholarly communication.

Previously:

> A paper should explain the research.

Increasingly:

> A paper should provide enough linked evidence and computational material for others to examine or reproduce the research.

The communication system was therefore becoming an **evidence network**.

---

# 12. Late 2010s: models, datasets, and benchmarks become scholarly objects

At approximately the same time, the scholarly network expanded beyond papers and code.

Researchers increasingly treated:

- datasets;
- benchmark suites;
- trained models;
- checkpoints;
- evaluation tables;
- documentation

as independently significant scholarly objects.

The **model card** framework published in 2019, for example, proposed standardized documentation accompanying trained machine-learning models, including information about intended uses, evaluation, limitations, and other characteristics. ([DOI](https://doi.org/10.1145/3287560.3287596?utm_source=chatgpt.com))

This represented another conceptual transition:

$$
\text{scientific knowledge}
\neq
\text{paper alone}.
$$

Instead:

$$
\text{scientific knowledge}
=
\text{paper}
+
\text{data}
+
\text{software}
+
\text{model}
+
\text{evaluation}
+
\text{documentation}.
$$

Benchmarking further connected papers to one another. Two papers might not merely *cite* one another; they could evaluate different systems on the **same dataset using the same metric**.

The resulting network had new kinds of edges:

$$
\text{paper} \xrightarrow{\text{cites}} \text{paper},
$$

but also:

$$
\text{model} \xrightarrow{\text{evaluated on}} \text{benchmark},
$$

$$
\text{model} \xrightarrow{\text{trained on}} \text{dataset}.
$$

This is considerably richer than a traditional citation network.

---

# 13. Around 2020 onward: the rise of model hubs

The emergence of large pretrained models produced yet another form of scholarly infrastructure: **model repositories or model hubs**.

Hugging Face describes the early Hub as arising from the idea that sharing machine-learning models should become as straightforward as sharing software. In late **2020**, the first version of its dedicated `huggingface_hub` library appeared as part of an effort to create common infrastructure for accessing and sharing models and datasets. ([GitHub](https://github.com/huggingface/blog/blob/main/huggingface-hub-v1.md?utm_source=chatgpt.com))

The modern structure illustrates mature networked scholarship particularly clearly.

A paper can be connected programmatically to:

- models;
- datasets;
- applications;
- documentation;
- related papers.

Hugging Face's current paper pages explicitly associate papers with related models, datasets, and applications, while model cards can identify datasets and paper relationships through structured metadata. ([Hugging Face](https://huggingface.co/docs/hub/paper-pages?utm_source=chatgpt.com))

The scholarly network now resembles:

$$
\begin{array}{ccccc}
&&\text{Paper}&&\\
&\swarrow&&\searrow&\\
\text{Dataset}&&&&\text{Code}\\
&\searrow&&\swarrow&\\
&&\text{Model}&&\\
&\swarrow&&\searrow&\\
\text{Benchmark}&&&&\text{Application}
\end{array}
$$

The **paper remains important**, but it is no longer necessarily the sole center of scholarly activity.

---

# 14. The 2020s: the “research object” becomes the real unit of communication

By the 2020s, it became increasingly useful to distinguish between the traditional **publication** and the broader **research object**.

A modern AI research object may be represented as:

$$
\mathcal{R}
=
(P,D,C,M,B,R,V)
$$

where:

- $P$ = publication,
- $D$ = dataset,
- $C$ = code,
- $M$ = model,
- $B$ = benchmarks,
- $R$ = peer-review record,
- $V$ = version history.

The important historical change is therefore not simply:

> “AI papers moved onto the Internet.”

It is:

> **The components of AI research became individually addressable digital objects and were increasingly connected to one another.**

That is why the word **networked** is appropriate.

---

# 15. 2023-2026: AI begins participating in scholarly communication itself

The most recent phase introduces a qualitatively different development.

AI is no longer merely the **subject matter** communicated through the scholarly network. AI systems increasingly become tools operating *within* that communication network.

They can assist with:

- literature retrieval;
- semantic search;
- summarization;
- manuscript preparation;
- code generation;
- data analysis;
- literature synthesis;
- peer-review assistance;
- interaction with research repositories.

This creates the possibility of:

$$
\text{human-to-human scholarly communication}
$$

becoming:

$$
\text{human}
\leftrightarrow
\text{AI}
\leftrightarrow
\text{scholarly network}
\leftrightarrow
\text{AI}
\leftrightarrow
\text{human}.
$$

A particularly recent example appeared on **September 16, 2026**, when *Nature* published work on **Paper2Agent**, which converts papers and their associated code, datasets, and workflows into interactive AI agents. The authors describe this as transforming research outputs from passive documents into systems capable of answering questions and executing methods. ([Nature](https://www.nature.com/articles/s41586-026-11044-y?utm_source=chatgpt.com))

This is still an emerging research direction rather than an established scholarly norm, but historically it extends the same trajectory:

$$
\text{printed paper}
\rightarrow
\text{digital paper}
\rightarrow
\text{linked paper}
\rightarrow
\text{executable research object}
\rightarrow
\text{interactive research object}.
$$

---

# 16. The complete historical trajectory

The history can therefore be condensed into the following chronology:

| Period | Major development | Historical significance |
|---|---|---|
| 1950s-1980s | Journals, technical reports, IJCAI, AAAI, NeurIPS | Establishes institutional AI scholarly communication |
| Late 1980s-early 1990s | E-mail, FTP, electronic networks | Enables direct electronic scholarly exchange |
| 1990 | Harnad's “scholarly skywriting” | Articulates scholarship as continuous networked communication |
| 1991 | arXiv precursor begins | Separates rapid dissemination from formal publication |
| 1993 | JAIR | Early AI-specific web-distributed scholarly journal |
| 1998 | CoRR | Provides common electronic repository infrastructure for computer science |
| 2000 | JMLR | Establishes free Web-based publishing as a major machine-learning model |
| 2000s | Digital libraries and software repositories | Extends scholarly communication beyond publishers |
| 2010s | Rapid adoption of arXiv in ML | Preprints become central to dissemination |
| 2013-2017 | OpenReview and ICLR | Review, rebuttal, revision, and discussion become networked |
| Late 2010s | Code/data sharing and reproducibility requirements | Computational artifacts become part of scientific evidence |
| Late 2010s-2020s | Model cards, benchmarks, artifact platforms | Models and datasets become distinct scholarly objects |
| 2020s | Model hubs | Papers, models, datasets, applications, and metadata become explicitly interconnected |
| Mid-2020s | AI research assistants and paper agents | AI begins mediating and executing scholarly communication |

## The central historical transformation

The deepest change can be stated very simply.

### Earlier scholarly communication

$$
\boxed{\text{The publication communicated the research.}}
$$

### Emerging networked scholarly communication

$$
\boxed{\text{The publication is one node in a network that communicates the research.}}
$$

That network may contain the manuscript, previous versions, citations, peer reviews, author responses, source code, datasets, trained models, evaluation results, benchmark relationships, documentation, subsequent reproductions, and derivative models.

The **history of networked scholarly communication in AI** is therefore the history of the gradual displacement of the **self-contained scholarly document** by an **interconnected computational research ecosystem**. The process began well before modern machine learning-with electronic scholarly communication and preprint archives-but AI intensified it because computational results depend unusually heavily on reusable software, data, models, and evaluation infrastructures. By the 2020s, those connections had become sufficiently important that the scholarly record in AI could no longer be adequately understood as a collection of papers alone.

---

**Sources:**

- [Proceedings of the First International Joint Conference on Artificial Intelligence | IJCAI](https://www.ijcai.org/node/46?utm_source=chatgpt.com)
- [About AAAI - AAAI](https://aaai.org/about-aaai/?utm_source=chatgpt.com)
- [About the Conference](https://neurips.cc/About?utm_source=chatgpt.com)
- [Scholarly Skywriting and the Prepublication Continuum of Scientific Inquiry - Stevan Harnad, 1990](https://journals.sagepub.com/doi/10.1111/j.1467-9280.1990.tb00234.x?utm_source=chatgpt.com)
- [JAIR at Five](https://www.jair.org/public/resources/jairfive.pdf?utm_source=chatgpt.com)
- [The Computing Research Repository: Promoting the Rapid Dissemination and Archiving of Computer Science Research](https://arxiv.org/abs/cs/9812020?utm_source=chatgpt.com)
- [Journal of Machine Learning Research](https://www.jmlr.org/history.html?utm_source=chatgpt.com)
- [About | OpenReview](https://openreview.net/about?utm_source=chatgpt.com)
- [Conference Track - Call For Papers -](https://iclr.cc/archive/www/doku.php%3Fid%3Diclr2017%3Acallforpapers.html?utm_source=chatgpt.com)
- [Model Cards for Model Reporting | Proceedings of the Conference on Fairness, Accountability, and Transparency](https://doi.org/10.1145/3287560.3287596?utm_source=chatgpt.com)
- [blog/huggingface-hub-v1.md at main · huggingface/blog · GitHub](https://github.com/huggingface/blog/blob/main/huggingface-hub-v1.md?utm_source=chatgpt.com)
- [Paper Pages · Hugging Face](https://huggingface.co/docs/hub/paper-pages?utm_source=chatgpt.com)
- [Reimagining research papers as interactive and reliable AI agents | Nature](https://www.nature.com/articles/s41586-026-11044-y?utm_source=chatgpt.com)

## Prompt:
9/20/2026, 12:25:44 PM

Could you please provide a timeline of the history of the emergence of networked scholarly communication in artificial intelligence?

## Response:
9/20/2026, 12:25:49 PM

I’ll organize the history around the major infrastructural shifts—from early electronic communication and preprints to open review, code/data repositories, benchmark ecosystems, model hubs, and AI-mediated scholarship. I’ll also separate milestones that originated outside AI from those that became distinctive within AI and machine learning.

# Timeline: The Emergence of Networked Scholarly Communication in Artificial Intelligence

The history is best understood as a **progressive transformation of the unit of scholarly communication**:

$$
\text{conference paper}
\rightarrow
\text{electronic paper}
\rightarrow
\text{preprint}
\rightarrow
\text{paper + code + data}
\rightarrow
\text{paper + model + benchmark + review}
\rightarrow
\text{interconnected research object}
\rightarrow
\text{AI-interactive research object}.
$$

The phrase **“networked scholarly communication in artificial intelligence” is a descriptive framework**, not the formal name of a single historical movement. The timeline below reconstructs the developments that collectively produced it.

| Date / period | Development | Why it matters for networked AI scholarship |
|---|---|---|
| **1969** | **First IJCAI conference** in Washington, D.C. | Establishes one of the principal international forums for communicating AI research. At this stage, the network is primarily a network of **researchers, institutions, papers, and conferences**, rather than digital artifacts. ([IJCAI](https://www.ijcai.org/node/46?utm_source=chatgpt.com)) |
| **1979-1980** | **AAAI founded in 1979; first AAAI conference in 1980** | Strengthens the institutional scholarly network of AI. Conference proceedings become an important archival mechanism for AI research. ([AAAI](https://aaai.org/about-aaai/?utm_source=chatgpt.com)) |
| **1987** | **Neural Information Processing Systems conference founded**, now NeurIPS | Creates what would become a central research venue for machine learning and computational AI, later playing a significant role in reproducibility, code sharing, and research-artifact policies. ([NeurIPS](https://neurips.cc/About?utm_source=chatgpt.com)) |
| **Late 1980s-early 1990s** | **E-mail, FTP, and academic computer networks expand** | Researchers increasingly circulate manuscripts and technical materials electronically. Scholarly communication begins escaping the limitations of physical distribution. |
| **1990** | Stevan Harnad publishes **“Scholarly Skywriting and the Prepublication Continuum of Scientific Inquiry”** | Provides an influential conceptual model for networked scholarship: scientific communication can be a continuum from preprints through formal publication, revisions, commentary, and replies rather than a sequence of isolated printed products. ([Sage Journals](https://journals.sagepub.com/doi/10.1111/j.1467-9280.1990.tb00234.x?utm_source=chatgpt.com)) |
| **August 14, 1991** | Electronic preprint archive that becomes **arXiv** begins operation | Demonstrates that manuscripts can be disseminated globally before conventional journal publication. This starts separating **dissemination** from **formal certification through peer review**. ([arXiv](https://arxiv.org/abs/1108.2700?utm_source=chatgpt.com)) |
| **1993** | **Journal of Artificial Intelligence Research (JAIR)** established | One of the earliest electronic scientific journals and an important specifically AI-oriented milestone. JAIR emerged partly from AI researchers already sharing papers by FTP; it initially distributed articles through FTP and Gopher before adopting the Web. ([JAIR](https://jair.org/public/resources/jairfive.pdf?utm_source=chatgpt.com)) |
| **September 1998** | **Computing Research Repository (CoRR)** created | Provides a common electronic archive for computer-science research, addressing the fragmentation of papers distributed across personal and institutional sites. CoRR becomes part of the infrastructure through which AI and ML preprint culture develops. ([arXiv](https://arxiv.org/abs/cs/9812020?utm_source=chatgpt.com)) |
| **2000** | **Journal of Machine Learning Research (JMLR)** founded | Establishes a major machine-learning journal designed around free Web access, rapid electronic publication, and community governance. It demonstrates that rigorous peer review and open electronic dissemination can coexist. ([Journal of Machine Learning Research](https://www.jmlr.org/history.html?utm_source=chatgpt.com)) |
| **2000s** | **Digital libraries, version control, software repositories, online conference systems, and searchable citation databases expand** | The scholarly system begins moving beyond merely putting PDFs online. Research products become searchable, linkable, versionable, and reusable across multiple digital services. |
| **Late 2000s-2010s** | **Research code increasingly accompanies AI papers** | AI scholarship becomes increasingly dependent on software implementations. A paper no longer necessarily contains everything needed to reproduce the scientific result; repositories, dependencies, scripts, and computational environments become part of communication. |
| **2013** | Intellectual origins of **OpenReview** presented at an ICML peer-review workshop | Extends networking to the *evaluation process itself*. OpenReview was designed around open reviewing, publishing, access, and discussion rather than treating peer review merely as private correspondence. ([OpenReview](https://openreview.net/about?utm_source=chatgpt.com)) |
| **2010s** | **arXiv becomes deeply embedded in machine-learning communication** | Prepublication dissemination becomes increasingly normal in ML. A 2017 study found that more than 60% of published machine-learning papers in the conferences it examined had arXiv versions, compared with much lower adoption in many other computer-science fields. ([arXiv](https://arxiv.org/abs/1710.05225?utm_source=chatgpt.com)) |
| **2017** | **ICLR uses OpenReview for its conference track** | A particularly clear example of networked scholarly evaluation: submissions were hosted online, authors could revise them and respond to comments, community members could comment, and reviews and discussions were publicly visible. ([ICLR](https://iclr.cc/archive/www/doku.php%3Fid%3Diclr2017%3Acallforpapers.html?utm_source=chatgpt.com)) |
| **2017-2018** | **Benchmark-centered AI research expands rapidly** | Shared datasets, tasks, and metrics increasingly connect papers to one another independently of conventional citations. Research can now be related through common experimental objects: *model A and model B were both tested on dataset X using metric Y*. A later large-scale study found especially rapid benchmark growth around 2017-2018. ([Nature](https://www.nature.com/articles/s41467-022-34591-0?utm_source=chatgpt.com)) |
| **March 2018** | **“Datasheets for Datasets”** proposed | Treats datasets as scholarly objects requiring their own documentation of motivation, composition, collection, uses, and limitations. This helps move scholarly communication beyond the paper itself. ([arXiv](https://arxiv.org/abs/1803.09010?utm_source=chatgpt.com)) |
| **July 2018** | **Papers with Code launched** | Creates a particularly explicit form of networked AI scholarship by systematically linking machine-learning **papers to source code**, and eventually to datasets, tasks, methods, and evaluation tables. ([Medium](https://medium.com/paperswithcode/papers-with-code-is-joining-facebook-ai-90b51055f694?utm_source=chatgpt.com)) |
| **October 2018-2019** | **Model Cards** proposed and subsequently formally published | Extends scholarly documentation to trained machine-learning models. Models increasingly become identifiable research objects with information about intended use, evaluation, performance, and limitations. ([arXiv](https://arxiv.org/abs/1810.03993?utm_source=chatgpt.com)) |
| **2019** | **NeurIPS introduces a formal reproducibility program** | The conference introduces a reproducibility checklist, a code-submission policy, and a reproducibility challenge. This institutionalizes the idea that adequate AI communication may require more than a paper-it may require code, data, and sufficient experimental documentation. ([NeurIPS](https://neurips.cc/Conferences/2019/CallForPapers?utm_source=chatgpt.com)) |
| **2020** | NeurIPS further integrates **code and data submission practices** | Recommendations increasingly encompass dependencies, training code, evaluation code, pretrained models, persistent dataset repositories, and metadata. Computational artifacts become increasingly integrated with conventional publication. ([NeurIPS](https://neurips.cc/Conferences/2020/PaperInformation/CodeSubmissionPolicy?utm_source=chatgpt.com)) |
| **Late 2020-2021** | **Hugging Face Hub infrastructure develops rapidly around model sharing** | The dedicated `huggingface_hub` library appeared in late 2020 as infrastructure for accessing and sharing models and datasets. Model repositories subsequently gained versioning and connections to datasets, applications, papers, and community activity. ([Hugging Face](https://huggingface.co/blog/huggingface-hub-v1?utm_source=chatgpt.com)) |
| **Early 2020s** | **Model hubs, dataset hubs, benchmark systems, and interactive demonstrations converge** | The scholarly unit increasingly resembles a **research-object ecosystem**: a paper may point to a model repository; the model references training datasets; datasets have documentation; evaluations link the model to benchmarks; and interactive demonstrations expose the model to users. ([Hugging Face](https://huggingface.co/?utm_source=chatgpt.com)) |
| **2020s** | **Reproducibility and responsible-research checklists become normalized** | Contemporary NeurIPS guidance, for example, asks authors about reproducibility, code and data availability, training details, model access, and experimental resources. This indicates how artifact-level communication has become embedded in institutional publishing practices. ([NeurIPS](https://neurips.cc/public/guides/PaperChecklist?utm_source=chatgpt.com)) |
| **2023-2026** | **Generative AI enters scholarly communication itself** | LLMs increasingly mediate literature search, summarization, coding, drafting, analysis, and other scholarly activities. The network is no longer merely a digital infrastructure *about AI*; AI systems increasingly operate *inside* the scholarly communication process. |
| **September 16, 2026** | *Nature* publishes **Paper2Agent** | Provides an especially clear example of the emerging next stage: papers plus their code, datasets, and workflows can be transformed into interactive AI agents capable of answering questions and executing methods. The authors explicitly characterize this as moving research output from passive artifacts toward interactive, agent-native knowledge. ([Nature](https://www.nature.com/articles/s41586-026-11044-y?utm_source=chatgpt.com)) |

## The timeline in five historical phases

### Phase I - Institutional scholarly networks: roughly 1960s-1980s

Early AI communication was already **networked socially**, even if it was not yet digitally networked. Researchers interacted through conferences such as IJCAI, AAAI, and NeurIPS, through journals, laboratories, correspondence, and technical reports.

The principal scholarly object remained:

$$
\boxed{\text{paper}}
$$

and the normal path was approximately:

$$
\text{researcher}
\rightarrow
\text{conference/journal}
\rightarrow
\text{proceedings/article}
\rightarrow
\text{reader}.
$$

The infrastructure connected *people and institutions* more strongly than it connected research artifacts.

---

### Phase II - Electronic and preprint scholarship: roughly 1990-2000

The crucial transformation during the 1990s was the decoupling of scholarly communication from physical publication.

Harnad's 1990 discussion of electronic “scholarly skywriting,” the emergence of arXiv in 1991, JAIR in 1993, CoRR in 1998, and JMLR in 2000 collectively demonstrated that research could be:

$$
\text{created}
\rightarrow
\text{distributed electronically}
\rightarrow
\text{searched}
\rightarrow
\text{updated}
\rightarrow
\text{accessed globally}.
$$

The important change was therefore **not merely converting paper articles into PDFs**. It was establishing persistent digital infrastructures connecting authors, readers, manuscripts, journals, and repositories.

---

### Phase III - Computational scholarship: roughly 2000-2015

As AI became increasingly experimental and computational, the scientific paper ceased to be a complete representation of many research results.

A machine-learning experiment might depend on:

$$
R=f(D,C,H,S,E),
$$

where $D$ represents data, $C$ code, $H$ hyperparameters, $S$ the software environment, and $E$ evaluation procedures.

Consequently:

$$
\boxed{\text{paper}}
$$

gradually expanded toward:

$$
\boxed{\text{paper}+\text{code}+\text{data}+\text{computational workflow}}.
$$

This was the **artifact turn** in AI scholarly communication.

---

### Phase IV - Fully networked research objects: roughly 2015-2022

During the late 2010s and early 2020s, the different components became systematically interconnected.

OpenReview linked papers to reviews and discussion. Papers with Code linked papers to software and benchmarks. Datasheets provided documentation for datasets. Model cards documented models. NeurIPS increasingly connected publications with reproducibility information. Model hubs connected models to datasets, applications, papers, and versions.

The scholarly architecture consequently became something like:

$$
\begin{array}{ccccc}
&&\text{Paper}&&\\
&\swarrow&&\searrow&\\
\text{Reviews}&&&&\text{Code}\\
&\searrow&&\swarrow&\\
&&\text{Model}&&\\
&\swarrow&&\searrow&\\
\text{Dataset}&&&&\text{Benchmark}\\
&\searrow&&\swarrow&\\
&&\text{Applications}&&
\end{array}
$$

At this point, **networked scholarly communication becomes an especially appropriate description**. The scholarly record is no longer adequately represented by a collection of articles.

---

### Phase V - AI-mediated and potentially agentic scholarship: 2020s onward

The most recent phase changes the role of AI itself.

Previously:

$$
\text{AI}=\text{object of scholarly communication}.
$$

Increasingly:

$$
\text{AI}=\text{object}+\text{medium}+\text{participant}.
$$

AI systems can assist researchers in navigating the scholarly network, retrieving and synthesizing literature, working with code, interrogating datasets, and interacting with scientific methods.

The 2026 Paper2Agent work pushes this trajectory further by representing a paper and its associated research materials as an **interactive executable agent**, rather than solely as a document. ([Nature](https://www.nature.com/articles/s41586-026-11044-y?utm_source=chatgpt.com))

---

## The overall historical progression

The most concise way to read the entire timeline is:

$$
\boxed{\text{1950s-1980s: document-centered scholarship}}
$$

$$
\downarrow
$$

$$
\boxed{\text{1990s: electronically distributed scholarship}}
$$

$$
\downarrow
$$

$$
\boxed{\text{2000s: digitally searchable and linked scholarship}}
$$

$$
\downarrow
$$

$$
\boxed{\text{2010s: computational and artifact-centered scholarship}}
$$

$$
\downarrow
$$

$$
\boxed{\text{late 2010s-2020s: networked research-object ecosystems}}
$$

$$
\downarrow
$$

$$
\boxed{\text{mid-2020s: AI-mediated and increasingly interactive scholarship}}
$$

The central historical change is therefore **not simply that AI researchers began communicating over the Internet**. It is that the **structure of the scholarly record changed**. A paper progressively became one node in a larger network containing authors, versions, reviews, citations, code, datasets, models, benchmarks, documentation, reproductions, and derivative research.

That transformation-from the **self-contained publication** to the **interconnected computational research object**-is the core history of the emergence of networked scholarly communication in artificial intelligence.

---

**Sources:**

- [Proceedings of the First International Joint Conference on Artificial Intelligence | IJCAI](https://www.ijcai.org/node/46?utm_source=chatgpt.com)
- [About AAAI - AAAI](https://aaai.org/about-aaai/?utm_source=chatgpt.com)
- [About the Conference](https://neurips.cc/About?utm_source=chatgpt.com)
- [Scholarly Skywriting and the Prepublication Continuum of Scientific Inquiry - Stevan Harnad, 1990](https://journals.sagepub.com/doi/10.1111/j.1467-9280.1990.tb00234.x?utm_source=chatgpt.com)
- [It was twenty years ago today ...](https://arxiv.org/abs/1108.2700?utm_source=chatgpt.com)
- [JAIR at Five](https://jair.org/public/resources/jairfive.pdf?utm_source=chatgpt.com)
- [Journal of Machine Learning Research](https://www.jmlr.org/history.html?utm_source=chatgpt.com)
- [About | OpenReview](https://openreview.net/about?utm_source=chatgpt.com)
- [Conference Track - Call For Papers -](https://iclr.cc/archive/www/doku.php%3Fid%3Diclr2017%3Acallforpapers.html?utm_source=chatgpt.com)
- [Mapping global dynamics of benchmark creation and saturation in artificial intelligence | Nature Communications](https://www.nature.com/articles/s41467-022-34591-0?utm_source=chatgpt.com)
- [Medium](https://medium.com/paperswithcode/papers-with-code-is-joining-facebook-ai-90b51055f694?utm_source=chatgpt.com)
- [huggingface_hub v1.0: Five Years of Building the Foundation of Open Machine Learning](https://huggingface.co/blog/huggingface-hub-v1?utm_source=chatgpt.com)

## Prompt:
9/20/2026, 12:28:20 PM

Where did the emergence of networked scholarly communication in artificial intelligence occur?

## Response:
9/20/2026, 12:28:29 PM

It did not emerge in one geographic location. The phenomenon developed across **research universities, national laboratories, conference communities, and Internet-based repositories**, with several important early institutions in the United States and later rapid international diffusion through the Web.

## Where did networked scholarly communication in AI emerge?

It did **not emerge in a single city, university, or country**. It developed through a geographically distributed set of research communities and Internet infrastructures, although several locations in the United States were particularly important during its early history.

A useful way to think about the answer is:

$$
\text{physical research institutions}
\quad+\quad
\text{international conference communities}
\quad+\quad
\text{Internet infrastructure}
\quad\longrightarrow\quad
\text{networked AI scholarship}.
$$

### 1. Los Alamos, New Mexico - an important starting point for preprint networking

One of the most important precursors arose at **Los Alamos National Laboratory in New Mexico**.

In 1991, physicist Paul Ginsparg created the electronic preprint service that became **arXiv** while working at Los Alamos. It originally served high-energy physicists rather than AI researchers, but its model subsequently became fundamental to computer science and machine learning: researchers could circulate manuscripts electronically before conventional journal publication. ([arXiv](https://arxiv.org/abs/1108.2700?utm_source=chatgpt.com))

This meant that a researcher no longer had to be physically located near a major research center to receive new work quickly. The system was explicitly intended in part to make preprints available more equitably to researchers around the world. ([Cornell Chronicle](https://news.cornell.edu/stories/2006/03/arxiv-founder-paul-ginsparg-wins-paul-evan-peters-award?utm_source=chatgpt.com))

Thus, **Los Alamos is an important geographical origin of the electronic preprint infrastructure that AI later adopted**, although networked AI scholarly communication itself did not originate there alone.

### 2. U.S. AI research institutions - early electronic AI publishing

A more specifically AI-centered development occurred with the creation of the **Journal of Artificial Intelligence Research (JAIR)** in 1993.

JAIR's origins were themselves geographically distributed. Its early organizers included Steven Minton, associated with the **USC Information Sciences Institute in Marina del Rey, California**, and Michael Wellman at the **University of Michigan in Ann Arbor**. Its history states that the idea grew partly from AI researchers already putting papers on FTP servers. A JAIR website was subsequently established at the **University of Washington in Seattle** as the World Wide Web expanded. ([JAIR](https://jair.org/public/resources/jairfive.pdf?utm_source=chatgpt.com))

This illustrates an important feature of networked scholarship: even an early electronic journal was not necessarily centered in one physical institution.

Its organization was already:

$$
\text{California}
\leftrightarrow
\text{Michigan}
\leftrightarrow
\text{Washington}
\leftrightarrow
\text{Internet users worldwide}.
$$

In other words, the **distributed structure was itself part of the innovation**.

### 3. Cambridge, Massachusetts - open machine-learning publishing

Another important center was **MIT in Cambridge, Massachusetts**.

The **Journal of Machine Learning Research (JMLR)** was founded in 2000 by MIT computer-science professor Leslie Kaelbling. Its purpose was to create a machine-learning journal whose contents would be freely available to the research community through the Web. ([Journal of Machine Learning Research](https://www.jmlr.org/history.html?utm_source=chatgpt.com))

This was particularly important for AI because it demonstrated that a major machine-learning publication could combine:

$$
\text{formal peer review}
+
\text{Internet distribution}
+
\text{free access}.
$$

JMLR therefore represents another institutional location from which networked scholarly practices in AI developed.

### 4. Cornell University, New York - consolidation of preprint infrastructure

In **2001**, Ginsparg moved from Los Alamos to Cornell University, and arXiv moved with him. Cornell subsequently managed the repository, helping turn what had originated as a physics preprint server into infrastructure serving mathematics, computer science, statistics, and other disciplines. ([Cornell Chronicle](https://news.cornell.edu/stories/2023/10/research-repository-arxiv-receives-10m-upgrades?utm_source=chatgpt.com))

For machine learning and AI, arXiv eventually became one of the most important mechanisms for distributing research before conference or journal publication.

So another important geographical point in the development was:

$$
\text{Los Alamos, New Mexico}
\rightarrow
\text{Cornell, New York}
\rightarrow
\text{global research community}.
$$

### 5. International machine-learning conferences

A substantial portion of the development occurred not at permanent institutions but through **international conference communities**.

For example, the 2013 ICML Workshop on Peer Reviewing and Publishing Models took place in **Atlanta, Georgia** and is connected with the early development of the ideas underlying OpenReview. ([OpenReview](https://openreview.net/group?id=ICML.cc%2F2013%2FPeerReview&utm_source=chatgpt.com))

Over subsequent years, systems such as OpenReview became important to AI and machine-learning conferences, allowing papers, reviews, author responses, revisions, and discussion to be connected through a common online infrastructure.

The relevant “place” was therefore increasingly not the conference venue itself but the **persistent digital platform connecting researchers before, during, and after the physical meeting**.

---

## 6. Increasingly, the principal location was the Internet itself

By the 2000s and especially the 2010s, asking where networked AI scholarship occurred geographically becomes less straightforward.

An AI project might involve:

- authors at universities in several countries;
- a preprint stored on arXiv;
- peer review conducted through an online conference system;
- source code stored on a repository;
- data hosted elsewhere;
- models stored on a model hub;
- researchers worldwide reproducing or extending the results.

The “location” of the scholarly activity therefore becomes **distributed**.

We could represent this as:

$$
\begin{array}{ccc}
\text{University A} & \longrightarrow & \text{Preprint repository}\\
\downarrow && \downarrow\\
\text{University B} & \longrightarrow & \text{Peer-review platform}\\
\downarrow && \downarrow\\
\text{Industry laboratory} & \longrightarrow & \text{Code/model repository}\\
\downarrow && \downarrow\\
\text{Researchers worldwide} & \longrightarrow & \text{Reuse/reproduction}
\end{array}
$$

The emergence therefore took place simultaneously in **physical research institutions and digital spaces**.

## Geographically, where were the principal early centers?

A simplified historical map would look like this:

| Location | Historical contribution |
|---|---|
| **Los Alamos, New Mexico** | Creation of the electronic preprint archive that became arXiv in 1991 |
| **Marina del Rey, California** | USC Information Sciences Institute involvement in the early JAIR project |
| **Ann Arbor, Michigan** | University of Michigan participation in early JAIR |
| **Seattle, Washington** | University of Washington hosted an early JAIR Web presence |
| **Cambridge, Massachusetts** | MIT-based founding of JMLR in 2000 |
| **Ithaca, New York** | Cornell became the institutional home of arXiv after 2001 |
| **Atlanta, Georgia** | 2013 ICML peer-review workshop associated with early OpenReview development |
| **Internationally** | AI and ML conferences, universities, laboratories, repositories, and online platforms expanded the model worldwide |

These should not be interpreted as exclusive origins. They are **important nodes in a distributed historical network**.

## The most accurate answer

If the question is literally **“Where did it occur?”**, the most precise answer is:

> **The emergence of networked scholarly communication in artificial intelligence occurred across an internationally distributed network of universities, research laboratories, scholarly conferences, electronic repositories, and Internet platforms rather than in a single geographic location. Early infrastructure was strongly associated with U.S. research centers such as Los Alamos National Laboratory, USC's Information Sciences Institute, the University of Michigan, the University of Washington, MIT, and Cornell, but the system became inherently global because its defining medium was the Internet.**

This is also why **“networked”** is important in the term: both the research objects and the institutions producing them ceased to be organized primarily around a single physical publishing location.

---

**Sources:**

- [It was twenty years ago today ...](https://arxiv.org/abs/1108.2700?utm_source=chatgpt.com)
- [Online science archive founder Paul Ginsparg to receive prestigious Internet award | Cornell Chronicle](https://news.cornell.edu/stories/2006/03/arxiv-founder-paul-ginsparg-wins-paul-evan-peters-award?utm_source=chatgpt.com)
- [JAIR at Five](https://jair.org/public/resources/jairfive.pdf?utm_source=chatgpt.com)
- [Journal of Machine Learning Research](https://www.jmlr.org/history.html?utm_source=chatgpt.com)
- [ICML 2013 PeerReview | OpenReview](https://openreview.net/group?id=ICML.cc%2F2013%2FPeerReview&utm_source=chatgpt.com)

## Prompt:
9/20/2026, 12:29:32 PM

Why did the emergence of networked scholarly communication in artificial intelligence occur?

## Response:
9/20/2026, 12:29:36 PM

The emergence occurred because several pressures converged: AI research became faster, more computational, more collaborative, and more dependent on reusable artifacts than traditional paper-based publishing could comfortably support. I’ll separate the technological, scientific, institutional, and cultural causes.

# Why Did Networked Scholarly Communication Emerge in Artificial Intelligence?

The emergence of **networked scholarly communication in artificial intelligence** was not caused by a single invention or policy. It resulted from the convergence of several technological, scientific, economic, and institutional pressures.

At the most general level, the traditional scholarly model

$$
\text{research} \rightarrow \text{paper} \rightarrow \text{publisher} \rightarrow \text{reader}
$$

became increasingly inadequate for a field in which research was **rapid, computational, collaborative, data-intensive, and dependent on reusable software and models**. The resulting communication system became more like

$$
\text{researchers}
\leftrightarrow
\text{preprints}
\leftrightarrow
\text{papers}
\leftrightarrow
\text{code}
\leftrightarrow
\text{data}
\leftrightarrow
\text{models}
\leftrightarrow
\text{benchmarks}
\leftrightarrow
\text{reviews}.
$$

Several forces explain why this happened.

## 1. The Internet radically lowered the cost of scholarly distribution

The first necessary condition was technological.

Before widespread computer networking, distributing a research paper required printing, mailing, publishing, or physically distributing conference proceedings. Electronic networks made it possible to reproduce and transmit research at very low marginal cost.

Preprint systems demonstrated that a manuscript could be:

$$
\text{uploaded once}
\rightarrow
\text{stored centrally}
\rightarrow
\text{retrieved globally}.
$$

The rise of arXiv beginning in 1991 was particularly important because electronic preprints could circulate before conventional journal publication. Later analyses of preprint systems describe rapid and broad Web-based dissemination as one of their principal advantages. ([arXiv](https://arxiv.org/abs/2102.09066?utm_source=chatgpt.com))

The Internet therefore supplied the **technical possibility** of networked scholarship.

But technological possibility alone does not explain why AI adopted it so strongly.

---

## 2. AI research began moving faster than conventional publishing

A second cause was **speed**.

Traditional journal publication can involve relatively long intervals between:

1. completing research;
2. submitting it;
3. receiving reviews;
4. revising it;
5. obtaining acceptance;
6. seeing the final article published.

Machine learning developed a much faster research cycle, heavily organized around conferences.

Yoshua Bengio observed in 2020 that the popularity of arXiv had greatly accelerated information discovery and dissemination in machine learning and described a field moving repeatedly among deadlines for conferences such as NeurIPS, ICML, and ICLR. ([Yoshua Bengio](https://yoshuabengio.org/en/blog/time-rethink-publication-process-machine-learning?utm_source=chatgpt.com))

That creates a straightforward incentive:

$$
\text{rapid research}
+
\text{slow publication}
\rightarrow
\text{alternative dissemination channels}.
$$

Preprints provided one solution.

The strength of this pressure can be seen in a 2017 analysis of selective computer-science conferences. It found that more than **60% of published papers in the machine-learning sample had arXiv versions**, substantially higher than in many other computer-science areas. ([arXiv](https://arxiv.org/abs/1710.05225?utm_source=chatgpt.com))

Thus, one reason networked communication emerged so strongly in AI was that **research results often needed to circulate faster than traditional publication mechanisms allowed**.

---

# 3. Priority became increasingly important

Speed also mattered because scholars wanted to establish **priority**.

In a rapidly developing field, multiple research groups may investigate similar ideas at approximately the same time.

Under a traditional publication model, there can be a considerable delay between discovery and publicly visible publication.

Preprints create a timestamped public record:

$$
\text{research completed}
\rightarrow
\text{preprint posted}
\rightarrow
\text{publicly documented claim}.
$$

This makes rapid dissemination attractive in competitive research environments.

The relationship is not entirely beneficial. Faster circulation can encourage premature publication, and Bengio has argued that the rapid conference cycle and competitive culture of machine learning can create pressure to release work quickly. ([Yoshua Bengio](https://yoshuabengio.org/en/blog/time-rethink-publication-process-machine-learning?utm_source=chatgpt.com))

Networked scholarly communication therefore arose partly because the scholarly system had to accommodate an increasingly rapid **competition-and-collaboration cycle**.

---

# 4. AI results increasingly could not be communicated adequately by prose alone

This is perhaps the most important specifically **AI-related** explanation.

A theoretical mathematical paper can sometimes communicate its central result through definitions, theorems, and proofs.

An experimental machine-learning result may depend on considerably more.

Suppose a paper claims that a model achieves accuracy $A$. In practice,

$$
A=f(D,C,H,S,R,E),
$$

where:

- $D$ = dataset;
- $C$ = implementation code;
- $H$ = hyperparameters;
- $S$ = software and hardware environment;
- $R$ = randomization and training procedure;
- $E$ = evaluation procedure.

A conventional article has limited ability to contain all of this information.

Consequently, a scientific paper increasingly needed connections to:

- source code;
- data;
- configuration files;
- dependencies;
- training scripts;
- evaluation scripts;
- pretrained models;
- supplementary material.

Modern NeurIPS reproducibility guidance explicitly addresses these components, including code, data, training details, model access, checkpoints, dependencies, and instructions for reproducing results. ([NeurIPS](https://neurips.cc/public/guides/PaperChecklist?utm_source=chatgpt.com))

The communication problem therefore changed from:

> **How do we distribute the paper?**

to:

> **How do we distribute the collection of artifacts necessary to understand and verify the research?**

That requirement naturally produces a **network**, because no single document necessarily contains everything.

---

# 5. Reproducibility created pressure to connect papers with evidence

Closely related was the growing concern with **reproducibility**.

Scientific claims are more useful when independent researchers can determine how those claims were produced and, where feasible, obtain similar results.

In 2019, NeurIPS introduced a reproducibility program consisting of a reproducibility checklist, a code-submission policy, and a community reproducibility challenge. The subsequent JMLR report described reproducibility as important both for evaluating the reliability of research findings and for allowing the scientific community to integrate new findings rapidly. ([NeurIPS](https://neurips.cc/Conferences/2019/CallForPapers?utm_source=chatgpt.com))

This encouraged a transition from:

$$
\boxed{\text{paper as evidence}}
$$

toward:

$$
\boxed{
\text{paper}
+
\text{code}
+
\text{data}
+
\text{experimental documentation}
}.
$$

In other words, **networking became partly an epistemic necessity**.

The connections among research artifacts helped readers move from merely reading a scientific claim to inspecting some of the materials underlying it.

---

# 6. Open access created an economic and institutional incentive

Another important cause concerned **access to scholarship**.

Traditional commercial publishing could restrict access through subscription costs. Electronic distribution made another model possible: scholars could make papers freely accessible through the Web.

The history of the **Journal of Machine Learning Research (JMLR)** is particularly illustrative. JMLR was founded in 2000 with the explicit goal of making machine-learning research freely available to the research community online. Its history also records dissatisfaction within the community concerning expensive subscriptions and closed access associated with conventional publishing arrangements. ([Journal of Machine Learning Research](https://www.jmlr.org/history.html?utm_source=chatgpt.com))

This created an institutional incentive for researchers to build communication mechanisms in which:

$$
\text{author}
\rightarrow
\text{online repository/journal}
\rightarrow
\text{reader}
$$

did not necessarily require a commercial publisher to control access.

Networked scholarly communication consequently developed partly as an expression of the broader **open-access and open-science movements**.

---

# 7. AI became increasingly collaborative and geographically distributed

AI research also became increasingly distributed across:

- universities;
- industrial laboratories;
- nonprofit research organizations;
- international collaborations;
- open-source communities.

Physical proximity therefore became less useful as an organizing principle.

A distributed research community needs infrastructure capable of connecting people who may never occupy the same institution or even the same country.

Networked systems provide:

$$
\text{asynchronous access}
+
\text{persistent records}
+
\text{shared repositories}
+
\text{version control}
+
\text{global discoverability}.
$$

This allowed geographically dispersed researchers to work on the same intellectual objects.

Thus, the communication network increasingly reflected the **distributed social structure of AI research itself**.

---

# 8. Shared datasets and benchmarks made research intrinsically relational

Another distinctive development was the growth of **benchmark-centered research**.

AI researchers increasingly compared systems using shared:

- datasets;
- tasks;
- metrics;
- benchmarks.

For example:

$$
M_1(D)=84.3,
$$

$$
M_2(D)=86.1,
$$

$$
M_3(D)=87.0.
$$

The models $M_1,M_2,M_3$ are connected because they are evaluated on the same dataset $D$.

This creates a scholarly relationship even if the papers do not directly cite one another.

A large-scale study of AI benchmarks found that benchmarks had become crucial to AI development and documented rapid growth in benchmark activity, particularly during the 2010s. ([Nature](https://www.nature.com/articles/s41467-022-34591-0?utm_source=chatgpt.com))

This meant that AI scholarship increasingly required systems capable of representing relationships such as:

$$
\text{paper}
\rightarrow
\text{model}
\rightarrow
\text{dataset}
\rightarrow
\text{task}
\rightarrow
\text{metric}
\rightarrow
\text{result}.
$$

Conventional bibliographic publishing was not designed to represent such relationships particularly well.

Networked scholarly infrastructure was.

---

# 9. Researchers wanted to reuse research, not merely read it

Traditional scholarly communication assumes that the primary action performed upon an article is **reading**.

Computational research supports another activity:

$$
\boxed{\text{reuse}}.
$$

A researcher may:

- download someone else's code;
- retrain a model;
- fine-tune a checkpoint;
- use a published dataset;
- modify an architecture;
- reproduce an evaluation;
- integrate a library into another project.

Therefore the recipient of scholarly communication becomes not merely a **reader**, but potentially a **user, developer, reproducer, or collaborator**.

This changes what effective communication requires.

A paragraph explaining an algorithm may be enough for reading.

It is not necessarily enough for reuse.

Reuse benefits from:

- executable code;
- versioning;
- machine-readable metadata;
- licenses;
- documentation;
- downloadable datasets;
- persistent identifiers.

Networked systems emerged because they support those functions better than conventional publishing does.

---

# 10. Peer review itself benefited from becoming networked

Traditional peer review ordinarily involved a fairly simple private chain:

$$
\text{author}
\rightarrow
\text{editor}
\rightarrow
\text{reviewer}
\rightarrow
\text{editor}
\rightarrow
\text{author}.
$$

Digital platforms made it possible to construct a richer system containing:

$$
\text{submission}
+
\text{reviews}
+
\text{author responses}
+
\text{discussion}
+
\text{revisions}
+
\text{decision}.
$$

OpenReview explicitly describes its objectives in terms of open peer review, open publishing, open access, and continued discussion associated with papers. ([OpenReview](https://openreview.net/about?utm_source=chatgpt.com))

The result is that **evaluation itself can become part of the scholarly network** rather than disappearing into private correspondence after publication.

This was particularly compatible with AI's conference-oriented publication culture.

---

# 11. The explosive growth of AI created an information-management problem

As the field expanded, researchers faced another problem: **too much research to navigate manually**.

For example, NeurIPS reported more than **9,400 full-paper submissions in 2020**, following several years of roughly 40% annual submission growth. ([NeurIPS Blog](https://blog.neurips.cc/2021/03/26/introducing-the-neurips-2021-paper-checklist/?utm_source=chatgpt.com))

A rapidly expanding literature creates needs for:

- searchable repositories;
- metadata;
- citation linking;
- topic classification;
- recommendation systems;
- benchmark aggregation;
- automated discovery.

Thus, scholarly networking was not merely useful for *publishing* more research. It was necessary for **finding relationships within an expanding literature**.

The larger the literature becomes, the more valuable structured links become.

---

# 12. Digital platforms made those relationships technically manageable

These pressures would not by themselves have produced networked scholarship without suitable infrastructure.

Different platforms eventually specialized in different scholarly functions:

$$
\begin{array}{ll}
\text{preprint repositories} & \rightarrow \text{early dissemination}\\
\text{review platforms} & \rightarrow \text{evaluation and discussion}\\
\text{code repositories} & \rightarrow \text{software and versioning}\\
\text{data repositories} & \rightarrow \text{dataset sharing}\\
\text{model hubs} & \rightarrow \text{trained models}\\
\text{benchmark systems} & \rightarrow \text{comparative evaluation}
\end{array}
$$

Once these systems could link to one another, the scholarly environment became structurally networked.

Thus, technological infrastructure did more than accelerate an existing publication process. It made possible **new kinds of scholarly relationships**.

---

# 13. These causes reinforced one another

The emergence is best understood as a **positive-feedback process**.

For example:

$$
\text{faster AI progress}
\rightarrow
\text{greater demand for rapid dissemination}
$$

$$
\downarrow
$$

$$
\text{greater preprint use}
\rightarrow
\text{faster circulation of ideas}
$$

$$
\downarrow
$$

$$
\text{faster research cycles}
\rightarrow
\text{greater demand for code and benchmarks}
$$

$$
\downarrow
$$

$$
\text{more reusable artifacts}
\rightarrow
\text{more interconnected research}
$$

$$
\downarrow
$$

$$
\text{greater need for networked infrastructure}.
$$

The technology and research culture therefore **co-evolved**.

AI research encouraged the development of networked communication practices, while those communication practices accelerated the circulation and reuse of AI research.

---

## The causes can be summarized in four categories

| Category | Main pressure | Result |
|---|---|---|
| **Technological** | Internet, Web, repositories, version control, cheap digital distribution | Research could be globally connected |
| **Scientific** | Computational experiments, datasets, models, benchmarks, reproducibility | Papers needed links to additional research artifacts |
| **Institutional** | Conference culture, rapid review cycles, open access, reproducibility policies | Faster and more transparent communication practices |
| **Social/economic** | Global collaboration, competition for priority, publication costs, rapid growth of the field | Demand for rapid, accessible, persistent communication |

## The fundamental reason

The deepest explanation is that **the nature of AI research changed faster than the traditional scholarly article could accommodate**.

Traditional scholarly communication was optimized for communicating:

$$
\boxed{\text{a written intellectual argument}}
$$

whereas contemporary AI increasingly requires communicating:

$$
\boxed{
\text{argument}
+
\text{algorithm}
+
\text{software}
+
\text{data}
+
\text{trained model}
+
\text{evaluation}
+
\text{experimental provenance}
}.
$$

Once scientific knowledge became distributed across all of those objects, the scholarly system needed a way to connect them.

That requirement produced the transition from **document-centered communication** to **networked scholarly communication**.

In concise terms, the emergence occurred because **digital networks made rapid global communication technically possible, while the speed, computational character, reproducibility requirements, openness norms, collaborative structure, benchmark culture, and rapid growth of AI made such networked communication increasingly necessary**.

---

**Sources:**

- [Is preprint the future of science? A thirty year journey of online preprint services](https://arxiv.org/abs/2102.09066?utm_source=chatgpt.com)
- [Time to rethink the publication process in machine learning | Yoshua Bengio](https://yoshuabengio.org/en/blog/time-rethink-publication-process-machine-learning?utm_source=chatgpt.com)
- [PaperInformation / PaperChecklist](https://neurips.cc/public/guides/PaperChecklist?utm_source=chatgpt.com)
- [Journal of Machine Learning Research](https://www.jmlr.org/history.html?utm_source=chatgpt.com)
- [Mapping global dynamics of benchmark creation and saturation in artificial intelligence | Nature Communications](https://www.nature.com/articles/s41467-022-34591-0?utm_source=chatgpt.com)
- [About | OpenReview](https://openreview.net/about?utm_source=chatgpt.com)
- [Introducing the NeurIPS 2021 Paper Checklist – NeurIPS Blog](https://blog.neurips.cc/2021/03/26/introducing-the-neurips-2021-paper-checklist/?utm_source=chatgpt.com)

## Prompt:
9/20/2026, 12:32:50 PM

How did the emergence of networked scholarly communication in artificial intelligence occur?

## Response:
9/20/2026, 12:32:54 PM

It occurred through a **layering of infrastructures and practices**, not through one invention. The key process was that successive digital systems first accelerated paper distribution, then connected papers to reviews, code, data, models, benchmarks, and eventually AI-mediated research tools.

# How Did Networked Scholarly Communication in Artificial Intelligence Emerge?

The emergence of **networked scholarly communication in artificial intelligence** occurred through a gradual restructuring of the scholarly communication system. It was not simply a matter of putting academic papers on the Internet. Instead, successive technologies and research practices transformed AI scholarship from a **document-centered publication system** into an **interconnected digital research ecosystem**.

The fundamental progression was:

$$
\text{paper-based scholarship}
\rightarrow
\text{electronic distribution}
\rightarrow
\text{online repositories}
\rightarrow
\text{preprints}
\rightarrow
\text{linked code and data}
\rightarrow
\text{networked peer review}
\rightarrow
\text{models and benchmarks}
\rightarrow
\text{interconnected research objects}.
$$

## 1. Scholarly communication first became electronic

The process began before contemporary machine learning.

Traditionally, scientific communication depended on printed journals, conference proceedings, technical reports, correspondence, and physical libraries. Researchers generally communicated through a comparatively linear system:

$$
\text{researcher}
\rightarrow
\text{manuscript}
\rightarrow
\text{journal/conference}
\rightarrow
\text{published paper}
\rightarrow
\text{reader}.
$$

Computer networking began weakening this structure during the 1980s and early 1990s. E-mail, FTP, electronic discussion systems, and eventually the World Wide Web allowed researchers to transmit manuscripts directly.

Stevan Harnad's 1990 discussion of **“scholarly skywriting”** captured this emerging possibility: electronic networks could make scholarly communication a more continuous exchange rather than a sequence ending in a fixed printed publication. ([Sage Journals](https://journals.sagepub.com/doi/10.1111/j.1467-9280.1990.tb00234.x?utm_source=chatgpt.com))

This was the conceptual beginning of the transformation.

---

## 2. Preprint repositories separated dissemination from formal publication

The next crucial step was the development of electronic preprint repositories.

In **August 1991**, Paul Ginsparg established the electronic archive that became arXiv. It originated in high-energy physics, but its underlying communication model was later extremely important for computer science and machine learning. ([arXiv](https://arxiv.org/abs/1108.2700?utm_source=chatgpt.com))

Previously, the conventional sequence was approximately:

$$
\text{write}
\rightarrow
\text{submit}
\rightarrow
\text{peer review}
\rightarrow
\text{publish}
\rightarrow
\text{disseminate}.
$$

Preprint repositories made another sequence possible:

$$
\text{write}
\rightarrow
\boxed{\text{disseminate}}
\rightarrow
\text{peer review}
\rightarrow
\text{formal publication}.
$$

That was an important structural change. **Distribution no longer had to wait for certification.**

AI and machine learning subsequently adopted this practice strongly. A 2017 study found that, among the selective computer-science conferences it analyzed, more than 60% of papers in machine learning had arXiv versions; many were posted before or during peer review. ([arXiv](https://arxiv.org/abs/1710.05225?utm_source=chatgpt.com))

Thus, preprints helped turn scholarly communication into a **continuous process occurring before, during, and after formal publication**.

---

## 3. AI-specific electronic publishing developed alongside repositories

The next step occurred when AI researchers began creating formal scholarly institutions specifically designed for electronic distribution.

The **Journal of Artificial Intelligence Research (JAIR)** emerged in 1993. Its historical account explains that increasing Internet use and the existing practice of AI researchers distributing papers through FTP sites helped inspire the idea of a systematically edited electronic AI journal. JAIR initially used FTP and Gopher and subsequently the Web. ([JAIR](https://jair.org/public/resources/jairfive.pdf?utm_source=chatgpt.com))

The **Journal of Machine Learning Research (JMLR)** followed in 2000. It was explicitly founded with the goal of making machine-learning research freely available to the research community through the Web. ([Journal of Machine Learning Research](https://www.jmlr.org/history.html?utm_source=chatgpt.com))

At this stage, the change was largely:

$$
\text{printed journal}
\rightarrow
\text{electronic journal}.
$$

That was important, but it was still primarily **document-centered**. The more distinctive form of networked AI scholarship appeared when the paper became connected to other research objects.

---

# 4. AI research became too computational for the paper alone

This was the critical transition.

Modern machine-learning results often depend on more than an algorithm described in prose. A result may depend upon:

$$
R=f(D,C,H,M,E,S)
$$

where:

- $D$ = dataset,
- $C$ = source code,
- $H$ = hyperparameters,
- $M$ = trained model,
- $E$ = evaluation procedure,
- $S$ = software and computational environment.

Consider a paper claiming that a model achieves 92% accuracy. To evaluate or reproduce that claim, another researcher may need to know exactly:

- which dataset version was used;
- how preprocessing was performed;
- what code implemented the algorithm;
- what hyperparameters were selected;
- which checkpoint produced the reported result;
- which evaluation script and metric were used.

A traditional paper can describe these elements, but it may not contain the executable artifacts themselves.

Consequently, scholarly communication expanded from:

$$
\boxed{\text{paper}}
$$

to:

$$
\boxed{\text{paper}+\text{code}+\text{data}+\text{computational artifacts}}.
$$

This is one of the central mechanisms through which networked scholarly communication emerged specifically in AI.

---

## 5. Software repositories turned code into a scholarly artifact

As version-control and software-hosting platforms became common, AI researchers increasingly released implementations alongside publications.

This changed the role of software.

Previously:

$$
\text{code}=\text{private research instrument}.
$$

Increasingly:

$$
\text{code}=\text{communicated research artifact}.
$$

A repository could contain:

- implementation code;
- installation instructions;
- configuration files;
- revision histories;
- releases;
- evaluation scripts;
- bug reports;
- community contributions.

The research paper could therefore point outward to an evolving computational object.

This made scholarly communication **networked in a stronger sense**. The scientific record was no longer contained within one document; information was distributed among linked objects.

---

# 6. Reproducibility requirements formalized the connection between papers and artifacts

AI conferences then began institutionalizing these practices.

NeurIPS introduced a formal reproducibility program in **2019**, including a reproducibility checklist, a code-submission policy, and a reproducibility challenge. The conference specifically experimented with expectations concerning code accompanying accepted experimental papers. ([NeurIPS](https://neurips.cc/Conferences/2019/CallForPapers?utm_source=chatgpt.com))

This represented a significant transformation in scholarly norms.

The conventional expectation had been approximately:

> Describe the method sufficiently clearly in the paper.

The emerging expectation became closer to:

> Describe the method and, where applicable, connect the paper to the code, data, instructions, and other information needed to evaluate or reproduce the experimental results.

Thus, the **research artifact network became part of formal scholarly evaluation**.

---

# 7. Peer review itself became networked

Another layer was added when digital systems began connecting the paper directly to its evaluation history.

Traditional peer review usually looked like:

$$
\text{author}
\rightarrow
\text{editor}
\rightarrow
\text{reviewer}
\rightarrow
\text{editor}
\rightarrow
\text{author}.
$$

Most of this communication was invisible to later readers.

**OpenReview**, whose earlier conception was described at the ICML 2013 Peer Review Workshop, was designed to support combinations of open peer review, publishing, access, discussion, and structured reviewing workflows. ([OpenReview](https://openreview.net/about?utm_source=chatgpt.com))

A scholarly object could consequently contain relationships such as:

$$
\text{paper}
\leftrightarrow
\text{review}
\leftrightarrow
\text{author response}
\leftrightarrow
\text{revision}
\leftrightarrow
\text{decision}.
$$

This matters because scholarly communication now included not merely **the final claim**, but potentially parts of **the deliberative process through which that claim was evaluated**.

Not every conference uses fully open review. For example, NeurIPS 2021 retained double-blind and closed reviewing while using OpenReview to support structured reviewer-author discussion. ([OpenReview](https://docs.openreview.net/reports/conferences/openreview-neurips-2021-summary-report?utm_source=chatgpt.com))

So networking and complete openness are distinct concepts.

---

# 8. Datasets became independent scholarly objects

AI's growing dependence on large datasets produced another expansion.

A dataset is not simply a neutral container of examples. It reflects decisions about:

$$
\text{sampling}
+
\text{categories}
+
\text{labels}
+
\text{inclusion criteria}
+
\text{measurement}.
$$

Researchers therefore began treating datasets as objects requiring their own documentation and provenance.

This meant that instead of merely writing:

$$
\text{Paper A used Dataset D},
$$

the scholarly infrastructure could explicitly connect:

$$
\boxed{\text{Paper A}}
\xrightarrow{\text{uses}}
\boxed{\text{Dataset D}}.
$$

Dataset documentation could then describe how $D$ was created, what it contains, and what limitations accompany its use.

The scholarly network acquired another class of nodes.

---

# 9. Trained models also became scholarly objects

The growth of deep learning produced another major change: the **trained model itself became something researchers could distribute**.

Traditionally, an article might communicate an algorithm and its results.

With modern machine learning, researchers can sometimes distribute the actual learned parameters or model checkpoint:

$$
\text{algorithm}
+
\text{training data}
+
\text{training process}
\rightarrow
\boxed{\text{trained model}}.
$$

That trained model can then be:

- downloaded;
- evaluated;
- fine-tuned;
- incorporated into another system;
- compared with other models.

Model documentation systems further formalized this development. Contemporary model cards, for example, can record intended uses, limitations, training information, datasets, and evaluation results. ([Hugging Face](https://huggingface.co/docs/hub/model-cards?utm_source=chatgpt.com))

Thus, researchers began communicating not merely **descriptions of machine-learning systems**, but sometimes **the systems themselves**.

---

# 10. Benchmark culture interconnected otherwise separate papers

Another important mechanism was benchmarking.

Suppose three papers introduce models $A$, $B$, and $C$. All are evaluated on dataset $D$ using metric $m$:

$$
m(A,D)=81.3
$$

$$
m(B,D)=83.7
$$

$$
m(C,D)=84.2.
$$

Even if the papers do not cite one another directly, they are now connected through the same:

$$
\text{task}
\rightarrow
\text{dataset}
\rightarrow
\text{metric}.
$$

Consequently, AI scholarship acquired a second network superimposed on its citation network.

The traditional network was largely:

$$
\text{Paper A} \xrightarrow{\text{cites}} \text{Paper B}.
$$

The emerging experimental network also contains:

$$
\text{Model A}
\xrightarrow{\text{evaluated on}}
\text{Benchmark X}.
$$

This is why benchmark-centered machine learning strongly encouraged networked scholarly infrastructure.

---

# 11. Model and dataset hubs integrated previously separate artifacts

During the 2020s, these separate components increasingly began to coexist within integrated research platforms.

For example, contemporary Hugging Face paper pages can connect papers to related **models, datasets, and interactive applications**, while model and dataset metadata can link those artifacts back to associated papers. ([Hugging Face](https://huggingface.co/docs/hub/paper-pages?utm_source=chatgpt.com))

This produces a much richer scholarly architecture:

$$
\begin{array}{ccccc}
&&\text{Paper}&&\\
&\swarrow&&\searrow&\\
\text{Dataset}&&&&\text{Code}\\
&\searrow&&\swarrow&\\
&&\text{Model}&&\\
&\swarrow&&\searrow&\\
\text{Benchmark}&&&&\text{Application}
\end{array}
$$

At this point, the phrase **networked scholarly communication** becomes especially appropriate.

The scholarly output is no longer a single file.

It is a **graph of related research objects**.

---

# 12. Metadata made the network machine-readable

Another subtle but important development was the increasing use of **structured metadata**.

A human-readable paper can say:

> “We trained this model using Dataset X.”

Structured metadata can encode that relationship computationally:

$$
\text{model}
\xrightarrow{\text{trained-on}}
\text{Dataset X}.
$$

Similarly:

$$
\text{model}
\xrightarrow{\text{described-by}}
\text{Paper Y}.
$$

Current model and dataset repositories use metadata to make such relationships searchable and navigable; for example, model cards can specify training datasets, evaluation information, and links to papers. ([Hugging Face](https://huggingface.co/docs/hub/model-cards?utm_source=chatgpt.com))

This matters because networking becomes more powerful when connections are recognizable not only to humans but also to **software systems**.

The system therefore develops from:

$$
\text{human-readable scholarship}
$$

toward:

$$
\text{human-readable}
+
\text{machine-readable scholarship}.
$$

---

# 13. The different innovations reinforced one another

The emergence was therefore cumulative.

One development created conditions for the next:

$$
\text{Internet}
$$

$$
\downarrow
$$

$$
\text{electronic journals and repositories}
$$

$$
\downarrow
$$

$$
\text{preprint culture}
$$

$$
\downarrow
$$

$$
\text{rapid research circulation}
$$

$$
\downarrow
$$

$$
\text{code and data sharing}
$$

$$
\downarrow
$$

$$
\text{reproducibility practices}
$$

$$
\downarrow
$$

$$
\text{networked peer review}
$$

$$
\downarrow
$$

$$
\text{model and dataset repositories}
$$

$$
\downarrow
$$

$$
\boxed{\text{interconnected scholarly ecosystem}}.
$$

No single step created networked scholarly communication. It **emerged from the accumulation and integration of all these practices**.

---

# 14. The final structural change was from a “publication” to a “research object”

The deepest way to understand *how* the emergence happened is to examine the changing unit of scholarly communication.

### Earlier model

The principal unit was:

$$
\boxed{P=\text{paper}}.
$$

### Transitional model

It became:

$$
R=P+C+D,
$$

where:

- $P$ = paper,
- $C$ = code,
- $D$ = data.

### Contemporary AI model

It increasingly resembles:

$$
R=
\{
P,C,D,M,B,V,R_v,A
\},
$$

where:

- $P$ = paper,
- $C$ = code,
- $D$ = dataset,
- $M$ = model,
- $B$ = benchmark results,
- $V$ = versions,
- $R_v$ = reviews,
- $A$ = applications or demonstrations.

And these components are connected by explicit relationships.

Thus:

$$
\boxed{\text{publication}}
$$

gradually became

$$
\boxed{\text{networked research object}}.
$$

---

# 15. A new stage is now emerging: interactive and AI-mediated scholarship

By the mid-2020s, AI itself began operating within this scholarly communication network.

AI systems can assist with searching literature, interpreting papers, synthesizing findings, generating or analyzing code, and interacting with computational artifacts.

A recent example is **Paper2Agent**, published in *Nature* on September 16, 2026. The system converts a paper and associated materials-including code, data, and workflows-into an interactive AI agent capable of answering questions and executing aspects of the research methodology. ([Nature](https://www.nature.com/articles/s41586-026-11044-y?utm_source=chatgpt.com))

Conceptually, this continues the same historical sequence:

$$
\text{printed paper}
\rightarrow
\text{digital paper}
\rightarrow
\text{linked paper}
\rightarrow
\text{computational research object}
\rightarrow
\text{interactive research object}.
$$

This is an emerging development rather than the established form of all scientific publication, but it demonstrates where the logic of networked scholarship can lead.

## In summary

The emergence of networked scholarly communication in AI occurred **incrementally through the interconnection of previously separate scholarly functions**. Electronic networks first made papers easier to distribute; preprint repositories separated dissemination from formal publication; Web journals normalized online access; code repositories made implementations shareable; reproducibility initiatives linked publications to experimental artifacts; review platforms connected papers to scholarly evaluation; datasets, benchmarks, and trained models became research objects in their own right; and integrated platforms made these relationships increasingly searchable and machine-readable.

The historical transformation can therefore be summarized as:

$$
\boxed{
\text{isolated scholarly documents}
\rightarrow
\text{interconnected scholarly objects}
}
$$

More specifically, AI moved from communicating research primarily **by describing it in papers** toward communicating research through a network in which **papers, code, data, models, reviews, benchmarks, documentation, and subsequent reuse collectively constitute the scholarly record**.

---

**Sources:**

- [Scholarly Skywriting and the Prepublication Continuum of Scientific Inquiry - Stevan Harnad, 1990](https://journals.sagepub.com/doi/10.1111/j.1467-9280.1990.tb00234.x?utm_source=chatgpt.com)
- [It was twenty years ago today ...](https://arxiv.org/abs/1108.2700?utm_source=chatgpt.com)
- [JAIR at Five](https://jair.org/public/resources/jairfive.pdf?utm_source=chatgpt.com)
- [Journal of Machine Learning Research](https://www.jmlr.org/history.html?utm_source=chatgpt.com)
- [NeurIPS 2019 Call for Papers](https://neurips.cc/Conferences/2019/CallForPapers?utm_source=chatgpt.com)
- [About | OpenReview](https://openreview.net/about?utm_source=chatgpt.com)
- [OpenReview NeurIPS 2021 Summary Report | OpenReview](https://docs.openreview.net/reports/conferences/openreview-neurips-2021-summary-report?utm_source=chatgpt.com)
- [Model Cards · Hugging Face](https://huggingface.co/docs/hub/model-cards?utm_source=chatgpt.com)
- [Reimagining research papers as interactive and reliable AI agents | Nature](https://www.nature.com/articles/s41586-026-11044-y?utm_source=chatgpt.com)

## Prompt:
9/20/2026, 12:35:57 PM

When did the emergence of networked scholarly communication in artificial intelligence occur?

## Response:
9/20/2026, 12:36:02 PM

There is **no single date** when networked scholarly communication in artificial intelligence suddenly began. It emerged in stages, beginning in the **early 1990s**, becoming clearly established in AI and computer science by the **late 1990s and early 2000s**, and developing into its present artifact-centered form during the **2010s and 2020s**.

### A concise chronology

| Period | Development | Significance |
|---|---|---|
| **Late 1980s-early 1990s** | E-mail, FTP, and academic networks spread | AI researchers increasingly exchanged papers electronically |
| **1991** | The preprint archive that became **arXiv** began | Demonstrated rapid, network-based dissemination before formal publication; arXiv later became central to computer science and machine learning. ([Cornell Chronicle](https://news.cornell.edu/stories/2026/06/digital-research-repository-arxiv-start-new-chapter-nonprofit?utm_source=chatgpt.com)) |
| **1992-1993** | **JAIR** was conceived and launched as an electronic AI journal | One of the clearest early AI-specific milestones. Its founders explicitly linked its creation to increasing Internet use and AI researchers distributing papers through FTP. ([JAIR](https://jair.org/public/resources/jairfive.pdf?utm_source=chatgpt.com)) |
| **1998** | **Computing Research Repository (CoRR)** established | Created shared infrastructure for rapid dissemination and archiving of computer-science research and explicitly anticipated a broader scholarly digital library. ([arXiv](https://arxiv.org/abs/cs/9812020?utm_source=chatgpt.com)) |
| **2000** | **Journal of Machine Learning Research (JMLR)** founded | Established a major machine-learning journal whose contents were freely available through the Web. ([Journal of Machine Learning Research](https://www.jmlr.org/history.html?utm_source=chatgpt.com)) |
| **2000s** | Digital repositories and software-sharing systems proliferated | Scholarship began moving beyond electronic papers toward linked computational artifacts |
| **2010s** | Preprints, code repositories, datasets, benchmarks, and reproducibility practices became common in ML | The paper increasingly became one node in a larger digital research network |
| **2013 onward** | **OpenReview** developed from work presented at an ICML peer-review workshop | Peer review, author responses, publication, and continuing discussion themselves became networked. ([OpenReview](https://openreview.net/about?utm_source=chatgpt.com)) |
| **Late 2010s-2020s** | Model repositories, dataset hubs, benchmark systems, model cards, and reproducibility policies expanded | AI scholarly communication became a network of papers, code, data, models, reviews, and evaluations |
| **2020s** | AI systems began assisting literature discovery, synthesis, coding, review, and interaction with research artifacts | A newer phase of **AI-mediated scholarly communication** emerged |

### So when did it actually “emerge”?

If one needs to assign a historical period, the strongest answer is:

> **Networked scholarly communication in artificial intelligence began emerging in the early 1990s, became institutionally established during the late 1990s and early 2000s, and matured into a fully interconnected computational research ecosystem during the 2010s and 2020s.**

The **early 1990s** are particularly important because that is when Internet-based scholarly distribution moved from an experimental possibility to functioning infrastructure. ArXiv began in 1991, while work on JAIR started in 1992 and the electronic AI journal launched in 1993. JAIR's own historical account says that increasing Internet popularity and the existing practice of AI researchers placing papers on FTP sites were causal factors in its establishment. ([JAIR](https://jair.org/public/resources/jairfive.pdf?utm_source=chatgpt.com))

The **late 1990s to early 2000s** can be viewed as the period of institutional consolidation. CoRR was established in 1998 to support rapid computer-science dissemination and archiving, while JMLR was founded in 2000 specifically to make machine-learning research freely available online. ([arXiv](https://arxiv.org/abs/cs/9812020?utm_source=chatgpt.com))

The **2010s**, however, mark the point when the phenomenon became more than electronic publishing. Papers increasingly became connected to **reviews, source code, datasets, benchmarks, and reproducibility materials**. OpenReview, for example, traces its development to work presented at the 2013 ICML Peer Review Workshop and explicitly integrates publishing, peer review, access, and continuing discussion. ([OpenReview](https://openreview.net/about?utm_source=chatgpt.com))

Accordingly, the historical development can be summarized as:

$$
\boxed{\text{1990s: emergence}}
$$

$$
\downarrow
$$

$$
\boxed{\text{2000s: consolidation}}
$$

$$
\downarrow
$$

$$
\boxed{\text{2010s: expansion into computational artifacts}}
$$

$$
\downarrow
$$

$$
\boxed{\text{2020s: mature networked and increasingly AI-mediated scholarship}}
$$

So, if only **one period** must be given, **the early 1990s** is the most defensible starting point. If the question concerns the **fully developed form recognizable in contemporary AI**, the decisive period is approximately the **2010s onward**.

---

**Sources:**

- [Digital research repository arXiv to start new chapter as nonprofit | Cornell Chronicle](https://news.cornell.edu/stories/2026/06/digital-research-repository-arxiv-start-new-chapter-nonprofit?utm_source=chatgpt.com)
- [JAIR at Five](https://jair.org/public/resources/jairfive.pdf?utm_source=chatgpt.com)
- [The Computing Research Repository: Promoting the Rapid Dissemination and Archiving of Computer Science Research](https://arxiv.org/abs/cs/9812020?utm_source=chatgpt.com)
- [Journal of Machine Learning Research](https://www.jmlr.org/history.html?utm_source=chatgpt.com)
- [About | OpenReview](https://openreview.net/about?utm_source=chatgpt.com)

## Prompt:
9/20/2026, 12:37:18 PM

When did the emergence of networked scholarly communication in artificial intelligence begin?

## Response:
9/20/2026, 12:37:22 PM

The **emergence of networked scholarly communication in artificial intelligence began in the early 1990s**.

The clearest starting point is **1991-1993**. In 1991, the electronic preprint archive that became **arXiv** demonstrated that researchers could circulate scholarly manuscripts rapidly over computer networks before formal publication. In AI specifically, work on the **Journal of Artificial Intelligence Research (JAIR)** began in **1992**, and JAIR launched in **1993** as an electronic journal. Its founders explicitly linked its creation to the growing Internet and to AI researchers already distributing papers through FTP servers. ([JAIR](https://jair.org/public/resources/jairfive.pdf?utm_source=chatgpt.com))

The development then became more firmly established around **1998-2000**. Computer science gained broader repository infrastructure through CoRR, while the **Journal of Machine Learning Research (JMLR)** was founded in **2000** as a freely accessible Web-based journal for machine-learning research. ([Journal of Machine Learning Research](https://jmlr.org/history.html?utm_source=chatgpt.com))

So the most precise answer is:

> **Networked scholarly communication in AI began emerging in the early 1990s, especially around 1991-1993, and became institutionally established during the late 1990s and early 2000s.**

Its modern form-linking papers not only to other papers but also to **code, datasets, peer reviews, benchmarks, and trained models**-developed mainly during the **2010s and 2020s**.

---

**Sources:**

- [JAIR at Five](https://jair.org/public/resources/jairfive.pdf?utm_source=chatgpt.com)
- [Journal of Machine Learning Research](https://jmlr.org/history.html?utm_source=chatgpt.com)

## Prompt:
9/20/2026, 12:38:47 PM

When did the emergence of networked scholarly communication in artificial intelligence end?

## Response:
9/20/2026, 12:38:51 PM

The **emergence of networked scholarly communication in artificial intelligence has not ended in any clearly defined historical sense**. As of **September 2026**, the system is still evolving.

What has changed is that the phenomenon has moved from an **emergent phase** into a more mature and institutionalized phase. By the late 2010s and early 2020s, preprints, online peer review, code repositories, datasets, reproducibility practices, benchmarks, and model repositories had become established components of AI scholarship. OpenReview, for example, continues to integrate publication, peer review, access, and ongoing scholarly discussion within a networked platform. ([OpenReview](https://openreview.net/about?utm_source=chatgpt.com))

A useful historical periodization is:

$$
\boxed{\text{Early 1990s: emergence begins}}
$$

$$
\downarrow
$$

$$
\boxed{\text{Late 1990s-2000s: institutional consolidation}}
$$

$$
\downarrow
$$

$$
\boxed{\text{2010s: rapid expansion and artifact networking}}
$$

$$
\downarrow
$$

$$
\boxed{\text{2020s: mature but continuing transformation}}
$$

There is good evidence that the development is **still continuing rather than ending**. For example, research published in *Nature* on **September 16, 2026** introduced Paper2Agent, a framework that transforms papers together with their code, datasets, and workflows into interactive AI agents. The authors characterize this as movement from passive research artifacts toward interactive, executable forms of scientific knowledge. ([Nature](https://www.nature.com/articles/s41586-026-11044-y?utm_source=chatgpt.com))

Therefore, if you need a concise historical answer:

> **The emergence of networked scholarly communication in artificial intelligence did not have a definite end date. It began in the early 1990s, became substantially established by the late 2010s and early 2020s, and continues to evolve in the 2020s through model hubs, machine-readable research objects, AI-assisted scholarship, and interactive research agents.**

If an academic timeline requires an approximate endpoint specifically for the **“emergence phase,”** rather than for the phenomenon itself, **around 2020** is a defensible analytical boundary. By then, the fundamental components-preprints, networked peer review, code and data sharing, reproducibility practices, benchmarks, and model repositories-had largely become recognizable parts of the AI scholarly ecosystem. After that point, it is more precise to speak of the **maturation and continuing evolution of networked scholarly communication** rather than its initial emergence.

---

**Sources:**

- [About | OpenReview](https://openreview.net/about?utm_source=chatgpt.com)
- [Reimagining research papers as interactive and reliable AI agents | Nature](https://www.nature.com/articles/s41586-026-11044-y?utm_source=chatgpt.com)

## Prompt:
9/20/2026, 12:40:03 PM

What was the duration of the emergence of networked scholarly communication in artificial intelligence?

## Response:
9/20/2026, 12:40:08 PM

There is **no officially defined duration**, because the emergence of networked scholarly communication in AI was a gradual historical process rather than a formally bounded event.

If we use the period established in the preceding discussion-**early 1990s to around 2020**-then the emergence phase lasted approximately **27-30 years**.

- Using **1991**, when the preprint system that became arXiv began, as the starting point gives about **29 years** to 2020. ([arXiv](https://arxiv.org/abs/1108.2700?utm_source=chatgpt.com))
- Using **1993**, when JAIR became an operational electronic AI journal, gives about **27 years** to 2020. JAIR's own history notes that work began in 1992 and that the journal emerged in 1993 amid growing Internet use and electronic paper distribution by AI researchers. ([JAIR](https://jair.org/public/resources/jairfive.pdf?utm_source=chatgpt.com))

So a reasonable historical formulation is:

> **The formative emergence of networked scholarly communication in artificial intelligence lasted roughly three decades, from the early 1990s to around 2020.**

That does **not** mean the phenomenon ended in 2020. Rather, by that point many of its defining mechanisms-preprints, electronic publishing, code and data sharing, online peer review, and interconnected research platforms-had become sufficiently established that it is more useful to describe the subsequent period as one of **maturation and continuing evolution**. OpenReview, for example, remains an active infrastructure for networked publishing, review, and scholarly discussion. ([OpenReview](https://openreview.net/about?utm_source=chatgpt.com))

In the broadest sense, if one counts from **1991 to 2026**, the development has been unfolding for about **35 years** and is still continuing.

---

**Sources:**

- [It was twenty years ago today ...](https://arxiv.org/abs/1108.2700?utm_source=chatgpt.com)
- [JAIR at Five](https://jair.org/public/resources/jairfive.pdf?utm_source=chatgpt.com)
- [About | OpenReview](https://openreview.net/about?utm_source=chatgpt.com)

## Prompt:
9/20/2026, 12:41:04 PM

Could you please provide a timeline of the emergence of networked scholarly communication in artificial intelligence?

## Response:
9/20/2026, 12:41:09 PM

## Timeline of the Emergence of Networked Scholarly Communication in Artificial Intelligence

There is no single date at which networked scholarly communication in AI began. It developed incrementally, with its **formative emergence beginning in the early 1990s**, consolidating during the 2000s, and becoming a mature network of papers, code, datasets, reviews, models, and benchmarks during the 2010s and 2020s.

| Date / period | Milestone | Significance |
|---|---|---|
| **Late 1980s-early 1990s** | Expansion of e-mail, FTP, and academic computer networks | Researchers increasingly circulated manuscripts and technical materials electronically, weakening dependence on physical distribution. |
| **1990** | Stevan Harnad develops the idea of electronic “scholarly skywriting” | Articulated the possibility that scholarly communication could become a continuous electronic process involving drafts, publication, commentary, and revision rather than only fixed printed documents. |
| **August 14, 1991** | The electronic preprint archive that became **arXiv** begins | A major precursor to contemporary AI communication. It demonstrated that manuscripts could be distributed globally before formal journal publication, separating rapid **dissemination** from later **peer-review certification**. ([arXiv](https://arxiv.org/abs/1108.2700?utm_source=chatgpt.com)) |
| **1992-1993** | Development and launch of the **Journal of Artificial Intelligence Research (JAIR)** | One of the most important early AI-specific milestones. Work began in 1992, and the journal emerged in 1993. Its founders explicitly connected its creation with growing Internet use and AI researchers already placing papers on FTP servers. ([JAIR](https://jair.org/public/resources/jairfive.pdf?utm_source=chatgpt.com)) |
| **1998** | Establishment of the **Computing Research Repository (CoRR)** | CoRR was created as an electronic archive for rapid dissemination and preservation of computer-science research and was conceived as part of a broader scholarly digital-library infrastructure. ([arXiv](https://arxiv.org/abs/cs/9812020?utm_source=chatgpt.com)) |
| **2000** | Founding of the **Journal of Machine Learning Research (JMLR)** | JMLR established a major machine-learning publication designed to make peer-reviewed research freely available through the Web. ([Journal of Machine Learning Research](https://www.jmlr.org/history.html?utm_source=chatgpt.com)) |
| **2000s** | Growth of digital libraries, online submission systems, version control, and software repositories | AI communication began moving beyond electronic PDFs. Research materials became searchable, linkable, version-controlled, and reusable. |
| **Late 2000s-2010s** | Increasing release of **research code** with machine-learning papers | Software increasingly became part of the scholarly record rather than remaining merely an internal research tool. This helped transform the unit of scholarship from the paper alone into the **paper plus computational artifacts**. |
| **2013** | Early development of **OpenReview** associated with the ICML Workshop on Peer Reviewing and Publishing Models | Digital networking expanded from publication into the peer-review process itself. OpenReview was designed to support different forms of open review, publishing, access, and ongoing discussion. ([OpenReview](https://openreview.net/about?utm_source=chatgpt.com)) |
| **2017** | **ICLR adopts OpenReview** for its conference track | Submissions, public reviews, comments, revisions, and author responses could coexist on the same platform. The review history itself became part of the network surrounding a scholarly work. ([ICLR](https://iclr.cc/archive/www/doku.php%3Fid%3Diclr2017%3Acallforpapers.html?utm_source=chatgpt.com)) |
| **March 2018** | **Datasheets for Datasets** proposed | Datasets were increasingly treated as scholarly objects requiring their own documentation concerning provenance, composition, collection, intended uses, and limitations. ([arXiv](https://arxiv.org/abs/1803.09010?utm_source=chatgpt.com)) |
| **July 2018** | **Papers with Code** launched | Explicitly connected machine-learning papers with source-code implementations and later tasks, datasets, and benchmark results, making relationships among research artifacts easier to navigate. ([Medium](https://medium.com/paperswithcode/papers-with-code-is-joining-facebook-ai-90b51055f694?utm_source=chatgpt.com)) |
| **October 2018-January 2019** | **Model Cards** proposed and formally published | Trained machine-learning models increasingly became documented scholarly objects rather than merely results described inside papers. ([DOI](https://doi.org/10.48550/arXiv.1810.03993?utm_source=chatgpt.com)) |
| **2019** | **NeurIPS reproducibility program** introduced | NeurIPS incorporated a reproducibility checklist and experimented with code-submission requirements, formally strengthening the relationship between papers and their underlying computational evidence. ([NeurIPS](https://neurips.cc/Conferences/2019/CallForPapers?utm_source=chatgpt.com)) |
| **Early 2020s** | Expansion of model and dataset repositories | Scholarly networks increasingly connected papers directly with downloadable models, datasets, documentation, applications, and evaluation information. |
| **2020s** | Development of integrated AI research hubs | Contemporary systems can connect a single paper with related models, datasets, and interactive applications. Hugging Face paper pages, for example, explicitly establish these relationships. ([Hugging Face](https://huggingface.co/docs/hub/paper-pages?utm_source=chatgpt.com)) |
| **2020s** | Increasingly machine-readable scholarly relationships | Metadata can encode relationships such as “this model was described by this paper,” “this model uses this dataset,” or “these models cite the same paper,” making the scholarly network computationally navigable. ([Hugging Face](https://huggingface.co/docs/hub/model-cards?utm_source=chatgpt.com)) |
| **Mid-2020s onward** | AI systems increasingly participate in scholarly communication | Generative AI and research assistants increasingly support literature search, synthesis, coding, analysis, and interaction with scholarly artifacts, adding an AI-mediated layer to the networked research environment. |

### The timeline in four main phases

**1. Emergence: approximately 1990-2000.**  
The essential digital infrastructure appeared. Electronic communication, arXiv, JAIR, CoRR, and JMLR demonstrated that scholarly material could be distributed, archived, searched, and accessed through computer networks. The principal object was still primarily the **paper**.

$$
\text{printed paper}
\rightarrow
\text{electronic paper}
\rightarrow
\text{online repository}
$$

**2. Expansion: approximately 2000-2015.**  
Scholarly communication increasingly incorporated software repositories, digital libraries, electronic conference systems, and reusable computational materials. AI's computational character encouraged researchers to connect papers with implementations and datasets.

$$
\text{paper}
\rightarrow
\text{paper + code + data}
$$

**3. Consolidation into a research-artifact network: approximately 2015-2020.**  
OpenReview, Papers with Code, datasheets, model cards, benchmark infrastructures, and reproducibility initiatives made the relationships among scholarly objects increasingly explicit.

$$
\text{paper}
\leftrightarrow
\text{reviews}
\leftrightarrow
\text{code}
\leftrightarrow
\text{data}
\leftrightarrow
\text{models}
\leftrightarrow
\text{benchmarks}
$$

**4. Maturation and continuing evolution: 2020s onward.**  
Models, datasets, papers, applications, metadata, and evaluation systems increasingly coexist within integrated platforms. For example, current research hubs allow a paper to be directly connected with models, datasets, and interactive applications. ([Hugging Face](https://huggingface.co/docs/hub/paper-pages?utm_source=chatgpt.com))

### Overall historical interpretation

The clearest starting period is therefore the **early 1990s**, especially **1991-1993**. By the **late 2010s**, the defining components of modern networked AI scholarship were largely recognizable, so approximately **1990-2020** can reasonably be treated as the main *formative emergence period*.

The phenomenon itself did not end in 2020. Rather, after roughly three decades of emergence, it entered a period of continuing maturation.

In condensed form:

$$
\boxed{\text{1990s - electronic and preprint emergence}}
$$

$$
\downarrow
$$

$$
\boxed{\text{2000s - digital consolidation}}
$$

$$
\downarrow
$$

$$
\boxed{\text{2010s - computational-artifact networking}}
$$

$$
\downarrow
$$

$$
\boxed{\text{2020s - mature, model-centered and AI-mediated scholarship}}
$$

The fundamental historical transformation was from **the scholarly paper as a relatively self-contained publication** to **the paper as one node within an interconnected network of reviews, software, datasets, trained models, benchmarks, documentation, and downstream research**.

---

**Sources:**

- [It was twenty years ago today ...](https://arxiv.org/abs/1108.2700?utm_source=chatgpt.com)
- [JAIR at Five](https://jair.org/public/resources/jairfive.pdf?utm_source=chatgpt.com)
- [Journal of Machine Learning Research](https://www.jmlr.org/history.html?utm_source=chatgpt.com)
- [About | OpenReview](https://openreview.net/about?utm_source=chatgpt.com)
- [Conference Track - Call For Papers -](https://iclr.cc/archive/www/doku.php%3Fid%3Diclr2017%3Acallforpapers.html?utm_source=chatgpt.com)
- [Medium](https://medium.com/paperswithcode/papers-with-code-is-joining-facebook-ai-90b51055f694?utm_source=chatgpt.com)
- [[1810.03993] Model Cards for Model Reporting](https://doi.org/10.48550/arXiv.1810.03993?utm_source=chatgpt.com)
- [NeurIPS 2019 Call for Papers](https://neurips.cc/Conferences/2019/CallForPapers?utm_source=chatgpt.com)
- [Paper Pages · Hugging Face](https://huggingface.co/docs/hub/paper-pages?utm_source=chatgpt.com)

## Prompt:
9/20/2026, 12:42:33 PM

What occurred before the emergence of networked scholarly communication in artificial intelligence?

## Response:
9/20/2026, 12:42:38 PM

Before networked scholarly communication emerged, AI research was communicated mainly through **printed journals, conference proceedings, technical reports, personal correspondence, seminars, and institution-based exchange networks**. The scholarly system was already collaborative, but it was not yet digitally interconnected in the modern sense.

Before the emergence of **networked scholarly communication in artificial intelligence in the early 1990s**, AI scholarship operated primarily through a **print- and institution-centered communication system**. Researchers were connected socially and professionally, but papers, data, software, reviews, and other research artifacts were not yet routinely linked through persistent digital networks.

## 1. AI first developed as a research field, 1950s-1960s

The immediate prehistory begins with the formation of artificial intelligence itself as an academic discipline. The **Dartmouth Summer Research Project on Artificial Intelligence in 1956** is widely treated as a foundational event; John McCarthy and other participants helped establish both the term *artificial intelligence* and a recognizable research agenda. ([AI at Dartmouth](https://ai.dartmouth.edu/our-story?utm_source=chatgpt.com))

During the following years, specialized AI research groups and laboratories developed at major institutions. MIT's coordinated AI research began in **1959**, while Stanford established its Artificial Intelligence Laboratory in the early 1960s. Carnegie Mellon likewise became an important center through researchers such as Allen Newell and Herbert Simon. ([MIT School of Engineering](https://engineering.mit.edu/about/history?utm_source=chatgpt.com))

Knowledge therefore circulated primarily through:

- research laboratories;
- seminars and visiting researchers;
- technical reports;
- conference presentations;
- journal articles;
- books and monographs;
- personal correspondence;
- informal exchange among researchers.

The basic structure was strongly **institution-centered**:

$$
\text{research laboratory}
\rightarrow
\text{paper or technical report}
\rightarrow
\text{conference/journal}
\rightarrow
\text{other researchers}.
$$

## 2. Conferences became the principal international communication network

As AI grew, conferences became especially important.

The first **International Joint Conference on Artificial Intelligence (IJCAI)** took place in Washington, D.C., in **1969**. IJCAI subsequently held biennial international conferences and describes its meetings as major forums for presenting AI research to the international research community. ([IJCAI](https://www.ijcai.org/node/46?utm_source=chatgpt.com))

Conference proceedings were therefore one of the major archival forms of AI scholarship. IJCAI itself describes its proceedings as a primary archival source for AI literature. ([IJCAI](https://www.ijcai.org/past_conferences?utm_source=chatgpt.com))

The process was approximately:

$$
\text{research}
\rightarrow
\text{submission}
\rightarrow
\text{conference review}
\rightarrow
\text{presentation}
\rightarrow
\text{printed proceedings}.
$$

This was already a **scholarly network in the social sense**: researchers traveled internationally, met colleagues, exchanged ideas, and cited one another. But the research objects themselves remained comparatively static and separate.

## 3. Professional societies institutionalized AI communication

A further stage occurred with the creation of professional organizations.

The organization now known as **AAAI** was founded in **1979**, and its first National Conference on Artificial Intelligence was held at Stanford University in **August 1980**. AAAI proceedings have been published continuously since then. ([AAAI](https://aaai.org/about-aaai/?utm_source=chatgpt.com))

By the 1980s, therefore, AI possessed a relatively mature conventional scholarly system consisting of:

$$
\text{universities}
+
\text{research laboratories}
+
\text{professional societies}
+
\text{journals}
+
\text{conferences}
+
\text{proceedings}.
$$

This system supplied peer review, scholarly recognition, dissemination, and archival preservation-but principally through **documents and meetings**, not interconnected digital research objects.

## 4. Technical reports were particularly important

Before Web repositories and preprint servers became widespread, **technical reports** were an important means of circulating computer-science and AI research.

Research laboratories could issue reports before or independently of journal publication. Copies might be:

- mailed directly to colleagues;
- exchanged between departments;
- stored in university libraries;
- distributed at conferences;
- requested from the originating laboratory.

This system anticipated some functions later performed by preprint repositories, but there was an important difference.

A technical report was generally tied to a particular institution:

$$
\text{MIT report},
\quad
\text{Stanford report},
\quad
\text{CMU report},
$$

rather than being deposited in one globally searchable repository.

Thus, the scholarly landscape was **distributed but fragmented**.

## 5. Communication depended much more heavily on physical proximity and professional networks

Before the Internet became a standard scholarly infrastructure, discovering research often depended more heavily on knowing:

- which journals to follow;
- which conferences to attend;
- which laboratories were doing relevant work;
- which colleagues to contact;
- which technical-report series to monitor.

Researchers at major institutions could consequently have informational advantages because they were closer to active research groups, strong libraries, conferences, and professional networks.

The scholarly network existed, but much of it was embedded in **human relationships and institutions**, rather than persistent digital connections.

One can characterize it as:

$$
\boxed{\text{people-networked but artifact-disconnected scholarship}}.
$$

## 6. Early computer networking began preparing the transition

The pre-network era was not completely devoid of computer networks.

Indeed, some of the same institutions conducting early AI research were also developing technologies that later made networked scholarship possible. MIT's Project MAC worked on time-sharing systems beginning in the 1960s, and MIT researchers were involved in developments associated with ARPANET and subsequent networking technologies. ([MIT CSAIL](https://www.csail.mit.edu/about/mission-history?utm_source=chatgpt.com))

Stanford similarly notes that research associated with Stanford and SRI during the late 1960s contributed to technologies underlying internetworking. ([Stanford University](https://www.stanford.edu/about/history?utm_source=chatgpt.com))

This produced an important transitional condition:

$$
\text{AI research institutions}
+
\text{computer networking research}
\rightarrow
\text{future digital scholarly infrastructure}.
$$

Thus, the institutions producing AI research were sometimes simultaneously helping create the technologies that would later transform scholarly communication.

## 7. What was missing before networked scholarly communication?

Compared with the system that emerged from the 1990s onward, the earlier period generally lacked several features now considered characteristic of networked AI scholarship.

| Before networked scholarship | Later networked scholarship |
|---|---|
| Printed proceedings | Searchable digital proceedings |
| Institutional technical reports | Global preprint repositories |
| Private correspondence | Persistent online discussion |
| Paper describes software | Paper links directly to code |
| Dataset described in paper | Downloadable, independently documented dataset |
| Model described conceptually | Shareable trained model/checkpoint |
| Private peer review | Digitally managed and sometimes public review |
| Citation relationships | Citations plus code, model, dataset, and benchmark relationships |
| Fixed publication | Versioned research artifacts |
| Library-based discovery | Searchable global repositories |

The earlier scholarly unit was primarily:

$$
\boxed{\text{paper}}
$$

whereas networked AI scholarship eventually developed toward:

$$
\boxed{
\text{paper}
+
\text{code}
+
\text{data}
+
\text{model}
+
\text{reviews}
+
\text{benchmarks}
}.
$$

## 8. The late 1980s were the transitional period

By the late 1980s, the traditional system was beginning to encounter technologies that would transform it.

Researchers increasingly had access to:

- academic computer networks;
- electronic mail;
- remote computing;
- shared computer systems;
- electronic file transfer.

These technologies did not immediately produce contemporary networked scholarship, but they created the infrastructure from which it could emerge.

The transition can therefore be represented as:

$$
\boxed{\text{1950s-1960s: formation of AI institutions}}
$$

$$
\downarrow
$$

$$
\boxed{\text{1960s-1980s: conference-, journal-, and laboratory-centered scholarship}}
$$

$$
\downarrow
$$

$$
\boxed{\text{1980s: increasing electronic communication}}
$$

$$
\downarrow
$$

$$
\boxed{\text{early 1990s: emergence of networked scholarly communication}}
$$

### In summary

Before networked scholarly communication emerged, **AI scholarship was organized primarily around universities and research laboratories, professional societies, conferences such as IJCAI and AAAI, printed proceedings, journals, technical-report series, libraries, and interpersonal scholarly networks**.

It was not an intellectually isolated period. Researchers already formed extensive international communities. What was missing was the **persistent digital integration of their research products**. Papers, reviews, software, datasets, and experimental materials generally existed as separate objects rather than as interconnected nodes in a common digital scholarly infrastructure.

The major transformation beginning in the early 1990s was therefore not the invention of scholarly communication itself, but the movement from **institution- and document-centered scholarship to digitally networked scholarly objects and communities**.

---

**Sources:**

- [Our Story | AI at Dartmouth](https://ai.dartmouth.edu/our-story?utm_source=chatgpt.com)
- [History | MIT School of Engineering](https://engineering.mit.edu/about/history?utm_source=chatgpt.com)
- [Proceedings of the First International Joint Conference on Artificial Intelligence | IJCAI](https://www.ijcai.org/node/46?utm_source=chatgpt.com)
- [About AAAI - AAAI](https://aaai.org/about-aaai/?utm_source=chatgpt.com)
- [Mission & History | MIT CSAIL](https://www.csail.mit.edu/about/mission-history?utm_source=chatgpt.com)
- [Our History | Stanford University](https://www.stanford.edu/about/history?utm_source=chatgpt.com)

## Prompt:
9/20/2026, 12:44:40 PM

What occurred during the emergence of networked scholarly communication in artificial intelligence?

## Response:
9/20/2026, 12:44:44 PM

During the emergence period, the main change was not a single event but a sequence of shifts in how AI research was distributed, reviewed, documented, and reused. The period saw papers move online first, then become connected to code, data, reviews, models, and benchmarks.

During the **emergence of networked scholarly communication in artificial intelligence-roughly from the early 1990s through the late 2010s-several major changes occurred simultaneously**. The scholarly system moved from distributing relatively self-contained papers toward connecting papers with repositories, peer review, software, datasets, models, benchmarks, and reproducibility materials.

## 1. AI research moved from print toward electronic distribution

The earliest change was the migration of scholarly communication onto computer networks.

Before this period, AI researchers depended heavily on printed journals, conference proceedings, institutional technical reports, postal correspondence, and physical libraries. During the early 1990s, researchers increasingly used:

- e-mail;
- FTP servers;
- electronic archives;
- the World Wide Web.

The **Journal of Artificial Intelligence Research (JAIR)** illustrates this transition particularly well. Its development began in 1992, and the journal launched in 1993. JAIR's historical account explicitly states that increasing Internet use and AI researchers' practice of putting papers on FTP sites helped inspire the creation of an electronic AI journal. ([JAIR](https://jair.org/public/resources/jairfive.pdf?utm_source=chatgpt.com))

The first major change was therefore:

$$
\text{printed distribution}
\rightarrow
\text{electronic distribution}.
$$

---

## 2. Research could circulate before formal publication

Electronic preprint repositories changed the timing of scholarly communication.

Traditionally, research typically became broadly visible after submission, review, acceptance, and publication. Preprints allowed researchers to circulate manuscripts earlier.

The establishment of the **Computing Research Repository (CoRR) in September 1998**, for example, explicitly sought to provide rapid dissemination and archiving of computer-science research and was conceived as infrastructure for a broader scholarly digital library. ([arXiv](https://arxiv.org/abs/cs/9812020?utm_source=chatgpt.com))

The communication sequence therefore shifted from:

$$
\text{research}
\rightarrow
\text{peer review}
\rightarrow
\text{publication}
\rightarrow
\text{distribution}
$$

toward:

$$
\text{research}
\rightarrow
\text{preprint}
\rightarrow
\text{distribution}
\rightarrow
\text{peer review}
\rightarrow
\text{formal publication}.
$$

This separated **dissemination** from **formal certification**.

---

## 3. Open Web-based publishing became institutionally credible

During the late 1990s and early 2000s, electronic scholarly communication became more than an experimental distribution method.

The **Journal of Machine Learning Research (JMLR)** was founded in 2000 specifically to make machine-learning research freely available to the research community through the Web. Its development was partly motivated by concerns about expensive subscriptions and restricted access in conventional publishing. ([Journal of Machine Learning Research](https://www.jmlr.org/history.html?utm_source=chatgpt.com))

This demonstrated that a scholarly venue could combine:

$$
\text{peer review}
+
\text{rapid electronic publication}
+
\text{free Web access}.
$$

Thus, digital communication increasingly became part of the formal institutional structure of AI scholarship.

---

## 4. The paper ceased to be the only important scholarly object

As machine learning became increasingly computational, researchers discovered that a paper alone often could not fully communicate an experiment.

Results might depend upon:

- software implementations;
- preprocessing procedures;
- datasets;
- hyperparameters;
- random seeds;
- training procedures;
- software dependencies;
- model checkpoints;
- evaluation scripts.

Consequently, the research output began expanding from:

$$
\boxed{\text{paper}}
$$

to:

$$
\boxed{\text{paper}+\text{code}+\text{data}+\text{computational artifacts}}.
$$

This was one of the most important developments during the emergence period.

The scientific record was becoming **distributed across multiple connected objects**.

---

## 5. Software became part of scholarly communication

During the 2000s and especially the 2010s, source-code repositories became increasingly important in AI research.

Rather than simply describing an algorithm, researchers could provide:

- source code;
- installation instructions;
- configuration files;
- training scripts;
- evaluation scripts;
- dependency specifications;
- revision histories.

This meant that other researchers could do more than **read** a publication. They could:

$$
\text{download}
\rightarrow
\text{execute}
\rightarrow
\text{modify}
\rightarrow
\text{reuse}.
$$

This changed scholarly communication from primarily **informational transmission** toward **computational reuse**.

---

## 6. Peer review itself became networked

Another important development occurred when scholarly evaluation moved onto networked platforms.

Traditional peer review generally consisted of private exchanges among authors, editors, and reviewers.

Systems such as **OpenReview** expanded this structure. OpenReview traces its origins to work presented at an ICML peer-review workshop in 2013 and was designed to support combinations of open peer review, publishing, access, and continuing discussion. ([NeurIPS](https://neurips.cc/Conferences/2019/CallForPapers?utm_source=chatgpt.com))

The scholarly record could therefore include:

$$
\text{submission}
\leftrightarrow
\text{review}
\leftrightarrow
\text{author response}
\leftrightarrow
\text{revision}
\leftrightarrow
\text{decision}.
$$

Thus, **the evaluation process itself became part of the communication network**.

---

## 7. Datasets became documented scholarly objects

During the late 2010s, researchers increasingly recognized that datasets required systematic documentation.

The **Datasheets for Datasets** proposal, introduced in 2018, argued that datasets should be accompanied by structured descriptions of their:

- motivation;
- composition;
- collection process;
- recommended uses;
- other relevant characteristics.

Its stated goals included improving communication between dataset creators and users and increasing transparency and accountability. ([arXiv](https://arxiv.org/abs/1803.09010?utm_source=chatgpt.com))

This was significant because the dataset was no longer merely something mentioned inside a paper.

It became a separately documented node:

$$
\text{paper}
\xrightarrow{\text{uses}}
\text{dataset}.
$$

---

## 8. Trained models became scholarly objects

A similar transformation occurred with machine-learning models.

The **Model Cards for Model Reporting** work proposed in 2018 that released models should be accompanied by structured documentation about matters such as:

- intended uses;
- performance;
- evaluation procedures;
- limitations.

([arXiv](https://arxiv.org/abs/1810.03993?utm_source=chatgpt.com))

Consequently, scholarly communication expanded again:

$$
\text{paper}
+
\text{data}
+
\text{code}
+
\boxed{\text{trained model}}.
$$

Researchers could increasingly communicate not just **how a model was constructed**, but in some cases the **trained computational object itself**.

---

## 9. Benchmarks connected otherwise separate research projects

The increasing importance of shared benchmarks also transformed scholarly relationships.

Traditionally, papers were connected primarily through citations:

$$
P_1 \xrightarrow{\text{cites}} P_2.
$$

In machine learning, papers could also be connected because their models were tested on the same benchmark:

$$
M_1
\rightarrow
B
\leftarrow
M_2.
$$

Suppose two papers report:

$$
\operatorname{Accuracy}(M_1,D)=86.4\%
$$

and

$$
\operatorname{Accuracy}(M_2,D)=88.1\%.
$$

The models are now part of a shared experimental comparison even without a direct citation relationship.

Thus AI developed a **benchmark network layered on top of the citation network**.

---

## 10. Reproducibility became an institutional concern

By the late 2010s, conferences began formally incorporating reproducibility into publication practices.

In **2019**, NeurIPS introduced a reproducibility program that included:

- a reproducibility checklist;
- a code-submission policy;
- a community reproducibility challenge.

NeurIPS also experimented with expectations that accepted experimental papers provide accompanying code. ([NeurIPS](https://neurips.cc/Conferences/2019/CallForPapers?utm_source=chatgpt.com))

By 2020, its guidance encouraged submissions to include such components as:

- dependency specifications;
- training code;
- evaluation code;
- instructions for reproducing results;
- pretrained models.

([NeurIPS](https://neurips.cc/Conferences/2020/PaperInformation/CodeSubmissionPolicy?utm_source=chatgpt.com))

This institutionalized an important principle:

> Communicating an AI result increasingly meant communicating enough of its computational context for other researchers to inspect, verify, or reproduce it.

---

## 11. Scholarly communication became a network of research artifacts

By the end of the formative period, these developments had converged.

The earlier scholarly structure was approximately:

$$
\text{author}
\rightarrow
\boxed{\text{paper}}
\rightarrow
\text{reader}.
$$

The emerging structure became:

$$
\begin{array}{ccccc}
&&\text{Paper}&&\\
&\swarrow&&\searrow&\\
\text{Reviews}&&&&\text{Code}\\
&\searrow&&\swarrow&\\
&&\text{Model}&&\\
&\swarrow&&\searrow&\\
\text{Dataset}&&&&\text{Benchmark}
\end{array}
$$

A paper therefore became **one node in a larger scholarly network**.

## Overall sequence

The principal developments during the emergence can be summarized chronologically:

| Period | What occurred |
|---|---|
| **Early 1990s** | AI papers increasingly circulated electronically |
| **1990s** | Electronic journals and repositories developed |
| **Late 1990s-2000s** | Open Web publishing and shared computer-science repositories became established |
| **2000s** | Digital libraries and software repositories expanded |
| **Early-mid 2010s** | Preprints, online review, and code sharing became deeply embedded in machine learning |
| **Late 2010s** | Datasets, models, benchmarks, and reproducibility materials became recognized scholarly artifacts |
| **Around 2020** | The interconnected paper-code-data-model-review ecosystem had become a recognizable feature of AI scholarship |

### In summary

What occurred during the emergence of networked scholarly communication in AI was a **progressive integration of previously separate scholarly activities**.

Research moved:

$$
\boxed{\text{from publishing documents}}
$$

toward

$$
\boxed{\text{maintaining networks of research objects}}.
$$

Papers became electronically accessible before formal publication; journals moved online; peer review became digitally mediated; source code and datasets became part of the evidentiary record; models became shareable and documentable objects; benchmarks connected competing systems; and reproducibility practices formally linked publications to the computational materials supporting their claims.

That transformation-from **the isolated paper to the interconnected research ecosystem**-was the defining development of the emergence period.

---

**Sources:**

- [JAIR at Five](https://jair.org/public/resources/jairfive.pdf?utm_source=chatgpt.com)
- [The Computing Research Repository: Promoting the Rapid Dissemination and Archiving of Computer Science Research](https://arxiv.org/abs/cs/9812020?utm_source=chatgpt.com)
- [Journal of Machine Learning Research](https://www.jmlr.org/history.html?utm_source=chatgpt.com)
- [NeurIPS 2019 Call for Papers](https://neurips.cc/Conferences/2019/CallForPapers?utm_source=chatgpt.com)

## Prompt:
9/20/2026, 12:45:49 PM

What occurred after the emergence of networked scholarly communication in artificial intelligence?

## Response:
9/20/2026, 12:45:56 PM

After the formative emergence period, networked scholarly communication in AI did not disappear; it **matured into an infrastructure for continuous, artifact-centered, and increasingly AI-mediated research**. The main post-emergence changes were consolidation, platform integration, stronger reproducibility norms, model/data hubs, and the use of AI itself inside the scholarly workflow.

# What Occurred After the Emergence of Networked Scholarly Communication in Artificial Intelligence?

Because networked scholarly communication in AI did not have a precise endpoint, “after the emergence” is best understood as the period **from roughly 2020 onward**, when many of its defining practices had become established and the system entered a phase of **maturation, integration, expansion, and increasing AI mediation**.

The central transition was:

$$
\text{emergence of connected research artifacts}
\rightarrow
\text{mature scholarly infrastructure built around those connections}.
$$

In other words, practices that had once been experimental-preprints, code sharing, online review, dataset publication, model sharing, and reproducibility documentation-became increasingly routine parts of the AI research ecosystem.

## 1. Networked scholarly communication became normalized

During the emergence period, researchers were developing ways to connect papers with digital repositories, code, reviews, datasets, and models.

Afterward, these mechanisms increasingly became **normal infrastructure rather than unusual additions**.

Contemporary AI scholarship commonly operates through combinations of:

$$
\text{preprint}
+
\text{conference submission}
+
\text{review platform}
+
\text{code repository}
+
\text{dataset}
+
\text{model repository}
+
\text{evaluation}.
$$

A paper therefore increasingly functions as the **entry point into a larger research environment**, rather than as an entirely self-contained scholarly product.

---

## 2. Model and dataset repositories became major scholarly infrastructures

One important post-emergence development has been the expansion of platforms specifically organized around **models and datasets**.

Contemporary model hubs allow models to exist as separately identifiable, versioned, documented, and reusable research objects.

For example, Hugging Face currently connects papers with related **models, datasets, and applications or demonstrations**, while paper pages provide mechanisms for navigating among those artifacts. ([Hugging Face](https://huggingface.co/docs/hub/paper-pages?utm_source=chatgpt.com))

This produces relationships such as:

$$
\text{Paper}
\rightarrow
\text{Model}
\rightarrow
\text{Dataset}
\rightarrow
\text{Application}.
$$

Dataset repositories likewise provide structured documentation, metadata, licensing information, and links back to relevant papers. ([Hugging Face](https://huggingface.co/docs/hub/en/datasets-cards?utm_source=chatgpt.com))

Thus, after the initial emergence, networked scholarship became increasingly **artifact-centered**.

---

## 3. The scholarly record became more machine-readable

Another development was the increasing use of **structured metadata**.

Earlier scholarship depended heavily on human readers recognizing relationships from prose and bibliographies.

More recent infrastructures can explicitly encode relationships such as:

$$
\text{model}
\xrightarrow{\text{trained on}}
\text{dataset},
$$

$$
\text{model}
\xrightarrow{\text{described by}}
\text{paper},
$$

or

$$
\text{model}
\xrightarrow{\text{evaluated on}}
\text{benchmark}.
$$

Current model cards, for example, can include structured information concerning datasets, experimental information, evaluation results, intended uses, limitations, and links to associated papers. ([Hugging Face](https://huggingface.co/docs/hub/model-cards?utm_source=chatgpt.com))

This means scholarly communication became increasingly:

$$
\text{human-readable}
+
\text{machine-readable}.
$$

That is an important development because software systems can now help discover, aggregate, compare, and navigate scholarly relationships.

---

## 4. Peer review remained part of the persistent digital scholarly record

The networked review systems developed during the emergence period continued to mature.

OpenReview, for example, currently supports configurable forms of peer review, publication management, access, and ongoing discussion associated with papers. ([OpenReview](https://openreview.net/about?utm_source=chatgpt.com))

This means that the scholarly record can include not merely:

$$
\boxed{\text{final paper}}
$$

but potentially:

$$
\boxed{
\text{submission}
+
\text{reviews}
+
\text{author responses}
+
\text{discussion}
+
\text{revisions}
}.
$$

This represents a continuation of the earlier transformation from **publication as a single event** toward **publication as an observable process**.

---

## 5. Models became reusable research products, not merely reported results

Before networked AI scholarship, a paper might explain a model architecture and report its performance.

After the development of mature model-sharing infrastructure, researchers could increasingly distribute the **trained computational object itself**.

Another researcher could then:

$$
\text{download}
\rightarrow
\text{evaluate}
\rightarrow
\text{fine-tune}
\rightarrow
\text{modify}
\rightarrow
\text{redistribute}.
$$

This changed scholarly communication profoundly.

The recipient of research was no longer merely a **reader**.

The recipient could also become:

- a user;
- reproducer;
- developer;
- evaluator;
- adapter;
- downstream model creator.

Research communication therefore became increasingly inseparable from **research reuse**.

---

## 6. Documentation became attached to individual research artifacts

The mature system also developed more specialized forms of documentation.

Instead of expecting one paper to document everything, information could be distributed among:

- paper;
- model card;
- dataset card;
- source-code documentation;
- repository metadata;
- benchmark record;
- evaluation report.

For example, current model cards can document training information, datasets, intended uses, limitations, and evaluation results, while dataset cards provide information intended to help users understand a dataset's composition and appropriate use. ([Hugging Face](https://huggingface.co/docs/hub/model-cards?utm_source=chatgpt.com))

The scholarly object therefore became **modular**.

Rather than:

$$
\text{one document contains the research},
$$

the newer model is:

$$
\text{research knowledge is distributed across connected artifacts}.
$$

---

# 7. AI scholarship became increasingly platform-mediated

A further consequence was the growing importance of digital platforms as intermediaries.

Researchers increasingly depend on platforms for:

- preprint distribution;
- peer review;
- code hosting;
- model distribution;
- dataset distribution;
- benchmark comparison;
- discussion;
- discovery.

This produces an apparent paradox.

Networked scholarship is geographically decentralized:

$$
\text{researchers worldwide}
\leftrightarrow
\text{Internet}.
$$

But it can also become technologically concentrated:

$$
\text{many researchers}
\rightarrow
\text{a relatively small number of major platforms}.
$$

Thus, after the emergence phase, questions concerning **platform governance, preservation, interoperability, moderation, persistence, and control of scholarly infrastructure** became increasingly important.

---

## 8. The scale of available research artifacts increased dramatically

Another post-emergence development has been sheer scale.

Modern AI platforms contain enormous collections of models, datasets, and applications. Hugging Face's current documentation, for example, describes a Hub containing millions of models and very large collections of datasets and AI applications. ([Hugging Face](https://huggingface.co/docs/hub/index?utm_source=chatgpt.com))

This creates both benefits and problems.

More research artifacts mean:

$$
\text{greater access}
+
\text{greater reuse}
+
\text{more opportunities for collaboration}.
$$

But also:

$$
\text{information overload}
+
\text{discovery problems}
+
\text{quality-control problems}.
$$

Networked scholarship therefore created demand for increasingly sophisticated search, recommendation, classification, and synthesis mechanisms.

---

# 9. AI began mediating scholarly communication itself

This is perhaps the most important post-emergence development.

Originally:

$$
\text{AI}=\text{subject of scholarly communication}.
$$

Increasingly:

$$
\text{AI}
=
\text{subject}
+
\text{tool for scholarly communication}.
$$

AI systems can now assist with activities such as:

- literature search;
- semantic retrieval;
- summarization;
- synthesis;
- code interpretation;
- data analysis;
- manuscript preparation;
- interaction with computational research artifacts.

Thus, the network is no longer merely connecting **human scholars and digital objects**.

It increasingly contains AI systems acting as intermediaries between researchers and those objects.

---

# 10. Research papers began becoming interactive computational objects

A particularly recent development extends this trend substantially.

On **September 16, 2026**, *Nature* published work describing **Paper2Agent**, a system designed to transform papers together with their associated code, datasets, supplementary materials, and workflows into interactive AI agents. These agents can answer questions and, where the underlying research permits, execute methods and apply them to new data. ([Nature](https://www.nature.com/articles/s41586-026-11044-y?utm_source=chatgpt.com))

Conceptually, this extends the historical progression:

$$
\text{printed document}
$$

$$
\downarrow
$$

$$
\text{digital document}
$$

$$
\downarrow
$$

$$
\text{linked research object}
$$

$$
\downarrow
$$

$$
\text{machine-readable research object}
$$

$$
\downarrow
$$

$$
\boxed{\text{interactive executable research object}}.
$$

The *Nature* study explicitly describes this as moving from passive research artifacts toward systems that can support interaction, reuse, and execution. ([Nature](https://www.nature.com/articles/s41586-026-11044-y?utm_source=chatgpt.com))

This is still an emerging development rather than the universal form of scholarly publishing, but it represents an important continuation of the networked-scholarship trajectory.

---

## 11. New problems also became more visible

The maturation of networked scholarship did not eliminate difficulties. Instead, it introduced or amplified several problems.

These include:

- **information overload** - researchers face more papers, repositories, datasets, and models than they can manually inspect;
- **version ambiguity** - a paper, codebase, dataset, or model may change independently;
- **artifact persistence** - repositories and links can disappear;
- **reproducibility barriers** - code may be available while compute, data, or dependencies remain inaccessible;
- **platform dependence** - important scholarly infrastructure may depend on particular organizations;
- **benchmark concentration** - researchers may repeatedly optimize around the same evaluation systems;
- **resource inequality** - access to papers or code does not imply access to the computing resources needed to reproduce large-scale AI experiments;
- **proprietary research artifacts** - papers may describe systems whose training data, model weights, or underlying infrastructure are not fully available.

Thus:

$$
\text{networked}
\neq
\text{fully open}
\neq
\text{fully reproducible}.
$$

The maturation period has therefore involved not merely expanding scholarly networks but confronting the limitations of those networks.

---

# 12. The scholarly unit continued changing

The overall development can be summarized through the changing unit of scholarship.

### Before networked scholarly communication

$$
\boxed{\text{paper}}
$$

### During its emergence

$$
\boxed{
\text{paper}
+
\text{code}
+
\text{data}
+
\text{reviews}
}
$$

### After its emergence

$$
\boxed{
\text{networked research object}
=
\text{paper}
+
\text{code}
+
\text{data}
+
\text{model}
+
\text{metadata}
+
\text{reviews}
+
\text{benchmarks}
+
\text{applications}
+
\text{version history}
}
$$

### Emerging next stage

$$
\boxed{
\text{interactive/agentic research object}
}
$$

## A concise historical periodization

| Period | Character of scholarly communication |
|---|---|
| **Before early 1990s** | Primarily print-, conference-, and institution-centered |
| **1990s** | Electronic journals, repositories, and preprints emerge |
| **2000s** | Digital scholarly infrastructure consolidates |
| **2010s** | Code, datasets, reviews, benchmarks, and models become interconnected |
| **Around 2020 onward** | Networked scholarly communication becomes mature infrastructure |
| **Mid-2020s onward** | AI increasingly mediates and interacts with the scholarly network |

### In summary

What occurred after the emergence of networked scholarly communication in AI was principally **maturation and extension**. The network became larger, more structured, more artifact-centered, and increasingly machine-readable. Models and datasets became independent scholarly objects; platforms integrated papers with models, data, applications, and discussions; peer-review histories remained digitally accessible; and AI systems themselves began helping researchers navigate and operate on the scholarly network.

The historical progression can therefore be summarized as:

$$
\boxed{\text{emergence of a scholarly network}}
\rightarrow
\boxed{\text{institutionalization of that network}}
\rightarrow
\boxed{\text{machine-readable research ecosystems}}
\rightarrow
\boxed{\text{increasingly AI-mediated and interactive scholarship}}.
$$

So, after its formative emergence, **networked scholarly communication did not end; it became the underlying infrastructure upon which contemporary AI research communication increasingly operates**.

---

**Sources:**

- [Paper Pages · Hugging Face](https://huggingface.co/docs/hub/paper-pages?utm_source=chatgpt.com)
- [About | OpenReview](https://openreview.net/about?utm_source=chatgpt.com)
- [Reimagining research papers as interactive and reliable AI agents | Nature](https://www.nature.com/articles/s41586-026-11044-y?utm_source=chatgpt.com)

## Prompt:
9/20/2026, 12:47:45 PM

What were the causes of the emergence of networked scholarly communication in artificial intelligence?

## Response:
9/20/2026, 12:47:49 PM

The causes were cumulative rather than singular. The strongest explanation combines **technological change, the computational character of AI, the speed of the field, open-access pressures, reproducibility concerns, and the need to connect papers with reusable research artifacts**.

# Causes of the Emergence of Networked Scholarly Communication in Artificial Intelligence

The emergence of **networked scholarly communication in artificial intelligence** was caused not by a single event but by the convergence of several technological, scientific, institutional, economic, and cultural developments. The most important underlying change was a mismatch between the **traditional document-centered publication system** and the increasingly **rapid, computational, collaborative, and artifact-dependent character of AI research**.

A useful distinction is between **enabling conditions** and **direct pressures**:

$$
\text{digital networks and the Web}
+
\text{changes in AI research}
+
\text{changes in scholarly norms}
\rightarrow
\text{networked scholarly communication}.
$$

## 1. The Internet and World Wide Web made networked scholarship technically possible

The most basic enabling cause was the development of digital networking.

Before widespread Internet access, scholarly communication depended heavily on printed journals, conference proceedings, technical reports, postal distribution, and institutional libraries. Computer networks drastically reduced the cost and time required to distribute research.

Researchers could increasingly:

- transmit manuscripts electronically;
- place papers on FTP servers;
- maintain electronic archives;
- distribute work globally;
- search collections remotely;
- update materials without reprinting them.

The history of the *Journal of Artificial Intelligence Research* is particularly instructive. Its founders reported that the growing popularity of the Internet was a **causal factor** in establishing the journal and that the existing practice of AI researchers putting papers on FTP sites helped inspire a systematic electronic AI journal. ([JAIR](https://jair.org/public/resources/jairfive.pdf?utm_source=chatgpt.com))

Thus, the first condition was:

$$
\boxed{\text{digital networking lowered the barriers to scholarly distribution}}
$$

Without this technological transformation, the later system of linked papers, code, datasets, models, and reviews would have been difficult to construct.

---

## 2. Electronic preprints separated dissemination from formal certification

A second major cause was the rise of the **preprint model**.

Traditionally, dissemination generally followed formal editorial and peer-review procedures:

$$
\text{research}
\rightarrow
\text{submission}
\rightarrow
\text{review}
\rightarrow
\text{publication}
\rightarrow
\text{distribution}.
$$

Electronic preprints allowed:

$$
\text{research}
\rightarrow
\boxed{\text{public dissemination}}
\rightarrow
\text{review and publication later}.
$$

ArXiv, launched in 1991, demonstrated that scientific findings could be circulated rapidly and inexpensively over the Internet before formal peer-reviewed publication. A historical analysis of preprints describes this rapid and broad dissemination as a central advantage of online preprint systems. ([arXiv](https://arxiv.org/abs/2102.09066?utm_source=chatgpt.com))

Although arXiv originated in physics rather than AI, its communication model became highly influential in computer science and machine learning.

This produced an important structural change:

$$
\boxed{\text{dissemination} \neq \text{certification}}
$$

A research result could enter the scholarly conversation before receiving formal publication status.

---

# 3. AI research accelerated faster than traditional publication cycles

A particularly important AI-specific cause was the **speed of research development**.

Machine learning became strongly conference-oriented, with research communities organized around recurring submission deadlines and rapid cycles of:

$$
\text{experiment}
\rightarrow
\text{paper}
\rightarrow
\text{conference}
\rightarrow
\text{new experiment}.
$$

Traditional publication mechanisms could become comparatively slow relative to the rate at which new techniques and results appeared.

Rapid electronic dissemination consequently became advantageous because researchers wanted:

- faster awareness of new methods;
- faster feedback;
- faster incorporation of results into subsequent work;
- public records of recent research;
- reduced delay between discovery and community access.

The more rapidly the field developed, the greater the value of networked dissemination.

This produced a reinforcing relationship:

$$
\text{rapid AI research}
\rightarrow
\text{demand for rapid communication}
\rightarrow
\text{preprints and digital platforms}
\rightarrow
\text{even faster circulation of research}.
$$

---

# 4. AI became fundamentally computational

This is probably the most important **scientific** cause.

A conventional article can communicate a theoretical argument through prose, equations, figures, and references. Experimental machine-learning research often depends upon considerably more.

A result can be modeled schematically as:

$$
R=f(D,C,H,E,S,M),
$$

where:

- $D$ = dataset;
- $C$ = implementation code;
- $H$ = hyperparameters;
- $E$ = evaluation procedure;
- $S$ = software and hardware environment;
- $M$ = trained model.

Suppose a paper reports that a new system achieves 91.8% accuracy. Reproducing or critically evaluating that claim might require knowing:

- the exact dataset version;
- preprocessing procedures;
- data splits;
- training code;
- optimization settings;
- random seeds;
- software dependencies;
- model checkpoint;
- evaluation script;
- hardware or computational resources.

A conventional paper can describe these components but cannot always adequately embody them.

Therefore:

$$
\boxed{\text{paper alone became increasingly insufficient}}
$$

and communication expanded toward:

$$
\boxed{
\text{paper}
+
\text{code}
+
\text{data}
+
\text{model}
+
\text{experimental metadata}
}.
$$

This computational character of AI created a strong internal pressure toward networked scholarship.

---

# 5. Reproducibility concerns encouraged links between papers and research artifacts

As machine learning became more experimental, **reproducibility** became an increasingly important concern.

A scientific result is easier to verify when other researchers can inspect or reconstruct:

- methods;
- software;
- data;
- experimental settings;
- evaluation procedures.

The NeurIPS reproducibility program illustrates this institutional response. In 2019, NeurIPS introduced a program containing a **reproducibility checklist, code-submission policy, and community reproducibility challenge**. ([NeurIPS](https://neurips.cc/Conferences/2019/CallForPapers?utm_source=chatgpt.com))

Current NeurIPS guidance explicitly addresses access to code and data, experimental details, model access, checkpoints, dependencies, and instructions needed to reproduce results. ([NeurIPS](https://neurips.cc/public/guides/PaperChecklist?utm_source=chatgpt.com))

This changed the implied standard of scholarly communication from:

> “Explain what you did.”

toward:

> “Provide enough connected evidence and artifacts for others to inspect, verify, or reproduce what you did.”

Thus, reproducibility transformed networking from a convenience into part of the **epistemic infrastructure of AI research**.

---

# 6. Open-access pressures encouraged alternative publication systems

An economic and institutional cause was dissatisfaction with restricted access to scholarly literature.

Electronic distribution demonstrated that scientific articles could be made available globally at relatively low distribution cost. This encouraged experiments with scholarly publishing models that did not rely entirely on expensive subscription access.

The history of the *Journal of Machine Learning Research* is particularly explicit. JMLR was founded in 2000 with the goal of making machine-learning research **freely available through the Web**. Its history also records concerns within the field about high subscription prices and closed access associated with conventional publishing. ([Journal of Machine Learning Research](https://www.jmlr.org/history.html?utm_source=chatgpt.com))

The resulting incentive was:

$$
\text{restricted conventional access}
+
\text{low-cost Web distribution}
\rightarrow
\text{open electronic publication}.
$$

Open access and networked scholarship are not identical, but the growth of open-access norms strongly encouraged network-based scholarly infrastructure.

---

# 7. AI research became increasingly collaborative and geographically distributed

Modern AI research frequently involves researchers distributed among:

- universities;
- industrial laboratories;
- nonprofit institutes;
- international collaborations;
- open-source communities.

A geographically dispersed research community requires mechanisms for exchanging scholarly material independently of physical location.

Digital networks provided:

$$
\text{global access}
+
\text{asynchronous communication}
+
\text{shared repositories}
+
\text{version control}
+
\text{persistent links}.
$$

The social structure of research therefore increasingly matched the technical structure of the Internet.

Instead of scholarship being organized primarily around:

$$
\text{laboratory}
\rightarrow
\text{local institution}
\rightarrow
\text{publication},
$$

it could operate as:

$$
\text{distributed researchers}
\leftrightarrow
\text{shared digital artifacts}.
$$

---

# 8. The rise of software reuse changed what researchers wanted from publications

Another important cause was that researchers increasingly wanted to **reuse** previous research, not merely read about it.

A modern machine-learning researcher may want to:

- download an implementation;
- rerun an experiment;
- fine-tune a model;
- modify an architecture;
- use an existing dataset;
- reproduce a benchmark result;
- incorporate a library into another system.

This is a fundamentally different relationship to scholarship.

Traditional communication assumes:

$$
\text{publication} \rightarrow \text{reader}.
$$

Computational scholarship increasingly assumes:

$$
\text{research artifact}
\rightarrow
\text{reader}
\rightarrow
\text{user}
\rightarrow
\text{modifier}
\rightarrow
\text{new researcher}.
$$

Reusable scholarship therefore requires infrastructure such as:

- persistent repositories;
- version histories;
- executable code;
- licenses;
- documentation;
- structured metadata.

The demand for **reuse** naturally encouraged networked research objects.

---

# 9. Datasets became central to knowledge production

As machine learning became increasingly data-driven, **datasets became scientifically significant artifacts in their own right**.

A dataset embodies choices concerning:

- sampling;
- labeling;
- categories;
- inclusion and exclusion;
- measurement;
- preprocessing.

Researchers therefore increasingly needed to identify and document datasets separately from papers.

The scholarly relationship became:

$$
\text{Paper A}
\xrightarrow{\text{uses}}
\text{Dataset X},
$$

rather than simply mentioning Dataset X somewhere in the prose.

This created another type of node in the scholarly network.

---

# 10. Benchmark culture created relationships that ordinary citations could not represent

AI also became heavily organized around shared **tasks, benchmarks, and evaluation metrics**.

Suppose several models are evaluated on benchmark $B$:

$$
M_1(B)=82.4,
\qquad
M_2(B)=84.1,
\qquad
M_3(B)=85.0.
$$

Those models are now intellectually connected through a common experimental reference point even if their corresponding papers do not directly cite one another.

Traditional bibliographic systems primarily represented:

$$
\text{Paper A}
\xrightarrow{\text{cites}}
\text{Paper B}.
$$

AI increasingly required representation of relationships such as:

$$
\text{Model A}
\xrightarrow{\text{evaluated on}}
\text{Benchmark B},
$$

and

$$
\text{Model A}
\xrightarrow{\text{trained on}}
\text{Dataset D}.
$$

This encouraged the development of scholarly systems organized around **artifact relationships**, not merely citation relationships.

---

# 11. The rapid growth of AI created an information-management problem

The increasing scale of AI research itself became another driver.

NeurIPS reported that submissions had been growing by roughly **40% annually over the preceding five years**, with more than **9,400 full-paper submissions in 2020**. ([NeurIPS Blog](https://blog.neurips.cc/2021/03/26/introducing-the-neurips-2021-paper-checklist/?utm_source=chatgpt.com))

When a research field produces very large numbers of papers, manual discovery becomes increasingly difficult.

Researchers require:

- searchable repositories;
- structured metadata;
- citation databases;
- topic classification;
- links to code and data;
- benchmark aggregation;
- recommendation and retrieval tools.

Thus, the scholarly network became necessary not merely for distributing research but for **organizing and navigating it**.

---

# 12. Digital platforms allowed previously separate scholarly functions to converge

Different digital technologies initially solved different problems:

| Infrastructure | Function |
|---|---|
| Preprint repositories | Rapid dissemination |
| Electronic journals | Formal publication |
| Conference platforms | Submission and review |
| Software repositories | Code and versioning |
| Data repositories | Dataset distribution |
| Benchmark systems | Comparative evaluation |
| Model repositories | Distribution of trained models |
| Metadata systems | Machine-readable relationships |

Over time these functions became interconnected.

That convergence was crucial.

The result was no longer simply a collection of online resources. It became a **scholarly ecosystem**:

$$
\text{paper}
\leftrightarrow
\text{review}
\leftrightarrow
\text{code}
\leftrightarrow
\text{dataset}
\leftrightarrow
\text{model}
\leftrightarrow
\text{benchmark}.
$$

---

# 13. Cultural norms shifted toward sharing and openness

Technology alone does not explain the phenomenon.

Researchers also developed stronger norms around:

- posting preprints;
- releasing code;
- sharing datasets;
- documenting models;
- publishing negative or reproducibility findings;
- making research available before formal proceedings appeared.

An analysis of arXiv's development argues that its success reflected both enabling technologies and research cultures in which collaboration and information sharing were increasingly important. ([arXiv](https://arxiv.org/abs/1709.07020?utm_source=chatgpt.com))

Thus, networked scholarly communication resulted from an interaction between **technical affordances and scholarly culture**.

---

## The causes can be organized into five levels

| Level | Cause | Effect |
|---|---|---|
| **Technological** | Internet, Web, repositories, version control | Made global digital communication technically possible |
| **Scientific** | Computational experiments, code, datasets, models, benchmarks | Made the paper alone insufficient |
| **Epistemic** | Reproducibility and verification requirements | Encouraged links between claims and underlying artifacts |
| **Institutional/economic** | Open-access concerns, conference culture, rapid publication cycles | Encouraged alternative publication infrastructures |
| **Social/cultural** | Global collaboration, sharing norms, rapid field growth | Increased demand for accessible and interconnected scholarship |

## The causal chain

The development can therefore be represented as:

$$
\boxed{\text{Internet and Web}}
$$

$$
\downarrow
$$

$$
\boxed{\text{rapid electronic dissemination}}
$$

$$
\downarrow
$$

$$
\boxed{\text{preprints and open electronic publishing}}
$$

$$
\downarrow
$$

$$
\boxed{\text{computational AI research}}
$$

$$
\downarrow
$$

$$
\boxed{\text{need to communicate code and data}}
$$

$$
\downarrow
$$

$$
\boxed{\text{reproducibility and artifact sharing}}
$$

$$
\downarrow
$$

$$
\boxed{\text{models, datasets, benchmarks, and reviews become linked}}
$$

$$
\downarrow
$$

$$
\boxed{\text{networked scholarly communication}}
$$

## Central explanation

The most fundamental cause was a **structural mismatch**.

Traditional scholarly publishing was designed principally for:

$$
\boxed{\text{communicating a document}}
$$

whereas modern AI increasingly required:

$$
\boxed{
\text{communicating an interconnected computational research process}
}.
$$

Once the scientific result depended on **papers, software, data, models, experimental settings, evaluation procedures, and reproducibility information simultaneously**, scholarly communication had to become correspondingly networked.

Therefore, the emergence of networked scholarly communication in AI can be explained as the combined consequence of **Internet technology, rapid growth of the field, computational research methods, open-access pressures, reproducibility requirements, global collaboration, reusable software and data, benchmark culture, and new digital scholarly platforms**. None alone was sufficient; together they transformed AI scholarship from a system centered on publishing documents into one centered increasingly on **interconnected research objects**.

---

**Sources:**

- [JAIR at Five](https://jair.org/public/resources/jairfive.pdf?utm_source=chatgpt.com)
- [Is preprint the future of science? A thirty year journey of online preprint services](https://arxiv.org/abs/2102.09066?utm_source=chatgpt.com)
- [NeurIPS 2019 Call for Papers](https://neurips.cc/Conferences/2019/CallForPapers?utm_source=chatgpt.com)
- [Journal of Machine Learning Research](https://www.jmlr.org/history.html?utm_source=chatgpt.com)
- [Introducing the NeurIPS 2021 Paper Checklist – NeurIPS Blog](https://blog.neurips.cc/2021/03/26/introducing-the-neurips-2021-paper-checklist/?utm_source=chatgpt.com)

## Prompt:
9/20/2026, 12:50:48 PM

What were the main events of the emergence of networked scholarly communication in artificial intelligence?

## Response:
9/20/2026, 12:50:51 PM

The main events can be organized as a sequence of infrastructure shifts: **electronic dissemination, preprint repositories, Web-native AI journals, shared computer-science archives, networked peer review, artifact sharing, and model/data platforms**.

## Main Events in the Emergence of Networked Scholarly Communication in Artificial Intelligence

The emergence of networked scholarly communication in AI was **not a single event**. It was a sequence of developments that progressively changed AI scholarship from a system centered on discrete publications into one connecting **papers, reviews, code, datasets, models, benchmarks, and other research artifacts**.

A useful chronological summary is:

| Date / period | Main event | Historical significance |
|---|---|---|
| **1991** | **Electronic preprint archive that became arXiv begins** | On August 14, 1991, the service that later became arXiv commenced operation. Although originally developed for physics, it established the preprint model later extensively adopted by computer science and machine learning: research could circulate electronically before formal publication. ([arXiv](https://arxiv.org/abs/1108.2700?utm_source=chatgpt.com)) |
| **1992-1993** | **Journal of Artificial Intelligence Research (JAIR) established** | One of the clearest AI-specific early events. Initial work began in 1992 and the journal emerged in 1993. Its founders explicitly identified increasing Internet use and AI researchers' practice of distributing papers through FTP as causes of the project. ([JAIR](https://jair.org/public/resources/jairfive.pdf?utm_source=chatgpt.com)) |
| **1998** | **Computing Research Repository (CoRR) created** | CoRR established a shared electronic archive for rapid dissemination and preservation of computer-science research. Its designers explicitly envisioned integration with other repositories and a broader scholarly digital-library infrastructure. ([arXiv](https://arxiv.org/abs/cs/9812020?utm_source=chatgpt.com)) |
| **2000** | **Journal of Machine Learning Research (JMLR) founded** | JMLR established a major machine-learning journal whose contents were freely available through the Web, showing that rigorous peer review, electronic publication, and open access could operate together. ([Journal of Machine Learning Research](https://www.jmlr.org/history.html?utm_source=chatgpt.com)) |
| **2000s-early 2010s** | **Research code and digital repositories become increasingly important** | AI research became progressively more computational, encouraging researchers to supplement papers with source code, data, supplementary files, and implementation documentation. The scholarly unit began expanding beyond the article itself. |
| **2013** | **OpenReview's conceptual foundations appear at an ICML peer-review workshop** | OpenReview grew from work presented at the 2013 ICML Peer Review Workshop. It extended digital scholarly communication from dissemination into the processes of peer review and scholarly discussion. ([OpenReview](https://openreview.net/about?utm_source=chatgpt.com)) |
| **2016-2017** | **ICLR develops open, networked reviewing and adopts OpenReview** | ICLR 2016 already used an open-reviewing model connecting preprints, reviews, comments, author responses, and revisions. For ICLR 2017, submissions moved to OpenReview, where papers could be revised, reviews were publicly visible, and the community could participate in discussion. ([ICLR](https://iclr.cc/archive/www/doku.php%3Fid%3Diclr2016%3Acfp.html?utm_source=chatgpt.com)) |
| **2018** | **Datasheets for Datasets proposed** | Gebru and colleagues proposed systematic documentation for datasets, treating the dataset itself as an independently documented scholarly object rather than merely something mentioned in a paper. ([arXiv](https://arxiv.org/abs/1803.09010?utm_source=chatgpt.com)) |
| **2018** | **Papers with Code develops a paper-code-benchmark network** | Papers with Code explicitly organized machine-learning scholarship around relationships among papers, implementations, datasets, methods, and evaluation tables. This made the research literature navigable as an artifact network rather than only as a citation network. ([Papers with Code](https://paperswithcode.com/about?utm_source=chatgpt.com)) |
| **2018-2019** | **Model Cards proposed** | Model Cards extended scholarly documentation to trained models, including intended uses, evaluation conditions, performance characteristics, and limitations. Models increasingly became research objects in their own right. ([arXiv](https://arxiv.org/abs/1810.03993?utm_source=chatgpt.com)) |
| **2019** | **NeurIPS introduces a formal reproducibility program** | NeurIPS added a reproducibility checklist, a new reproducibility chair, and an experimental code-submission policy. Accepted papers could therefore become formally connected to the computational evidence supporting them. ([NeurIPS](https://neurips.cc/Conferences/2019/CallForPapers?utm_source=chatgpt.com)) |
| **2020 and afterward** | **Code, data, checkpoints, and reproducibility materials become more institutionalized** | NeurIPS guidance increasingly encouraged training code, evaluation code, dependency information, reproducibility instructions, persistent datasets, and pretrained models. ([NeurIPS](https://neurips.cc/Conferences/2020/PaperInformation/CodeSubmissionPolicy?utm_source=chatgpt.com)) |
| **2020s** | **Integrated model and dataset hubs mature** | Modern research platforms increasingly connect papers directly to models, datasets, applications, metadata, and version histories. Hugging Face, for example, allows paper pages to connect with related models, datasets, and applications, while model cards encode links to datasets and papers. ([Hugging Face](https://huggingface.co/docs/hub/model-cards?utm_source=chatgpt.com)) |

### The major transitions behind these events

These events can be condensed into **five major historical transformations**.

**First: papers became electronic.**  
During the early 1990s, Internet distribution, preprint repositories, and electronic journals demonstrated that scientific communication did not have to depend primarily on printed publication.

$$
\text{printed paper}
\rightarrow
\text{electronic paper}
$$

**Second: dissemination became partly independent of publication.**  
Preprints allowed research to enter the scholarly conversation before conventional peer review and final publication.

$$
\text{research}
\rightarrow
\text{preprint}
\rightarrow
\text{community}
\rightarrow
\text{formal publication}
$$

**Third: peer review itself became networked.**  
Open-review systems connected papers to reviews, author responses, revisions, and public discussion.

$$
\text{paper}
\leftrightarrow
\text{reviews}
\leftrightarrow
\text{responses}
\leftrightarrow
\text{revisions}
$$

**Fourth: computational artifacts became part of scholarly communication.**  
During the 2010s, the scholarly record increasingly incorporated:

$$
\text{code}
+
\text{datasets}
+
\text{models}
+
\text{benchmarks}.
$$

Datasheets, model cards, Papers with Code, and reproducibility policies are especially important manifestations of this change.

**Fifth: these objects became integrated into research platforms.**  
By the 2020s, a single research paper could exist within a network such as:

$$
\boxed{\text{Paper}}
$$

$$
\updownarrow
$$

$$
\boxed{\text{Reviews}}
\quad
\boxed{\text{Code}}
\quad
\boxed{\text{Dataset}}
\quad
\boxed{\text{Model}}
\quad
\boxed{\text{Benchmark}}
\quad
\boxed{\text{Application}}
$$

Modern platforms can encode some of these relationships through machine-readable metadata-for example, linking a model to its training datasets or connecting models and datasets to the papers describing them. ([Hugging Face](https://huggingface.co/docs/hub/model-cards?utm_source=chatgpt.com))

### The most important events, reduced to a short list

If only the **principal milestones** are required, I would identify these:

1. **1991 - arXiv precursor begins:** establishes electronic preprint dissemination. ([arXiv](https://arxiv.org/abs/1108.2700?utm_source=chatgpt.com))  
2. **1993 - JAIR launches:** establishes an early Internet-based AI journal. ([JAIR](https://jair.org/public/resources/jairfive.pdf?utm_source=chatgpt.com))  
3. **1998 - CoRR begins:** creates common electronic repository infrastructure for computer science. ([arXiv](https://arxiv.org/abs/cs/9812020?utm_source=chatgpt.com))  
4. **2000 - JMLR founded:** establishes free Web-based machine-learning publishing. ([Journal of Machine Learning Research](https://www.jmlr.org/history.html?utm_source=chatgpt.com))  
5. **2013-2017 - OpenReview and ICLR:** network peer review, revision, and scholarly discussion. ([OpenReview](https://openreview.net/about?utm_source=chatgpt.com))  
6. **2018 - Datasheets, Papers with Code, and Model Cards:** datasets, code, benchmarks, and models become explicitly connected scholarly objects. ([arXiv](https://arxiv.org/abs/1803.09010?utm_source=chatgpt.com))  
7. **2019 - NeurIPS reproducibility program:** computational artifacts become increasingly integrated into formal publication and evaluation. ([NeurIPS](https://neurips.cc/Conferences/2019/CallForPapers?utm_source=chatgpt.com))  
8. **2020s - model/data hubs mature:** papers become nodes within broader networks of models, datasets, applications, metadata, and community interaction. ([Hugging Face](https://huggingface.co/docs/hub/paper-pages?utm_source=chatgpt.com))

The **central historical event was therefore not one invention**, but the cumulative transformation from:

$$
\boxed{\text{paper-centered scholarly communication}}
$$

to

$$
\boxed{\text{networked computational scholarly communication}}
$$

in which the scientific record consists increasingly of **interconnected publications, reviews, software, datasets, models, benchmarks, and reusable research artifacts**.

---

**Sources:**

- [It was twenty years ago today ...](https://arxiv.org/abs/1108.2700?utm_source=chatgpt.com)
- [JAIR at Five](https://jair.org/public/resources/jairfive.pdf?utm_source=chatgpt.com)
- [Journal of Machine Learning Research](https://www.jmlr.org/history.html?utm_source=chatgpt.com)
- [About | OpenReview](https://openreview.net/about?utm_source=chatgpt.com)
- [Call for Papers (Main Track) -](https://iclr.cc/archive/www/doku.php%3Fid%3Diclr2016%3Acfp.html?utm_source=chatgpt.com)
- [About Papers With Code | Papers With Code](https://paperswithcode.com/about?utm_source=chatgpt.com)
- [NeurIPS 2019 Call for Papers](https://neurips.cc/Conferences/2019/CallForPapers?utm_source=chatgpt.com)
- [Model Cards · Hugging Face](https://huggingface.co/docs/hub/model-cards?utm_source=chatgpt.com)

## Prompt:
9/20/2026, 12:52:24 PM

What were the effects of the emergence of networked scholarly communication in artificial intelligence?

## Response:
9/20/2026, 12:52:29 PM

The effects were broad: they changed **speed, access, reproducibility, collaboration, scholarly credit, evaluation, and the structure of the research record**. They also introduced new problems, including information overload, benchmark concentration, platform dependence, and unequal access to compute.

# Effects of the Emergence of Networked Scholarly Communication in Artificial Intelligence

The emergence of **networked scholarly communication in artificial intelligence** changed not merely how AI papers were distributed, but the **speed, structure, evaluation, reproducibility, accessibility, and cumulative development of AI research**.

Its most fundamental effect was the transition from a scholarly system organized mainly around individual publications to one organized around **interconnected research objects**:

$$
\text{paper}
\leftrightarrow
\text{code}
\leftrightarrow
\text{dataset}
\leftrightarrow
\text{model}
\leftrightarrow
\text{benchmark}
\leftrightarrow
\text{review}
\leftrightarrow
\text{later research}.
$$

The effects were both beneficial and problematic.

## 1. Research circulated much more rapidly

One of the most immediate effects was the **acceleration of scholarly dissemination**.

Under the older publication model:

$$
\text{research}
\rightarrow
\text{submission}
\rightarrow
\text{peer review}
\rightarrow
\text{publication}
\rightarrow
\text{readership}.
$$

Preprints allowed:

$$
\text{research}
\rightarrow
\text{preprint}
\rightarrow
\text{immediate readership}
\rightarrow
\text{peer review and publication later}.
$$

This became particularly pronounced in machine learning. A 2017 study found that more than **60% of published machine-learning papers** in the conferences studied had corresponding arXiv versions, and many had been posted before or during peer review. ([arXiv](https://arxiv.org/abs/1710.05225?utm_source=chatgpt.com))

As a result, researchers could learn about new techniques months before conventional publication would otherwise have made them available.

### Effect

$$
\boxed{\text{shorter communication cycle}}
$$

This contributed to the unusually rapid research cycles characteristic of contemporary AI.

---

## 2. Access to scholarship broadened

Networked communication also reduced the extent to which access depended on:

- owning printed proceedings;
- belonging to a well-funded institutional library;
- receiving private technical reports;
- subscribing to particular journals.

Preprints and open-access systems enabled researchers in geographically dispersed institutions to obtain research directly through the Internet.

This did not eliminate inequalities-computational resources remain highly unequal-but it substantially reduced one important barrier: **access to the research document itself**.

The result was a movement from:

$$
\text{institutionally restricted access}
$$

toward:

$$
\text{globally network-accessible research}.
$$

---

# 3. The scholarly paper ceased to be the sole research product

Perhaps the most important structural effect was the expansion of what counted as the **scholarly record**.

Previously, one could represent the principal scholarly unit approximately as:

$$
R=P,
$$

where $P$ is the publication.

Networked AI scholarship increasingly produces:

$$
R=\{P,C,D,M,E,B\},
$$

where:

- $P$ = paper;
- $C$ = code;
- $D$ = dataset;
- $M$ = model;
- $E$ = evaluation information;
- $B$ = benchmark relationships.

Modern model-card infrastructure, for example, can associate a trained model with its intended uses, limitations, training information, datasets, evaluation results, and relevant papers. ([Hugging Face](https://huggingface.co/docs/hub/model-cards?utm_source=chatgpt.com))

The effect was therefore a movement from **document-centered scholarship** toward **artifact-centered scholarship**.

---

## 4. Reproducibility became more central to publication practices

Once code, datasets, and computational environments could be shared, expectations concerning **reproducibility** changed.

A reader could increasingly ask not merely:

> Is the explanation persuasive?

but:

> Can I inspect or reconstruct the computational process that produced the result?

NeurIPS formalized this development in 2019 through a reproducibility program involving a code-submission policy, reproducibility challenge, and reproducibility checklist. Its subsequent checklist explicitly asked researchers about code, data, experimental details, compute resources, transparency, limitations, and reproducibility. ([arXiv](https://arxiv.org/abs/2003.12206?utm_source=chatgpt.com))

This encouraged a stronger connection between:

$$
\text{scientific claim}
$$

and

$$
\text{computational evidence underlying the claim}.
$$

It also changed research practice itself. NeurIPS stated that its checklist was intended to influence how researchers conduct and document their work, not merely what they report after experiments are completed. ([NeurIPS Blog](https://blog.neurips.cc/2021/03/26/introducing-the-neurips-2021-paper-checklist/?utm_source=chatgpt.com))

---

# 5. Research became easier to reuse and extend

Traditional scholarly communication largely assumes a **reader**.

Networked computational scholarship creates additional roles:

$$
\text{reader}
\rightarrow
\text{user}
\rightarrow
\text{reproducer}
\rightarrow
\text{modifier}
\rightarrow
\text{developer}.
$$

A researcher can now potentially:

- download another group's implementation;
- reproduce an experiment;
- fine-tune an existing model;
- adapt a dataset;
- extend a benchmark;
- incorporate a model into another project.

Code-sharing guidelines developed in the machine-learning community explicitly emphasize components such as dependencies, training code, evaluation code, pretrained models, and reproducibility instructions to make it easier for others to build on existing work. ([GitHub](https://github.com/paperswithcode/releasing-research-code?utm_source=chatgpt.com))

This substantially increased the **cumulative character of AI research**.

Instead of independently rebuilding everything from first principles, researchers could construct new work on top of existing computational artifacts.

---

## 6. Peer review became more visible and interactive

Networked communication also affected **scientific evaluation**.

Traditional peer review often leaves only the final paper publicly visible.

Platforms such as OpenReview can preserve:

$$
\text{submission}
+
\text{reviews}
+
\text{author responses}
+
\text{discussion}
+
\text{decision}.
$$

OpenReview explicitly supports configurable open peer review, open publishing, free access, and continuing discussion associated with papers. ([OpenReview](https://openreview.net/about?utm_source=chatgpt.com))

Not every conference makes all reviews public. Nevertheless, even closed-review configurations can benefit from persistent, structured reviewer-author interaction. For NeurIPS 2021, for example, OpenReview supported rolling author-reviewer discussion rather than a single static author response. ([OpenReview](https://docs.openreview.net/reports/conferences/openreview-neurips-2021-summary-report?utm_source=chatgpt.com))

The effect was to transform peer review from a purely private exchange into, in some venues, a **networked scholarly object in its own right**.

---

# 7. Benchmarks became powerful organizers of AI research

Networked scholarship also strengthened **benchmark culture**.

Researchers could compare many models against shared tasks, datasets, and metrics:

$$
M_1(D)=81.7,
\qquad
M_2(D)=84.2,
\qquad
M_3(D)=86.1.
$$

This made progress easier to quantify and compare.

A large study covering **3,765 AI benchmarks** found that benchmarks had become central to measuring and steering AI progress. ([Nature](https://www.nature.com/articles/s41467-022-34591-0?utm_source=chatgpt.com))

This had a substantial organizational effect:

$$
\text{research communities}
\rightarrow
\text{shared tasks}
\rightarrow
\text{common benchmarks}
\rightarrow
\text{comparable results}.
$$

But this effect has an important negative side.

The same study found problems including:

- rapid benchmark saturation;
- benchmarks that receive little adoption;
- benchmark overfitting concerns;
- increasing concentration in benchmark creation. ([Nature](https://www.nature.com/articles/s41467-022-34591-0?utm_source=chatgpt.com))

Thus, networked evaluation can help define progress while simultaneously **narrowing what the field recognizes as progress**.

---

# 8. Visibility and scholarly influence became more network-dependent

Preprints and online dissemination also changed **how research attracts attention**.

A paper is no longer discovered only by appearing in a journal issue or conference proceeding. Its visibility can depend on:

- when it appears online;
- repository indexing;
- links from code repositories;
- benchmark results;
- model adoption;
- online discussion;
- recommendation systems.

A study of computer-science papers found that papers posted to arXiv before acceptance had substantially higher subsequent citation counts than papers posted after acceptance, although the authors explicitly cautioned that the result was **associational rather than proof of causation**. ([arXiv](https://arxiv.org/abs/1805.05238?utm_source=chatgpt.com))

Consequently, the scholarly communication network does not merely distribute attention-it can influence **where attention accumulates**.

---

# 9. Scholarly credit expanded beyond conventional papers

Traditional academic recognition concentrates heavily on:

- authorship;
- venue prestige;
- citation counts.

Networked AI scholarship increased the visibility of other contributions:

- dataset creation;
- open-source software;
- pretrained models;
- benchmark design;
- model documentation;
- reproducibility work.

A dataset or software library may become foundational to hundreds of later papers even when its contribution does not resemble a conventional theoretical publication.

This helped broaden the conception of a scholarly contribution from:

$$
\boxed{\text{write a paper}}
$$

toward:

$$
\boxed{\text{produce a reusable research artifact}}.
$$

The academic reward system has not necessarily adjusted completely to this change, but the artifacts themselves have become much more visible.

---

# 10. The literature became easier to navigate computationally

Once papers, models, datasets, and other objects acquired structured metadata, scholarly relationships became increasingly **machine-readable**.

A system can encode relationships such as:

$$
\text{Model M}
\xrightarrow{\text{uses}}
\text{Dataset D},
$$

or:

$$
\text{Model M}
\xrightarrow{\text{described by}}
\text{Paper P}.
$$

For example, model and dataset cards can link artifacts to papers and enable navigation among other models associated with the same research. ([Hugging Face](https://huggingface.co/docs/hub/model-cards?utm_source=chatgpt.com))

This produces an important transition:

$$
\text{scholarship readable by humans}
$$

toward

$$
\text{scholarship readable by humans and computational systems}.
$$

That development underlies modern semantic search, automated literature discovery, research graphs, and increasingly AI-assisted research tools.

---

# 11. Information overload became substantially worse

Rapid distribution has an obvious consequence: **more material reaches researchers more quickly**.

The scale of machine-learning publication illustrates the problem. NeurIPS reported more than **9,400 full-paper submissions in 2020**, after several years of approximately 40% annual submission growth. ([NeurIPS Blog](https://blog.neurips.cc/2021/03/26/introducing-the-neurips-2021-paper-checklist/?utm_source=chatgpt.com))

Networked scholarly communication therefore produces a paradox:

$$
\text{easier publication and discovery}
\rightarrow
\text{more available information}
\rightarrow
\text{greater difficulty reading everything}.
$$

This increased the importance of:

- search engines;
- recommendation systems;
- bibliographic databases;
- automated summarization;
- semantic retrieval;
- AI-assisted literature review.

The scholarly network solved one problem-**scarcity of access**-while intensifying another-**scarcity of attention**.

---

# 12. The scholarly record became more dynamic but also more complicated

Traditional publications are comparatively stable.

Networked research artifacts may change independently:

- the preprint may be revised;
- the conference paper may differ from the preprint;
- the code repository may receive updates;
- a model checkpoint may change;
- the dataset may be corrected;
- dependencies may become obsolete.

Thus:

$$
\text{fixed scholarly object}
\rightarrow
\text{versioned scholarly ecosystem}.
$$

This improves correction and maintenance but creates problems of **provenance and version control**.

A reader may need to determine:

> Which version of the paper corresponds to which version of the code and which model checkpoint?

This is a fundamentally different archival problem from preserving a printed article.

---

# 13. Platform dependence increased

Networked scholarship also created dependence on digital infrastructures.

Research activity increasingly occurs through:

- preprint repositories;
- review platforms;
- software hosts;
- dataset repositories;
- model hubs;
- benchmark systems.

This creates a tension:

$$
\text{geographically decentralized scholarship}
$$

can nevertheless become

$$
\text{technologically dependent on centralized platforms}.
$$

Consequently, questions concerning preservation, governance, metadata standards, interoperability, moderation, and long-term institutional control became increasingly important.

---

# 14. Open access did not eliminate inequality

One of the most important limitations is that **access to information and capacity to reproduce research are not equivalent**.

A paper, source code, and model architecture can all be freely available while reproducing the underlying experiment requires:

- expensive accelerators;
- large compute clusters;
- substantial cloud budgets;
- inaccessible training datasets;
- proprietary infrastructure.

Therefore:

$$
\boxed{\text{open communication} \neq \text{equal research capacity}}.
$$

This issue has become particularly consequential with large foundation models.

Networked scholarly communication can democratize **knowledge access** without necessarily democratizing **experimental capability**.

---

# 15. AI itself eventually became part of the communication network

A further effect became especially visible in the 2020s.

Originally:

$$
\text{AI}=\text{subject being communicated}.
$$

Increasingly:

$$
\text{AI}=
\text{subject}
+
\text{tool for navigating scholarly communication}.
$$

AI systems can now assist with:

- literature retrieval;
- semantic search;
- summarization;
- synthesis;
- code analysis;
- scholarly question answering;
- interaction with research artifacts.

This development depends heavily on the preceding creation of **digitized, searchable, structured, interconnected scholarly corpora**.

In other words, networked scholarly communication helped create the informational environment in which AI systems could themselves become research intermediaries.

---

## Overall effects

The major consequences can be summarized as follows:

| Effect | Benefit | Associated problem |
|---|---|---|
| **Faster dissemination** | New findings circulate rapidly | Unreviewed findings can spread rapidly |
| **Broader access** | More researchers can obtain scholarship | Access to compute remains unequal |
| **Code/data/model sharing** | Easier reproduction and reuse | Artifacts can disappear or become obsolete |
| **Networked peer review** | More visible and interactive evaluation | Greater complexity and reviewer workload |
| **Benchmarking** | Comparable measures of progress | Saturation, overfitting, and narrow incentives |
| **Machine-readable metadata** | Better discovery and automation | Dependence on metadata quality and platforms |
| **Versioning** | Research can be corrected and updated | Provenance becomes harder to track |
| **Rapid research growth** | Faster cumulative innovation | Severe information overload |
| **Reusable artifacts** | Others can build directly on previous work | Academic credit may not adequately recognize artifact creators |
| **AI-mediated scholarship** | Powerful search and synthesis tools | Raises new questions about reliability and scholarly evaluation |

## The deepest effect

The most significant effect was ultimately **epistemological**: it changed what it means to communicate an AI research result.

Under the earlier model:

$$
\boxed{\text{To communicate research was principally to publish a paper.}}
$$

Under networked scholarly communication:

$$
\boxed{
\text{To communicate research increasingly means connecting a claim to its data, code, model, evaluation, review history, and subsequent reuse.}
}
$$

The emergence therefore transformed AI scholarship from a system of **relatively isolated documents** into an evolving **network of evidence, computational artifacts, evaluations, and scholarly interactions**. It made research faster, more accessible, reusable, and potentially more transparent, while simultaneously creating new difficulties involving information overload, platform concentration, benchmarking incentives, preservation, version control, and unequal computational resources.

---

**Sources:**

- [Popularity of arXiv.org within Computer Science](https://arxiv.org/abs/1710.05225?utm_source=chatgpt.com)
- [Model Cards · Hugging Face](https://huggingface.co/docs/hub/model-cards?utm_source=chatgpt.com)
- [Introducing the NeurIPS 2021 Paper Checklist – NeurIPS Blog](https://blog.neurips.cc/2021/03/26/introducing-the-neurips-2021-paper-checklist/?utm_source=chatgpt.com)
- [GitHub - paperswithcode/releasing-research-code: Tips for releasing research code in Machine Learning (with official NeurIPS 2020 recommendations) · GitHub](https://github.com/paperswithcode/releasing-research-code?utm_source=chatgpt.com)
- [About | OpenReview](https://openreview.net/about?utm_source=chatgpt.com)
- [OpenReview NeurIPS 2021 Summary Report | OpenReview](https://docs.openreview.net/reports/conferences/openreview-neurips-2021-summary-report?utm_source=chatgpt.com)
- [Mapping global dynamics of benchmark creation and saturation in artificial intelligence | Nature Communications](https://www.nature.com/articles/s41467-022-34591-0?utm_source=chatgpt.com)

## Prompt:
9/20/2026, 12:54:25 PM

What forms our understanding of the emergence of networked scholarly communication in artificial intelligence?

## Response:
9/20/2026, 12:54:28 PM

Our understanding is formed by **multiple kinds of evidence rather than by one canonical history**. The strongest account combines institutional records, platform histories, publication practices, archival traces, bibliometric studies, reproducibility initiatives, and scholarship on digital/open science.

# What Forms Our Understanding of the Emergence of Networked Scholarly Communication in Artificial Intelligence?

Our understanding of the **emergence of networked scholarly communication in artificial intelligence** is formed by several different kinds of historical evidence and analytical perspectives. There is no single document or event that defines the phenomenon. Instead, we reconstruct it by examining **technologies, institutions, scholarly practices, research artifacts, policies, publication data, and theories of digital scholarship together**.

A useful formulation is:

$$
\text{historical understanding}
=
\text{documents}
+
\text{infrastructure}
+
\text{practices}
+
\text{quantitative evidence}
+
\text{institutional change}
+
\text{scholarly interpretation}.
$$

## 1. Historical records of electronic publishing

One important source is the documentary record left by the institutions that pioneered electronic scholarly communication.

For example, the history of **JAIR** provides unusually direct evidence about early AI-specific electronic publishing. Its founders state that increasing Internet use was a causal factor in the journal's establishment and that AI researchers were already putting papers on FTP servers before the journal began in 1993. ([JAIR](https://jair.org/public/resources/jairfive.pdf?utm_source=chatgpt.com))

Records such as these tell us:

- when new communication practices appeared;
- what problems researchers were trying to solve;
- which technologies they used;
- how researchers themselves understood the transition.

They allow historians to distinguish later interpretations from what participants actually said at the time.

---

## 2. The history of repositories and preprint culture

Repositories provide another major source of evidence.

The rise of electronic preprints showed that scholarly dissemination could become partly independent of formal publication. By examining:

- repository launch dates;
- submission records;
- disciplinary categories;
- version histories;
- download patterns;
- relationships between preprints and published papers,

we can reconstruct how networked distribution became part of scholarly practice.

This is important because one of the defining changes was:

$$
\text{publication first, dissemination later}
$$

becoming increasingly:

$$
\text{dissemination first, certification later}.
$$

The historical importance lies not merely in the existence of digital files but in the **change in scholarly workflow**.

---

## 3. The histories of AI and machine-learning journals

Journal histories also reveal institutional change.

For example, **JMLR was founded in 2000 with the explicit objective of making machine-learning research freely available to the research community through the Web**. Its own institutional history links its creation to earlier experiments such as JAIR. ([Journal of Machine Learning Research](https://jmlr.org/history.html?utm_source=chatgpt.com))

Evidence of this kind shows that networked scholarly communication was not simply an accidental consequence of new technology. Researchers deliberately redesigned publishing institutions around:

- electronic distribution;
- broad access;
- rapid publication;
- disciplinary communities.

Therefore, institutional history forms an important part of our understanding.

---

# 4. Changes in peer-review infrastructure

We also understand the emergence by examining changes in **how research was evaluated**.

OpenReview is especially informative. It traces its origins to work presented at an **ICML peer-review workshop in 2013** and was explicitly designed around experimentation with scholarly review and communication. ([OpenReview](https://openreview.net/about?utm_source=chatgpt.com))

Platforms of this kind created relationships such as:

$$
\text{paper}
\leftrightarrow
\text{review}
\leftrightarrow
\text{author response}
\leftrightarrow
\text{revision}.
$$

These records reveal that networked scholarly communication expanded beyond simply distributing papers. **Peer review itself became part of the digital scholarly infrastructure.**

Thus, review platforms provide both:

1. **historical evidence** of changing scholarly institutions; and
2. **primary data** about how researchers actually communicate during evaluation.

---

# 5. Code, datasets, and models form another body of evidence

A major part of our understanding comes from observing the expansion of the scholarly record beyond publications.

Platforms and repositories increasingly connect:

$$
\text{papers}
\rightarrow
\text{code}
\rightarrow
\text{datasets}
\rightarrow
\text{models}
\rightarrow
\text{evaluations}.
$$

Papers with Code, for example, was explicitly organized around links among **papers and code, evaluation tables, methods, and datasets**. ([Papers with Code](https://paperswithcode.com/about?utm_source=chatgpt.com))

This provides concrete evidence of a major historical transformation.

If the scholarly record consisted only of digital papers, we would describe the development primarily as **electronic publishing**.

When papers become systematically connected to code, data, methods, benchmarks, and models, it becomes more appropriate to describe the system as **networked scholarship**.

---

## 6. Reproducibility policies reveal changing scholarly norms

Conference policies provide another particularly valuable source.

In **2019**, NeurIPS introduced a reproducibility checklist and experimented with a code-submission policy. ([NeurIPS](https://neurips.cc/Conferences/2019/CallForPapers?utm_source=chatgpt.com)) Contemporary NeurIPS requirements continue to address reproducibility, transparency, code, data, model access, and experimental details. ([NeurIPS](https://neurips.cc/public/guides/PaperChecklist?utm_source=chatgpt.com))

This evidence is important because policies reveal **normative change**.

They show what the research community increasingly considers necessary for adequately communicating scientific work.

The evolution can be represented as:

$$
\text{“describe the experiment”}
$$

becoming

$$
\text{“document enough of the experiment and its artifacts to make it verifiable.”}
$$

Thus, reproducibility policies help us identify when research artifacts became institutionally recognized components of scholarly communication rather than optional supplements.

---

# 7. Bibliometric and scientometric evidence

Our understanding is also formed quantitatively.

Researchers can measure changes such as:

- proportions of conference papers appearing as preprints;
- citation patterns;
- growth of repositories;
- frequency of code links;
- dataset reuse;
- benchmark adoption;
- collaborative authorship;
- publication volume.

These methods are generally called **bibliometrics** or **scientometrics**.

They are valuable because institutional histories tell us what organizations *intended*, whereas quantitative evidence helps show **what researchers actually did**.

For example, if preprint use rises dramatically within machine learning, that provides evidence that a new communication mechanism has moved from experimentation into ordinary disciplinary practice.

Thus:

$$
\text{institutional statement}
+
\text{behavioral data}
$$

provides stronger historical evidence than either alone.

---

# 8. The artifacts themselves constitute historical evidence

An unusual feature of digital scholarly communication is that much of its history remains visible within the infrastructure itself.

Researchers can study:

- repository timestamps;
- archived Web pages;
- version histories;
- commit histories;
- publication metadata;
- review records;
- dataset cards;
- model cards;
- citations;
- persistent identifiers.

These are analogous to archival documents in conventional history.

For example, a researcher examining the history of one AI project could reconstruct:

$$
\text{preprint v1}
\rightarrow
\text{code release}
\rightarrow
\text{conference submission}
\rightarrow
\text{reviews}
\rightarrow
\text{revised paper}
\rightarrow
\text{model release}
\rightarrow
\text{downstream adaptations}.
$$

The **digital trace itself becomes a historical source**.

---

# 9. Theoretical work on digital scholarship shapes our interpretation

Raw evidence alone does not tell us what the historical transformation means. Our understanding is also shaped by theories of scholarly communication.

Stevan Harnad's **1990** discussion of “scholarly skywriting” is important because it conceptualized electronic communication as potentially creating a **prepublication continuum of scientific inquiry**, rather than merely reproducing print publication electronically. ([Sage Journals](https://journals.sagepub.com/doi/10.1111/j.1467-9280.1990.tb00234.x?utm_source=chatgpt.com))

Christine Borgman's *Scholarship in the Digital Age* provides another influential perspective. Borgman treats digital scholarship as a combination of **technical, social, legal, economic, and institutional infrastructure**, emphasizing that the Internet supports increasingly distributed, collaborative, and data-intensive research. ([MIT Press](https://mitpress.mit.edu/9780262514903/scholarship-in-the-digital-age/?utm_source=chatgpt.com))

These perspectives help us recognize that the transformation was not simply:

$$
\text{paper} \rightarrow \text{PDF}.
$$

It was instead:

$$
\text{publication system}
\rightarrow
\text{information infrastructure}.
$$

That distinction strongly shapes how the history is interpreted.

---

# 10. Open-science scholarship provides another interpretive framework

The development is also understood through the history of **open science**.

The UNESCO Recommendation on Open Science, adopted in 2021, provides a useful mature formulation of this broader development. It treats scientific publications, research data, metadata, software, source code, workflows, repositories, and evaluation processes as interconnected components of scientific knowledge infrastructure. ([UNESCO](https://www.unesco.org/en/legal-affairs/recommendation-open-science?utm_source=chatgpt.com))

This helps clarify an important distinction.

**Networked scholarship** concerns the **structure of relationships**:

$$
\text{paper}
\leftrightarrow
\text{data}
\leftrightarrow
\text{software}.
$$

**Open science** concerns, among other matters, whether those objects are:

$$
\text{accessible}
+
\text{reusable}
+
\text{transparent}.
$$

The two developments overlap heavily, but they are not identical.

---

# 11. The history of AI itself is necessary for interpreting the change

Our understanding also depends on the changing character of **AI research**.

Networked scholarly communication became especially significant in AI because AI increasingly depended on:

- software;
- training datasets;
- computational environments;
- pretrained models;
- benchmarks;
- evaluation scripts.

That means the nature of the research created a particular communication problem.

If a result can be completely expressed in a paper, document-centered publication may be sufficient.

But if:

$$
R=f(\text{paper, data, code, model, configuration, evaluation}),
$$

then adequate scholarly communication increasingly requires relationships among all of those objects.

Consequently, the history of networked scholarly communication cannot be separated from the **history of AI becoming an experimental, computational, and data-intensive discipline**.

---

# 12. Social and institutional behavior also shapes our understanding

The emergence was not produced by technology alone.

Researchers had to adopt particular behaviors:

- posting preprints;
- sharing implementations;
- releasing datasets;
- documenting models;
- participating in online review;
- citing digital artifacts;
- building on publicly available software.

Publishers, conferences, universities, research laboratories, funding organizations, and professional societies also had to adapt.

Therefore, the development is better understood as **socio-technical**:

$$
\boxed{
\text{technology}
+
\text{research practices}
+
\text{institutions}
+
\text{norms}
=
\text{networked scholarly communication}
}
$$

rather than as a purely technological revolution.

---

## The main sources forming our understanding

They can be summarized as follows:

| Evidence or perspective | What it tells us |
|---|---|
| **Institutional histories** | Why electronic journals and repositories were created |
| **Repository archives** | When and how preprint dissemination expanded |
| **Publication records** | How digital scholarly communication became established |
| **Peer-review records** | How scholarly evaluation became networked |
| **Code repositories** | How software became part of the research record |
| **Dataset and model repositories** | How non-paper artifacts became scholarly objects |
| **Benchmark records** | How research became connected through shared evaluation |
| **Conference policies** | How reproducibility and transparency became institutional norms |
| **Bibliometric studies** | How rapidly new practices were actually adopted |
| **Scholarly-communication theory** | How researchers interpret the significance of digitization and networking |
| **Open-science frameworks** | How openness, infrastructure, reuse, and interoperability fit together |
| **History of AI research** | Why computational AI particularly encouraged artifact-centered communication |

## The central interpretive framework

Taken together, these forms of evidence lead to a particular historical interpretation.

The emergence should **not** primarily be understood as:

$$
\boxed{\text{academics began using the Internet}}
$$

or merely:

$$
\boxed{\text{journals became electronic}}.
$$

A more accurate interpretation is:

$$
\boxed{
\text{scholarly knowledge moved from being represented principally by individual documents to being represented by networks of interconnected research objects.}
}
$$

Those objects increasingly included:

$$
\{
\text{papers},
\text{reviews},
\text{code},
\text{datasets},
\text{models},
\text{benchmarks},
\text{metadata},
\text{versions}
\}.
$$

Thus, **our understanding of the emergence of networked scholarly communication in AI is formed by reconstructing both technological infrastructure and changing scholarly practices**. Institutional archives tell us when and why systems were created; bibliometric and repository evidence tells us how researchers used them; policies reveal changing norms; and scholarship on digital and open science provides the conceptual framework for understanding why those developments collectively constitute a transformation of scholarly communication rather than merely a change in publication technology.

---

**Sources:**

- [JAIR at Five](https://jair.org/public/resources/jairfive.pdf?utm_source=chatgpt.com)
- [Journal of Machine Learning Research](https://jmlr.org/history.html?utm_source=chatgpt.com)
- [About | OpenReview](https://openreview.net/about?utm_source=chatgpt.com)
- [About Papers With Code | Papers With Code](https://paperswithcode.com/about?utm_source=chatgpt.com)
- [NeurIPS 2019 Call for Papers](https://neurips.cc/Conferences/2019/CallForPapers?utm_source=chatgpt.com)
- [Scholarly Skywriting and the Prepublication Continuum of Scientific Inquiry - Stevan Harnad, 1990](https://journals.sagepub.com/doi/10.1111/j.1467-9280.1990.tb00234.x?utm_source=chatgpt.com)
- [Scholarship in the Digital Age](https://mitpress.mit.edu/9780262514903/scholarship-in-the-digital-age/?utm_source=chatgpt.com)
- [Recommendation on Open Science - Legal Affairs](https://www.unesco.org/en/legal-affairs/recommendation-open-science?utm_source=chatgpt.com)

## Prompt:
9/20/2026, 12:56:50 PM

What are the main concepts of the emergence of networked scholarly communication in artificial intelligence?

## Response:
9/20/2026, 12:56:55 PM

The **main concepts of the emergence of networked scholarly communication in artificial intelligence** concern the shift from isolated, document-centered publishing toward a digitally connected research ecosystem. The most important concepts are the following.

1. **Networked scholarship**  
   AI research increasingly exists within networks connecting researchers, institutions, papers, repositories, code, datasets, models, benchmarks, and reviews. The scholarly record is therefore relational rather than merely a collection of separate publications.

2. **Digital scholarly communication**  
   Research moved from print-based channels toward electronic journals, preprint servers, digital libraries, online review systems, and Web-based repositories. This provided the technological foundation for networking.

3. **Preprint culture**  
   Researchers began circulating manuscripts before formal publication. This separated **dissemination** from **peer-review certification** and accelerated the circulation of new AI research.

4. **Open access and open science**  
   Networked communication increasingly emphasized broader access to papers, code, data, methods, and other research materials. Open science overlaps with networked scholarship, although the two are not identical: a system can be networked without every component being open.

5. **Computational scholarship**  
   AI research depends heavily on computation. Consequently, scholarly communication increasingly includes not only descriptions of experiments but also the computational artifacts needed to understand or reproduce them.

6. **Research artifacts**  
   Code, datasets, model checkpoints, configuration files, evaluation scripts, and documentation became important scholarly objects. The research output therefore expanded beyond the paper itself.

7. **The networked research object**  
   This is one of the central concepts. A modern AI contribution can be represented as:

   $$
   \text{research object}
   =
   \text{paper}
   +
   \text{code}
   +
   \text{data}
   +
   \text{model}
   +
   \text{evaluation}
   +
   \text{documentation}.
   $$

   These components may be distributed across different platforms but linked together.

8. **Reproducibility**  
   Networked scholarly communication increasingly aims to make it possible for other researchers to inspect, rerun, verify, or extend computational experiments. Reproducibility therefore connects scientific claims with the artifacts that support them.

9. **Networked peer review**  
   Peer review itself became digitally mediated. Submission systems can connect papers with reviewer reports, author responses, revisions, discussions, and editorial decisions.

10. **Versioning**  
    Research outputs are increasingly dynamic. A preprint may have several versions; code may be updated; models may receive new checkpoints; datasets may be corrected. Scholarly communication therefore becomes a process rather than a single publication event.

11. **Benchmark culture**  
    AI research is frequently organized around shared tasks, datasets, and metrics. Benchmarks create relationships among otherwise separate research projects:

    $$
    \text{model}
    \rightarrow
    \text{benchmark}
    \rightarrow
    \text{performance comparison}.
    $$

12. **Model and dataset documentation**  
    Concepts such as model cards and dataset documentation recognize that models and datasets require their own scholarly explanations, including provenance, intended use, limitations, and evaluation context.

13. **Machine-readable scholarship**  
    Scholarly relationships are increasingly encoded through metadata. A system can identify that a model uses a particular dataset, corresponds to a particular paper, or was evaluated on a specific benchmark.

14. **Platform-mediated scholarship**  
    Scholarly communication increasingly occurs through digital platforms that specialize in preprints, review, code, models, data, or benchmarking. This creates both interoperability benefits and dependence on shared infrastructure.

15. **Scholarly knowledge graphs**  
    The emerging system can be understood as a graph:

    $$
    G=(V,E)
    $$

    where $V$ contains papers, researchers, datasets, models, code, and benchmarks, while $E$ contains relations such as *cites*, *uses*, *trains on*, *reviews*, *evaluates*, and *reproduces*.

16. **Reuse and cumulative research**  
    Researchers increasingly do more than read previous work. They can reuse code, fine-tune models, modify datasets, reproduce experiments, and build new systems from existing research artifacts.

17. **Distributed collaboration**  
    Networked scholarly communication enables researchers at different universities, laboratories, companies, and countries to participate in the same research ecosystem without sharing a physical location.

18. **Information overload and discoverability**  
    Faster publication and easier sharing produce much larger volumes of research. This increases the importance of indexing, search, recommendation systems, semantic retrieval, and literature-synthesis tools.

19. **Platformization and infrastructure dependence**  
    Although scholarship becomes geographically decentralized, it can become technologically concentrated around major repositories and platforms. This raises questions about governance, preservation, interoperability, and long-term access.

20. **AI-mediated scholarly communication**  
    A newer concept is that AI is no longer merely the subject of scholarly communication. AI systems increasingly assist with literature search, synthesis, coding, review, and interaction with scholarly artifacts.

### The central conceptual transformation

All of these concepts can be condensed into one major transition:

$$
\boxed{\text{document-centered scholarship}}
$$

becomes

$$
\boxed{\text{network-centered computational scholarship}}.
$$

Earlier scholarly communication treated the **paper** as the principal unit of knowledge. Networked AI scholarship increasingly treats the paper as **one node within a larger system of evidence, software, data, models, reviews, benchmarks, metadata, and subsequent reuse**.

The five most fundamental concepts are therefore **networked scholarship, computational research artifacts, reproducibility, open and rapid dissemination, and the networked research object**.

## Prompt:
9/20/2026, 12:57:47 PM

What are the main theories of the emergence of networked scholarly communication in artificial intelligence?

## Response:
9/20/2026, 12:57:52 PM

There is no single canonical “theory of networked scholarly communication in AI.” The phenomenon is usually explained by applying broader theories of **innovation diffusion, sociotechnical systems, infrastructure, networks, open science, and institutional change** to the specific conditions of AI research.

# Main Theories for Explaining the Emergence of Networked Scholarly Communication in AI

There is no single accepted theory called the **“theory of the emergence of networked scholarly communication in artificial intelligence.”** Rather, the phenomenon can be explained through several established theories from communication studies, sociology, science and technology studies, information science, and institutional theory.

The strongest theoretical framework combines approximately **seven major perspectives**:

$$
\boxed{
\text{Network Society}
+
\text{Diffusion of Innovations}
+
\text{Sociotechnical Infrastructure}
+
\text{SCOT}
+
\text{Actor-Network Theory}
+
\text{Knowledge Commons}
+
\text{Institutional Theory}
}
$$

Each explains a different part of the transformation.

## 1. Network Society Theory

**Associated principally with:** Manuel Castells

Network Society Theory argues that information and communication technologies make **networks** increasingly important forms of social organization. Castells describes the Information Age as one in which social structures are increasingly organized through electronically enabled networks rather than exclusively through centralized hierarchical institutions. ([DOI](https://doi.org/10.1111/j.1468-4446.2000.00005.x?utm_source=chatgpt.com))

Applied to AI scholarly communication, the theory suggests a transition from:

$$
\text{Author}
\rightarrow
\text{Journal}
\rightarrow
\text{Reader}
$$

toward:

$$
\text{Researcher}
\leftrightarrow
\text{Repository}
\leftrightarrow
\text{Paper}
\leftrightarrow
\text{Code}
\leftrightarrow
\text{Dataset}
\leftrightarrow
\text{Model}
\leftrightarrow
\text{Community}.
$$

The important point is not merely that communication becomes electronic. **Network structure itself becomes organizationally important.**

For AI, this theory helps explain why geographically dispersed researchers can participate in common research ecosystems and why scholarly communication increasingly occurs across interconnected repositories and platforms rather than through a single publisher.

### Central proposition

$$
\boxed{\text{Digital communication technologies favor network-based organization of knowledge.}}
$$

This is probably the broadest sociological theory for understanding the phenomenon.

---

# 2. Diffusion of Innovations Theory

**Associated principally with:** Everett Rogers

Diffusion of Innovations theory explains how a new idea, practice, or technology spreads through a social system over time through communication channels.

It distinguishes such categories as:

- innovators;
- early adopters;
- early majority;
- late majority;
- laggards.

It also argues that adoption depends partly upon perceived characteristics such as:

- relative advantage;
- compatibility;
- complexity;
- trialability;
- observability.

This theoretical framework has actually been used to study **preprint adoption in scholarly communication**. Research using Innovation Diffusion Theory found that rapid dissemination and broader access were important perceived benefits of preprints, while trust and concerns about quality assurance affected adoption. ([PubMed Central (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6961415/?utm_source=chatgpt.com))

Applied to AI, one can interpret networked communication approximately as:

$$
\text{small group adopts preprints}
$$

$$
\downarrow
$$

$$
\text{advantages become observable}
$$

$$
\downarrow
$$

$$
\text{disciplinary adoption increases}
$$

$$
\downarrow
$$

$$
\text{preprinting becomes a community norm}.
$$

The same framework can be applied to:

- code sharing;
- open peer review;
- dataset publication;
- reproducibility checklists;
- model sharing.

### Central proposition

$$
\boxed{\text{Networked scholarship emerged as researchers progressively adopted useful new communication practices.}}
$$

Unlike Network Society Theory, this theory is particularly good at explaining **how a new practice spreads through a research community**.

---

# 3. Sociotechnical and Scholarly-Infrastructure Theory

**Associated particularly with:** Christine Borgman; also broader infrastructure-studies traditions

This perspective is especially important for understanding scholarly communication.

Christine Borgman's work on digital scholarship argues that the Internet forms part of an information infrastructure supporting increasingly **distributed, collaborative, and data-intensive research**. Crucially, she emphasizes that scholarly transformation cannot be explained by technology alone: technical, social, economic, legal, institutional, and disciplinary factors interact. ([JSTOR](https://www.jstor.org/stable/j.ctt5hhbk7?utm_source=chatgpt.com))

Accordingly:

$$
\text{technology alone}
\neq
\text{scholarly transformation}.
$$

Instead:

$$
\boxed{
\text{technology}
+
\text{people}
+
\text{institutions}
+
\text{norms}
+
\text{policies}
=
\text{scholarly infrastructure}
}
$$

Infrastructure studies add another useful insight: a technological service becomes genuine **infrastructure** when it is sufficiently embedded in routine practice that researchers begin to rely upon it as part of ordinary work. ([OUP Academic](https://academic.oup.com/spp/article/48/4/499/6250984?utm_source=chatgpt.com))

This explains an important distinction.

A preprint server that exists but is rarely used is a **technology**.

A repository that researchers routinely depend upon for discovering, distributing, and establishing the visibility of research has become **scholarly infrastructure**.

### Applied to AI

This theory explains the gradual normalization of:

$$
\text{repositories}
+
\text{review systems}
+
\text{code infrastructure}
+
\text{model/data infrastructure}.
$$

The transformation occurs when researchers reorganize their actual practices around those systems.

### Central proposition

$$
\boxed{\text{Networked scholarly communication emerged through the co-development of technical infrastructure and scholarly practice.}}
$$

This is arguably one of the most useful theoretical perspectives for the subject.

---

# 4. Social Construction of Technology

**Usually abbreviated:** SCOT  
**Associated principally with:** Trevor Pinch and Wiebe Bijker

The **Social Construction of Technology** approach rejects a simple technological-determinist explanation such as:

> “The Internet appeared, therefore scholars inevitably adopted networked communication.”

Instead, SCOT argues that technologies acquire their forms and meanings through interactions among **relevant social groups**. Different groups initially interpret a technology differently, and particular uses eventually become stabilized through social negotiation. ([DOI](https://doi.org/10.1177/016224390202700102?utm_source=chatgpt.com))

SCOT has been applied directly to scholarly repositories. Research on institutional repositories emphasizes that repository adoption has to be understood in relation to existing scholarly cultures and the negotiations among users, institutions, technologies, and disciplinary practices. ([DOI](https://doi.org/10.3998/3336451.0011.301?utm_source=chatgpt.com))

For example, a preprint repository might be understood differently by:

- authors as a rapid publication mechanism;
- publishers as a challenge or complement to journals;
- libraries as preservation infrastructure;
- institutions as research-output infrastructure;
- readers as an access mechanism.

The meaning of the technology is therefore **constructed through use**.

### Applied to AI

Researchers did not simply receive technologies such as repositories and adapt automatically.

They actively developed conventions concerning:

- when to post manuscripts;
- whether code should be released;
- what constitutes acceptable model documentation;
- whether reviews should be public;
- how datasets should be documented.

Thus:

$$
\text{technology}
\leftrightarrow
\text{research community}.
$$

Each influences the other.

### Central proposition

$$
\boxed{\text{Scholarly technologies are shaped by the communities that adopt and interpret them.}}
$$

---

# 5. Actor-Network Theory

**Usually abbreviated:** ANT  
**Associated principally with:** Bruno Latour, Michel Callon, and John Law

Actor-Network Theory provides an especially interesting interpretation because it argues that scientific activity cannot be adequately explained by separating the **social** from the **technical**.

Humans and nonhuman objects both participate in networks of action. ANT therefore examines heterogeneous networks containing people, organizations, technologies, documents, instruments, standards, and other objects. ([DOI](https://doi.org/10.1002/9781118955567.wbieoc002?utm_source=chatgpt.com))

This approach is particularly appropriate for scholarly communication. It has been applied to scholarly repositories precisely because academic publishing involves interconnected human and nonhuman elements-authors, publishers, repositories, editorial policies, articles, funding systems, and disciplinary practices. ([DOI](https://doi.org/10.3998/3336451.0011.301?utm_source=chatgpt.com))

Applied to contemporary AI scholarship, the network might contain:

$$
\begin{aligned}
V=\{&
\text{researchers},\\
&\text{papers},\\
&\text{software},\\
&\text{datasets},\\
&\text{models},\\
&\text{reviewers},\\
&\text{repositories},\\
&\text{benchmarks},\\
&\text{standards}\}.
\end{aligned}
$$

From an ANT perspective, a scientific result becomes authoritative through the stabilization of relationships among these components.

For example:

$$
\text{claim}
\rightarrow
\text{paper}
\rightarrow
\text{code}
\rightarrow
\text{dataset}
\rightarrow
\text{benchmark result}
\rightarrow
\text{review}
\rightarrow
\text{later reuse}.
$$

The knowledge claim is therefore not simply produced by one scientist. It is supported by an **actor-network**.

### Central proposition

$$
\boxed{\text{AI scholarship emerges from networks of human and technological actors acting together.}}
$$

ANT is especially useful when analyzing AI because AI research itself is so dependent upon technological artifacts.

---

# 6. Knowledge Commons Theory

**Associated particularly with:** Elinor Ostrom and Charlotte Hess

Knowledge Commons Theory treats knowledge as a **shared resource** whose production, access, governance, preservation, and reuse require institutions and collective action.

Hess and Ostrom argue that digital networks create unprecedented possibilities for access to knowledge while simultaneously introducing problems involving:

- intellectual property;
- licensing;
- commercialization;
- preservation;
- enclosure;
- governance.

Their framework explicitly addresses scholarly communication, open access, digital libraries, open-source practices, and collaborative academic communities. ([JSTOR](https://www.jstor.org/stable/j.ctt5hhdf6?utm_source=chatgpt.com))

Applied to AI, the fundamental issue becomes:

> How should communities govern shared scientific resources?

Those resources can include:

$$
\text{papers}
+
\text{code}
+
\text{datasets}
+
\text{models}
+
\text{benchmarks}.
$$

For example, a dataset can function as a shared scholarly resource. Its usefulness depends not only on technical availability but also on:

- licensing;
- documentation;
- maintenance;
- governance;
- community norms;
- preservation.

Research applying commons theory to scientific information similarly emphasizes that robust scientific commons require technical systems, standards, social networks, institutions, intellectual-property arrangements, and collective commitment. ([Wiley Online Library](https://onlinelibrary.wiley.com/doi/full/10.1111/j.1468-2451.2006.00622.x?utm_source=chatgpt.com))

### Central proposition

$$
\boxed{\text{Networked scholarship developed partly through collective creation and governance of shared knowledge resources.}}
$$

This is particularly helpful for understanding **open science and open-source AI**.

---

# 7. Institutional Theory

Institutional theory explains how practices become **legitimate, expected, and eventually routine within organizations and professional communities**.

A new behavior may begin as an experiment:

$$
\text{optional innovation}.
$$

As respected researchers, conferences, journals, universities, and funding bodies adopt it, the practice can become:

$$
\text{accepted norm}
$$

and eventually:

$$
\boxed{\text{institutionalized expectation}}.
$$

Institutional theories of communication emphasize that communication itself contributes to the creation, maintenance, and transformation of institutions. ([Academy of Management Journals](https://journals.aom.org/doi/10.5465/amr.2014.0381?utm_source=chatgpt.com))

This framework is particularly useful for explaining developments such as:

- preprints becoming normal;
- code availability becoming expected;
- conference reproducibility checklists appearing;
- dataset documentation becoming standard practice;
- model documentation becoming expected.

The important mechanism is **legitimation**.

Researchers may initially release code because they personally favor openness.

Later, they may release it because:

> “This is what credible work in this research community is expected to provide.”

That marks institutionalization.

### Central proposition

$$
\boxed{\text{Networked scholarly practices became established when institutions converted innovations into norms.}}
$$

---

# 8. Communities of Practice Theory

**Associated especially with:** Jean Lave and Etienne Wenger

Communities of Practice theory emphasizes that knowledge develops through participation in communities whose members share an activity, expertise, and common practices.

Modern reviews characterize communities of practice as groups connected through shared activity and expertise that can support learning, knowledge sharing, and innovation. ([DOI](https://doi.org/10.5465/annals.2020.0330?utm_source=chatgpt.com))

Applied to AI, communities form around areas such as:

- machine learning;
- natural-language processing;
- computer vision;
- reinforcement learning;
- interpretability.

Researchers develop collective conventions about:

- preferred publication venues;
- benchmark practices;
- code sharing;
- preprinting;
- citation;
- reproducibility.

Thus, networked scholarly communication spreads not just through technological adoption but through **social learning within research communities**.

### Central proposition

$$
\boxed{\text{Scholarly communication practices emerge and stabilize through collective learning within disciplinary communities.}}
$$

---

# How the theories differ

Their differences become clearer if we ask what each theory regards as the principal explanatory mechanism.

| Theory | Main explanatory question | Main mechanism |
|---|---|---|
| **Network Society** | Why do networks become dominant organizational forms? | Digital information networks |
| **Diffusion of Innovations** | How do new scholarly practices spread? | Adoption through social systems |
| **Sociotechnical Infrastructure** | How do digital systems become embedded in scholarship? | Interaction of technology, practice, institutions, and policy |
| **SCOT** | Why do scholarly technologies take particular forms? | Social negotiation and interpretation |
| **Actor-Network Theory** | How is scholarly activity assembled? | Networks of human and nonhuman actors |
| **Knowledge Commons** | How are shared scholarly resources created and governed? | Collective action and institutional governance |
| **Institutional Theory** | How do new practices become legitimate norms? | Institutionalization and professional expectations |
| **Communities of Practice** | How do scholarly practices spread within communities? | Participation and collective learning |

## They are complementary rather than mutually exclusive

The emergence can therefore be modeled as a sequence in which different theories explain different stages.

### Technological possibility

**Network Society Theory**

$$
\text{digital networks make distributed organization possible}
$$

↓

### Initial experimentation

**SCOT / Actor-Network Theory**

$$
\text{researchers and technologies mutually shape new practices}
$$

↓

### Adoption

**Diffusion of Innovations**

$$
\text{successful practices spread through research communities}
$$

↓

### Embedding

**Sociotechnical Infrastructure Theory**

$$
\text{repositories and platforms become routine research infrastructure}
$$

↓

### Normalization

**Institutional Theory**

$$
\text{practices become professional expectations}
$$

↓

### Collective resource development

**Knowledge Commons Theory**

$$
\text{communities maintain shared papers, software, data, and models}
$$

↓

### Mature networked scholarship

$$
\boxed{
\text{papers}
\leftrightarrow
\text{code}
\leftrightarrow
\text{datasets}
\leftrightarrow
\text{models}
\leftrightarrow
\text{reviews}
\leftrightarrow
\text{benchmarks}
}
$$

## Which theories are most important?

For this particular subject, four perspectives are especially foundational:

**Network Society Theory** explains the broad historical shift toward network organization.

**Sociotechnical Infrastructure Theory** explains why the transformation cannot be reduced to technological change and why repositories and platforms become embedded in scholarly practice.

**Actor-Network Theory** explains the distinctive AI situation in which people, publications, software, datasets, models, benchmarks, and technical infrastructure jointly constitute the scholarly system.

**Diffusion of Innovations Theory** explains how new practices such as preprinting, code sharing, and open review spread from experimental practices into disciplinary norms.

Taken together, they produce a stronger explanation than technological determinism alone:

$$
\boxed{
\text{Networked scholarly communication in AI emerged not simply because the Internet existed, but because researchers, technologies, institutions, shared resources, and disciplinary norms co-evolved into an interconnected scholarly infrastructure.}
}
$$

---

**Sources:**

- [Materials for an exploratory theory of the network society1 - Castells - 2000 - The British Journal of Sociology - Wiley Online Library](https://doi.org/10.1111/j.1468-4446.2000.00005.x?utm_source=chatgpt.com)
- [Preprints and Scholarly Communication: An Exploratory Qualitative Study of Adoption, Practices, Drivers and Barriers - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC6961415/?utm_source=chatgpt.com)
- [Scholarship in the Digital Age: Information, Infrastructure, and the Internet | JSTOR](https://www.jstor.org/stable/j.ctt5hhbk7?utm_source=chatgpt.com)
- [Making a Research Infrastructure: Conditions and Strategies to Transform a Service into an Infrastructure | Science and Public Policy | Oxford Academic](https://academic.oup.com/spp/article/48/4/499/6250984?utm_source=chatgpt.com)
- [A framework for analysing the microbiological commons - Hess - 2006 - International Social Science Journal - Wiley Online Library](https://onlinelibrary.wiley.com/doi/full/10.1111/j.1468-2451.2006.00622.x?utm_source=chatgpt.com)
- [Putting Communication Front and Center in Institutional Theory and Analysis | Academy of Management Review](https://journals.aom.org/doi/10.5465/amr.2014.0381?utm_source=chatgpt.com)

## Prompt:
9/20/2026, 12:59:54 PM

When was the emergence of networked scholarly communication in artificial intelligence proposed?

## Response:
9/20/2026, 1:00:01 PM

The **“emergence of networked scholarly communication in artificial intelligence” was not formally proposed at one identifiable date under that exact name**. It is better understood as a later descriptive framework for several developments that began around **1990-1993**.

The clearest intellectual precursor is **Stevan Harnad’s 1990 article, “Scholarly Skywriting and the Prepublication Continuum of Scientific Inquiry.”** Harnad argued that scientific communication could operate electronically as a continuum encompassing preprints, refereed publications, revisions, commentaries, and replies. This anticipated many features later associated with networked scholarly communication. ([Sage Journals](https://journals.sagepub.com/doi/10.1111/j.1467-9280.1990.tb00234.x?utm_source=chatgpt.com))

For **artificial intelligence specifically**, **1993** is a particularly important date. The **Journal of Artificial Intelligence Research (JAIR)** was established that year as one of the earliest electronic scientific journals devoted to AI. ([AAAI Conference Proceedings](https://ocs.aaai.org/Press/Journals/journals.php?utm_source=chatgpt.com))

So the most precise answer is:

> **The idea was not formally proposed as a single AI-specific theory. Its conceptual foundations were articulated around 1990, while its specifically AI-oriented institutional realization became visible by 1993 with the establishment of JAIR.**

Accordingly, a useful distinction is:

$$
\boxed{\text{1990: conceptual precursor}}
$$

$$
\boxed{\text{1991-1993: practical emergence}}
$$

$$
\boxed{\text{late 1990s onward: broader institutional development}}
$$

Thus, if you need **one date for the proposal of the underlying idea**, **1990** is the strongest choice; if you need **one date for its early manifestation specifically in AI scholarly communication**, **1993** is more appropriate.

---

**Sources:**

- [Scholarly Skywriting and the Prepublication Continuum of Scientific Inquiry - Stevan Harnad, 1990](https://journals.sagepub.com/doi/10.1111/j.1467-9280.1990.tb00234.x?utm_source=chatgpt.com)
- [AAAI Press Journals](https://ocs.aaai.org/Press/Journals/journals.php?utm_source=chatgpt.com)

## Prompt:
9/20/2026, 1:02:11 PM

Who proposed the emergence of networked scholarly communication in artificial intelligence?

## Response:
9/20/2026, 1:02:15 PM

No single person can accurately be identified as having **“proposed the emergence of networked scholarly communication in artificial intelligence.”** The phrase describes a historical development assembled from several related ideas and infrastructures rather than a named theory proposed by one scholar.

The closest **conceptual precursor** is **Stevan Harnad**. In his 1990 article *“Scholarly Skywriting and the Prepublication Continuum of Scientific Inquiry,”* Harnad argued that electronic networks could transform scholarly communication into a continuous process encompassing preprints, formal publications, revisions, commentary, and replies. He explicitly argued that electronic networking could restructure scientific communication well beyond simply creating electronic journals. ([Sage Journals](https://journals.sagepub.com/doi/10.1111/j.1467-9280.1990.tb00234.x?utm_source=chatgpt.com))

However, Harnad was discussing scholarly communication generally, **not specifically artificial intelligence**. Other figures and institutions subsequently turned related ideas into working infrastructure. **Paul Ginsparg** created the electronic preprint archive that became arXiv in 1991, while **Steven Minton and colleagues** initiated work in 1992 on the *Journal of Artificial Intelligence Research* (JAIR). JAIR's own history states that Minton contacted a small group of researchers to explore an electronic AI journal, leading to its establishment in 1993. ([JAIR](https://jair.org/public/resources/jairfive.pdf?utm_source=chatgpt.com))

There was also a broader institutional effort. The **Coalition for Networked Information (CNI)** was explicitly discussing “innovative networked scholarly communication and publication” by 1991-1992, including architectures that could incorporate text, executable algorithms, datasets, images, and other compound scholarly objects. ([ERIC](https://files.eric.ed.gov/fulltext/ED361004.pdf?utm_source=chatgpt.com)) By the mid-1990s, CNI explicitly described one of its goals as facilitating the transition to **“networked scholarly communication and publishing.”** ([CNI: Coalition for Networked Information](https://www.cni.org/program/program-plan-archive/1996-1997?utm_source=chatgpt.com))

Therefore, the attribution is best stated this way:

> **Stevan Harnad was an important early theorist of electronically networked scholarly communication, particularly through his 1990 concept of “scholarly skywriting.” Paul Ginsparg helped operationalize networked preprint communication through arXiv beginning in 1991, while Steven Minton and colleagues provided an early AI-specific implementation through the development of JAIR beginning in 1992 and its launch in 1993.**

So, if you require **one name for the intellectual precursor**, **Stevan Harnad** is the strongest answer. If the question is specifically about **who created an early networked scholarly-communication system for artificial intelligence**, **Steven Minton and the group that established JAIR** are more directly relevant.

---

**Sources:**

- [Scholarly Skywriting and the Prepublication Continuum of Scientific Inquiry - Stevan Harnad, 1990](https://journals.sagepub.com/doi/10.1111/j.1467-9280.1990.tb00234.x?utm_source=chatgpt.com)
- [JAIR at Five](https://jair.org/public/resources/jairfive.pdf?utm_source=chatgpt.com)
- [DOCUMENT RESUME](https://files.eric.ed.gov/fulltext/ED361004.pdf?utm_source=chatgpt.com)
- [1996–1997 Program Plan](https://www.cni.org/program/program-plan-archive/1996-1997?utm_source=chatgpt.com)

## Prompt:
9/20/2026, 1:03:39 PM

When was the emergence of networked scholarly communication in artificial intelligence named?

## Response:
9/20/2026, 1:03:42 PM

There is **no evidence that “the emergence of networked scholarly communication in artificial intelligence” was formally named at a particular moment**. The full expression is best treated as a later descriptive label applied to a historical development, rather than the title of a movement coined by a specific person.

The underlying term **“networked scholarly communication” was already in use by the early 1990s**. One particularly clear documentary instance comes from the **Coalition for Networked Information (CNI)**. Its *Architectures for Innovative Networked Scholarly Communication and Publication* project was launched at a meeting in Los Angeles on **September 14, 1991**. CNI documents from 1991-1992 explicitly discussed the potential of network technologies for scholarly communication involving not only conventional text but also datasets, executable algorithms, images, video, and other compound information objects. ([ERIC](https://files.eric.ed.gov/fulltext/ED361004.pdf?utm_source=chatgpt.com))

The terminology was also appearing in scholarly literature by **1993**. A *College & Research Libraries* article from May 1993 explicitly referred to technologies that would make possible **“networked scholarly communication.”** ([College & Research Libraries](https://crl.acrl.org/index.php/crl/article/viewFile/14808/16254?utm_source=chatgpt.com)) By the mid-1990s, CNI was routinely discussing the transition toward networked scholarly communication and publishing as part of its institutional mission. ([CNI: Coalition for Networked Information](https://www.cni.org/program/program-plan-archive/1996-1997?utm_source=chatgpt.com))

What is important, however, is that these early uses referred to **scholarly communication generally**, not specifically to artificial intelligence. The AI-specific developments-electronic AI journals such as JAIR, computer-science preprint repositories, later code sharing, networked peer review, datasets, benchmarks, and model repositories-subsequently made AI a particularly strong example of this broader phenomenon.

Modern historical scholarship reinforces this interpretation. Corina MacDonald's 2022 study describes a **“sociotechnical imaginary of networked scholarly communication”** emerging around early-Internet self-archiving practices and traces important intellectual antecedents to Stevan Harnad's writings of **1990 and 1994**. ([Taylor & Francis Online](https://www.tandfonline.com/doi/abs/10.1080/24701475.2022.2103987?utm_source=chatgpt.com))

So the chronology is best stated as:

$$
\boxed{\text{1990: conceptual antecedents}}
$$

$$
\boxed{\text{1991-1993: “networked scholarly communication” terminology demonstrably in use}}
$$

$$
\boxed{\text{1990s onward: application to emerging digital scholarly infrastructures}}
$$

$$
\boxed{\text{later: useful descriptive framework for developments in AI}}
$$

Therefore, **if you are asking when the general concept was named, the early 1990s-especially 1991-1993-is the strongest documented period**. If you are asking when the exact phrase **“emergence of networked scholarly communication in artificial intelligence”** was coined, I would not assign it a specific historical naming date; it does not appear to have originated as a formally named AI theory or movement.

---

**Sources:**

- [DOCUMENT RESUME](https://files.eric.ed.gov/fulltext/ED361004.pdf?utm_source=chatgpt.com)
- [Networks, Hypertext, and](https://crl.acrl.org/index.php/crl/article/viewFile/14808/16254?utm_source=chatgpt.com)
- [1996–1997 Program Plan](https://www.cni.org/program/program-plan-archive/1996-1997?utm_source=chatgpt.com)
- [Imagining networked scholarly communication: self-archiving, academic labour, and the early internet: Internet Histories: Vol 6, No 4](https://www.tandfonline.com/doi/abs/10.1080/24701475.2022.2103987?utm_source=chatgpt.com)

## Prompt:
9/20/2026, 1:04:23 PM

What developments contributed to the naming of the emergence of networked scholarly communication in artificial intelligence?

## Response:
9/20/2026, 1:04:27 PM

The phrase was not formally coined in one event, so the most accurate answer is to identify the developments that made the label **“networked scholarly communication”** increasingly apt, and then explain why AI became a particularly strong case of it.

The phrase **“the emergence of networked scholarly communication in artificial intelligence” was not formally named by a single person or institution**. Rather, several developments made the terminology increasingly appropriate. The important point is that the term **“networked scholarly communication” already existed in the early 1990s**, while AI later became a particularly clear example of the phenomenon.

## Developments that contributed to the terminology

### 1. Academic computer networks became a scholarly medium

By the late 1980s and early 1990s, e-mail, FTP, Gopher, and the early Internet were no longer being used only for technical communication. Scholars increasingly used networks to exchange manuscripts, discuss research, and retrieve academic information.

Stevan Harnad's 1990 article **“Scholarly Skywriting and the Prepublication Continuum of Scientific Inquiry”** was an important conceptual precursor. Harnad argued that scientific communication could become an electronic continuum encompassing preprints, formal publications, revisions, commentary, and responses. ([Sage Journals](https://journals.sagepub.com/doi/10.1111/j.1467-9280.1990.tb00234.x?utm_source=chatgpt.com))

This helped establish the idea that networking could transform the **structure of scholarly communication**, rather than merely provide a faster delivery mechanism.

### 2. “Networked scholarly communication” entered explicit institutional vocabulary

A particularly important development was the formation of the **Coalition for Networked Information (CNI)** in 1990.

In **September 1991**, CNI launched its *Architectures for Innovative Networked Scholarly Communication and Publication* project. Its documents discussed scholarly objects that could combine traditional text with **images, video, sound, executable algorithms, and associated datasets**. ([ERIC](https://files.eric.ed.gov/fulltext/ED361004.pdf?utm_source=chatgpt.com))

This is highly significant for the later AI context because it anticipated precisely the idea that a scholarly product might consist of **interconnected heterogeneous objects rather than only an article**.

By 1996-1997, CNI explicitly described one of its goals as facilitating the **“transition to networked scholarly communication and publishing.”** ([CNI: Coalition for Networked Information](https://www.cni.org/program/program-plan-archive/1996-1997?utm_source=chatgpt.com))

Thus, the general terminology was already established before modern networked AI scholarship developed fully.

### 3. Self-archiving and preprint repositories made the idea concrete

The launch of the electronic archive that became **arXiv in 1991** showed what networked scholarly communication could look like operationally.

Researchers could:

$$
\text{write}
\rightarrow
\text{deposit}
\rightarrow
\text{distribute globally}
$$

without waiting for conventional publication.

Later scholarship has described 1990s self-archiving as part of a broader **“sociotechnical imaginary of networked scholarly communication”** connected with the popularization of the Internet. ([Taylor & Francis Online](https://www.tandfonline.com/doi/abs/10.1080/24701475.2022.2103987?utm_source=chatgpt.com))

This development helped shift scholarly communication from publisher-controlled distribution toward **researcher-to-network dissemination**.

### 4. Electronic journals demonstrated that formal scholarship could operate online

The next important development was the emergence of genuinely electronic scholarly journals.

For AI specifically, the **Journal of Artificial Intelligence Research (JAIR)** is especially important. Work began in 1992, and the journal emerged in 1993. Its founders explicitly stated that the growth of the Internet and AI researchers' existing practice of putting papers on FTP sites helped generate the idea of a systematically edited electronic AI journal. ([JAIR](https://jair.org/public/resources/jairfive.pdf?utm_source=chatgpt.com))

Thus AI moved from:

$$
\text{informal electronic distribution}
$$

toward:

$$
\text{formal peer-reviewed electronic scholarly communication}.
$$

This helped make **networked scholarly communication in AI** an identifiable historical development rather than merely a technological possibility.

### 5. Shared repositories replaced fragmented institutional distribution

The creation of the **Computing Research Repository (CoRR) in 1998** was another important step.

CoRR was explicitly intended to support rapid dissemination and archiving of computer-science research and to provide a foundation for a broader scholarly digital library capable of integrating with other repositories. ([arXiv](https://arxiv.org/abs/cs/9812020?utm_source=chatgpt.com))

This moved scholarly communication from:

$$
\text{many isolated institutional servers}
$$

toward:

$$
\boxed{\text{shared networked research infrastructure}}.
$$

Because AI and machine learning are part of computer science, this repository infrastructure became central to their later communication culture.

### 6. Open Web publishing became a machine-learning norm

The creation of the **Journal of Machine Learning Research (JMLR) in 2000** strengthened this process.

JMLR was founded specifically to make machine-learning research freely available to the research community through the Web. ([Journal of Machine Learning Research](https://www.jmlr.org/history.html?utm_source=chatgpt.com))

This contributed two further ideas associated with networked scholarly communication:

- **open accessibility**, and
- **rapid electronic dissemination**.

Thus, by the beginning of the 2000s, AI and machine learning had developed durable online scholarly institutions rather than merely experimental electronic publications.

---

## 7. Code transformed “networked communication” into “networked research objects”

The phrase became even more appropriate when AI research ceased to consist primarily of papers.

As machine learning became increasingly computational, research depended on:

- source code;
- datasets;
- configuration files;
- evaluation procedures;
- software dependencies.

The paper therefore became connected to other objects:

$$
\text{paper}
\leftrightarrow
\text{code}
\leftrightarrow
\text{data}.
$$

This was an important conceptual threshold. At this point, “networked” no longer referred merely to **people communicating through networks**. It increasingly referred to **scholarly objects themselves being connected through networks**.

## 8. Networked peer review expanded the concept further

Beginning in the 2010s, peer review itself increasingly became part of the network.

OpenReview traces its origins to work presented at the **2013 ICML Workshop on Peer Reviewing and Publishing Models**. ([OpenReview](https://openreview.net/group?id=ICML.cc%2F2013%2FPeerReview&utm_source=chatgpt.com))

This enabled relationships such as:

$$
\text{paper}
\leftrightarrow
\text{review}
\leftrightarrow
\text{author response}
\leftrightarrow
\text{revision}.
$$

The scholarly communication system therefore increasingly included not only the publication but also **the process by which the publication was evaluated**.

---

## 9. Datasets became independently documented scholarly objects

In **2018**, the proposal for **Datasheets for Datasets** argued that datasets should receive systematic documentation concerning their motivation, composition, collection process, and appropriate use. Its explicit aim included improving communication between dataset creators and users. ([arXiv](https://arxiv.org/abs/1803.09010?utm_source=chatgpt.com))

This made the network more complex:

$$
\text{paper}
\rightarrow
\text{dataset}
\rightarrow
\text{documentation}.
$$

The dataset was no longer merely a detail inside a methodology section; it could become an identifiable scholarly object.

## 10. Models became independently documented objects

Also in **2018**, the proposal for **Model Cards** argued that released machine-learning models should be accompanied by structured documentation concerning their performance, intended uses, evaluation conditions, and limitations. ([arXiv](https://arxiv.org/abs/1810.03993?utm_source=chatgpt.com))

The network now expanded toward:

$$
\text{paper}
\leftrightarrow
\text{code}
\leftrightarrow
\text{data}
\leftrightarrow
\text{model}.
$$

This development is particularly important for explaining why the phrase applies so strongly to AI. In many other scholarly fields, the paper remains the overwhelmingly dominant object. In AI, **models themselves can become reusable scholarly artifacts**.

## 11. Benchmarking connected research through shared experimental objects

Machine-learning research also became organized around common:

- tasks;
- datasets;
- metrics;
- benchmarks.

This added another type of scholarly relationship.

Traditional scholarly communication centered heavily on:

$$
P_1 \xrightarrow{\text{cites}} P_2.
$$

Networked AI scholarship increasingly also contains:

$$
M_1
\xrightarrow{\text{evaluated on}}
B
\leftarrow
M_2.
$$

Thus, AI research became networked not only through citations but through **shared experimental infrastructure**.

---

# Why these developments encouraged the label

The naming becomes understandable if we compare the successive stages.

### Stage 1: Electronic scholarly communication

$$
\text{paper}
\rightarrow
\text{electronic paper}.
$$

The emphasis was on digitization.

### Stage 2: Networked scholarly communication

$$
\text{authors}
\leftrightarrow
\text{repositories}
\leftrightarrow
\text{papers}
\leftrightarrow
\text{readers}.
$$

The emphasis became connectivity.

### Stage 3: Networked computational scholarship in AI

$$
\text{paper}
\leftrightarrow
\text{review}
\leftrightarrow
\text{code}
\leftrightarrow
\text{dataset}
\leftrightarrow
\text{model}
\leftrightarrow
\text{benchmark}.
$$

The emphasis became the **interconnection of scholarly research objects themselves**.

## The most important contributing developments

In condensed form, the developments that made the terminology possible were:

| Development | Contribution to the concept |
|---|---|
| **Academic Internet expansion** | Created the underlying communication network |
| **Harnad's electronic-scholarship arguments, 1990** | Conceptualized scientific communication as an electronic continuum |
| **CNI networked-communication initiatives, 1991 onward** | Explicitly established “networked scholarly communication” terminology |
| **Preprint repositories** | Created researcher-driven, rapid network distribution |
| **JAIR, 1993** | Demonstrated formal Internet-based AI publishing |
| **CoRR, 1998** | Created shared computer-science repository infrastructure |
| **JMLR, 2000** | Normalized free Web-based ML publication |
| **Code repositories** | Made software part of the scholarly record |
| **OpenReview and online review systems** | Networked evaluation and discussion |
| **Dataset documentation** | Made datasets explicit scholarly objects |
| **Model documentation and repositories** | Made trained models scholarly objects |
| **Benchmark ecosystems** | Connected research through common experimental standards |

### The central point

What contributed most to the naming was the realization that digital scholarship was becoming **more than electronic publishing**.

The system had evolved from:

$$
\boxed{\text{electronic documents}}
$$

into:

$$
\boxed{\text{interconnected people, institutions, documents, software, data, models, and evaluations}}.
$$

That is what makes **“networked scholarly communication”** the appropriate concept. The qualifier **“in artificial intelligence”** becomes especially useful because AI subsequently developed one of the clearest examples of this architecture: a scholarly ecosystem in which papers increasingly derive their meaning, evidence, reproducibility, and reuse from their relationships with **code, datasets, models, benchmarks, reviews, and other digital research artifacts**.

---

**Sources:**

- [Scholarly Skywriting and the Prepublication Continuum of Scientific Inquiry - Stevan Harnad, 1990](https://journals.sagepub.com/doi/10.1111/j.1467-9280.1990.tb00234.x?utm_source=chatgpt.com)
- [DOCUMENT RESUME](https://files.eric.ed.gov/fulltext/ED361004.pdf?utm_source=chatgpt.com)
- [1996–1997 Program Plan](https://www.cni.org/program/program-plan-archive/1996-1997?utm_source=chatgpt.com)
- [Imagining networked scholarly communication: self-archiving, academic labour, and the early internet: Internet Histories: Vol 6, No 4](https://www.tandfonline.com/doi/abs/10.1080/24701475.2022.2103987?utm_source=chatgpt.com)
- [JAIR at Five](https://jair.org/public/resources/jairfive.pdf?utm_source=chatgpt.com)
- [The Computing Research Repository: Promoting the Rapid Dissemination and Archiving of Computer Science Research](https://arxiv.org/abs/cs/9812020?utm_source=chatgpt.com)
- [Journal of Machine Learning Research](https://www.jmlr.org/history.html?utm_source=chatgpt.com)
- [ICML 2013 PeerReview | OpenReview](https://openreview.net/group?id=ICML.cc%2F2013%2FPeerReview&utm_source=chatgpt.com)

## Prompt:
9/20/2026, 1:06:26 PM

What is the history of the concept of the emergence of networked scholarly communication in artificial intelligence?

## Response:
9/20/2026, 1:06:30 PM

The concept has a layered history: first, scholars theorized **electronic and networked scholarly communication** in general; later, AI and machine learning became a distinctive case because papers became linked to code, data, reviews, models, and benchmarks. I’ll trace the evolution of the *concept itself*, not just the chronology of the technologies.

# History of the Concept of the Emergence of Networked Scholarly Communication in Artificial Intelligence

The concept has a **longer intellectual history than its specifically AI form**. It was not invented as a single theory called *“the emergence of networked scholarly communication in artificial intelligence.”* Rather, that expression brings together several historical traditions: studies of scientific communication networks, early theories of electronic publishing, the networked-scholarship movement of the 1990s, digital and open scholarship in the 2000s, and the distinctive development of artifact-centered research communication in machine learning during the 2010s.

The conceptual history can be summarized as:

$$
\text{scholarly networks}
\rightarrow
\text{electronic scholarly communication}
\rightarrow
\text{networked scholarly communication}
\rightarrow
\text{digital research infrastructure}
\rightarrow
\text{networked research objects}
\rightarrow
\text{AI-specific computational scholarship}.
$$

## 1. Before the Internet: scholarship was already understood as a network

The intellectual background begins well before digital networking.

During the 1960s and 1970s, sociologists and information scientists studied how scientific knowledge circulated through both **formal publications** and **informal networks among researchers**.

An important concept was the **“invisible college.”** Derek de Solla Price used the idea to characterize networks of researchers who maintained informal communication with one another, and Diana Crane developed it systematically in *Invisible Colleges: Diffusion of Knowledge in Scientific Communities* in 1972. Later scholarship describes the invisible college as one of the best-known models of scientific communication. ([Sage Journals](https://journals.sagepub.com/doi/10.1177/009365089016005004?utm_source=chatgpt.com))

This introduced a foundational idea:

$$
\text{science}
\neq
\text{collection of isolated publications}.
$$

Rather:

$$
\text{science}
=
\text{formal publications}
+
\text{informal communication networks}.
$$

The modern concept of networked scholarly communication inherits this insight. What changed later was that digital technology made previously informal and partially invisible networks **technically persistent, searchable, and globally accessible**.

---

## 2. The late 1980s: scholarly communication theory meets computer networking

By the late 1980s, researchers were explicitly reconsidering scientific communication in network terms.

Leah Lievrouw's 1989 reconsideration of the “invisible college,” for example, argued that scientific communication theory needed to distinguish **network structure** from the actual **processes of communication** occurring within those networks. ([Sage Journals](https://journals.sagepub.com/doi/10.1177/009365089016005004?utm_source=chatgpt.com))

At essentially the same historical moment, universities were gaining access to e-mail, electronic discussion groups, file-transfer systems, and increasingly interconnected computer networks.

Two previously separate traditions therefore began converging:

$$
\boxed{\text{theory of scholarly networks}}
$$

and

$$
\boxed{\text{computer-mediated communication}}.
$$

That convergence prepared the conceptual ground for *networked scholarly communication*.

---

# 3. 1990: Harnad conceptualizes scholarship as an electronic continuum

A major intellectual turning point occurred with **Stevan Harnad's 1990 article, “Scholarly Skywriting and the Prepublication Continuum of Scientific Inquiry.”**

Harnad argued that scholarly communication should not be understood simply as the production of finished journal articles. Scientific communication forms a continuum encompassing:

- preliminary exchange;
- preprints;
- formal publication;
- revisions;
- commentary;
- replies.

He argued that electronic networks could support this entire process rather than merely serving as electronic storage for conventional journals. ([Sage Journals](https://journals.sagepub.com/doi/10.1111/j.1467-9280.1990.tb00234.x?utm_source=chatgpt.com))

The conceptual shift was profound.

The older model was approximately:

$$
\text{research}
\rightarrow
\boxed{\text{publication}}.
$$

Harnad's model was closer to:

$$
\text{discussion}
\leftrightarrow
\text{preprint}
\leftrightarrow
\text{review}
\leftrightarrow
\text{publication}
\leftrightarrow
\text{commentary}.
$$

This is one of the strongest intellectual antecedents of what we now call networked scholarly communication.

Importantly, Harnad was **not writing specifically about AI**. His argument concerned scientific and scholarly communication generally.

---

# 4. 1991-1993: “networked scholarly communication” becomes explicit terminology

The phrase itself became institutionally visible in the **early 1990s**.

The **Coalition for Networked Information (CNI)** launched an initiative called *Architectures for Innovative Networked Scholarly Communication and Publication* at a meeting on **September 14, 1991**. Its program explicitly considered scholarly communication involving not merely text, but compound information objects containing **images, sound, video, executable algorithms, and datasets**. ([ERIC](https://files.eric.ed.gov/fulltext/ED361004.pdf?utm_source=chatgpt.com))

This is remarkably close to the later AI research environment.

The conceptual object was already becoming:

$$
\text{text}
+
\text{data}
+
\text{algorithms}
+
\text{multimedia}.
$$

By **1993**, academic literature was explicitly using the expression **“networked scholarly communication.”** ([College & Research Libraries](https://crl.acrl.org/index.php/crl/article/viewFile/14808/16254?utm_source=chatgpt.com))

And by CNI's **1996-1997** program plan, one of its explicit objectives was to facilitate the transition to **“networked scholarly communication and publishing.”** ([CNI: Coalition for Networked Information](https://www.cni.org/program/program-plan-archive/1996-1997?utm_source=chatgpt.com))

Thus, historically:

$$
\boxed{\text{early 1990s}}
$$

is when *networked scholarly communication* became an identifiable conceptual vocabulary.

---

# 5. The concept initially concerned scholarship generally, not AI

This distinction is important.

In the early 1990s, theorists were generally asking:

> What happens to scholarship when scientific communication moves onto computer networks?

They were **not yet asking primarily**:

> How should papers, source code, datasets, trained AI models, and benchmarks be linked?

Those later questions became important because of changes within computational research.

Therefore, the conceptual history has two layers:

$$
\boxed{\text{general concept of networked scholarly communication}}
$$

followed later by

$$
\boxed{\text{distinctive realization of that concept in AI}}.
$$

---

# 6. 1993: AI provides an unusually early practical realization

The **Journal of Artificial Intelligence Research (JAIR)** became an important bridge between the general concept and AI specifically.

Initial work on JAIR began in **1992**, and it emerged in **1993** as one of the earliest electronic scientific journals. Its founders explicitly reported that the increasing popularity of the Internet was a causal factor and that AI researchers' existing practice of placing papers on FTP servers helped generate the idea of creating a systematically edited electronic AI journal. ([JAIR](https://jair.org/public/resources/jairfive.pdf?utm_source=chatgpt.com))

Conceptually, JAIR demonstrated that Internet communication could support:

$$
\text{electronic distribution}
+
\text{peer review}
+
\text{formal scholarly certification}.
$$

It therefore represents one of the earliest **AI-specific manifestations** of networked scholarly communication.

But at this point, the principal scholarly object remained the article.

---

# 7. Late 1990s-2000s: the concept becomes “digital scholarship” and infrastructure

As Internet-based scholarly communication became ordinary, theoretical attention broadened from **electronic publication** toward **digital research infrastructure**.

This was an important conceptual change.

The question ceased to be only:

> How can journals be placed online?

It increasingly became:

> How does digital infrastructure alter the entire research process?

Christine Borgman's influential 2007 book *Scholarship in the Digital Age* described the Internet as an information infrastructure supporting **distributed, collaborative, and data-intensive research**. Crucially, Borgman emphasized that this infrastructure had technical, social, legal, economic, and policy dimensions. ([JSTOR](https://www.jstor.org/stable/j.ctt5hhbk7?utm_source=chatgpt.com))

The conceptual model therefore expanded:

$$
\text{electronic publishing}
$$

into

$$
\boxed{\text{sociotechnical scholarly infrastructure}}.
$$

This matters for AI because contemporary AI scholarship cannot be explained by technology alone. Conferences, repositories, research norms, intellectual-property rules, platform governance, incentives, and computational practices interact.

---

# 8. The concept changes from “communication network” to “research infrastructure”

During the 2000s, the meaning of networking therefore became deeper.

Originally:

$$
\text{networked}
\approx
\text{people communicating electronically}.
$$

Increasingly:

$$
\text{networked}
\approx
\text{people}
+
\text{institutions}
+
\text{documents}
+
\text{data}
+
\text{software}
+
\text{infrastructure}.
$$

This is the conceptual transition that made the later AI-specific formulation possible.

It is no longer enough to think of a network merely as **researchers exchanging messages**. The research materials themselves become nodes in the network.

---

# 9. The 2010s: the “scholarly record” expands beyond publications

An especially important conceptual development occurred when scholars began explicitly redefining what constituted the **scholarly record**.

OCLC Research's 2014 *The Evolving Scholarly Record* argued that digital research was expanding and blurring the traditional boundaries of the scholarly record. It distinguished conventional research outcomes from materials generated during research-such as methods, evidence, and discussion-and materials produced afterward through revision, discussion, and reuse. ([OCLC](https://www.oclc.org/research/publications/2014/oclcresearch-evolving-scholarly-record-2014-overview.html?utm_source=chatgpt.com))

This can be represented as:

$$
\text{traditional scholarly record}
=
\text{published outputs}
$$

becoming:

$$
\text{evolving scholarly record}
=
\text{process}
+
\text{outcomes}
+
\text{aftermath}.
$$

That formulation is extremely important for understanding AI.

A model checkpoint, source-code repository, experimental configuration, dataset, review, or reproduction can now be understood as part of the **context surrounding the formal article**.

The concept therefore moved decisively toward **research-object-centered scholarship**.

---

# 10. AI and machine learning transformed the concept during the 2010s

The AI-specific conceptual history becomes especially distinctive at this point.

Machine-learning research increasingly depended on:

$$
R=f(P,C,D,M,E),
$$

where:

- $P$ = publication;
- $C$ = code;
- $D$ = data;
- $M$ = model;
- $E$ = evaluation.

Because those components could reside in separate digital systems, adequate scholarly communication increasingly required **links among them**.

The network was no longer merely:

$$
\text{researcher}
\leftrightarrow
\text{researcher}.
$$

It became:

$$
\text{paper}
\leftrightarrow
\text{code}
\leftrightarrow
\text{dataset}
\leftrightarrow
\text{model}
\leftrightarrow
\text{benchmark}.
$$

This is the conceptual point at which the general idea of networked scholarship becomes especially powerful for explaining AI.

---

# 11. Networked peer review broadens the definition of communication

OpenReview added another conceptual layer.

Its origins lie in work presented at the **2013 ICML Peer Review Workshop**, and the platform was developed around ideas including open peer review, publishing, access, and ongoing discussion. ([JAIR](https://jair.org/public/resources/jairfive.pdf?utm_source=chatgpt.com))

The relevant conceptual change was:

$$
\text{publication}
$$

becoming:

$$
\text{submission}
+
\text{review}
+
\text{response}
+
\text{revision}
+
\text{publication}.
$$

Thus, scholarly **evaluation itself** became potentially part of the networked record.

This extends Harnad's original idea of scholarly communication as a continuum.

---

# 12. 2018-2019: datasets and models become communication objects

Two particularly important developments broadened the concept still further.

In **2018**, *Datasheets for Datasets* proposed standardized documentation covering such matters as dataset motivation, composition, collection, and recommended uses. The authors explicitly described improved communication between dataset creators and users as one objective. ([arXiv](https://arxiv.org/abs/1803.09010?utm_source=chatgpt.com))

In **2018-2019**, *Model Cards for Model Reporting* proposed analogous structured documentation for trained machine-learning models, including performance characteristics, intended uses, evaluation procedures, and limitations. ([DOI](https://doi.org/10.1145/3287560.3287596?utm_source=chatgpt.com))

The conceptual unit of communication therefore expanded again:

$$
\boxed{\text{paper}}
$$

became:

$$
\boxed{
\text{paper}
+
\text{dataset documentation}
+
\text{model documentation}
}.
$$

That matters because **datasets and models became communicative objects in their own right**.

---

# 13. Reproducibility changes the meaning of scholarly communication

Another conceptual development concerned reproducibility.

NeurIPS introduced a formal reproducibility program in **2019**, consisting of a code-submission policy, a community reproducibility challenge, and a reproducibility checklist. ([NeurIPS](https://neurips.cc/Conferences/2019/CallForPapers?utm_source=chatgpt.com))

This transformed the concept of communication from:

> communicating what the researcher claims to have done

toward:

> communicating sufficient components of the research process for other researchers to inspect, evaluate, or reconstruct it.

Thus:

$$
\text{communication of conclusions}
$$

became increasingly:

$$
\boxed{\text{communication of evidentiary provenance}}.
$$

For computational AI, this is a fundamental conceptual shift.

---

# 14. Open science supplied a broader conceptual framework

By the 2020s, these developments were increasingly integrated within the larger concept of **open science**.

UNESCO's 2021 Recommendation on Open Science explicitly treats scientific publications, research data, metadata, software, source code, workflows, repositories, evaluation processes, and research infrastructures as interconnected components of scientific knowledge. It also stresses interoperability and links between publications and associated scientific outputs. ([UNESCO](https://www.unesco.org/en/legal-affairs/recommendation-open-science?utm_source=chatgpt.com))

This provides a mature formal framework for ideas that networked-scholarship theorists had been developing since the early Internet.

However:

$$
\text{open science}
\neq
\text{networked scholarly communication}.
$$

Open science emphasizes **access, transparency, reuse, and participation**.

Networked scholarly communication emphasizes the **relations among scholarly actors and objects**.

They overlap heavily but remain analytically distinct.

---

# 15. Recent historiography has reconstructed this lineage

Interestingly, the history of the concept itself has now become an object of research.

Corina MacDonald's 2022 study *Imagining Networked Scholarly Communication* argues that the self-archiving practices of the 1990s formed part of a **sociotechnical imaginary of networked scholarly communication** closely connected with the popularization of the Internet. ([Taylor & Francis Online](https://www.tandfonline.com/doi/abs/10.1080/24701475.2022.2103987?utm_source=chatgpt.com))

This retrospective scholarship is important because it demonstrates that “networked scholarly communication” should not be understood merely as the inevitable consequence of technological progress.

It was also an **imagined social project** involving assumptions about:

- academic labor;
- openness;
- scholarly authority;
- peer review;
- access;
- institutional roles;
- ownership and control of scholarly knowledge.

The concept therefore has a technological history **and** an intellectual and institutional history.

---

## The conceptual chronology

| Period | Dominant concept | Central idea |
|---|---|---|
| **1960s-1980s** | Invisible colleges/scientific communication networks | Knowledge circulates through formal and informal communities |
| **Late 1980s** | Computer-mediated scientific communication | Electronic networks may alter scholarly interaction |
| **1990-1991** | Scholarly skywriting/electronic communication continuum | Networks can transform the entire communication process |
| **1991-mid-1990s** | Networked scholarly communication | Scholarship can be reorganized around computer networks |
| **1993 onward in AI** | Electronic AI publishing | AI begins adopting network-based formal publication |
| **Late 1990s-2000s** | Digital scholarship/information infrastructure | Networking involves research systems, institutions, and resources |
| **2010s** | Evolving scholarly record/networked research objects | Code, data, review, and research process enter the scholarly record |
| **Late 2010s in AI** | Artifact-centered computational scholarship | Datasets, models, code, benchmarks, and reviews become explicit objects |
| **2020s** | Open, machine-readable research ecosystems | Relationships among research objects become increasingly structured and computationally navigable |

## The most important conceptual transformation

The history can ultimately be reduced to three major changes.

In the **first conception**, scholarship was understood principally as a network **among people**:

$$
\text{researcher}
\leftrightarrow
\text{researcher}.
$$

In the **second conception**, electronic networks connected people to publications:

$$
\text{researcher}
\leftrightarrow
\text{repository}
\leftrightarrow
\text{publication}
\leftrightarrow
\text{researcher}.
$$

In the specifically modern **AI conception**, the research objects themselves form a network:

$$
\boxed{
\text{researcher}
\leftrightarrow
\text{paper}
\leftrightarrow
\text{review}
\leftrightarrow
\text{code}
\leftrightarrow
\text{dataset}
\leftrightarrow
\text{model}
\leftrightarrow
\text{benchmark}
}.
$$

That third stage is what makes **“networked scholarly communication in artificial intelligence”** a useful contemporary concept.

### Bottom line

The concept did **not originate as a named AI theory**. Its intellectual roots lie in mid-twentieth-century studies of scientific communication and “invisible colleges”; its specifically **networked** formulation emerged with electronic scholarly communication around **1990-1993**; it broadened during the 2000s into theories of **digital scholarship and research infrastructure**; and during the 2010s, machine learning transformed it into an increasingly **artifact-centered concept**, in which code, datasets, models, benchmarks, reviews, and reproducibility materials became part of the scholarly record.

Thus, the concept's history is essentially the history of a changing answer to the question **“What is the unit of scholarly communication?”**:

$$
\boxed{\text{paper}}
\rightarrow
\boxed{\text{digital publication}}
\rightarrow
\boxed{\text{networked scholarly record}}
\rightarrow
\boxed{\text{interconnected computational research object}}.
$$

---

**Sources:**

- [The Invisible College Reconsidered - LEAH A. LIEVROUW, 1989](https://journals.sagepub.com/doi/10.1177/009365089016005004?utm_source=chatgpt.com)
- [DOCUMENT RESUME](https://files.eric.ed.gov/fulltext/ED361004.pdf?utm_source=chatgpt.com)
- [Networks, Hypertext, and](https://crl.acrl.org/index.php/crl/article/viewFile/14808/16254?utm_source=chatgpt.com)
- [1996–1997 Program Plan](https://www.cni.org/program/program-plan-archive/1996-1997?utm_source=chatgpt.com)
- [JAIR at Five](https://jair.org/public/resources/jairfive.pdf?utm_source=chatgpt.com)
- [Scholarship in the Digital Age: Information, Infrastructure, and the Internet | JSTOR](https://www.jstor.org/stable/j.ctt5hhbk7?utm_source=chatgpt.com)
- [The Evolving Scholarly Record](https://www.oclc.org/research/publications/2014/oclcresearch-evolving-scholarly-record-2014-overview.html?utm_source=chatgpt.com)
- [Datasheets for Datasets](https://arxiv.org/abs/1803.09010?utm_source=chatgpt.com)
- [Model Cards for Model Reporting | Proceedings of the Conference on Fairness, Accountability, and Transparency](https://doi.org/10.1145/3287560.3287596?utm_source=chatgpt.com)
- [NeurIPS 2019 Call for Papers](https://neurips.cc/Conferences/2019/CallForPapers?utm_source=chatgpt.com)
- [Recommendation on Open Science - Legal Affairs](https://www.unesco.org/en/legal-affairs/recommendation-open-science?utm_source=chatgpt.com)
- [Imagining networked scholarly communication: self-archiving, academic labour, and the early internet: Internet Histories: Vol 6, No 4](https://www.tandfonline.com/doi/abs/10.1080/24701475.2022.2103987?utm_source=chatgpt.com)

## Prompt:
9/20/2026, 1:08:25 PM

Could you please provide a timeline of the history of the concept of the emergence of networked scholarly communication in artificial intelligence?

## Response:
9/20/2026, 1:08:34 PM

The conceptual history differs from the technological timeline. I’ll focus on how the **idea itself evolved**—from “invisible colleges,” to electronic scholarly communication, to networked scholarship, and finally to AI-specific networks of papers, code, data, models, reviews, and benchmarks.

# Timeline of the History of the Concept of Networked Scholarly Communication in Artificial Intelligence

The concept did **not originate as a formally named theory specific to artificial intelligence**. Its history is better understood as an intellectual genealogy: ideas about scientific communication networks developed first, followed by theories of electronic and networked scholarship, and only later by an AI-specific conception in which **papers, code, datasets, models, reviews, and benchmarks form an interconnected scholarly system**.

A concise conceptual trajectory is:

$$
\text{scientific social networks}
\rightarrow
\text{electronic scholarly communication}
\rightarrow
\text{networked scholarly communication}
\rightarrow
\text{digital research infrastructure}
\rightarrow
\text{networked research objects}
\rightarrow
\text{AI-native computational scholarship}.
$$

![Image](https://images.openai.com/static-rsc-4/5xetdBrDuTVfAWs_l5EEiO9M9iHY7Dm-pUblmXrFzNIap0n5351bGzVJ_y3COcZ32SkNrQOEBKG8bV7vZHaYYoramlNAjNVa5XlFecuIriDCrmmgACR-ZpJg2xsb-PckKOP2S73X8jv3FCNbYfR_JIYG2cXz25a7IBc8JkcbtmR-GB9-Bkrrq3-SehGxx1QV?purpose=fullsize)

![Image](https://images.openai.com/static-rsc-4/MZWtT2nhyahCVcU-0eOKWgJJf1Dd4lDxeKKYMeHM8Q-haGApMe9He57_aB-Zrkk8DCl52cvj69CruX1ctDJAb31JoKJrOUfNet-VXc9Fqww7yAdmUR2lxIX_Ywq1ICQ4HUox4cLUs0Gnm81yFRZesjYSmntbUQL0A6pNV-6fzfFpWbDgyABgLi6bxXVxAM88?purpose=fullsize)

## Conceptual timeline

| Date / period | Development in the concept | Importance for the later AI conception |
|---|---|---|
| **1963** | **Derek de Solla Price develops the “invisible colleges” idea.** In *Little Science, Big Science*, Price devoted a chapter to “Invisible Colleges and the Affluent Scientific Commuter,” treating scientific communities as communication networks extending beyond formal institutions and publications. ([De Gruyter Brill](https://www.degruyterbrill.com/document/doi/10.7312/pric91844/html?utm_source=chatgpt.com)) | Establishes the idea that science is produced through **networks of researchers**, not merely through isolated publications. |
| **1972** | **Diana Crane develops the sociology of invisible colleges.** Her *Invisible Colleges: Diffusion of Knowledge in Scientific Communities* analyzed the social organization and diffusion of knowledge within scientific communities. ([WorldCat](https://search.worldcat.org/title/Invisible-colleges-diffusion-of-knowledge-in-scientific-communities/oclc/1165034?utm_source=chatgpt.com)) | Strengthens the conceptual foundation for thinking about scholarly communication as a **networked social process**. |
| **Late 1980s** | Scholarly-network theory begins intersecting with expanding academic computer networks, e-mail, and electronic file exchange. | Creates the conditions for an important conceptual shift: a scholarly network could become not merely social but **technically mediated and persistent**. |
| **1990** | **Stevan Harnad proposes “scholarly skywriting.”** He described scientific publication as a continuum running from unrefereed preprints through formal publication, revisions, commentaries, and replies, arguing that this continuum could operate electronically. ([Sage Journals](https://journals.sagepub.com/doi/10.1111/j.1467-9280.1990.tb00234.x?utm_source=chatgpt.com)) | One of the clearest theoretical antecedents of networked scholarly communication: scholarship becomes an **ongoing electronic process**, rather than a sequence ending with a static publication. |
| **1991** | **“Networked scholarly communication” becomes explicit institutional vocabulary.** The Coalition for Networked Information launched its *Architectures for Innovative Networked Scholarly Communication and Publication* project in September 1991. It envisioned compound scholarly objects containing text, images, sound, executable algorithms, and datasets. ([ERIC](https://files.eric.ed.gov/fulltext/ED361004.pdf?utm_source=chatgpt.com)) | Particularly prescient for AI: it anticipates research objects containing **algorithms and data in addition to text**. |
| **1991 onward** | **arXiv operationalizes networked self-archiving.** The repository began in 1991 and allowed researchers to disseminate work before conventional publication. Ginsparg later described its early purpose partly in terms of giving researchers more equal and timely access to new results. ([PubMed Central (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8335983/?utm_source=chatgpt.com)) | Demonstrates practically that **dissemination can be separated from formal certification**, a defining feature of later machine-learning culture. |
| **1993** | **JAIR provides an early AI-specific manifestation.** The *Journal of Artificial Intelligence Research* began receiving manuscripts in 1993 as an experiment in electronic publishing. Its founders explicitly linked its creation to increasing Internet use and AI researchers sharing papers through FTP. ([studylib.net](https://studylib.net/doc/13821195/?utm_source=chatgpt.com)) | The general theory of electronic/networked scholarship becomes concretely applicable to **artificial intelligence as a discipline**. |
| **1998** | **CoRR reframes computer-science communication as repository infrastructure.** The Computing Research Repository was created for rapid dissemination and archiving and was explicitly conceived as a foundation for a broader scholarly digital library. ([arXiv](https://arxiv.org/abs/cs/9812020?utm_source=chatgpt.com)) | Moves the concept from isolated electronic publications toward **shared disciplinary infrastructure**. |
| **2000** | **JMLR institutionalizes open Web-based machine-learning publishing.** JMLR was founded to make machine-learning scholarship freely available via the Web. ([Journal of Machine Learning Research](https://jmlr.org/history.html?utm_source=chatgpt.com)) | Networked communication becomes a sustainable **institutional model within machine learning**, not merely an experiment. |
| **2004** | **The “scholarly ecology” idea becomes more explicit.** Herbert Van de Sompel and colleagues described the digital, networked environment around arXiv in terms of multiple service hubs performing functions such as registration, certification, awareness, and archiving. ([DOI](https://doi.org/10.1045/september2004-vandesompel?utm_source=chatgpt.com)) | Helps shift thinking from a single publication venue to a **distributed ecology of interoperating scholarly services**. |
| **2007** | **Christine Borgman conceptualizes digital scholarship as information infrastructure.** In *Scholarship in the Digital Age*, she described the Internet as infrastructure for distributed, collaborative, and data-intensive research and emphasized its technical, social, legal, and economic dimensions. ([JSTOR](https://www.jstor.org/stable/j.ctt5hhbk7?utm_source=chatgpt.com)) | Supplies a major sociotechnical interpretation: networked scholarship results from **institutions, practices, policies, and technologies interacting**, not from the Internet alone. |
| **2013** | **OpenReview extends networking into scholarly evaluation.** OpenReview was built on work presented at the 2013 ICML Peer Review Workshop and was designed to support open peer review, publishing, access, and continuing discussion. ([OpenReview](https://openreview.net/about?utm_source=chatgpt.com)) | The conceptual scholarly object expands from the paper to include **reviews, responses, revisions, and discussion**. |
| **2014-2015** | **The “evolving scholarly record” is articulated.** OCLC argued that the scholarly record was becoming digital and networked and expanding beyond formal outcomes to include research methods, evidence, discussion, revision, and reuse. ([OCLC](https://www.oclc.org/research/publications/2014/oclcresearch-evolving-scholarly-record-2014-overview.html?utm_source=chatgpt.com)) | This provides an important conceptual bridge to AI, where code, data, experimental configurations, and later reuse become part of the relevant scholarly record. |
| **2018** | **Datasets are reconceptualized as documented scholarly objects.** *Datasheets for Datasets* proposed standardized documentation covering motivation, composition, collection, uses, and other characteristics, explicitly seeking better communication between dataset creators and users. ([arXiv](https://arxiv.org/abs/1803.09010?utm_source=chatgpt.com)) | The network acquires a new type of node: the **dataset as an independently documented object**, not merely an appendix to a paper. |
| **2018-2019** | **Models are reconceptualized as communication objects.** *Model Cards for Model Reporting* proposed structured documentation for trained machine-learning models; the peer-reviewed paper appeared in 2019. ([DOI](https://doi.org/10.1145/3287560.3287596?utm_source=chatgpt.com)) | The specifically AI form of networked scholarship becomes clearer: **trained models themselves enter the scholarly record**. |
| **2019-2021** | **Reproducibility becomes institutionally integrated into ML communication.** NeurIPS introduced a reproducibility program in 2019 involving a checklist, code policy, and reproducibility challenge; subsequent guidance expanded responsible-research documentation. ([NeurIPS](https://neurips.cc/Conferences/2019/CallForPapers?utm_source=chatgpt.com)) | The concept shifts from networking research outputs for convenience toward networking the **evidence needed to assess scientific claims**. |
| **2021** | **Open science provides a mature umbrella framework.** UNESCO's Recommendation on Open Science explicitly includes publications, research data, metadata, software, source code, workflows, repositories, and evaluation processes, and calls for research outputs to be properly linked to publications. ([UNESCO](https://www.unesco.org/en/legal-affairs/recommendation-open-science?utm_source=chatgpt.com)) | Formalizes internationally many of the relationships already visible in AI's paper-code-data-model ecosystem. |
| **2022** | **The early history itself is conceptualized retrospectively.** Corina MacDonald's *Imagining Networked Scholarly Communication* argues that 1990s self-archiving formed part of a **sociotechnical imaginary of networked scholarly communication**, focusing particularly on Harnad's writings. ([Taylor & Francis Online](https://www.tandfonline.com/doi/full/10.1080/24701475.2022.2103987?utm_source=chatgpt.com)) | Confirms that “networked scholarly communication” can be treated not merely as technology but as a historically constructed **vision of how scholarship ought to work**. |
| **2020s** | Networked AI scholarship increasingly becomes **machine-readable**: relationships among papers, models, datasets, software, benchmarks, and metadata can be represented computationally. | The scholarly network is no longer only navigable by humans; software and AI systems can increasingly traverse and interpret it. |
| **2026** | **Interactive or “agent-native” scholarship appears as an emerging extension.** *Nature* published Paper2Agent, which converts papers together with code, data, and workflows into interactive AI agents capable of answering questions and executing aspects of the reported methods. ([Nature](https://www.nature.com/articles/s41586-026-11044-y?utm_source=chatgpt.com)) | Extends the concept from a network of **machine-readable research objects** toward research objects that can become **interactive and executable**. |

## The history can be divided into five conceptual phases

### 1. **Social-network conception: 1960s-1980s**

The earliest intellectual foundation concerned **networks among scientists**.

$$
\text{researcher}
\leftrightarrow
\text{researcher}
$$

The “invisible college” tradition showed that formal publication was only one component of scientific communication. Informal social networks were equally important to the circulation of ideas.

### 2. **Electronic-communication conception: approximately 1990-2000**

With Harnad, CNI, arXiv, JAIR, CoRR, and JMLR, the central question became:

> What happens when scholarly communication itself moves onto computer networks?

The conceptual model became:

$$
\text{researcher}
\leftrightarrow
\text{electronic manuscript}
\leftrightarrow
\text{repository}
\leftrightarrow
\text{research community}.
$$

This is the period in which **“networked scholarly communication” became an identifiable idea**.

### 3. **Infrastructure conception: approximately 2000-2014**

The concept then broadened beyond electronic publishing.

Borgman and related infrastructure scholarship encouraged a view in which digital scholarship consists of interconnected:

$$
\text{people}
+
\text{institutions}
+
\text{technologies}
+
\text{policies}
+
\text{data}
+
\text{services}.
$$

The scholarly system became an **information infrastructure**, not merely an online publishing mechanism.

### 4. **AI research-object conception: approximately 2014-2021**

This is where the concept becomes particularly distinctive in artificial intelligence.

The unit of scholarship expands from:

$$
\boxed{\text{paper}}
$$

toward:

$$
\boxed{
\text{paper}
+
\text{code}
+
\text{dataset}
+
\text{model}
+
\text{review}
+
\text{benchmark}
+
\text{metadata}
}.
$$

Datasheets, model cards, OpenReview, reproducibility requirements, and related infrastructures make the **relationships among those objects** part of scholarly communication itself.

### 5. **Machine-readable and AI-mediated conception: 2020s onward**

The newest stage asks whether scholarly objects should be not merely digitally accessible but also **machine-readable, computationally actionable, and interactive**.

The conceptual trajectory therefore becomes:

$$
\text{human-readable paper}
$$

$$
\downarrow
$$

$$
\text{digital paper}
$$

$$
\downarrow
$$

$$
\text{networked research object}
$$

$$
\downarrow
$$

$$
\text{machine-readable research object}
$$

$$
\downarrow
$$

$$
\text{interactive or agentic research object}.
$$

## The key historical distinction

It is useful to distinguish **three different things that are often conflated**:

**The concept of scholarly networks** is older, reaching at least to the “invisible college” literature of the 1960s and 1970s.

**The concept of networked scholarly communication** emerged distinctly around **1990-1993**, when scholars began explicitly imagining the Internet as a medium capable of reorganizing publication and scholarly exchange. Harnad's 1990 work and CNI's 1991 project are especially important markers. ([Sage Journals](https://journals.sagepub.com/doi/10.1111/j.1467-9280.1990.tb00234.x?utm_source=chatgpt.com))

**The specifically AI form of the concept** became progressively clearer from the 1990s onward and especially during the **2010s**, when source code, datasets, models, peer reviews, benchmark results, and reproducibility artifacts became increasingly integrated with publications.

Thus the most concise history is:

$$
\boxed{\text{1960s-70s: scholars understood science as a social network}}
$$

$$
\downarrow
$$

$$
\boxed{\text{1990s: scholars conceptualized communication itself as electronically networked}}
$$

$$
\downarrow
$$

$$
\boxed{\text{2000s: the network was reconceived as scholarly infrastructure}}
$$

$$
\downarrow
$$

$$
\boxed{\text{2010s: AI turned publications into networks of computational research objects}}
$$

$$
\downarrow
$$

$$
\boxed{\text{2020s: those networks become increasingly machine-readable and AI-mediated}}
$$

The central conceptual change across this entire timeline is therefore a changing answer to **“What constitutes a scholarly communication?”** It moved from **a publication exchanged among researchers**, to **a digital document embedded in infrastructure**, and finally in AI to **an interconnected, computational research object consisting of papers, data, code, models, reviews, benchmarks, and increasingly executable interfaces**.

---

**Sources:**

- [Little Science, Big Science](https://www.degruyterbrill.com/document/doi/10.7312/pric91844/html?utm_source=chatgpt.com)
- [Invisible colleges; diffusion of knowledge in scientific communities | WorldCat.org](https://search.worldcat.org/title/Invisible-colleges-diffusion-of-knowledge-in-scientific-communities/oclc/1165034?utm_source=chatgpt.com)
- [Scholarly Skywriting and the Prepublication Continuum of Scientific Inquiry - Stevan Harnad, 1990](https://journals.sagepub.com/doi/10.1111/j.1467-9280.1990.tb00234.x?utm_source=chatgpt.com)
- [DOCUMENT RESUME](https://files.eric.ed.gov/fulltext/ED361004.pdf?utm_source=chatgpt.com)
- [Lessons from arXiv’s 30 years of information sharing - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC8335983/?utm_source=chatgpt.com)
- [Document 13821195](https://studylib.net/doc/13821195/?utm_source=chatgpt.com)
- [The Computing Research Repository: Promoting the Rapid Dissemination and Archiving of Computer Science Research](https://arxiv.org/abs/cs/9812020?utm_source=chatgpt.com)
- [Journal of Machine Learning Research](https://jmlr.org/history.html?utm_source=chatgpt.com)
- [Rethinking Scholarly Communication: Building the System that Scholars Deserve](https://doi.org/10.1045/september2004-vandesompel?utm_source=chatgpt.com)
- [Scholarship in the Digital Age: Information, Infrastructure, and the Internet | JSTOR](https://www.jstor.org/stable/j.ctt5hhbk7?utm_source=chatgpt.com)
- [About | OpenReview](https://openreview.net/about?utm_source=chatgpt.com)
- [The Evolving Scholarly Record](https://www.oclc.org/research/publications/2014/oclcresearch-evolving-scholarly-record-2014-overview.html?utm_source=chatgpt.com)
- [NeurIPS 2019 Call for Papers](https://neurips.cc/Conferences/2019/CallForPapers?utm_source=chatgpt.com)
- [Recommendation on Open Science - Legal Affairs](https://www.unesco.org/en/legal-affairs/recommendation-open-science?utm_source=chatgpt.com)
- [Full article: Imagining networked scholarly communication](https://www.tandfonline.com/doi/full/10.1080/24701475.2022.2103987?utm_source=chatgpt.com)
- [Reimagining research papers as interactive and reliable AI agents | Nature](https://www.nature.com/articles/s41586-026-11044-y?utm_source=chatgpt.com)

## Prompt:
9/20/2026, 1:11:33 PM

What is the historiography of the emergence of networked scholarly communication in artificial intelligence?

## Response:
9/20/2026, 1:11:54 PM

The historiography is more fragmented than the history itself. There is not yet a large, unified literature explicitly titled “the historiography of networked scholarly communication in AI”; instead, the subject has been reconstructed through **histories of electronic publishing and open access, infrastructure studies, bibliometrics, science-and-technology studies, and more recent work on AI research artifacts and platforms**.

# Historiography of the Emergence of Networked Scholarly Communication in Artificial Intelligence

The **historiography** of networked scholarly communication in artificial intelligence is the study of **how scholars have interpreted and narrated its historical development**, rather than simply a chronology of what happened.

That distinction matters. The **history** asks:

> When did electronic journals, preprints, repositories, online peer review, code sharing, datasets, models, and benchmarks appear?

The **historiography** asks:

> How have different scholars explained those developments? Were they a technological revolution, a social transformation, an open-access movement, an infrastructural change, a reorganization of academic labor, or a process of platformization?

There is not yet a single, consolidated historiography devoted specifically to **“networked scholarly communication in AI.”** The literature remains distributed across the history of electronic publishing, information science, science and technology studies, open-access scholarship, infrastructure studies, bibliometrics, and more recent studies of scientific platforms and AI research artifacts. OCLC itself characterized discussions of the evolving scholarly record as fragmented, while a 2022 study of scientific digital platforms similarly noted the absence of a comprehensive historical interpretation of their emergence. ([OCLC](https://www.oclc.org/research/areas/research-collections/scholarcomm.html?utm_source=chatgpt.com))

The historiography can nevertheless be reconstructed as a series of **interpretive turns**.

---

## 1. The early “electronic revolution” interpretation

The earliest accounts, especially around **1990-1995**, tended to interpret computer networks as potentially revolutionary technologies that could transform scholarly publishing.

Stevan Harnad's 1990 essay **“Scholarly Skywriting and the Prepublication Continuum of Scientific Inquiry”** is a central primary source for this interpretation. Harnad argued that scientific communication extended from preliminary exchanges and preprints through refereed publication, revision, commentary, and response, and that electronic networks could support this entire continuum. ([Sage Journals](https://journals.sagepub.com/doi/10.1111/j.1467-9280.1990.tb00234.x?utm_source=chatgpt.com))

The underlying historical narrative was roughly:

$$
\text{print}
\rightarrow
\text{electronic networking}
\rightarrow
\text{faster and more interactive scholarship}.
$$

Harnad explicitly compared the prospective transformation to earlier revolutions in the production and dissemination of knowledge. ([PhilPapers](https://philpapers.org/rec/HARSSA-3?utm_source=chatgpt.com))

From a historiographical perspective, this can be called a **transformational or technologically optimistic interpretation**. Computer networks are depicted as removing constraints imposed by print:

- slow distribution;
- geographical limitation;
- limited interaction;
- high dissemination costs;
- dependence on conventional publishing channels.

The early Internet therefore appears as an enabling technology capable of making scholarship more immediate, interactive, and widely accessible.

This interpretation profoundly influenced later open-access narratives.

But there is an important qualification: **Harnad and similar early writers were participants and advocates in the transformation, not detached historians writing retrospectively**. Their writings therefore function simultaneously as intellectual arguments and historical evidence concerning what early networked-scholarship advocates believed was possible.

---

# 2. The self-archiving and open-access interpretation

A closely related historiographical tradition centers on **self-archiving, preprints, and open access**.

In this interpretation, the central historical development is the ability of scholars to disseminate their own work through digital networks without depending exclusively on traditional publishers.

The narrative becomes:

$$
\text{publisher-mediated circulation}
\rightarrow
\text{researcher self-archiving}
\rightarrow
\text{open networked access}.
$$

Repositories such as arXiv became emblematic of this transformation.

This interpretation frequently emphasizes:

- democratization of access;
- faster dissemination;
- author autonomy;
- reduced dependence on commercial publishers;
- disciplinary repositories;
- open access.

It is particularly relevant to AI because the machine-learning community became a heavy user of preprints.

However, later historians have complicated the simple democratization narrative.

Corina MacDonald's 2022 article **“Imagining Networked Scholarly Communication”** is one of the clearest genuinely historiographical studies of the early period. Rather than treating self-archiving as an inevitable consequence of better technology, MacDonald interprets 1990s self-archiving as part of a **“sociotechnical imaginary of networked scholarly communication”** linked to the popularization of the Internet and to changing understandings of academic labor. ([Taylor & Francis Online](https://www.tandfonline.com/doi/abs/10.1080/24701475.2022.2103987?utm_source=chatgpt.com))

This represents a major historiographical shift.

Instead of asking merely:

> What technology appeared?

the historian asks:

> What vision of scholarship did researchers imagine that technology would create?

Thus, the open-access transformation becomes a story about **values, labor, institutional authority, and expectations about scholarly life**, not merely technical efficiency.

---

# 3. The social-shaping critique of technological determinism

Around the turn of the millennium, scholars began challenging the assumption that every discipline would inevitably follow the same path toward electronic communication.

Rob Kling and Geoffrey McKim's influential 2000 study, **“Not Just a Matter of Time,”** directly criticized the idea that disciplines were simply at different stages of an inevitable electronic revolution.

They argued that scientific fields possessed different communication cultures and that adoption depended upon disciplinary understandings of:

- trust;
- legitimacy;
- appropriate communication forums;
- scholarly authority.

They concluded that disciplinary differences and communicative heterogeneity would persist even as electronic media became more widespread. ([ASIST](https://asistdl.onlinelibrary.wiley.com/doi/abs/10.1002/1097-4571%282000%299999%3A9999%3C%3A%3AAID-ASI1047%3E3.0.CO%3B2-T?utm_source=chatgpt.com))

This created an important historiographical corrective.

The earlier implicit model was:

$$
\text{new technology}
\rightarrow
\text{inevitable adoption}.
$$

The social-shaping interpretation proposed:

$$
\text{new technology}
+
\text{disciplinary norms}
+
\text{trust}
+
\text{institutions}
\rightarrow
\text{particular communication practices}.
$$

This is especially useful for explaining AI.

Machine learning did not adopt preprints, conference publishing, code release, or benchmark culture simply because those technologies existed. These practices also fit the **particular institutional and epistemic culture of computer science and machine learning**.

This perspective therefore opposes a simple technological-determinist history.

---

# 4. The sociotechnical-infrastructure interpretation

During the 2000s, historiography and scholarship increasingly moved away from thinking principally about **electronic publications** and toward thinking about **research infrastructure**.

Christine Borgman's **2007** *Scholarship in the Digital Age* is particularly important in this transition.

Borgman describes the Internet as part of an information infrastructure for **distributed, collaborative, and data-intensive research**, while emphasizing that scholarly transformation involves technical, social, legal, economic, and policy dimensions. ([JSTOR](https://www.jstor.org/stable/j.ctt5hhbk7?utm_source=chatgpt.com))

The historical object therefore becomes much larger.

Instead of:

$$
\boxed{\text{electronic publishing}}
$$

the historian studies:

$$
\boxed{
\text{researchers}
+
\text{institutions}
+
\text{repositories}
+
\text{standards}
+
\text{data}
+
\text{software}
+
\text{policies}
}.
$$

This can be called the **sociotechnical infrastructure interpretation**.

From this perspective, the emergence of networked scholarly communication is not principally the history of replacing paper with electronic documents.

It is the history of constructing a new **information infrastructure for knowledge production**.

That interpretation is particularly powerful for AI because contemporary AI scholarship depends heavily upon infrastructure: computing resources, repositories, code hosts, datasets, model repositories, conference systems, benchmark services, and metadata systems.

---

# 5. The “evolving scholarly record” interpretation

During the 2010s, another historiographical and conceptual shift concerned the meaning of the **scholarly record itself**.

OCLC Research's **2014** *The Evolving Scholarly Record* argued that the boundaries of that record were expanding and becoming less distinct. Traditional published outputs were increasingly contextualized by materials generated during research and afterward, including:

- methods;
- evidence;
- formative discussions;
- revisions;
- reuse.

([OCLC](https://www.oclc.org/research/publications/2014/oclcresearch-evolving-scholarly-record-2014-overview.html?utm_source=chatgpt.com))

OCLC explicitly contrasted the older, largely print- and outcome-focused model with a more dynamic digital and process-oriented scholarly record. ([OCLC](https://www.oclc.org/research/areas/research-collections/scholarcomm.html?utm_source=chatgpt.com))

This produced a different interpretation of historical change.

The traditional scholarly record could be modeled as:

$$
R_{\text{traditional}}
\approx
\{\text{books, articles, proceedings}\}.
$$

The evolving record becomes:

$$
R_{\text{networked}}
=
\{
\text{outcomes},
\text{methods},
\text{evidence},
\text{discussion},
\text{revision},
\text{reuse}
\}.
$$

For the historiography of AI, this is a particularly important conceptual bridge.

It makes it possible to interpret:

- code;
- datasets;
- reviews;
- model checkpoints;
- benchmark results;
- reproducibility materials

as parts of an expanding scholarly record rather than as peripheral technical supplements.

---

# 6. The AI “artifact turn”

The literature becomes specifically AI-centered most clearly during the **late 2010s**.

Here, however, a historiographical caution is necessary: much of the relevant literature is **not retrospective history**. It is contemporary normative and technical literature produced by researchers attempting to change research practices.

Nevertheless, later historians can use it as primary evidence.

Two particularly important examples are **Datasheets for Datasets** and **Model Cards for Model Reporting**.

The 2018 *Datasheets for Datasets* proposal argued that machine-learning datasets should carry standardized documentation covering their motivation, composition, collection processes, recommended uses, and related characteristics. Its authors explicitly intended datasheets to improve communication between dataset creators and dataset users. ([arXiv](https://arxiv.org/abs/1803.09010?utm_source=chatgpt.com))

The 2019 *Model Cards for Model Reporting* paper similarly proposed documentation accompanying trained models, including performance characteristics, intended uses, evaluation procedures, and limitations. ([DOI](https://doi.org/10.1145/3287560.3287596?utm_source=chatgpt.com))

Viewed historiographically, these texts document an **artifact turn** in AI scholarly communication:

$$
\text{paper-centered record}
\rightarrow
\text{artifact-centered record}.
$$

The objects requiring communication now include:

$$
\{
\text{paper},
\text{code},
\text{dataset},
\text{model},
\text{evaluation}
\}.
$$

This development substantially distinguishes AI from the earlier generic history of electronic publishing.

---

# 7. The reproducibility interpretation

Another strand interprets recent changes through the history of **scientific reproducibility**.

From this perspective, networked communication becomes important because scientific claims in computational fields increasingly require access to the artifacts underlying the claims.

The relevant historical transition is:

$$
\text{communicating conclusions}
$$

toward:

$$
\text{communicating conclusions}
+
\text{computational provenance}.
$$

This historiography emphasizes:

- executable code;
- experimental configurations;
- datasets;
- model checkpoints;
- software dependencies;
- evaluation procedures.

Networked scholarly communication is therefore interpreted less as a publishing revolution and more as an **epistemological transformation**: the relationship between scientific claims and their evidentiary basis becomes more explicit.

In AI, this interpretation overlaps strongly with the rise of reproducibility checklists, artifact evaluation, code submission, and data/model documentation.

---

# 8. The benchmark and metric-centered interpretation

A further AI-specific literature focuses on the historical role of **benchmarks**.

Benchmark studies suggest that shared datasets, tasks, and metrics do not merely measure progress; they can help **organize and steer research activity**.

A 2022 *Nature Communications* study examining thousands of AI benchmarks described benchmarks as crucial mechanisms for measuring and steering AI progress, while documenting issues including saturation, overfitting, and concentration in benchmark creation. ([Nature](https://www.nature.com/articles/s41467-022-34591-0?utm_source=chatgpt.com))

This adds another historiographical dimension.

AI research is not connected merely by:

$$
\text{Paper A}
\xrightarrow{\text{cites}}
\text{Paper B}.
$$

It is also organized through relationships such as:

$$
\text{Model A}
\xrightarrow{\text{evaluated on}}
\text{Benchmark X}.
$$

Consequently, historians of contemporary AI may increasingly need to reconstruct not just **citation networks**, but **benchmark, dataset, software, and model networks**.

This represents a significant methodological expansion of the history of science.

---

# 9. The platformization interpretation

A more recent historiographical tendency is substantially more critical.

Rather than emphasizing openness or decentralized communication, scholars increasingly ask whether networked science has become **platformized**.

A 2022 study of the **platformization of science** argued that the literature lacked a coherent historical account of scientific digital platforms and sought to classify the platforms increasingly mediating scientific work. ([Springer Nature](https://link.springer.com/article/10.1007/s11024-022-09477-6?utm_source=chatgpt.com))

More recent work on scholarly communication emphasizes that digital platforms can introduce mechanisms such as:

- network effects;
- commercialization;
- centralized data control;
- new forms of intermediation.

A 2025 analysis of academic social-networking platforms argues that such systems constitute new scholarly infrastructures while also differing from traditional infrastructures through platform mechanisms including commercialization and control over data. ([Sage Journals](https://journals.sagepub.com/doi/10.1177/27523543251346565?icid=int.sj-abstract.similar-articles.3&utm_source=chatgpt.com))

This changes the historical narrative substantially.

The earlier optimistic story was:

$$
\text{centralized publishing}
\rightarrow
\text{decentralized Internet scholarship}.
$$

The platformization interpretation asks whether the longer trajectory may instead be:

$$
\text{centralized publishers}
\rightarrow
\text{open distributed Web}
\rightarrow
\text{new platform intermediaries}.
$$

For contemporary AI, this is highly relevant because communication increasingly depends upon repositories, code-hosting systems, review platforms, model hubs, and benchmark infrastructures.

The historiographical question therefore becomes not only:

> How did networks democratize scholarship?

but also:

> Who owns, governs, and controls the infrastructure through which networked scholarship occurs?

---

# The major historiographical interpretations

| Interpretation | Historical emphasis | Typical explanation |
|---|---|---|
| **Electronic-revolution narrative** | Early Internet and electronic publication | Digital networks liberate scholarship from limitations of print |
| **Open-access/self-archiving narrative** | Repositories and preprints | Researchers gain greater control over dissemination |
| **Social-shaping interpretation** | Disciplinary practices | Technology is adopted differently according to trust, norms, and scholarly cultures |
| **Sociotechnical infrastructure interpretation** | Entire research ecosystem | Scholarly change results from interaction among technology, institutions, law, economics, and research practice |
| **Evolving-record interpretation** | Expansion beyond publications | Methods, evidence, data, discussion, and reuse become parts of the scholarly record |
| **AI artifact interpretation** | Code, data, models | The paper ceases to be the sole scholarly object |
| **Reproducibility interpretation** | Claims and evidence | Networking connects scientific assertions with computational provenance |
| **Benchmark interpretation** | Metrics and evaluation infrastructure | Shared benchmarks organize and steer AI research |
| **Platformization interpretation** | Platforms, governance, and power | Networked communication creates new intermediaries and forms of infrastructural control |

## How the historiography itself has changed

The historiographical movement can be summarized as a sequence of changing questions.

### Around 1990

> **What will electronic networks make possible?**

This was largely visionary and future-oriented.

### Around 2000

> **Why do different scholarly communities adopt electronic communication differently?**

The literature became more sociological and less technologically deterministic. Kling and McKim's work is a key example. ([ASIST](https://asistdl.onlinelibrary.wiley.com/doi/abs/10.1002/1097-4571%282000%299999%3A9999%3C%3A%3AAID-ASI1047%3E3.0.CO%3B2-T?utm_source=chatgpt.com))

### During the 2000s

> **What infrastructure is required for digital scholarship?**

Attention shifted toward institutions, policies, data, standards, and research workflows. Borgman's work exemplifies this turn. ([JSTOR](https://www.jstor.org/stable/j.ctt5hhbk7?utm_source=chatgpt.com))

### During the 2010s

> **What belongs to the scholarly record?**

Research data, code, methods, discussions, and reuse increasingly entered the analysis. ([OCLC](https://www.oclc.org/research/publications/2014/oclcresearch-evolving-scholarly-record-2014-overview.html?utm_source=chatgpt.com))

### During the late 2010s and 2020s

> **What happens when AI scholarship consists of interconnected computational artifacts?**

Datasets, models, benchmarks, documentation, and reproducibility become central objects of study. ([arXiv](https://arxiv.org/abs/1803.09010?utm_source=chatgpt.com))

### More recently

> **Who controls the resulting platforms and infrastructures?**

The historiography increasingly incorporates questions of platform power, commercialization, governance, and data control. ([Springer Nature](https://link.springer.com/article/10.1007/s11024-022-09477-6?utm_source=chatgpt.com))

---

# A key historiographical caution

One should therefore avoid writing the history as a simple progression:

$$
\text{print}
\rightarrow
\text{Internet}
\rightarrow
\text{open scholarship}
\rightarrow
\text{better science}.
$$

That is essentially a **Whiggish or technologically deterministic narrative**: it treats later developments as an inevitable improvement over earlier ones.

The stronger historiographical interpretation is:

$$
\boxed{
\text{technological affordances}
+
\text{disciplinary cultures}
+
\text{institutional incentives}
+
\text{economic structures}
+
\text{normative commitments}
+
\text{research practices}
}
$$

$$
\Downarrow
$$

$$
\boxed{\text{particular forms of networked scholarly communication}}.
$$

Kling and McKim's work is especially important here because it explicitly rejects the assumption that disciplinary convergence toward one electronic model is merely “a matter of time.” ([ASIST](https://asistdl.onlinelibrary.wiley.com/doi/abs/10.1002/1097-4571%282000%299999%3A9999%3C%3A%3AAID-ASI1047%3E3.0.CO%3B2-T?utm_source=chatgpt.com)) MacDonald's retrospective history similarly treats early self-archiving as a socially constructed vision of scholarly communication rather than the inevitable result of technological progress. ([Taylor & Francis Online](https://www.tandfonline.com/doi/abs/10.1080/24701475.2022.2103987?utm_source=chatgpt.com))

## Historiographical status of the specifically AI story

The specifically **AI-centered historiography remains comparatively young and incomplete**.

There is substantial scholarship on individual components:

- preprints;
- electronic publishing;
- open access;
- peer review;
- reproducibility;
- datasets;
- model documentation;
- benchmarking;
- scientific platforms.

But comparatively little historical scholarship yet integrates the entire sequence

$$
\text{arXiv/online journals}
\rightarrow
\text{code repositories}
\rightarrow
\text{OpenReview}
\rightarrow
\text{datasets}
\rightarrow
\text{models}
\rightarrow
\text{benchmarks}
\rightarrow
\text{model platforms}
$$

into one sustained historical account of **AI scholarly communication**. This assessment is consistent with broader scholarship noting the fragmentation of discussions about the changing scholarly record and the lack of comprehensive histories of scientific digital platforms. ([OCLC](https://www.oclc.org/research/areas/research-collections/scholarcomm.html?utm_source=chatgpt.com))

Accordingly, the phrase **“the emergence of networked scholarly communication in artificial intelligence” is itself partly a historiographical synthesis**: it brings together developments that earlier literatures often studied separately.

### In concise terms

The historiography has moved through roughly this interpretive progression:

$$
\boxed{\text{1990s: technological and open-access optimism}}
$$

$$
\downarrow
$$

$$
\boxed{\text{2000s: social-shaping and infrastructure interpretations}}
$$

$$
\downarrow
$$

$$
\boxed{\text{2010s: expanding scholarly-record and reproducibility interpretations}}
$$

$$
\downarrow
$$

$$
\boxed{\text{late 2010s-2020s: AI artifact and benchmark interpretations}}
$$

$$
\downarrow
$$

$$
\boxed{\text{2020s: sociotechnical, labor, governance, and platformization critiques}}
$$

The deepest historiographical change is therefore that scholars have moved from explaining networked scholarly communication primarily as a **technological revolution in publishing** toward understanding it as a **sociotechnical reorganization of scientific knowledge production**-one involving not only publications and researchers, but also software, datasets, models, benchmarks, platforms, institutional rules, labor, economic interests, and infrastructure.

---

**Sources:**

- [Changes in Scholarly Communication](https://www.oclc.org/research/areas/research-collections/scholarcomm.html?utm_source=chatgpt.com)
- [Scholarly Skywriting and the Prepublication Continuum of Scientific Inquiry - Stevan Harnad, 1990](https://journals.sagepub.com/doi/10.1111/j.1467-9280.1990.tb00234.x?utm_source=chatgpt.com)
- [Stevan Harnad, Scholarly skywriting and the prepublicationcontinuum of scientific inquiry - PhilPapers](https://philpapers.org/rec/HARSSA-3?utm_source=chatgpt.com)
- [Imagining networked scholarly communication: self-archiving, academic labour, and the early internet: Internet Histories: Vol 6, No 4](https://www.tandfonline.com/doi/abs/10.1080/24701475.2022.2103987?utm_source=chatgpt.com)
- [Not just a matter of time: Field differences and the shaping of electronic media in supporting scientific communication - Kling - 2000 - Journal of the American Society for Information Science - Wiley Online Library](https://asistdl.onlinelibrary.wiley.com/doi/abs/10.1002/1097-4571%282000%299999%3A9999%3C%3A%3AAID-ASI1047%3E3.0.CO%3B2-T?utm_source=chatgpt.com)
- [Scholarship in the Digital Age: Information, Infrastructure, and the Internet | JSTOR](https://www.jstor.org/stable/j.ctt5hhbk7?utm_source=chatgpt.com)
- [Datasheets for Datasets](https://arxiv.org/abs/1803.09010?utm_source=chatgpt.com)
- [Model Cards for Model Reporting | Proceedings of the Conference on Fairness, Accountability, and Transparency](https://doi.org/10.1145/3287560.3287596?utm_source=chatgpt.com)
- [Mapping global dynamics of benchmark creation and saturation in artificial intelligence | Nature Communications](https://www.nature.com/articles/s41467-022-34591-0?utm_source=chatgpt.com)
- [The Platformization of Science: Towards a Scientific Digital Platform Taxonomy | Minerva | Springer Nature Link](https://link.springer.com/article/10.1007/s11024-022-09477-6?utm_source=chatgpt.com)

## Prompt:
9/20/2026, 1:14:45 PM

Could you please provide a timeline of the historiography of the emergence of networked scholarly communication in artificial intelligence?

## Response:
9/20/2026, 1:14:49 PM

I’ll distinguish **historiography** from the underlying events. The timeline will therefore track how scholars have *interpreted* the development—from early social-network accounts of science, through electronic-publishing optimism, to sociotechnical, infrastructure, artifact, and platformization interpretations of AI scholarship.

# Timeline of the Historiography of Networked Scholarly Communication in Artificial Intelligence

A key qualification is necessary: there is **not yet a single, established historiographical tradition devoted specifically to “the emergence of networked scholarly communication in artificial intelligence.”** The historiography has developed by combining scholarship on scientific communication, electronic publishing, digital infrastructure, open access, reproducibility, research artifacts, and scientific platforms.

The timeline below therefore tracks **changes in how scholars have interpreted the phenomenon**, rather than merely listing the technologies that appeared.

| Period | Historiographical development | Dominant interpretation | Relevance to AI |
|---|---|---|---|
| **1963** | Derek de Solla Price's *Little Science, Big Science* includes “Invisible Colleges and the Affluent Scientific Commuter.” ([De Gruyter Brill](https://www.degruyterbrill.com/document/doi/10.7312/pric91844/html?utm_source=chatgpt.com)) | **Science as a social network.** Scientific knowledge circulates through informal communities as well as publications. | Establishes the conceptual ancestor of later networked-scholarship interpretations. |
| **1972** | Diana Crane's *Invisible Colleges: Diffusion of Knowledge in Scientific Communities* examines scientific communities, social organization, and diffusion of knowledge. ([Google Books](https://books.google.com/books?hl=en&vid=ISBN0226118576&utm_source=chatgpt.com)) | **Sociological interpretation.** Communication networks help structure research fields and the diffusion of ideas. | Provides a framework for understanding AI communities as communication networks before digital networking. |
| **1990** | Stevan Harnad publishes **“Scholarly Skywriting and the Prepublication Continuum of Scientific Inquiry.”** ([Sage Journals](https://journals.sagepub.com/doi/10.1111/j.1467-9280.1990.tb00234.x?utm_source=chatgpt.com)) | **Electronic-revolution interpretation.** Digital networks could transform scholarly communication into a continuous process involving preprints, publication, commentary, revision, and response. | Becomes a major intellectual precursor to later histories of digital and networked scholarship. |
| **1990s** | Early writers and open-access advocates interpret electronic networks, self-archiving, and repositories as alternatives or complements to traditional publishing. | **Transformational/open-access narrative.** Networks promise faster circulation, wider access, and greater scholarly autonomy. | This interpretation later fits AI particularly well because preprints become highly important in machine learning. |
| **2000** | Rob Kling and Geoffrey McKim publish **“Not Just a Matter of Time.”** They reject the idea that all scientific fields will inevitably converge on the same electronic communication system. ([ASIST](https://asistdl.onlinelibrary.wiley.com/doi/abs/10.1002/1097-4571%282000%299999%3A9999%3C%3A%3AAID-ASI1047%3E3.0.CO%3B2-T?utm_source=chatgpt.com)) | **Social-shaping interpretation.** Technologies are adopted differently because disciplines have different norms of trust, legitimacy, and communication. | Provides an important corrective: AI's strong adoption of preprints and conference-based networking must be explained by AI/computer-science culture, not technology alone. |
| **2007** | Christine Borgman publishes *Scholarship in the Digital Age*. ([JSTOR](https://www.jstor.org/stable/j.ctt5hhbk7?utm_source=chatgpt.com)) | **Sociotechnical-infrastructure interpretation.** Digital scholarship depends on technical, social, legal, economic, institutional, and policy arrangements. | Helps historians interpret AI scholarship as an infrastructure involving repositories, conferences, software, data, and institutions-not merely online papers. |
| **2014** | OCLC Research publishes **The Evolving Scholarly Record**. It argues that the scholarly record is expanding to encompass methods, evidence, formative discussion, revision, and reuse in addition to formal outcomes. ([OCLC](https://www.oclc.org/research/publications/2014/oclcresearch-evolving-scholarly-record-2014-overview.html?utm_source=chatgpt.com)) | **Expanded-scholarly-record interpretation.** Digital scholarship blurs the boundary between publication and the wider research process. | Provides a conceptual framework for treating AI code, datasets, reviews, and experimental artifacts as parts of the scholarly record. |
| **Late 2010s** | AI researchers develop **Datasheets for Datasets** and **Model Cards**, explicitly treating datasets and trained models as objects requiring their own documentation. ([arXiv](https://arxiv.org/abs/1803.09010?utm_source=chatgpt.com)) | **Artifact-centered interpretation.** The scholarly unit is no longer only the article; datasets and models themselves communicate scientific information. | Marks a distinctly AI/ML form of networked scholarship. |
| **2019-2021** | NeurIPS institutionalizes reproducibility through code policies, checklists, and reproducibility challenges. ([NeurIPS](https://neurips.cc/Conferences/2019/CallForPapers?utm_source=chatgpt.com)) | **Reproducibility interpretation.** Scholarly communication should link scientific claims to the code, data, methods, and experimental conditions supporting them. | Strengthens the interpretation of AI scholarship as a network of evidence rather than a collection of papers. |
| **2022** | Corina MacDonald publishes **“Imagining Networked Scholarly Communication: Self-Archiving, Academic Labour, and the Early Internet.”** ([Taylor & Francis Online](https://www.tandfonline.com/doi/abs/10.1080/24701475.2022.2103987?utm_source=chatgpt.com)) | **Explicitly historical/sociotechnical interpretation.** The 1990s self-archiving movement is reconstructed as a “sociotechnical imaginary,” involving ideas about academic labor, openness, publication, and the public good-not simply technological progress. | This is one of the clearest examples of networked scholarly communication becoming a subject of retrospective historiography in its own right. |
| **2022-2023** | Da Silva Neto and Chiarini develop a historical account of the **platformization of science**, explicitly noting the previous lack of a comprehensive history of scientific digital platforms. ([Springer Nature](https://link.springer.com/article/10.1007/s11024-022-09477-6?utm_source=chatgpt.com)) | **Platformization interpretation.** The history is increasingly about platforms, markets, state actors, infrastructures, governance, and control as well as openness. | Highly relevant to contemporary AI, where publication, review, code, datasets, models, and evaluation increasingly depend on major digital platforms. |
| **2020s** | The various traditions increasingly converge, but a unified AI-specific historiography remains emergent. | **Integrated sociotechnical interpretation.** Networked AI scholarship is understood through infrastructure, labor, openness, artifacts, metrics, platforms, and institutional power simultaneously. | The object of study is increasingly the entire **paper-code-data-model-benchmark-review ecosystem**. |

## The major historiographical phases

### 1. **1960s-1970s: science as a network of people**

The earliest historiographical ancestor was the study of **scientific communities and “invisible colleges.”** Price and Crane emphasized that scientific knowledge did not travel exclusively through formal publications; it circulated through networks of researchers. ([De Gruyter Brill](https://www.degruyterbrill.com/document/doi/10.7312/pric91844-005/html?utm_source=chatgpt.com))

The central object was:

$$
\text{researcher}
\leftrightarrow
\text{researcher}.
$$

This was not yet a history of digital scholarship, but it supplied the vocabulary for thinking about science as a communication network.

### 2. **1990s: electronic networks as a scholarly revolution**

With Harnad, interpretation shifted toward the possibilities of computer-mediated scholarship. His 1990 conception treated scientific publication as a continuum from preprints through formal publication, revision, commentary, and replies. ([EPrints Soton](https://eprints.soton.ac.uk/251894/?utm_source=chatgpt.com))

This period tended toward an optimistic narrative:

$$
\text{print constraints}
\rightarrow
\text{electronic networks}
\rightarrow
\text{faster, broader, more interactive scholarship}.
$$

Much of this literature was **prospective and normative rather than retrospective historiography**: participants were describing the future they wanted to create.

### 3. **Around 2000: critique of technological determinism**

Kling and McKim provided an important corrective. They argued that electronic scholarly communication developed differently across scientific fields because disciplines possessed different conventions regarding legitimate publication, trust, and communication. ([ASIST](https://asistdl.onlinelibrary.wiley.com/doi/abs/10.1002/1097-4571%282000%299999%3A9999%3C%3A%3AAID-ASI1047%3E3.0.CO%3B2-T?utm_source=chatgpt.com))

The explanation therefore changed from:

$$
\text{technology} \rightarrow \text{change}
$$

to:

$$
\text{technology}
+
\text{disciplinary culture}
+
\text{institutions}
\rightarrow
\text{change}.
$$

This is particularly important for AI historiography because it explains why machine learning developed distinctive practices rather than merely following a universal digital-publishing trajectory.

### 4. **2000s-mid-2010s: the infrastructure turn**

Borgman's work shifted attention from individual publications toward the **information infrastructure supporting the entire research lifecycle**. ([JSTOR](https://www.jstor.org/stable/j.ctt5hhbk7?utm_source=chatgpt.com)) OCLC subsequently broadened the “scholarly record” to encompass research methods, evidence, discussion, revision, and reuse. ([OCLC](https://www.oclc.org/research/publications/2014/oclcresearch-evolving-scholarly-record-2014-overview.html?utm_source=chatgpt.com))

The object of historical interpretation became:

$$
\text{people}
+
\text{institutions}
+
\text{repositories}
+
\text{data}
+
\text{software}
+
\text{standards}.
$$

This was the conceptual bridge between general digital scholarship and modern AI scholarship.

### 5. **Late 2010s: the AI artifact turn**

The distinctively AI-centered layer emerged when **datasets and trained models themselves became formally documented research objects**. Datasheets were proposed to improve communication between dataset producers and users, while model cards were designed to document the characteristics and appropriate uses of released models. ([arXiv](https://arxiv.org/abs/1803.09010?utm_source=chatgpt.com))

Historiographically, this supports a transition from:

$$
\boxed{\text{publication history}}
$$

toward:

$$
\boxed{\text{history of interconnected computational artifacts}}.
$$

NeurIPS's reproducibility initiatives added the idea that code and data were not merely supplemental outputs but elements connecting a scientific claim to its evidentiary basis. ([Journal of Machine Learning Research](https://www.jmlr.org/papers/v22/20-303.html?utm_source=chatgpt.com))

### 6. **2020s: retrospective and critical historiography**

The 2020s have brought more explicitly historical interpretation.

MacDonald's 2022 study reconstructs early self-archiving not as the inevitable result of the Internet but as a **sociotechnical imaginary** involving visions of scholarly labor, collective exchange, open access, and the public good. ([Taylor & Francis Online](https://www.tandfonline.com/doi/abs/10.1080/24701475.2022.2103987?utm_source=chatgpt.com))

At the same time, platformization scholarship complicates the earlier narrative of Internet decentralization. Da Silva Neto and Chiarini argue that scientific digital platforms developed through interactions among **science, state, and market actors**, and that different phases of research have been platformized unevenly. ([Springer Nature](https://link.springer.com/article/10.1007/s11024-022-09477-6?utm_source=chatgpt.com))

The historical question has therefore shifted from:

> How did the Internet liberate scholarly communication?

toward the more complex:

> How did digital infrastructures reorganize scholarly labor, authority, access, research objects, markets, institutions, and control?

## The historiographical trajectory in one diagram

$$
\boxed{\text{1960s-70s: social networks of scientists}}
$$

$$
\downarrow
$$

$$
\boxed{\text{1990s: electronic-network revolution}}
$$

$$
\downarrow
$$

$$
\boxed{\text{2000s: social-shaping critique}}
$$

$$
\downarrow
$$

$$
\boxed{\text{2000s-2010s: sociotechnical infrastructure}}
$$

$$
\downarrow
$$

$$
\boxed{\text{2010s: expanding scholarly record}}
$$

$$
\downarrow
$$

$$
\boxed{\text{late 2010s: AI artifact and reproducibility turn}}
$$

$$
\downarrow
$$

$$
\boxed{\text{2020s: historical, labor, governance, and platformization critiques}}
$$

### Overall interpretation

The historiography has therefore moved from a relatively simple story of **technological progress-from print to electronic publishing-to a much richer account of sociotechnical transformation**.

The emerging historiographical consensus is not that the Internet automatically produced networked AI scholarship. Rather, contemporary AI scholarly communication developed through the interaction of:

$$
\boxed{
\text{technology}
+
\text{disciplinary culture}
+
\text{academic labor}
+
\text{institutions}
+
\text{open-access ideals}
+
\text{reproducibility norms}
+
\text{computational artifacts}
+
\text{platform governance}
}.
$$

The specifically **AI-centered historiography is still developing**. Much of the relevant literature remains divided among studies of preprints, open access, reproducibility, datasets, models, benchmarking, and platforms. A future integrated historiography would treat these not as separate developments but as parts of one historical transformation: **the movement from the paper as the principal scholarly object to a networked computational scholarly record composed of papers, code, datasets, models, reviews, benchmarks, and their supporting infrastructures**.

---

**Sources:**

- [Little Science, Big Science](https://www.degruyterbrill.com/document/doi/10.7312/pric91844/html?utm_source=chatgpt.com)
- [Invisible Colleges; Diffusion of Knowledge in Scientific Communities - Diana Crane - Google Books](https://books.google.com/books?hl=en&vid=ISBN0226118576&utm_source=chatgpt.com)
- [Scholarly Skywriting and the Prepublication Continuum of Scientific Inquiry - Stevan Harnad, 1990](https://journals.sagepub.com/doi/10.1111/j.1467-9280.1990.tb00234.x?utm_source=chatgpt.com)
- [Not just a matter of time: Field differences and the shaping of electronic media in supporting scientific communication - Kling - 2000 - Journal of the American Society for Information Science - Wiley Online Library](https://asistdl.onlinelibrary.wiley.com/doi/abs/10.1002/1097-4571%282000%299999%3A9999%3C%3A%3AAID-ASI1047%3E3.0.CO%3B2-T?utm_source=chatgpt.com)
- [Scholarship in the Digital Age: Information, Infrastructure, and the Internet | JSTOR](https://www.jstor.org/stable/j.ctt5hhbk7?utm_source=chatgpt.com)
- [The Evolving Scholarly Record](https://www.oclc.org/research/publications/2014/oclcresearch-evolving-scholarly-record-2014-overview.html?utm_source=chatgpt.com)
- [Datasheets for Datasets](https://arxiv.org/abs/1803.09010?utm_source=chatgpt.com)
- [NeurIPS 2019 Call for Papers](https://neurips.cc/Conferences/2019/CallForPapers?utm_source=chatgpt.com)
- [Imagining networked scholarly communication: self-archiving, academic labour, and the early internet: Internet Histories: Vol 6, No 4](https://www.tandfonline.com/doi/abs/10.1080/24701475.2022.2103987?utm_source=chatgpt.com)
- [The Platformization of Science: Towards a Scientific Digital Platform Taxonomy | Minerva | Springer Nature Link](https://link.springer.com/article/10.1007/s11024-022-09477-6?utm_source=chatgpt.com)
- [Scholarly Skywriting and the Prepublication Continuum of Scientific Inquiry - ePrints Soton](https://eprints.soton.ac.uk/251894/?utm_source=chatgpt.com)
- [Improving Reproducibility in Machine Learning Research(A Report from the NeurIPS 2019 Reproducibility Program)](https://www.jmlr.org/papers/v22/20-303.html?utm_source=chatgpt.com)

## Prompt:
9/20/2026, 1:16:33 PM

What is the significance of the emergence of networked scholarly communication in artificial intelligence?

## Response:
9/20/2026, 1:16:36 PM

The significance lies in how it changed both the **speed and the epistemic structure of AI research**. It made scholarship more rapid, distributed, reusable, and inspectable, while also creating new dependencies on platforms, benchmarks, metadata, and computational resources.

# Significance of the Emergence of Networked Scholarly Communication in Artificial Intelligence

The emergence of **networked scholarly communication in artificial intelligence** is significant because it changed AI research from a system centered mainly on publishing individual papers into a system centered increasingly on **interconnected research objects, infrastructures, and communities**.

The most important transformation can be expressed as:

$$
\boxed{\text{paper-centered scholarship}}
$$

becoming

$$
\boxed{
\text{paper}
\leftrightarrow
\text{code}
\leftrightarrow
\text{data}
\leftrightarrow
\text{model}
\leftrightarrow
\text{benchmark}
\leftrightarrow
\text{review}
}
$$

This has consequences for how quickly knowledge moves, how research is verified, who can participate, what counts as a scholarly contribution, and how scientific authority is established.

## 1. It accelerated the circulation of AI research

One of its most immediate effects was to shorten the time between producing a research result and making it available to other researchers.

The traditional sequence was approximately:

$$
\text{research}
\rightarrow
\text{submission}
\rightarrow
\text{peer review}
\rightarrow
\text{publication}
\rightarrow
\text{readership}.
$$

Networked systems enabled:

$$
\text{research}
\rightarrow
\text{preprint}
\rightarrow
\text{immediate readership}
\rightarrow
\text{review and publication}.
$$

For a rapidly developing field such as machine learning, this substantially changes the research cycle. Researchers can react to new work, reproduce it, criticize it, or extend it before the final archival publication appears.

The significance is therefore **temporal**: networked scholarly communication helped make AI a much faster-moving scientific field.

---

## 2. It broadened access to scientific knowledge

Networked scholarly communication also reduced dependence on physical libraries, printed proceedings, and subscription-controlled distribution.

Open-science frameworks now explicitly treat publications, research data, metadata, software, source code, workflows, and related outputs as parts of scientific knowledge that can be made accessible through interoperable repositories. UNESCO's 2021 Recommendation on Open Science specifically emphasizes linking publications with associated research data, software, source code, workflows, and other outputs. ([UNESCO](https://www.unesco.org/en/legal-affairs/recommendation-open-science?utm_source=chatgpt.com))

This matters because scholarly participation becomes less dependent on geographic proximity to a major research center.

The significance is therefore also **institutional and geographic**:

$$
\text{local institutional access}
\rightarrow
\text{potentially global network access}.
$$

This does not eliminate inequality-especially inequality in computing resources-but it reduces one important barrier: access to research information.

---

## 3. It changed what counts as a scholarly object

Perhaps the deepest significance is that the **paper ceased to be the only meaningful unit of scholarly communication**.

In contemporary AI, a scientific result may depend upon:

$$
R=f(P,C,D,M,E),
$$

where:

- $P$ = paper,
- $C$ = code,
- $D$ = dataset,
- $M$ = trained model,
- $E$ = evaluation procedure.

A paper may explain an experiment, but understanding or reproducing the result may require the associated software, data, model, configuration, and evaluation procedure.

Modern research platforms make this structure explicit. For example, paper pages can link publications to associated models, datasets, and applications or demonstrations. ([Hugging Face](https://huggingface.co/docs/hub/paper-pages?utm_source=chatgpt.com))

The scholarly record therefore changes from:

$$
\boxed{\text{publication}}
$$

to:

$$
\boxed{\text{networked research object}}.
$$

That is a major conceptual change in the organization of scientific knowledge.

---

## 4. It made reproducibility part of scholarly communication

Networked communication also strengthened the relationship between a scientific claim and the materials required to evaluate that claim.

NeurIPS's reproducibility initiatives illustrate this clearly. Its 2019 program introduced a code-submission policy, a reproducibility challenge, and a reproducibility checklist. ([Journal of Machine Learning Research](https://www.jmlr.org/beta/papers/v22/20-303.html?utm_source=chatgpt.com))

Later NeurIPS checklists explicitly asked whether authors had supplied:

- code;
- data;
- reproduction instructions;
- training details;
- information about computational resources. ([NeurIPS](https://neurips.cc/Conferences/2021/PaperInformation/PaperChecklist?utm_source=chatgpt.com))

This changes the epistemic relationship from:

$$
\text{scientific claim}
\rightarrow
\text{written description}
$$

toward:

$$
\text{scientific claim}
\rightarrow
\text{data}
\rightarrow
\text{code}
\rightarrow
\text{model}
\rightarrow
\text{evaluation}.
$$

The significance is therefore **epistemological**: the evidence behind an AI claim can increasingly become part of the communicative record.

---

## 5. It transformed readers into users and collaborators

Traditional academic publishing assumes that the primary recipient is a **reader**.

Networked computational scholarship allows the recipient also to become:

- a reproducer;
- a software user;
- a model fine-tuner;
- a dataset user;
- a benchmark contributor;
- a downstream developer.

The relationship therefore changes from:

$$
\text{author}
\rightarrow
\text{reader}
$$

to:

$$
\text{author}
\rightarrow
\text{artifact}
\rightarrow
\text{reader/user}
\rightarrow
\text{modified artifact}
\rightarrow
\text{new research}.
$$

This greatly increases the **cumulative and reusable character of AI research**.

Instead of merely citing previous work, researchers can sometimes directly incorporate its computational components into new systems.

---

## 6. It changed peer review from a hidden process into a potentially networked record

Networked scholarly communication also affects **scientific evaluation**.

OpenReview provides infrastructure for configurable peer review, publication, open access, and continuing discussion associated with papers. ([OpenReview](https://openreview.net/about?utm_source=chatgpt.com))

This can make the scholarly record include:

$$
\text{submission}
+
\text{review}
+
\text{author response}
+
\text{revision}
+
\text{discussion}.
$$

The importance is that scholarly communication can preserve not only the final result but also some of the **deliberative process through which the result was evaluated**.

Not all peer review is fully open, but the underlying principle is significant: evaluation itself can become a networked scholarly object.

---

## 7. It altered the meaning of scientific credibility

In a paper-centered system, credibility is established principally through:

- authorship;
- peer review;
- publication venue;
- citations.

In a networked AI system, additional forms of evidence become relevant:

- whether code is available;
- whether datasets are documented;
- whether results can be reproduced;
- whether a model can be independently evaluated;
- whether benchmark claims can be verified;
- whether limitations are documented.

NeurIPS explicitly frames its checklist around reproducibility, transparency, research ethics, and societal impact and asks reviewers to consider the checklist as part of evaluation. ([NeurIPS Blog](https://blog.neurips.cc/2021/03/26/introducing-the-neurips-2021-paper-checklist/?utm_source=chatgpt.com))

Thus, networked communication changes not merely dissemination but the **criteria through which research quality can be assessed**.

---

## 8. It expanded the forms of scholarly credit

The traditional academic reward system privileges papers and citations.

Networked AI scholarship creates more visible roles for:

- software creators;
- dataset curators;
- model developers;
- benchmark designers;
- reproducibility researchers;
- documentation authors.

This matters because a dataset or software package can influence hundreds of subsequent papers even if it does not resemble a conventional journal article.

The significance is therefore also **sociological**: it expands the range of activities that can constitute important scholarly contributions, even if formal academic reward systems have not fully caught up.

---

## 9. It made AI research more explicitly cumulative

AI research increasingly operates through chains of reuse.

For example:

$$
\text{Dataset A}
\rightarrow
\text{Model B}
\rightarrow
\text{Fine-tuned Model C}
\rightarrow
\text{Benchmark D}
\rightarrow
\text{Application E}.
$$

Each object may be produced by a different research group.

The resulting science resembles a dependency network rather than a sequence of isolated publications.

This is significant because the intellectual structure of AI increasingly resembles the structure of software engineering:

$$
\text{reuse}
+
\text{versioning}
+
\text{dependencies}
+
\text{modification}.
$$

That makes scientific knowledge more modular and compositional.

---

# 10. It made scholarly relationships machine-readable

Once relationships among papers, datasets, models, code, and benchmarks are represented through structured metadata, they can be processed computationally.

This means software can potentially identify:

$$
\text{which models cite Paper X},
$$

$$
\text{which datasets are associated with Model Y},
$$

or

$$
\text{which artifacts derive from a particular research project}.
$$

For example, current paper-page infrastructure can identify models and datasets related to a particular publication and enable users to navigate among them. ([Hugging Face](https://huggingface.co/docs/hub/paper-pages?utm_source=chatgpt.com))

The significance is substantial:

$$
\text{human-readable scholarship}
$$

becomes

$$
\text{human-readable}
+
\text{machine-readable scholarship}.
$$

This creates the foundation for semantic retrieval, automated literature synthesis, scholarly knowledge graphs, and AI-assisted research.

---

## 11. It contributed to the extraordinary speed of cumulative AI development

Networked communication and reusable artifacts create a reinforcing cycle:

$$
\text{research released}
$$

$$
\downarrow
$$

$$
\text{code/data/model shared}
$$

$$
\downarrow
$$

$$
\text{other researchers reuse it}
$$

$$
\downarrow
$$

$$
\text{new research appears}
$$

$$
\downarrow
$$

$$
\text{new artifacts are shared}.
$$

This feedback structure helps explain why contemporary AI can develop rapidly.

Networked scholarly communication is therefore not merely a **recording mechanism for AI progress**. It can also function as one of the mechanisms that **accelerates that progress**.

---

# 12. It created new forms of information overload

The same mechanisms that accelerate dissemination also create a major problem: **too much research becomes available too quickly**.

NeurIPS reported more than 9,400 full-paper submissions in 2020 after several years of rapid submission growth. ([NeurIPS Blog](https://blog.neurips.cc/2021/03/26/introducing-the-neurips-2021-paper-checklist/?utm_source=chatgpt.com))

Consequently:

$$
\text{better access}
\rightarrow
\text{more available information}
\rightarrow
\text{greater attention scarcity}.
$$

This increases dependence on:

- search systems;
- recommendation tools;
- bibliographic databases;
- automated classification;
- AI-assisted synthesis.

Thus, networked communication resolves one scarcity-**access to knowledge**-while intensifying another-**human attention**.

---

## 13. It increased dependence on scholarly platforms

Another major significance is infrastructural.

As research becomes networked, scholarship depends increasingly on:

- preprint repositories;
- review platforms;
- code hosts;
- model repositories;
- dataset repositories;
- benchmark systems.

This produces an apparent paradox:

$$
\text{geographically decentralized scholarship}
$$

can coexist with

$$
\text{technological concentration in major platforms}.
$$

This raises questions about:

- governance;
- preservation;
- interoperability;
- platform ownership;
- moderation;
- long-term accessibility;
- dependence on commercial infrastructure.

Thus, the emergence of networked scholarly communication is also significant because it shifts **institutional power** within science.

---

# 14. It did not eliminate inequality

Networked scholarship can democratize access to information without democratizing the capacity to conduct research.

For modern AI:

$$
\text{paper access}
+
\text{code access}
$$

does not necessarily imply:

$$
\text{ability to reproduce the experiment}.
$$

Replication may require:

- expensive GPUs;
- large clusters;
- proprietary datasets;
- substantial energy;
- specialized infrastructure.

NeurIPS's reproducibility checklist explicitly asks researchers to report the amount and type of computational resources used, reflecting the importance of compute to the interpretability and reproducibility of experimental results. ([NeurIPS](https://neurips.cc/Conferences/2021/PaperInformation/PaperChecklist?utm_source=chatgpt.com))

This distinction is especially important for large-scale AI.

Therefore:

$$
\boxed{\text{networked access} \neq \text{equal scientific capacity}}.
$$

---

## 15. It prepared scholarship for AI-mediated research

Perhaps the most consequential long-term effect is that networked scholarly communication created an environment that **AI systems themselves can navigate**.

When scholarship consists of digitized, indexed, structured, and interconnected materials, AI systems can assist with:

- literature search;
- paper retrieval;
- synthesis;
- code interpretation;
- dataset discovery;
- model comparison;
- research question answering.

This creates a new historical progression:

$$
\text{AI as object of scholarship}
$$

toward

$$
\text{AI as object and tool of scholarship}.
$$

That development would be much more difficult in a world where research remained principally distributed through isolated printed documents.

---

## Significance by dimension

| Dimension | Significance |
|---|---|
| **Temporal** | Accelerated dissemination and research cycles |
| **Geographic** | Expanded access beyond particular institutions and locations |
| **Epistemological** | Connected scientific claims more directly to evidence and computational artifacts |
| **Methodological** | Strengthened reproducibility and transparency practices |
| **Technological** | Made code, datasets, and models integral research objects |
| **Social** | Enabled distributed collaboration and broader scholarly participation |
| **Institutional** | Changed publication, peer review, and conference practices |
| **Economic** | Reduced some distribution barriers while creating new platform and compute dependencies |
| **Bibliographic** | Expanded the scholarly record beyond conventional publications |
| **Computational** | Made scholarly relationships increasingly machine-readable |
| **Historiographical** | Changed what historians must treat as the archival record of AI research |

## The deepest significance

The most important consequence can be expressed as a change in what it means **to communicate scientific knowledge**.

Before:

$$
\boxed{\text{To communicate research was principally to publish a document.}}
$$

After the emergence of networked scholarly communication:

$$
\boxed{
\text{To communicate AI research increasingly means linking a scientific claim to the artifacts, evidence, evaluations, and scholarly interactions that give that claim meaning.}
}
$$

That is why the phenomenon is historically significant. It represents not merely the digitization of publishing but a **reorganization of the scientific knowledge system itself**.

AI scholarship increasingly operates as an interconnected computational ecosystem in which **papers, people, code, datasets, models, peer reviews, benchmarks, and platforms mutually constitute the scholarly record**.

---

**Sources:**

- [Recommendation on Open Science - Legal Affairs](https://www.unesco.org/en/legal-affairs/recommendation-open-science?utm_source=chatgpt.com)
- [Paper Pages · Hugging Face](https://huggingface.co/docs/hub/paper-pages?utm_source=chatgpt.com)
- [Improving Reproducibility in Machine Learning Research(A Report from the NeurIPS 2019 Reproducibility Program)](https://www.jmlr.org/beta/papers/v22/20-303.html?utm_source=chatgpt.com)
- [PaperInformation / PaperChecklist](https://neurips.cc/Conferences/2021/PaperInformation/PaperChecklist?utm_source=chatgpt.com)
- [About | OpenReview](https://openreview.net/about?utm_source=chatgpt.com)
- [Introducing the NeurIPS 2021 Paper Checklist – NeurIPS Blog](https://blog.neurips.cc/2021/03/26/introducing-the-neurips-2021-paper-checklist/?utm_source=chatgpt.com)

## Prompt:
9/20/2026, 1:18:07 PM

What is the importance of the emergence of networked scholarly communication in artificial intelligence?

## Response:
9/20/2026, 1:18:10 PM

The **importance of the emergence of networked scholarly communication in artificial intelligence** lies in the fact that it changed not merely *how AI research is distributed*, but *what counts as the scholarly record and how scientific knowledge is produced, evaluated, reused, and preserved*.

At the broadest level, it marks a transition from:

$$
\boxed{\text{publication-centered scholarship}}
$$

to

$$
\boxed{\text{network-centered computational scholarship}}
$$

in which papers are linked to code, datasets, models, reviews, benchmarks, metadata, and later research.

## 1. It transformed the scholarly record

Traditional scholarly communication treated the published article as the principal research output. Networked scholarship expands the record to include **research processes and artifacts**, not merely final publications. OCLC describes this as a shift from a static, print- and outcome-focused record toward a dynamic, digital, process-focused one. ([OCLC](https://www.oclc.org/research/activities/scholarcomm.html?utm_source=chatgpt.com))

For AI, this is particularly important because a result may depend on:

$$
\text{paper}
+
\text{code}
+
\text{dataset}
+
\text{trained model}
+
\text{evaluation}.
$$

The scientific contribution is therefore distributed across multiple connected objects.

## 2. It accelerated scientific communication

Preprints, electronic repositories, and digital conference systems allow AI research to circulate before conventional publication is complete.

That means researchers can:

- encounter new methods earlier;
- reproduce results sooner;
- critique work more rapidly;
- incorporate findings into subsequent research.

This accelerated feedback cycle is one reason contemporary AI research can develop so quickly.

## 3. It made AI research more cumulative and reusable

Networked communication enables researchers not only to **read** previous work but also to **reuse** it.

A researcher may:

$$
\text{download code}
\rightarrow
\text{run model}
\rightarrow
\text{fine-tune it}
\rightarrow
\text{evaluate it}
\rightarrow
\text{publish a derivative}.
$$

This makes AI scholarship resemble a dependency network in which later research can be constructed directly on earlier computational artifacts.

The importance is therefore not merely communicative; it affects the **rate and structure of knowledge production itself**.

## 4. It strengthened reproducibility and transparency

Networked research artifacts can provide evidence supporting published claims.

Instead of relying solely on a prose description, other researchers may inspect:

- software;
- model parameters;
- evaluation scripts;
- experimental configurations;
- datasets;
- metadata.

Recent work on scientific knowledge preservation emphasizes that reproducibility and reuse depend heavily on sharing not only publications but also data, code, detailed methods, and metadata. ([Nature](https://www.nature.com/articles/s41467-026-72667-3?utm_source=chatgpt.com))

Thus, networked scholarly communication potentially strengthens the relationship between:

$$
\boxed{\text{claim}}
$$

and

$$
\boxed{\text{evidence underlying the claim}}.
$$

## 5. It broadened participation in scholarly communication

Digital networking reduced dependence on physical proximity to elite institutions, printed proceedings, and local libraries.

Networked scholarship permits geographically dispersed researchers to access and contribute to shared repositories and research communities.

This contributes to a broader transition from a relatively closed, print-centered scholarly culture toward an open network of researchers, organizations, institutions, methods, and data. ([OUP Academic](https://academic.oup.com/joc/article/71/5/827/6372230?utm_source=chatgpt.com))

The effect is significant even though inequalities in funding, computing resources, and institutional prestige remain.

## 6. It changed peer review and scholarly evaluation

Evaluation itself can become networked.

A research object may be connected to:

$$
\text{submission}
\leftrightarrow
\text{review}
\leftrightarrow
\text{author response}
\leftrightarrow
\text{revision}.
$$

This potentially makes scholarly criticism and revision more visible and persistent than conventional private peer-review correspondence.

Consequently, scholarly communication becomes not simply the distribution of conclusions but also, in some systems, the documentation of **how those conclusions were evaluated**.

## 7. It made datasets and models scholarly objects

This is especially important in AI.

A dataset embodies decisions concerning sampling, categories, labeling, and measurement. A trained model embodies architecture, data dependencies, optimization procedures, and learned statistical relationships.

Once such objects are independently documented and connected to papers, they become part of scholarly communication themselves.

That changes the implicit unit of research from:

$$
R=\text{paper}
$$

to something closer to:

$$
R=
\{
\text{paper},
\text{code},
\text{data},
\text{model},
\text{evaluation}
\}.
$$

## 8. It created machine-readable scholarly networks

When relationships among research objects are represented through structured metadata, scholarship becomes navigable computationally.

Software can potentially identify relationships such as:

$$
\text{model}
\xrightarrow{\text{trained on}}
\text{dataset},
$$

$$
\text{model}
\xrightarrow{\text{described by}}
\text{paper},
$$

or

$$
\text{paper}
\xrightarrow{\text{evaluated through}}
\text{benchmark}.
$$

This provides the foundation for:

- semantic search;
- scholarly knowledge graphs;
- automated literature discovery;
- AI-assisted research synthesis.

The significance therefore extends beyond digitization toward **machine-actionable scholarly knowledge**.

## 9. It created new forms of scholarly contribution

Traditional academic recognition emphasizes publications and citations.

Networked AI scholarship makes other contributions more visible, including:

- open-source software;
- datasets;
- model releases;
- benchmark creation;
- documentation;
- reproducibility studies.

A widely used dataset or software library may influence an entire research field even if its scholarly importance is not adequately captured by conventional citation measures.

## 10. It also created new vulnerabilities

Its importance is not purely beneficial.

Networked scholarly communication introduces problems involving:

- information overload;
- broken links and disappearing repositories;
- incompatible versions;
- benchmark overuse;
- platform dependence;
- incomplete documentation;
- unequal access to computing resources;
- unreliable or AI-generated scholarly material.

Recent research on scientific knowledge preservation argues that modern publication systems still frequently fail to preserve sufficient procedural detail, data, code, and metadata for durable reuse. ([Nature](https://www.nature.com/articles/s41467-026-72667-3?utm_source=chatgpt.com))

The rapid integration of generative AI into publishing has also created new concerns about provenance, attribution, transparency, licensing, and scholarly integrity. These issues were prominent in NISO's 2025 workshops on AI and scholarly communication infrastructure. ([NISO](https://www.niso.org/niso-io/2025/06/niso-ai-workshops-report-now-available-and-open-comment?utm_source=chatgpt.com))

## 11. It prepared scholarship for AI-mediated communication

A further significance is recursive: **AI is now entering the communication infrastructure that developed around AI research**.

Once research becomes digital, structured, searchable, and interconnected, AI systems can assist with:

- literature discovery;
- summarization;
- citation analysis;
- manuscript preparation;
- code interpretation;
- research synthesis.

Recent bibliometric research indicates that generative AI has already become a measurable part of scientific writing practices. ([Springer Nature](https://link.springer.com/article/10.1007/s11192-026-05774-z?utm_source=chatgpt.com))

Thus, the historical progression is increasingly:

$$
\text{AI as research subject}
\rightarrow
\text{AI communicated through networks}
\rightarrow
\text{AI participating in scholarly communication}.
$$

## Overall importance

The importance can be summarized across several dimensions:

| Dimension | Why it matters |
|---|---|
| **Scientific** | Makes AI research more cumulative and reusable |
| **Epistemological** | Connects claims more directly with evidence and research artifacts |
| **Temporal** | Accelerates dissemination and feedback |
| **Institutional** | Changes publishing, review, and conference practices |
| **Technological** | Integrates papers with code, data, models, and benchmarks |
| **Social** | Supports geographically distributed research communities |
| **Archival** | Expands what must be preserved as part of the scholarly record |
| **Computational** | Makes scholarship increasingly machine-readable |
| **Critical** | Creates new questions about platforms, governance, provenance, and inequality |

The deepest importance is therefore this:

> **Networked scholarly communication transformed AI scholarship from the communication of finished documents into the communication of interconnected research processes and artifacts.**

That transformation affects not only how AI knowledge is **published**, but how it is **verified, reused, extended, preserved, governed, and increasingly interpreted by AI systems themselves**.

---

**Sources:**

- [Changes in Scholarly Communication](https://www.oclc.org/research/activities/scholarcomm.html?utm_source=chatgpt.com)
- [Knowledge preservation in the era of big science and AI: strategies for sustainable scientific research | Nature Communications](https://www.nature.com/articles/s41467-026-72667-3?utm_source=chatgpt.com)
- [Toward Open Research: A Narrative Review of the Challenges and Opportunities for Open Humanities | Journal of Communication | Oxford Academic](https://academic.oup.com/joc/article/71/5/827/6372230?utm_source=chatgpt.com)
- [NISO AI Workshops Report Now Available and Open for Comment | NISO website](https://www.niso.org/niso-io/2025/06/niso-ai-workshops-report-now-available-and-open-comment?utm_source=chatgpt.com)
- [Does scientific writing converge to U.S. english? evidence from generative AI-assisted publications | Scientometrics | Springer Nature Link](https://link.springer.com/article/10.1007/s11192-026-05774-z?utm_source=chatgpt.com)

## Prompt:
9/20/2026, 1:19:40 PM

Could you please provide a detailed alphanumeric outline of the topics of this conversation?

## Response:
9/20/2026, 1:19:45 PM

# Detailed Alphanumeric Outline of the Conversation

**I. Definition and General Meaning of Networked Scholarly Communication in Artificial Intelligence**  
   **A. Basic definition**  
   1. Networked scholarly communication as a digitally interconnected system of research communication  
   2. Movement beyond the isolated scholarly paper  
   3. Integration of multiple research objects  
      a. Papers and preprints  
      b. Peer reviews and author responses  
      c. Source code  
      d. Datasets  
      e. Trained models and checkpoints  
      f. Benchmarks and evaluation results  
      g. Documentation and metadata  
      h. Subsequent reproductions and derivative research  
   **B. Central structural transformation**  
   1. Traditional document-centered model  
      a. Researcher → manuscript → journal/conference → reader  
   2. Network-centered model  
      a. Researchers ↔ papers ↔ reviews ↔ code ↔ data ↔ models ↔ benchmarks  
   3. Emergence of the “networked research object”  
   **C. Distinguishing characteristics**  
   1. Digital connectivity  
   2. Social connectivity  
   3. Epistemic connectivity  
   4. Temporal continuity and versioning  
   5. Computational interdependence  

**II. Alternative Terms and Related Concepts**  
   **A. Closely related terminology**  
   1. Networked scholarship  
   2. Digital scholarly communication  
   3. Networked science  
   4. Digital scholarship  
   5. Computational scholarship  
   6. Networked computational scholarship  
   7. Scholarly communication ecosystem  
   8. Scholarly knowledge infrastructure  
   9. Research-object ecosystem  
   **B. Related but nonidentical concepts**  
   1. Open science  
   2. Open scholarship  
   3. e-Science and e-Research  
   4. Science 2.0  
   5. Executable scholarship  
   6. Reproducible computational research  
   7. Machine-readable scholarship  
   8. Machine-actionable scholarship  
   9. Platform-mediated scholarly communication  
   10. Platformization of science  
   **C. Conceptual distinctions**  
   1. Networked does not necessarily mean open  
   2. Open access does not necessarily mean reproducible  
   3. Digital does not necessarily mean highly networked  
   4. Networked scholarship emphasizes relationships among scholarly objects  

**III. Why It Is Called the “Emergence of Networked Scholarly Communication in Artificial Intelligence”**  
   **A. Meaning of “emergence”**  
   1. Gradual historical development  
   2. No single founding event  
   3. Accumulation of technological and institutional changes  
   **B. Meaning of “networked”**  
   1. Connections among people  
   2. Connections among institutions  
   3. Connections among publications  
   4. Connections among computational research artifacts  
   **C. Meaning of “scholarly”**  
   1. Production of scientific knowledge  
   2. Evaluation and peer review  
   3. Preservation and citation  
   4. Reproduction and reuse  
   **D. Meaning of “communication”**  
   1. Transmission of findings  
   2. Communication of methods  
   3. Communication of code, data, and models  
   4. Communication of evaluation and provenance  
   **E. Why AI is specifically important**  
   1. Dependence on computation  
   2. Dependence on software  
   3. Dependence on datasets  
   4. Dependence on benchmark evaluation  
   5. Importance of model sharing and reproducibility  

**IV. Historical Background Before the Emergence**  
   **A. Early AI scholarly communication, 1950s–1960s**  
   1. Universities and laboratories  
   2. Technical reports  
   3. Personal correspondence  
   4. Books and journal articles  
   5. Seminars and workshops  
   **B. Rise of formal AI conferences**  
   1. IJCAI beginning in 1969  
   2. AAAI founded in 1979  
   3. First AAAI conference in 1980  
   4. NeurIPS beginning in 1987  
   **C. Characteristics of pre-networked scholarship**  
   1. Print-centered dissemination  
   2. Institution-centered communication  
   3. Library-dependent discovery  
   4. Fragmented technical-report circulation  
   5. Strong reliance on personal and professional networks  
   **D. Transitional technologies of the 1980s**  
   1. Academic computer networks  
   2. E-mail  
   3. FTP  
   4. Remote computing  
   5. Electronic file exchange  

**V. Beginning and Early Emergence, Approximately 1990–2000**  
   **A. 1990: conceptual precursor**  
   1. Stevan Harnad’s “Scholarly Skywriting”  
   2. Scientific communication as a continuum  
   3. Preprints, publications, commentary, and revisions as interconnected stages  
   **B. 1991: arXiv precursor begins**  
   1. Electronic preprint dissemination  
   2. Separation of dissemination from formal certification  
   3. Foundation for later computer-science and machine-learning preprint culture  
   **C. 1991–1993: “networked scholarly communication” terminology appears**  
   1. Coalition for Networked Information  
   2. Architectures for Innovative Networked Scholarly Communication and Publication  
   3. Early discussion of compound scholarly objects  
      a. Text  
      b. Data  
      c. Images  
      d. Executable algorithms  
   **D. 1992–1993: JAIR**  
   1. Development of an electronic AI journal  
   2. Influence of Internet growth and FTP-based paper sharing  
   3. Early AI-specific realization of networked scholarly communication  
   **E. 1998: Computing Research Repository (CoRR)**  
   1. Common repository infrastructure for computer science  
   2. Rapid dissemination and archiving  
   3. Movement from fragmented institutional servers toward shared infrastructure  
   **F. 2000: Journal of Machine Learning Research (JMLR)**  
   1. Free Web-based machine-learning publication  
   2. Institutional consolidation of electronic scholarly communication  

**VI. Expansion and Consolidation, Approximately 2000–2015**  
   **A. Growth of digital scholarly infrastructure**  
   1. Digital libraries  
   2. Online conference-management systems  
   3. Citation databases  
   4. Institutional repositories  
   5. Version-control systems  
   **B. Transition from electronic papers to computational scholarship**  
   1. Research code becomes increasingly important  
   2. Software repositories support scholarly reuse  
   3. Data sharing grows in importance  
   **C. Changing unit of scholarship**  
   1. Paper alone  
   2. Paper + code  
   3. Paper + code + data  
   **D. 2007 infrastructure perspective**  
   1. Christine Borgman and digital scholarship  
   2. Distributed, collaborative, and data-intensive research  
   3. Technical, social, legal, economic, and institutional dimensions  

**VII. Networked Peer Review and Evaluation**  
   **A. Traditional peer-review structure**  
   1. Author → editor → reviewer → editor → author  
   2. Review largely invisible to later readers  
   **B. OpenReview**  
   1. Origins associated with 2013 ICML peer-review work  
   2. Digital review infrastructure  
   3. Connection of submission, review, rebuttal, revision, and decision  
   **C. ICLR and open-review practices**  
   1. Publicly visible reviews in certain years  
   2. Author responses  
   3. Community discussion  
   **D. Significance**  
   1. Evaluation becomes part of the scholarly network  
   2. Publication becomes a process rather than a single event  

**VIII. The AI Research-Artifact Turn, Approximately 2015–2020**  
   **A. Code as a scholarly artifact**  
   1. Implementation transparency  
   2. Reuse and modification  
   3. Version history  
   4. Dependency documentation  
   **B. Datasets as scholarly objects**  
   1. Datasheets for Datasets, 2018  
   2. Provenance  
   3. Composition  
   4. Collection process  
   5. Intended uses and limitations  
   **C. Models as scholarly objects**  
   1. Model Cards, 2018–2019  
   2. Performance documentation  
   3. Intended uses  
   4. Evaluation context  
   5. Limitations  
   **D. Papers with Code**  
   1. Linking papers and implementations  
   2. Linking datasets, methods, and evaluation tables  
   3. Emergence of an artifact graph layered over the citation graph  
   **E. Benchmark culture**  
   1. Shared tasks  
   2. Shared datasets  
   3. Common metrics  
   4. Leaderboards and comparative evaluation  
   5. Benchmarks as organizers of research agendas  

**IX. Reproducibility and Scientific Evidence**  
   **A. Growing reproducibility concerns**  
   1. Need to inspect computational procedures  
   2. Difficulty reproducing results from papers alone  
   **B. NeurIPS reproducibility initiatives**  
   1. 2019 reproducibility checklist  
   2. Code-submission policy  
   3. Reproducibility challenge  
   **C. Expanded requirements for communication**  
   1. Code  
   2. Data  
   3. Training details  
   4. Evaluation scripts  
   5. Checkpoints  
   6. Dependency information  
   **D. Epistemological shift**  
   1. From communicating claims  
   2. Toward communicating claims plus evidentiary provenance  

**X. Maturation in the 2020s**  
   **A. Integrated model and dataset hubs**  
   1. Models as versioned research objects  
   2. Datasets as versioned research objects  
   3. Paper–model–dataset–application relationships  
   **B. Model hubs and research platforms**  
   1. Structured metadata  
   2. Repository interoperability  
   3. Model cards and dataset cards  
   **C. Machine-readable scholarly relationships**  
   1. “Trained on” relationships  
   2. “Described by” relationships  
   3. “Evaluated on” relationships  
   4. “Derived from” relationships  
   **D. Transformation of the scholarly record**  
   1. Paper  
   2. Code  
   3. Data  
   4. Model  
   5. Review history  
   6. Benchmark record  
   7. Version history  
   8. Applications and demonstrations  

**XI. AI-Mediated and Interactive Scholarship**  
   **A. AI as a tool within scholarly communication**  
   1. Literature search  
   2. Semantic retrieval  
   3. Summarization  
   4. Synthesis  
   5. Code interpretation  
   6. Data analysis  
   7. Review assistance  
   **B. AI as participant in scholarly communication**  
   1. Human–AI interaction around research objects  
   2. AI-generated or AI-assisted scholarly text  
   **C. Interactive research objects**  
   1. Machine-readable scholarship  
   2. Machine-actionable scholarship  
   3. Executable research objects  
   4. Agentic research interfaces  
   **D. Paper2Agent, 2026**  
   1. Papers linked with code, data, and workflows  
   2. Transformation into interactive research agents  
   3. Movement from passive to interactive scholarly objects  

**XII. Chronology of the Emergence**  
   **A. Starting period**  
   1. Early 1990s  
   2. Especially 1991–1993  
   **B. Consolidation**  
   1. Late 1990s–2000s  
   **C. Rapid expansion**  
   1. 2010s  
   **D. Maturation**  
   1. Around 2020 onward  
   **E. Duration**  
   1. Formative emergence approximately 27–30 years  
   2. Roughly early 1990s to around 2020  
   3. Broader development continues beyond 2020  

**XIII. Geographic Development**  
   **A. No single geographical origin**  
   1. Distributed across universities, laboratories, conferences, and digital networks  
   **B. Important early locations**  
   1. Los Alamos, New Mexico  
      a. Early arXiv infrastructure  
   2. Marina del Rey, California  
      a. USC Information Sciences Institute and JAIR  
   3. Ann Arbor, Michigan  
      a. University of Michigan and JAIR  
   4. Seattle, Washington  
      a. Early JAIR Web infrastructure  
   5. Cambridge, Massachusetts  
      a. MIT and JMLR  
   6. Ithaca, New York  
      a. Cornell and arXiv  
   7. Atlanta, Georgia  
      a. ICML peer-review workshop associated with OpenReview  
   **C. Increasingly global character**  
   1. Internet as the principal “location”  
   2. Distributed participation across countries and institutions  

**XIV. Causes of the Emergence**  
   **A. Technological causes**  
   1. Internet expansion  
   2. World Wide Web  
   3. Electronic repositories  
   4. Version control  
   5. Cheap digital distribution  
   **B. Scientific causes**  
   1. Computational nature of AI  
   2. Dependence on datasets  
   3. Dependence on code  
   4. Dependence on models  
   5. Dependence on benchmark evaluation  
   **C. Temporal causes**  
   1. Rapid research cycles  
   2. Conference-oriented publication culture  
   3. Need for rapid dissemination  
   **D. Epistemic causes**  
   1. Reproducibility  
   2. Verification  
   3. Experimental provenance  
   **E. Institutional and economic causes**  
   1. Open-access pressures  
   2. Subscription costs  
   3. Alternative publication models  
   **F. Social and cultural causes**  
   1. Global collaboration  
   2. Sharing norms  
   3. Priority and competition  
   4. Open-source culture  
   **G. Information-management causes**  
   1. Rapid increase in publication volume  
   2. Need for search and discovery systems  

**XV. How the Emergence Occurred**  
   **A. Electronic communication first developed**  
   **B. Preprints separated dissemination from certification**  
   **C. Electronic journals institutionalized digital publishing**  
   **D. Software repositories connected papers to implementations**  
   **E. Reproducibility policies formalized artifact sharing**  
   **F. Peer review became digitally networked**  
   **G. Datasets became separately documented objects**  
   **H. Models became independently distributed objects**  
   **I. Benchmarks created experimental networks**  
   **J. Metadata made scholarly relationships machine-readable**  
   **K. Platforms integrated previously separate scholarly functions**  

**XVI. Major Events of the Emergence**  
   **A. 1990 — Harnad’s “Scholarly Skywriting”**  
   **B. 1991 — Beginning of arXiv precursor**  
   **C. 1991 — CNI networked scholarly communication initiative**  
   **D. 1993 — JAIR launched**  
   **E. 1998 — CoRR created**  
   **F. 2000 — JMLR founded**  
   **G. 2013 — OpenReview conceptual foundations**  
   **H. 2016–2017 — ICLR open-review practices**  
   **I. 2018 — Datasheets for Datasets**  
   **J. 2018 — Papers with Code**  
   **K. 2018–2019 — Model Cards**  
   **L. 2019 — NeurIPS reproducibility program**  
   **M. 2020s — integrated model and dataset hubs**  
   **N. 2026 — interactive/agentic research-object developments**  

**XVII. Effects of the Emergence**  
   **A. Faster dissemination**  
   1. Shorter communication cycles  
   2. Earlier access to findings  
   **B. Broader access**  
   1. Reduced dependence on physical libraries  
   2. Greater geographic reach  
   **C. Expansion of the scholarly record**  
   1. Code  
   2. Data  
   3. Models  
   4. Reviews  
   5. Benchmarks  
   **D. Greater reproducibility and transparency**  
   **E. Greater reuse and cumulative research**  
   **F. More visible peer-review processes**  
   **G. Stronger benchmark-centered evaluation**  
   **H. New forms of scholarly credit**  
   1. Software development  
   2. Dataset creation  
   3. Model development  
   4. Benchmark design  
   **I. Increased information overload**  
   **J. Greater platform dependence**  
   **K. More complicated versioning and preservation**  
   **L. Continued inequality in computational resources**  
   **M. Emergence of AI-assisted scholarship**  

**XVIII. What Occurred After the Emergence**  
   **A. Normalization of networked practices**  
   **B. Institutionalization of artifact sharing**  
   **C. Expansion of model and dataset repositories**  
   **D. Growth of machine-readable metadata**  
   **E. Platform-mediated scholarship**  
   **F. Growth of AI-assisted research tools**  
   **G. Development toward interactive and executable research objects**  
   **H. New governance and preservation problems**  

**XIX. Sources Forming Our Understanding of the Emergence**  
   **A. Institutional histories**  
   **B. Repository archives**  
   **C. Publication records**  
   **D. Peer-review records**  
   **E. Code repositories**  
   **F. Dataset and model repositories**  
   **G. Benchmark records**  
   **H. Conference policies**  
   **I. Bibliometric and scientometric studies**  
   **J. Digital trace data**  
      1. Timestamps  
      2. Versions  
      3. Commit histories  
      4. Metadata  
   **K. Scholarship on digital communication and open science**  
   **L. Histories of AI and machine learning**  

**XX. Main Concepts Discussed**  
   **A. Networked scholarship**  
   **B. Digital scholarly communication**  
   **C. Preprint culture**  
   **D. Open access**  
   **E. Open science**  
   **F. Computational scholarship**  
   **G. Research artifacts**  
   **H. Networked research objects**  
   **I. Reproducibility**  
   **J. Networked peer review**  
   **K. Versioning**  
   **L. Benchmark culture**  
   **M. Model documentation**  
   **N. Dataset documentation**  
   **O. Machine-readable scholarship**  
   **P. Platform-mediated scholarship**  
   **Q. Scholarly knowledge graphs**  
   **R. Distributed collaboration**  
   **S. Information overload**  
   **T. Platformization**  
   **U. AI-mediated scholarly communication**  

**XXI. Main Theoretical Frameworks Discussed**  
   **A. Network Society Theory**  
   1. Manuel Castells  
   2. Networks as dominant organizational forms  
   **B. Diffusion of Innovations Theory**  
   1. Everett Rogers  
   2. Adoption of preprints, code sharing, and other practices  
   **C. Sociotechnical Infrastructure Theory**  
   1. Christine Borgman and related infrastructure scholarship  
   2. Interaction of technology, institutions, norms, and policy  
   **D. Social Construction of Technology (SCOT)**  
   1. Technologies shaped through social interpretation and negotiation  
   **E. Actor-Network Theory (ANT)**  
   1. Human and nonhuman actors in scholarly networks  
   **F. Knowledge Commons Theory**  
   1. Shared governance of knowledge resources  
   **G. Institutional Theory**  
   1. Transformation of innovations into scholarly norms  
   **H. Communities of Practice Theory**  
   1. Collective learning and disciplinary practice  

**XXII. Proposal, Naming, and Intellectual Origins**  
   **A. Whether the phenomenon was formally proposed**  
   1. No single formal proposal under the exact AI-specific phrase  
   **B. Intellectual precursor**  
   1. Stevan Harnad, 1990  
   **C. Operational precursor**  
   1. Paul Ginsparg and arXiv, 1991  
   **D. Early AI-specific implementation**  
   1. Steven Minton and collaborators  
   2. JAIR, 1992–1993  
   **E. Early institutional use of terminology**  
   1. Coalition for Networked Information  
   2. 1991–1993  
   **F. Distinction between naming and later historical description**  
   1. “Networked scholarly communication” as early general terminology  
   2. “Emergence of networked scholarly communication in AI” as a later synthetic description  

**XXIII. Developments Contributing to the Naming**  
   **A. Academic networking**  
   **B. Harnad’s electronic communication continuum**  
   **C. CNI’s explicit “networked scholarly communication” terminology**  
   **D. Self-archiving and preprints**  
   **E. Electronic AI journals**  
   **F. Common disciplinary repositories**  
   **G. Open Web-based machine-learning journals**  
   **H. Research code repositories**  
   **I. Networked peer review**  
   **J. Dataset documentation**  
   **K. Model documentation**  
   **L. Benchmark ecosystems**  

**XXIV. History of the Concept Itself**  
   **A. 1960s–1970s: invisible colleges and scientific social networks**  
   **B. Late 1980s: computer-mediated scientific communication**  
   **C. 1990: electronic communication continuum**  
   **D. 1991–1993: explicit networked scholarly communication terminology**  
   **E. 1990s: early AI electronic publishing**  
   **F. 2000s: digital scholarship and infrastructure perspectives**  
   **G. 2010s: expanding scholarly record**  
   **H. Late 2010s: artifact-centered AI scholarship**  
   **I. 2020s: machine-readable and AI-mediated scholarship**  
   **J. Emerging interactive and agentic research-object conception**  

**XXV. Historiography of the Emergence**  
   **A. Difference between history and historiography**  
   1. History asks what happened  
   2. Historiography asks how scholars have interpreted what happened  
   **B. Early electronic-revolution interpretation**  
   1. Digital networks as liberation from print constraints  
   **C. Open-access and self-archiving interpretation**  
   1. Researcher control over dissemination  
   2. Democratization of access  
   **D. Social-shaping interpretation**  
   1. Kling and McKim  
   2. Disciplinary cultures and trust shape adoption  
   **E. Sociotechnical-infrastructure interpretation**  
   1. Borgman  
   2. Interaction among technical, institutional, economic, and legal structures  
   **F. Evolving-scholarly-record interpretation**  
   1. OCLC  
   2. Expansion beyond formal publications  
   **G. AI artifact interpretation**  
   1. Code, data, models, and benchmarks as scholarly objects  
   **H. Reproducibility interpretation**  
   1. Scholarly communication as connection between claims and evidence  
   **I. Benchmark-centered interpretation**  
   1. Metrics and shared tasks as organizers of AI research  
   **J. Platformization interpretation**  
   1. New intermediaries  
   2. Governance and control  
   3. Commercialization and data ownership  
   **K. Recent critical historiography**  
   1. Academic labor  
   2. Sociotechnical imaginaries  
   3. Institutional power  
   4. Platform dependence  

**XXVI. Timeline of the Historiography**  
   **A. 1960s–1970s — science understood as social networks**  
   **B. 1990s — technological and open-access optimism**  
   **C. Around 2000 — critique of technological determinism**  
   **D. 2000s — infrastructure turn**  
   **E. 2010s — evolving scholarly record**  
   **F. Late 2010s — AI artifact and reproducibility turn**  
   **G. 2020s — retrospective, governance, labor, and platformization critiques**  

**XXVII. Significance of the Emergence**  
   **A. Temporal significance**  
   1. Faster research circulation  
   **B. Geographic significance**  
   1. Greater global accessibility  
   **C. Epistemological significance**  
   1. Stronger connection between claims and evidence  
   **D. Methodological significance**  
   1. Greater emphasis on reproducibility  
   **E. Technological significance**  
   1. Code, data, and models become scholarly objects  
   **F. Social significance**  
   1. Distributed collaboration  
   **G. Institutional significance**  
   1. Changes to journals, conferences, peer review, and repositories  
   **H. Bibliographic significance**  
   1. Expansion of the scholarly record  
   **I. Computational significance**  
   1. Machine-readable scholarly relationships  
   **J. Critical significance**  
   1. Information overload  
   2. Platform dependence  
   3. Benchmark concentration  
   4. Resource inequality  
   **K. Historiographical significance**  
   1. Historians must study code, datasets, models, and platforms in addition to publications  

**XXVIII. Importance of the Emergence**  
   **A. It changed what constitutes a scientific contribution**  
   **B. It made AI research more cumulative**  
   **C. It increased reuse of prior work**  
   **D. It strengthened reproducibility expectations**  
   **E. It made scientific communication more distributed**  
   **F. It helped create machine-readable research ecosystems**  
   **G. It prepared scholarship for AI-mediated discovery and synthesis**  
   **H. It exposed new governance, preservation, and inequality problems**  
   **I. It transformed scholarly communication from publication of documents into maintenance of interconnected research processes and artifacts**  

**XXIX. Overall Interpretive Synthesis**  
   **A. Earliest stage**  
   1. Scholarship as communication among researchers  
   **B. Electronic stage**  
   1. Scholarship as digitally distributed documents  
   **C. Networked stage**  
   1. Scholarship as relationships among people, institutions, and publications  
   **D. Computational stage**  
   1. Scholarship as papers plus code, data, models, and evaluations  
   **E. Contemporary stage**  
   1. Scholarship as machine-readable networks of research objects  
   **F. Emerging stage**  
   1. Scholarship as increasingly interactive, executable, and AI-mediated knowledge infrastructure  
   **G. Central theme of the entire conversation**  
   1. The historical movement from  
      a. **the isolated scholarly paper**  
      to  
      b. **the interconnected computational scholarly ecosystem**.

## Prompt:
9/20/2026, 1:23:35 PM

[EMERGENCE OF NETWORKED SCHOLARLY COMMUNICATION IN ARTIFICIAL INTELLIGENCE]

AI-GENERATED TITLE: "Explain AI Scholarly Communication"

CONVERSATION ID: 6ab00488-26c8-83ea-a82e-a25b9a965ff8

ASSISTANT: ChatGPT (GPT-5.6 Sol)

DEVELOPER: OpenAI

USER: John Blattner

SETTINGS

GENERAL
APPEARANCE: SYSTEM
CONTRAST: SYSTEM
ACCENT COLOR: DEFAULT
LANGUAGE: ENGLISH (US)
HIGHER INTELLIGENCE: ON
ENABLE DICTATION: OFF

INTELLIGENCE
MODEL: GPT-5.6 Sol
LEVEL: HIGH

PERSONALIZATION
BASE STYLE AND TONE: PROFESSIONAL

CHARACTERISTICS
WARM: LESS
ENTHUSIASTIC: LESS
HEADERS & LISTS: MORE
EMOJI: LESS
FAST ANSWERS: OFF
SUGGESTED PROMPTS: OFF

CUSTOM INSTRUCTIONS: Use a formal, professional, and academic tone. Prioritize factual, historical, scientific, and mathematical accuracy. Use American English. Do not generate, retrieve, display, or include images or image carousels unless I explicitly request visual content. Do not use emojis or slang. Do not address me by name or personalize responses using profile information, saved memories, or previous conversations. Do not infer my preferences, background, identity, interests, or prior knowledge. Use such information only when I explicitly provide it in the current conversation and it is relevant to my request. Explain concepts clearly and do not assume prior background knowledge unless I specify otherwise. Do not append unsolicited follow-up questions, offers of further assistance, or suggested additional actions.

PET: DEFAULT

ABOUT YOU
NICKNAME: John Blattner
OCCUPATION: NONE
MORE ABOUT YOU: NONE

MEMORY
ENABLE MEMORY: OFF

WRITING
REFERENCE MY WRITING STYLE: OFF

RECORD MODE
REFERENCE RECORD HISTORY: OFF

ADVANCED
WEB SEARCH: ON
CANVAS: OFF
CHATGPT VOICE: OFF
LIBRARY SEARCH: OFF
CONNECTOR SEARCH: OFF

TIMESTAMP: Sunday, September 20th, 2026 at 13:23:35 EDT (-04:00) - RFC 2822: Sun, 20 Sep 2026 13:23:35 -0400 - ISO 8601: 2026-09-20T17:23:35Z - UNIX TIMESTAMP: 1789925015 - [TIMESTAMP AND CHAT DETAILS RECORDED FOR ARCHIVAL REFERENCE] - Could you please provide a summary of this conversation?

## Response:
9/20/2026, 1:23:39 PM

# Summary of the Conversation: Emergence of Networked Scholarly Communication in Artificial Intelligence

This conversation developed a comprehensive historical, conceptual, theoretical, and historiographical account of the **emergence of networked scholarly communication in artificial intelligence (AI)**.

The central conclusion was that **“the emergence of networked scholarly communication in artificial intelligence” is best understood as a descriptive analytical framework rather than the formally established name of a single movement, theory, or event**. It describes the gradual transformation of AI scholarship from communication centered primarily on discrete papers, printed proceedings, journals, and institutional networks into an interconnected digital ecosystem linking **papers, preprints, peer reviews, source code, datasets, trained models, benchmarks, metadata, documentation, and subsequent research**.

## 1. Core Definition

The conversation defined networked scholarly communication in AI as the transition from a relatively linear scholarly model:

$$
\text{researcher}
\rightarrow
\text{paper}
\rightarrow
\text{journal/conference}
\rightarrow
\text{reader}
$$

toward a networked model:

$$
\text{researchers}
\leftrightarrow
\text{papers}
\leftrightarrow
\text{reviews}
\leftrightarrow
\text{code}
\leftrightarrow
\text{datasets}
\leftrightarrow
\text{models}
\leftrightarrow
\text{benchmarks}.
$$

The fundamental change was characterized as a movement from **document-centered scholarship to network-centered computational scholarship**.

The paper remains important, but increasingly functions as **one node within a larger networked research object**.

---

## 2. Related Terminology

Several overlapping terms were examined, including:

- networked scholarship;
- digital scholarly communication;
- digital scholarship;
- computational scholarship;
- networked computational scholarship;
- open scholarship;
- open science;
- e-Science/e-Research;
- executable scholarship;
- reproducible computational research;
- machine-readable scholarship;
- machine-actionable scholarship;
- scholarly knowledge infrastructure;
- research-object ecosystems;
- platform-mediated scholarly communication;
- platformization of science.

An important distinction was repeatedly emphasized:

$$
\text{networked} \neq \text{open} \neq \text{reproducible}.
$$

A research system can be highly networked while containing proprietary models, restricted datasets, private reviews, or inaccessible computational resources.

---

# 3. Historical Origins

The conversation traced the prehistory of networked AI scholarship to conventional twentieth-century scientific communication.

Before widespread digital networking, AI researchers communicated through:

- journals;
- books;
- technical reports;
- printed conference proceedings;
- correspondence;
- seminars;
- institutional libraries;
- professional meetings.

Important institutional milestones included **IJCAI beginning in 1969, AAAI's establishment in 1979 and first conference in 1980, and NeurIPS beginning in 1987**.

This earlier system was described as:

$$
\boxed{\text{socially networked but digitally artifact-disconnected}}
$$

because researchers already formed international intellectual networks, but research artifacts were not routinely interconnected through persistent digital systems.

---

# 4. Beginning of the Emergence

The strongest starting period identified was the **early 1990s, particularly 1991–1993**.

Several developments were central:

- **1990:** Stevan Harnad's *“Scholarly Skywriting and the Prepublication Continuum of Scientific Inquiry”* articulated an influential vision of scholarship as a continuous electronic exchange rather than simply a collection of finished publications.
- **1991:** the electronic archive that became **arXiv** demonstrated large-scale electronic preprint distribution.
- **1991:** the Coalition for Networked Information was explicitly discussing **“networked scholarly communication”** and compound scholarly objects involving text, data, and executable algorithms.
- **1992–1993:** work on the **Journal of Artificial Intelligence Research (JAIR)** produced an early specifically AI-oriented electronic scholarly journal.
- **1998:** the **Computing Research Repository (CoRR)** established broader repository infrastructure for computer science.
- **2000:** the **Journal of Machine Learning Research (JMLR)** institutionalized free Web-based machine-learning publication.

Thus, the conversation distinguished between:

$$
\boxed{\text{1990: conceptual antecedent}}
$$

$$
\boxed{\text{1991–1993: practical emergence}}
$$

$$
\boxed{\text{late 1990s–2000s: institutional consolidation}}.
$$

---

# 5. Geographic Origins

The phenomenon was not attributed to one geographical birthplace.

Important early nodes included:

- **Los Alamos, New Mexico** — early arXiv infrastructure;
- **Marina del Rey, California** — USC Information Sciences Institute and JAIR;
- **Ann Arbor, Michigan** — University of Michigan participation in JAIR;
- **Seattle, Washington** — early JAIR Web infrastructure;
- **Cambridge, Massachusetts** — MIT and JMLR;
- **Ithaca, New York** — Cornell and arXiv;
- **Atlanta, Georgia** — ICML peer-review workshop connected with OpenReview's development.

The larger conclusion was that the defining “location” increasingly became **the Internet itself**, because the scholarly system was geographically distributed.

---

# 6. Causes of the Emergence

The conversation identified multiple interacting causes.

### Technological causes

The Internet, World Wide Web, FTP, digital repositories, version-control systems, and inexpensive electronic distribution made global networked communication technically possible.

### Scientific causes

AI became increasingly computational. Results depended on:

$$
R=f(D,C,H,S,M,E)
$$

where $D$ is data, $C$ code, $H$ hyperparameters, $S$ computational environment, $M$ trained model, and $E$ evaluation.

A paper alone therefore became increasingly insufficient.

### Temporal causes

Machine learning developed rapid conference and research cycles. Preprints reduced the delay between discovery and community access.

### Epistemological causes

Concerns about reproducibility created pressure to connect claims with code, datasets, configurations, checkpoints, and evaluations.

### Economic and institutional causes

Open-access movements challenged expensive or restrictive conventional publication arrangements.

### Social causes

International collaboration, open-source culture, competition for priority, and disciplinary sharing norms encouraged networked practices.

The overall causal interpretation was:

$$
\boxed{
\text{Internet technology}
+
\text{computational research}
+
\text{open-science norms}
+
\text{reproducibility}
+
\text{rapid research cycles}
=
\text{networked scholarly communication}
}
$$

---

# 7. How the Transformation Occurred

The conversation described the transformation as a cumulative sequence rather than a single revolution.

First, **papers became electronic**.

Then **preprints separated dissemination from formal certification**:

$$
\text{research}
\rightarrow
\text{preprint}
\rightarrow
\text{community}
\rightarrow
\text{formal peer review}.
$$

Next, **formal journals became Web-based**.

Then **code repositories connected papers with implementations**.

Afterward, **datasets, models, benchmarks, and documentation became independent scholarly objects**.

Finally, digital infrastructures increasingly integrated all of these components into interconnected ecosystems.

The result was:

$$
\boxed{\text{isolated scholarly documents}}
\rightarrow
\boxed{\text{interconnected research objects}}.
$$

---

# 8. Networked Peer Review

OpenReview and related systems represented another major development.

Traditional review generally followed:

$$
\text{author}
\rightarrow
\text{editor}
\rightarrow
\text{reviewer}
\rightarrow
\text{author}.
$$

Networked systems could preserve:

$$
\text{submission}
+
\text{reviews}
+
\text{author responses}
+
\text{discussion}
+
\text{revisions}
+
\text{decision}.
$$

The peer-review process itself could therefore become part of the scholarly record.

---

# 9. The AI “Artifact Turn”

The late 2010s were identified as especially important.

Three developments were emphasized:

### Datasheets for Datasets

Datasets increasingly became independently documented research objects whose provenance, composition, intended uses, and limitations required scholarly communication.

### Model Cards

Trained models similarly became objects requiring documentation concerning evaluation, intended applications, performance characteristics, and limitations.

### Papers with Code and benchmark infrastructure

Papers became systematically linked to implementations, datasets, methods, tasks, and quantitative evaluation results.

Consequently, the scholarly record expanded from:

$$
\boxed{\text{paper}}
$$

toward:

$$
\boxed{
\text{paper}
+
\text{code}
+
\text{dataset}
+
\text{model}
+
\text{benchmark}
+
\text{documentation}
}.
$$

---

# 10. Reproducibility

The conversation repeatedly identified reproducibility as an important institutional and epistemological development.

NeurIPS's reproducibility initiatives beginning around **2019** illustrated the increasing expectation that scientific communication should include sufficient information and artifacts for other researchers to inspect or reconstruct experiments.

The transition was described as:

> “Tell me what you discovered”

becoming increasingly:

> “Provide enough of the research environment that others can inspect, evaluate, reproduce, or extend the discovery.”

This represented a movement from the **communication of conclusions** toward the **communication of evidentiary provenance**.

---

# 11. Benchmark Culture

Shared datasets, tasks, and metrics created another network layered over conventional citations.

Traditional relationship:

$$
P_1\xrightarrow{\text{cites}}P_2.
$$

AI-specific relationship:

$$
M_1\xrightarrow{\text{evaluated on}}B
\leftarrow M_2.
$$

Benchmarks therefore became mechanisms for structuring entire research communities, although the conversation also noted problems involving benchmark saturation, overfitting, and narrowing of research incentives.

---

# 12. Maturation in the 2020s

By approximately **2020**, many defining components had become recognizable as normal AI research infrastructure.

The conversation therefore suggested a useful periodization:

$$
\boxed{\text{1990s: emergence}}
$$

$$
\boxed{\text{2000s: consolidation}}
$$

$$
\boxed{\text{2010s: artifact networking and expansion}}
$$

$$
\boxed{\text{2020s: maturation and continuing evolution}}.
$$

The formative emergence was estimated at approximately **27–30 years**, from the early 1990s to around 2020.

This does **not** mean networked scholarly communication ended in 2020. Rather, the initial emergence gave way to continuing maturation.

---

# 13. Effects and Importance

The conversation identified numerous consequences.

### Positive or enabling effects

- faster dissemination;
- broader geographic access;
- easier reuse of research;
- stronger reproducibility practices;
- distributed collaboration;
- greater visibility for software and dataset contributions;
- richer scholarly records;
- machine-readable relationships among research objects;
- more cumulative AI development.

### Problems and limitations

- information overload;
- unstable versions;
- disappearing repositories;
- benchmark gaming or saturation;
- platform dependence;
- concentration of infrastructural power;
- unequal access to computing resources;
- incomplete reproducibility despite open artifacts.

A key conclusion was:

$$
\boxed{\text{open access to knowledge} \neq \text{equal ability to reproduce research}}.
$$

---

# 14. Main Concepts

The principal concepts developed throughout the discussion included:

- networked scholarship;
- scholarly communication ecosystems;
- computational scholarship;
- networked research objects;
- preprint culture;
- open access;
- open science;
- reproducibility;
- versioning;
- benchmark culture;
- dataset and model documentation;
- machine-readable scholarship;
- scholarly knowledge graphs;
- platform-mediated research;
- platformization;
- distributed collaboration;
- information overload;
- AI-mediated scholarship.

---

# 15. Main Theoretical Frameworks

The phenomenon was interpreted through several established theories rather than one dedicated AI theory.

### Network Society Theory

Associated with Manuel Castells; explains the increasing importance of digitally enabled networks as organizational forms.

### Diffusion of Innovations

Associated with Everett Rogers; explains how practices such as preprinting, code sharing, and open review spread through communities.

### Sociotechnical Infrastructure Theory

Explains scholarship through interactions among technologies, institutions, policies, norms, and researchers.

### Social Construction of Technology

Emphasizes that scholarly technologies acquire their forms and meanings through social interpretation and negotiation.

### Actor-Network Theory

Treats papers, researchers, code, datasets, repositories, models, and standards as heterogeneous actors forming scientific networks.

### Knowledge Commons Theory

Explains shared scholarly resources through questions of governance, collective action, licensing, and preservation.

### Institutional Theory

Explains how experimental practices become accepted and eventually expected professional norms.

### Communities of Practice

Explains disciplinary knowledge sharing and the stabilization of research practices through participation in communities.

---

# 16. Naming and Intellectual Origins

The conversation repeatedly clarified that the exact phrase **“emergence of networked scholarly communication in artificial intelligence” was not coined as a named AI theory at a known date**.

The strongest intellectual precursor identified was **Stevan Harnad in 1990**.

The general terminology **“networked scholarly communication” was demonstrably in institutional and scholarly use by approximately 1991–1993**.

Early operational developments included:

- Paul Ginsparg and arXiv;
- Steven Minton and collaborators associated with JAIR;
- the Coalition for Networked Information.

The specifically AI-oriented phrase is therefore best understood as a **retrospective synthesis** of multiple developments.

---

# 17. History of the Concept

The conceptual genealogy was traced through several stages.

### 1960s–1970s: “Invisible colleges”

Derek de Solla Price and Diana Crane emphasized that scientific knowledge travels through social networks as well as formal publications.

### Around 1990: electronic scholarly communication

Harnad conceptualized scholarly communication as an electronic continuum.

### Early 1990s: networked scholarly communication

CNI and other institutions explicitly adopted the terminology.

### 2000s: digital scholarship as infrastructure

Scholars such as Christine Borgman broadened the analysis to technical, institutional, social, legal, and economic infrastructures.

### 2010s: expanding scholarly record

Research methods, evidence, code, data, reviews, models, and reuse increasingly entered discussions of what constitutes the scholarly record.

### 2020s: machine-readable and AI-mediated scholarship

Research objects increasingly became computationally navigable and usable by AI systems.

---

# 18. Historiography

The conversation distinguished **history** from **historiography**:

- **History** asks what happened.
- **Historiography** asks how scholars have interpreted what happened.

Several historiographical schools or tendencies were identified.

### Electronic-revolution interpretation

Early accounts emphasized the liberating effects of electronic networks and the removal of print-era limitations.

### Open-access/self-archiving interpretation

Emphasized researcher autonomy, preprints, open dissemination, and alternatives to commercial publishing.

### Social-shaping interpretation

Associated especially with Rob Kling and Geoffrey McKim; rejected the assumption that technology automatically produces uniform changes across disciplines.

### Sociotechnical infrastructure interpretation

Emphasized the interaction of technology, institutions, policies, norms, law, economics, and research practices.

### Evolving-scholarly-record interpretation

Expanded the historical object from final publications to research processes, evidence, data, and reuse.

### AI artifact interpretation

Focused on code, datasets, models, and benchmarks as components of the scholarly record.

### Reproducibility interpretation

Viewed networked communication as a mechanism connecting claims with computational evidence.

### Benchmark interpretation

Examined shared metrics and evaluation infrastructures as mechanisms that organize and steer AI research.

### Platformization interpretation

Shifted attention toward governance, commercialization, infrastructure ownership, network effects, and platform power.

The historiographical trajectory was summarized as:

$$
\boxed{\text{1990s: technological/open-access optimism}}
$$

$$
\downarrow
$$

$$
\boxed{\text{2000s: social-shaping and infrastructure analysis}}
$$

$$
\downarrow
$$

$$
\boxed{\text{2010s: expanding scholarly record and reproducibility}}
$$

$$
\downarrow
$$

$$
\boxed{\text{2020s: artifacts, labor, governance, and platformization}}.
$$

---

# 19. AI-Mediated Scholarly Communication

The final stage discussed was the increasing participation of AI systems in scholarly communication itself.

AI can now assist with:

- literature discovery;
- semantic retrieval;
- summarization;
- synthesis;
- code analysis;
- data interpretation;
- review assistance;
- interaction with computational research artifacts.

The conceptual trajectory therefore extends from:

$$
\text{AI as subject of scholarship}
$$

to:

$$
\text{AI as subject + medium + participant in scholarship}.
$$

Recent work on interactive or agentic research objects was discussed as a possible next stage in which scholarly materials become not merely readable or machine-readable, but **computationally actionable and interactive**.

---

# 20. Central Conclusion of the Conversation

The entire discussion converged on one fundamental historical transformation:

$$
\boxed{\text{scholarly paper as principal research object}}
$$

$$
\Downarrow
$$

$$
\boxed{\text{interconnected computational research ecosystem}}.
$$

In earlier scholarly communication, publishing a paper largely constituted the act of communicating the research.

In contemporary networked AI scholarship, communicating research increasingly means connecting a scientific claim to a wider structure containing:

$$
\{
\text{paper},
\text{reviews},
\text{code},
\text{datasets},
\text{models},
\text{benchmarks},
\text{metadata},
\text{versions},
\text{reproductions},
\text{derivative work}
\}.
$$

The emergence of networked scholarly communication in AI is therefore significant not merely as a history of **electronic publishing**, but as a history of the **reorganization of scientific knowledge production itself**—from isolated documents toward interconnected, computational, increasingly machine-readable and AI-mediated scholarly systems.



---
Powered by [ChatGPT Exporter](https://www.chatgptexporter.com)