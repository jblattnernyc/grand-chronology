# AI in Nonfiction

https://chat.openai.com/c/69897322-f19c-832c-88e2-52e9761066c8

## USER
What is artificial intelligence in nonfiction?

## ASSISTANT
## What “artificial intelligence” means in nonfiction

In **nonfiction**, *artificial intelligence (AI)* refers to **real-world computational systems**—software and/or hardware—that perform tasks associated with human intelligence by using **algorithms, data, and models**. Nonfiction treats AI as a **factual subject**: what it is, how it works at a high level, where it’s used, what it can and can’t do, and what impacts it has.

## How nonfiction typically frames AI

### 1) AI as a set of techniques (the technical framing)
Nonfiction often describes AI as:
- **Machine learning (ML):** systems that learn patterns from data (e.g., classification, prediction).
- **Deep learning:** ML using multi-layer neural networks, often for vision, speech, and language.
- **Natural language processing (NLP):** language understanding/generation (chatbots, translation, search).
- **Computer vision:** interpreting images/video (medical imaging, quality control).
- **Reinforcement learning:** learning by trial-and-error via rewards (games, robotics).

### 2) AI as a product capability (the practical framing)
In everyday nonfiction (business, journalism, popular science), “AI” is frequently shorthand for features like:
- Recommendations (feeds, shopping suggestions)
- Pattern detection (fraud, anomalies)
- Automation (document processing, customer support)
- Generation (text, images, code)

### 3) AI as a social system (the impact framing)
Nonfiction also emphasizes that AI is not “just code,” but part of a larger system involving:
- **Data collection**
- **Human choices** (what to optimize, what counts as “success”)
- **Deployment context** (who uses it, with what safeguards)
- **Impacts** (bias, privacy, labor shifts, security, accountability)

## What nonfiction usually *doesn’t* mean by AI
Nonfiction generally distinguishes between:
- **Narrow AI:** systems good at specific tasks (what most AI is today).
- **General intelligence / “AGI”:** human-level, flexible intelligence across domains (still speculative; discussed cautiously).

## A compact definition you can reuse
**Artificial intelligence in nonfiction is the study and description of real computational systems that perform tasks requiring human-like cognition by learning from data or following complex decision rules, along with their practical applications and societal effects.**

If you tell me *what kind* of nonfiction you mean (academic textbook, journalism, memoir, business writing), I can tailor the definition and give examples in that style.

## USER
Could you please explain artificial intelligence in nonfiction in depth?

## Thoughts
The user asks for an in-depth explanation. I'll provide a thorough response that's well-structured, using markdown where applicable for clarity. I'll include definitions, history, methods, types, evaluation, deployment, and risks, focusing on the general concepts and avoiding specific entity names unless necessary.

## ASSISTANT
## Artificial intelligence in nonfiction: an in-depth explanation

In **nonfiction**, *artificial intelligence (AI)* is treated as a **real, engineered phenomenon**—a family of computational methods and systems that can **perceive, predict, decide, generate, or control** in ways that *resemble* aspects of human cognition. Nonfiction focuses less on “sentient machines” and more on **what AI systems actually are**, **how they’re built**, **how they behave**, and **what they do to institutions and daily life**.

---

## 1) What AI *is* (in nonfiction terms)

A practical nonfiction definition:

> **AI is a system that maps inputs to outputs in a way that appears intelligent, usually by learning patterns from data or optimizing behavior through feedback.**

That definition hides a lot, so nonfiction typically unpacks it into:

- **A task**: “Translate text,” “detect tumors,” “recommend videos,” “draft an email.”
- **A model**: a parameterized function (rules, statistical model, neural net) that produces outputs.
- **Data and/or environment feedback**: examples, labels, rewards, demonstrations, logs.
- **An objective**: what “good performance” means (accuracy, profit, safety, speed, user engagement).
- **An evaluation**: how performance is measured and validated.
- **A deployment context**: humans, workflows, policies, and consequences.

Nonfiction writing is usually strongest when it treats AI as **a socio-technical system**, not just an algorithm.

---

## 2) What AI is *not* (common nonfiction corrections)

Nonfiction often corrects three misconceptions:

1) **AI is not “a brain.”**  
   Even advanced models don’t have human-like understanding or lived experience. They compute.

2) **AI is not one thing.**  
   “AI” is an umbrella for many approaches: pattern recognition, planning, search, optimization, generation, control.

3) **AI is not automatically objective.**  
   AI can reflect biases in data, definitions of success, and deployment choices.

---

## 3) The main approaches nonfiction describes

### A) Rule-based systems (classic “symbolic” AI)
- **How it works**: Humans encode logic: *if X then Y*.
- **Strengths**: Transparent, consistent, good for constrained domains.
- **Weaknesses**: Brittle; hard to scale to messy real-world variation.

Examples: tax rules engines, compliance checkers, expert systems.

---

### B) Machine learning (statistical learning from data)
This is the dominant nonfiction framing today.

**Core idea**: Instead of programming rules, you provide **examples**, and the system **learns parameters** that generalize.

Key modes:
- **Supervised learning**: learns from labeled examples (spam vs not spam).
- **Unsupervised learning**: finds structure without labels (clustering).
- **Self-supervised learning**: creates “labels” from the data itself (predict missing words, next frame).
- **Reinforcement learning**: learns actions by maximizing reward (control, games, robotics).

**Deep learning** is machine learning using **neural networks with many layers**, especially effective for vision, speech, and language.

---

### C) Generative AI (text, images, audio, code)
Nonfiction increasingly focuses on generative models, where the output is **new content** rather than a class label.

- **Generative**: produces plausible continuations/samples consistent with training data patterns.
- **Discriminative**: classifies or scores (fraud/not fraud).

Important nonfiction nuance: generative models can be *useful* without being *truthful*. They optimize **plausibility** (and whatever additional constraints you apply), not factuality by default.

---

## 4) The training–inference split (how AI “learns” vs “runs”)

Nonfiction explanations usually distinguish:

### Training
- The model adjusts its internal parameters to reduce error on data.
- Often uses iterative optimization (e.g., gradient-based methods).
- Main risks: **overfitting**, **data leakage**, **bad labels**, **mis-specified objective**.

### Inference (deployment/use)
- The trained model is applied to new inputs.
- Main risks: **dataset shift** (the real world differs from training), **edge cases**, **feedback loops**, **misuse**.

A lot of nonfiction critique comes from seeing that **training success doesn’t guarantee deployment success**.

---

## 5) Data: the hidden protagonist in nonfiction AI

Nonfiction that’s serious about AI spends time on data because data largely determines behavior.

### What matters about data
- **Coverage**: does it represent the world where the model will be used?
- **Quality**: noise, missingness, measurement error.
- **Labeling**: who labeled it, with what guidance, and what disagreements existed?
- **Provenance**: where it came from; permissions; privacy.
- **Skew**: rare-but-important cases (fraud, medical emergencies) may be underrepresented.

A clean nonfiction summary:
> *Models learn what the data and objective function make easy to learn.*

---

## 6) Evaluation: how nonfiction decides if AI “works”

Nonfiction ideally moves beyond demos to **measurement**.

### Common metrics (depending on task)
- Classification: precision, recall, F1, ROC-AUC
- Ranking/recommendation: click-through rate, NDCG
- Generation: human evaluation, task success, factuality, toxicity rates

### Why evaluation is hard
- **Goodhart’s Law**: when a metric becomes a target, it can stop measuring what you care about.
- **Distribution shift**: test data may not match real usage.
- **Second-order effects**: systems change user behavior (recommendations shape tastes, moderation shapes speech).

So nonfiction often stresses: *“Performance” is not a single number; it’s a bundle of tradeoffs.*

---

## 7) Limits and failure modes nonfiction emphasizes

### A) Generalization limits
AI systems can fail when:
- inputs are out-of-distribution,
- the environment changes,
- the system faces adversarial manipulation,
- the task requires causal reasoning beyond learned correlations.

### B) “Hallucinations” / confabulations in generative systems
Generative models may output confident but incorrect statements because the objective is to generate likely text, not verify truth.

### C) Brittleness and spurious features
A model might learn shortcuts that correlate with the label (watermarks, background artifacts) rather than the underlying concept.

### D) Misaligned objectives
If the system is optimized for engagement, it will pursue engagement—even if that conflicts with wellbeing or truth.

---

## 8) AI as a socio-technical system (where nonfiction gets “real”)

Nonfiction analysis goes beyond the model to the full stack:

- **Product design**: what choices users are offered
- **Human-in-the-loop**: oversight, review, escalation, training feedback
- **Infrastructure**: compute, latency, cost, reliability
- **Security**: prompt injection, data exfiltration, model theft, abuse
- **Policy and law**: privacy, discrimination, liability, IP
- **Institutions**: who benefits, who bears risk, who gets recourse

Many nonfiction disputes about AI are not about algorithms—they’re about **power, incentives, accountability, and governance**.

---

## 9) Typical nonfiction “genres” of AI explanation

When you read AI in nonfiction, the framing often matches the author’s aim:

1) **Popular science / explainer**: intuition, simplified models, big picture.
2) **Business / strategy**: productivity, competitive advantage, ROI, operations.
3) **Investigative journalism**: harms, failures, secrecy, labor, regulation.
4) **Policy / ethics**: rights, safety standards, audits, governance.
5) **Memoir / narrative nonfiction**: lived experience of people affected by AI.

A useful reader’s trick: identify the lens early, because it predicts what gets emphasized and what’s omitted.

---

## 10) A concrete example (how nonfiction might break it down)

**Scenario**: A hospital uses AI to help flag risky radiology images.

Nonfiction “full system” breakdown:
- **Task**: triage—identify scans that need urgent review.
- **Data**: past scans + diagnoses; potential gaps (rare conditions).
- **Model**: vision network; outputs a risk score.
- **Objective**: maximize sensitivity for critical cases while controlling false alarms.
- **Evaluation**: prospective trial, subgroup performance, calibration.
- **Deployment**: integrates into workflow; alerts routed to clinicians.
- **Risks**: false negatives; automation bias; drift as scanners/protocols change.
- **Governance**: auditing, incident reporting, retraining policy, accountability.

This style is what “AI in nonfiction” looks like when it’s rigorous: **system + context + consequences**, not just “the model is smart.”

---

## 11) How to write or judge nonfiction about AI (hype filters)

When an AI claim is made (“AI understands,” “AI is unbiased,” “AI replaces workers”), a nonfiction-quality checklist is:

- **What task, specifically?**
- **What data and what population?**
- **What baseline comparison?**
- **What failure cases?**
- **What’s the incentive structure (who gains)?**
- **What happens when it’s wrong (and how often is it wrong)?**
- **Who can appeal or override decisions?**
- **Does the system change the environment it measures?**

If those questions aren’t answerable, nonfiction is drifting into **marketing** or **speculation**.

---

If you tell me what kind of nonfiction you mean—**academic**, **journalistic**, or **general-audience explanatory**—I can go one level deeper in the appropriate style (e.g., adding more math/notation for academic, or more case-law/governance for policy/journalism).

## USER
Are there any other terms for artificial intelligence in nonfiction?

## ASSISTANT
Yes. In nonfiction, writers often swap in *near-synonyms* or *adjacent technical terms* depending on audience and precision. Here are the most common alternatives, grouped by how they’re used.

## Common substitute terms (general-audience nonfiction)
- **AI** (abbreviation)
- **intelligent systems**
- **smart systems / smart technology** (more marketing-leaning)
- **automated decision systems** / **algorithmic decision-making systems**
- **computational intelligence** (less common; sometimes academic-leaning)

## Technical terms nonfiction uses instead of “AI”
These are often *more precise* than “AI”:
- **machine learning (ML)** (a major subset of AI)
- **deep learning** (subset of ML using deep neural networks)
- **neural networks**
- **statistical learning**
- **pattern recognition**
- **natural language processing (NLP)** (language-focused AI)
- **computer vision** (image/video-focused AI)
- **reinforcement learning** (learning via reward feedback)

## Terms used in policy, ethics, and governance nonfiction
These emphasize social impact and accountability:
- **algorithmic systems**
- **automated systems**
- **automated decision-making (ADM)**
- **algorithmic accountability** (topic term, not a synonym)
- **AI-enabled systems** (signals AI is one component, not the whole)

## Terms common in business/industry nonfiction
These often blur marketing and tech:
- **data-driven systems**
- **predictive analytics** (usually narrower than AI; forecasting/scorecards)
- **decision intelligence** (consulting/management framing)
- **cognitive computing** (older branding term; less common now)

## Older or adjacent academic terms
- **symbolic AI** / **rule-based systems** (classic approach, not ML)
- **expert systems** (1980s–1990s knowledge-based AI)
- **computational methods** (broad; may include non-AI techniques)
- **cybernetics** (historical/disciplinary context; not a synonym in modern usage)

## Quick guidance on which to use (if you’re writing)
- If you mean “trained on data”: use **machine learning** (or **deep learning** if relevant).
- If you mean “makes decisions that affect people”: use **automated decision-making** or **algorithmic decision system**.
- If you mean “language models/chatbots”: use **NLP** or **large language models (LLMs)**.

If you share a sentence you’re writing, I can suggest the best substitute term based on what you actually mean (prediction, generation, automation, decisioning, etc.).

## USER
Why is it known as artificial intelligence in nonfiction?

## ASSISTANT
## Why it’s called “artificial intelligence” in nonfiction

Nonfiction uses the term **artificial intelligence** because it’s a compact label for **machine-made (artificial)** capabilities that resemble **intelligent behavior (intelligence)**—perceiving, learning, reasoning, deciding, planning, or generating language—without implying they’re human minds.

### 1) “Artificial” signals *constructed, not biological*
In nonfiction, *artificial* distinguishes these systems from:
- human/animal cognition (biological intelligence)
- naturally evolved perception and learning

It also cues the reader that the “intelligence” is produced by **engineering**—algorithms, data, compute, and design choices.

### 2) “Intelligence” is a functional claim, not a consciousness claim
Nonfiction typically uses *intelligence* in a **behavioral/functional** sense:

- Does the system perform tasks that normally require human cognitive skill?
- Can it adapt to new inputs (generalize) rather than follow fixed scripts?
- Can it optimize behavior toward a goal?

That’s different from claiming the system is **sentient**, **self-aware**, or **conscious**. Serious nonfiction usually treats those as separate questions.

### 3) The term persists because it’s a broad umbrella
Nonfiction audiences span technical and non-technical readers. “AI” functions as an umbrella over multiple approaches:
- machine learning and deep learning
- language and vision systems
- planning, search, optimization
- robotics and control

Writers often start with “AI” for accessibility, then narrow to more precise terms (e.g., “machine learning model,” “large language model,” “computer vision system”) as needed.

### 4) Historical momentum made it the standard name
The phrase has been used in academia and public discourse for decades, so nonfiction keeps it because it’s:
- widely recognizable
- institutionally embedded (research labs, policy documents, industry categories)
- useful as a headline term even when the underlying methods change

### 5) Nonfiction also uses it as a rhetorical shortcut—and that can be a problem
Because “AI” sounds like a single unified thing, nonfiction sometimes uses it loosely, which can:
- inflate capabilities (“the AI understands…”)
- obscure human roles (data labeling, policy decisions, oversight)
- hide specificity (is it a rules engine, a classifier, a generative model?)

High-quality nonfiction will **define what “AI” means in that context** and avoid treating it as a magical agent.

---

### A concise one-sentence answer
It’s called **artificial intelligence** in nonfiction because it describes **engineered systems** that **perform intelligence-like functions** in the world, and the term has become the **standard umbrella label** for those technologies.

If you’re asking in the context of writing (e.g., an essay), tell me the audience and I’ll give you a tighter thesis sentence plus supporting points.

## USER
What is the history of artificial intelligence in nonfiction?

## Thoughts
I need to pull in some fresh data to ensure everything is up-to-date, focusing on key events in AI history. I'll gather info on AI’s early foundations, important milestones like the Dartmouth 1956 workshop, AI winters, and crucial developments through to 2025, while keeping an eye on newer features like language models and regulations.
For post-2025, I’ll search for recent developments in 2024-2026. The user asked for history, so I’ll focus on key events, but I can still mention the latest changes if they’re relevant. I need to highlight important historical names (like Dartmouth College, John McCarthy) without over-repeating them, and I wonder if I can use a timeline table to present it clearly.
I’m thinking of using entity wrappers for the first mention of key events in the timeline and plain text afterward. Since the user is asking about the history of AI, I’ll include relevant images like Turing’s portrait and the Dartmouth workshop photo. To make it more engaging, it’s a good idea to call for a few images.

## Thoughts
I’m collecting key moments in AI history like AlexNet, AlphaGo, 1997’s Deep Blue, and others. I need relevant sources for these events, including papers and articles. I'll search for specific queries on major AI breakthroughs and regulatory updates like the EU AI Act adoption in 2024. This will help gather reliable references.

## Thoughts
I need sources on expert systems and AI winters, such as the Lighthill report and articles about the 1980s market bust. I’ll also look for key papers on BERT (2018), ChatGPT (2022), and earlier AI milestones like the perceptron, ELIZA, MYCIN, and XCON. I’ll wrap up with a search for the EU AI Act.

## Thoughts
I need sources on the expert systems bubble, including the XCON system from the 1980s and additional articles from that time. I'll also look for references on backpropagation (1986) and deep learning, as well as the role of big data and GPUs in the 2000s. Time to search for these quickly!

## Thoughts
I need solid academic or primary sources, avoiding lower-quality ones. For AI winter, we have the ACM article and AAAI proposal, and Nature covers backpropagation and AlphaGo. I'll search for the Lighthill 1973 report from UK Parliament or the Royal Society to enrich the references.

## Thoughts
The user is likely asking about how AI is covered in nonfiction, focusing on factual history. I'll provide a well-structured narrative, mentioning key eras, papers, and breakthroughs—from early works like Dartmouth proposal and Rumelhart's backprop to modern milestones such as GPT-3 and AlphaGo. Citations will be included.
The current image sources aren't very reputable (LinkedIn, CSDN), so I should aim for higher-quality images. I’m thinking of using trusted sources, such as portraits from Britannica or the NPG, and historical images from Dartmouth College or AAAI. I'll try running a new query to find better image sources from these platforms.
I'll aim to collect four high-quality images: the Alan Turing portrait from NPG, a Dartmouth workshop screenshot (possibly linked to AAAI), a Deep Blue vs. Kasparov match photo, and an AlphaGo vs. Lee Sedol image from Nature or DeepMind. I'll run four specific queries to find these images.

## Thoughts
To get the best images, I'll use: Alan Turing from NPG, Dartmouth proposal from their website, and the Deep Blue match from the Computer History Museum. For AlphaGo, I'll aim for a higher-quality photo, possibly from Wired or Nature, and will try another query to get the best option.

## Thoughts
Great, we have a reputable New Yorker image for AlphaGo, so we can replace the Chinadaily photo. As for AlexNet, the CSDN and Sina images aren't ideal, so we'll skip those for now. Instead, I'll focus on four key images for the carousel: Turing, Dartmouth proposal, Deep Blue, and the AlphaGo photo. I’ll move forward with crafting the chronological AI history response, starting with the field’s definition and early foundations.
Hmm, I should be careful about how much detail to include without overcomplicating things, especially since citations are necessary. For thoroughness, I could mention McCulloch-Pitts (1943), Wiener's cybernetics (1948), and Shannon (1950) but I don't think it's crucial. I'll search for the sources, though, to back this up.

## Thoughts
I've got sources for McCulloch-Pitts and cybernetics, plus the Dartmouth proposal PDF—good so far! Now, I need to focus on citing the AI winters. I'll reference the Lighthill report and expert systems bubble, and then the second AI winter around expert systems, Lisp machines, and PC competition. Time to search!

## Thoughts
I’ve got the transformer primary source now, but I still need sources for AlexNet. I’ll search for Krizhevsky’s 2012 paper on ImageNet classification with deep convolutional neural networks. I’ll make sure to get proper citations too. Time to look it up!

## Thoughts
We have sources for AlexNet and ImageNet. Now, for the ChatGPT release date, I can use either History.com or the OpenAI blog. I’d prefer sourcing directly from OpenAI but may need to double check. I'll search "OpenAI ChatGPT launched November 30 2022 blog" for references.

## Thoughts
We now have trusted sources for the ChatGPT release and LLM. Now, I need the early history, particularly Turing’s 1950 paper. It was "Computing Machinery and Intelligence," but I didn't capture it earlier. I’ll search for the primary source from Oxford Academic, but it might be behind a paywall. If so, I can cite Wikipedia or other sources.

## Thoughts
I need to address the question about AI's history in nonfiction, covering essential milestones: Deep Blue in 1997, AlphaGo in 2016, transformer models in 2017, and more. I'll reference terms like "cybernetics," "machine intelligence," and "machine learning," and explain how "AI" has shifted over time. I'll format it with an intro, timeline, and explanations on definitional drift, along with suggested nonfiction readings.
I'll provide a brief reading list at the end, even though the user didn't specifically ask for one. I'll also wrap entities like people, organizations, and companies in the appropriate labels, such as "OpenAI" as a company, or "DARPA" as an organization. Some models like GPT-3 and BERT won't need wrapping. I'll also keep the timeline concise but well-detailed.
Entities only need to be wrapped once per mention, ideally the first time they appear. After that, no need for extra wrappers. But, since all identifiable entities must be wrapped at least once, any person, place, or organization should have their first mention wrapped. Keeping it concise and clear, while considering disambiguation terms is essential.
I’m organizing AI history into phases, starting with cybernetics in the 1940s, the birth of AI in 1956, and progressing through a few AI winters and booms, like the expert systems era and deep learning. I also need to search for sources on the EU AI Act from 2024 and reference them.

## Thoughts
I’ve found some authoritative sources from Europarl and EUR-Lex. Now, for AlphaGo, I’m aiming to cite Nature's 2016 paper, "Mastering the Game of Go with Deep Neural Networks and Tree Search". I’ll search to locate the relevant source, considering earlier references and maybe using tool outputs for citations.
I’ll locate the reference for the AlphaGo paper and make sure to include it properly in the citations. It’s important to get it right, so I’ll confirm the details and proceed with including the citation where necessary.

## Thoughts
I’ll focus on crafting a clear history of AI while keeping it concise. There should be definitions of key terms like "AI," a timeline of developments from the 1940s to the present, and an explanation of cycles like AI winters. Citations will be included after major claims, and a glossary could be optional. I'll also ensure citations are focused on important statements, not URLs. I'll aim for clarity and depth without overloading the response.
I’ll highlight major turning points and conceptual changes in bullet form. The entities to focus on include influential people like Turing, Wiener, and Minsky, along with organizations and companies like DARPA and IBM. However, based on entity rules, certain things, like “Deep Blue,” won’t be wrapped.
Deep Blue doesn't fit entity type rules, so I won’t wrap it. Garry Kasparov and Lee Sedol are athletes, but they’re chess and Go players respectively. Some entities like the ImageNet dataset are not allowed, so I won’t wrap them but will mention others as required, like DeepMind and OpenAI.
I need to stick to the user's request for "artificial intelligence" without overthinking the entities. I can't wrap certain terms like "AI Act" or "ChatGPT" since they don’t fit the allowed types. I'll mention them as they are without wrapping them as entities, following guidelines properly.
I need to organize the citations for the historical points like Turing's 1950 paper, Wiener’s cybernetics, the Rockefeller Foundation, the Dartmouth workshop, and several other key moments like ImageNet and AlphaGo. I’ll search for any missing references, like BERT 2018, and make sure each claim is properly cited.

## Thoughts
For the term coined at Dartmouth, I'll cite the Dartmouth proposal PDF and possibly Wikipedia. On AI winters, I’ll reference both the "AI Winter" Wikipedia page and the Lighthill report, potentially using authoritative sources like UCL. I’ll search one more time for specific details on the Lighthill report.

## Thoughts
For the "AI" term, I'll cite the Rockefeller Foundation summary and the Dartmouth proposal, ensuring those citations are correct. I'll also use sources for cybernetics and McCulloch-Pitts, and may mention the perceptron (Rosenblatt 1958) with critiques by Minsky and Papert (1969). I'll make sure the citations are accurate.
I can cite the "AI winter" Wikipedia page, including criticisms of perceptrons (1969) and references to Minsky and Papert's book. For backpropagation, I'll use the Nature 1986 paper. I'll search for the transformer "Attention Is All You Need" paper to ensure I capture the proper citation.

## Thoughts
I have the citations for the transformer paper and Dartmouth proposal ready. Next, for early cybernetics, I’ll rely on sources like Wikipedia's Cybernetics page, or possibly the Stanford Encyclopedia or Britannica. I won’t need any further web searches, so I’ll start crafting the response now.
I’ll first explain "in nonfiction" meaning factual writing and how the field emerged as a research program. I'll then provide a broad background with a timeline, showcasing shifts like symbolic AI vs statistical learning and machine learning vs deep learning. The eras will be laid out, then summarized with key themes at the end.
I'll keep the reading list short, including books like "The Quest for Artificial Intelligence," "Machines Who Think," and the textbook "Artificial Intelligence: A Modern Approach." Each will be entity-wrapped as needed. I’ll also tie in early terms for AI like cybernetics and automata theory, citing the Dartmouth workshop page for context. I'll mention "definitional drift" too and consider citing the AI winter page.
I'll gather sources for McCulloch-Pitts 1943 from JSTOR or Wikipedia, citing one of the sources. I'll also include Turing's 1950 paper, the Dartmouth proposal and 1956 workshop, and ELIZA, all with appropriate citations. For more, I'll include the Lighthill report, MYCIN expert systems, backpropagation in 1986, and ImageNet from AlexNet. I'll find relevant sources for these references.
For ImageNet, I'll cite the AlexNet paper and mention the ImageNet 2012 competition. I’ll pull from its known sources, like NIPS, and include the citations. I'll handle AlphaGo, Transformer, BERT, and GPT logs as well. I’ll finalize by searching for "Introducing ChatGPT" to find that blog and close the loop.

## Thoughts
I have secured the sources for ChatGPT and gathered the images. I’ve double-checked the image sources, including Turing and others, and confirmed they’re accurate. Now, I’ll add the image carousel at the beginning, followed by a markdown timeline. I'll ensure citations aren’t embedded within bold or code blocks and keep the formatting clean—simplified with bullet points for the timeline. Let's proceed!
The user asked for a detailed timeline, so I’ll go with a bullet point list. A table could work, but it might make citing more complicated. Bullet points will be easier to manage and simpler for attaching citations while keeping the timeline clear and organized.
I’m thinking of breaking the timeline into key phases:

1. **Foundations (1940s-1955)**: Start with McCulloch & Pitts’ neuron model, Wiener’s cybernetics concepts, and Turing’s imitation game. Each will include citations.
2. **Naming the field (1955-1969)**: Mention Dartmouth’s workshop proposing AI and key early programs like ELIZA.
3. **AI Winter (1970s)**: Discuss the Lighthill report and funding cuts.
4. **Commercialization (1970s-1980s)**: Highlight expert systems like MYCIN and XCON.
I’ll organize the timeline in sections starting from the 1940s to the present:

1. **Foundations (1940s-1955):** Neuron model, cybernetics, Turing’s imitation game.
2. **AI Naming & Early Optimism (1955-1969):** Dartmouth workshop, early programs like ELIZA.
3. **AI Winter (1970s):** Lighthill report, funding cuts.
4. **Expert Systems & Commercialization (1970s-80s):** ENYCIN, XCON, AI boom and bust.
5. **Machine Learning Shift & Compute (1990s-2000s):** Statistical learning, backprop.
6. **Deep Learning (2010s):** AlexNet, AlphaGo, AlphaZero.
7. **Foundation Models & AI (2020s):** Transformer, BERT, GPT-3, ChatGPT, and policy debates.
I'll start by creating the narrative, making sure each entity is wrapped at the first mention. This includes people like Alan Turing, John McCarthy, Marvin Minsky, and organizations like DARPA, IBM, and Stanford. I’ll also note key terminology like “AI” and why McCarthy chose it to avoid cybernetics, referring to the Dartmouth Workshop. Lastly, I’ll include both smaller notes and bigger entities like the EU and books like *Machines Who Think*. Let's keep it all concise without repetitions!

## ASSISTANT
iturn0image0turn5image3turn5image1turn6image6

When nonfiction talks about the “history of artificial intelligence,” it’s usually describing the evolution of a scientific/engineering project: **building machines that can perform tasks we associate with intelligent behavior** (reasoning, learning, perception, language, planning), plus the institutions, funding cycles, and breakthroughs that shaped what “AI” meant in practice.

Below is a field-history view (what happened, when, and why it mattered).

---

## Foundations before the name (1940s–1955)

- **Computational models of brains (1943):** entity["people","Warren McCulloch","neuroscientist 1898-1969"] and entity["people","Walter Pitts","logician 1923-1969"] published a mathematical model of neural activity—an early conceptual bridge between biology and computation. citeturn7search16  
- **Cybernetics and feedback (1948):** entity["people","Norbert Wiener","cybernetics pioneer"] framed control, communication, and feedback as general principles spanning machines and organisms—hugely influential on early “thinking machines” discourse. citeturn7search17  
- **A behavioral test for machine intelligence (1950):** entity["people","Alan Turing","british mathematician"] proposed the “imitation game” (later called the Turing Test) to shift debate from “Can machines think?” to observable performance. citeturn11search3  

**Nonfiction theme:** early work was as much *philosophical reframing* and *mathematical modeling* as it was software.

---

## “Artificial intelligence” gets named (1955–1956)

- **The Dartmouth proposal (1955):** entity["people","John McCarthy","ai researcher 1927-2011"] (with entity["people","Marvin Minsky","ai researcher 1927-2016"], entity["people","Claude Shannon","information theory pioneer"], and entity["people","Nathaniel Rochester","ibm engineer"]) proposed a summer project explicitly using the phrase “artificial intelligence.” citeturn16search1turn16search3  
- **The Dartmouth workshop (1956):** Hosted at entity["organization","Dartmouth College","hanover nh, us"], it’s widely treated as the field’s “founding event,” and it also documents that alternative labels (cybernetics, automata theory, etc.) were in play—McCarthy chose “AI” partly as a neutral banner. citeturn16search9  

**Nonfiction theme:** the *name* mattered—it created a research identity broad enough to include logic, learning, language, and perception under one umbrella.

---

## Early optimism, early limits (late 1950s–1960s)

This era produced striking demos, but they often worked only in “toy” or highly controlled settings.

- **Language interaction as a demo (1966):** entity["people","Joseph Weizenbaum","computer scientist eliza"] created ELIZA, an early natural-language conversation program that shaped public imagination about machine “understanding.” citeturn11search1  
- **Growing skepticism:** By the late 1960s, critics highlighted brittleness and the difficulty of scaling early approaches (a thread that leads directly into the “AI winter” narrative). citeturn15search1  

---

## The first “AI winter” and why it happened (1970s)

Two interacting forces show up repeatedly in nonfiction histories:

1) **Ambitious claims outran hardware/data/methods**, and  
2) **Funders demanded near-term payoff.**

Key catalysts:

- **The Lighthill report (UK, 1973):** a critical evaluation arguing that many AI ambitions weren’t being met (and highlighting issues like combinatorial explosion/intractability). citeturn15search2turn15search7  
- **Funding contraction:** The notion of “AI winter” crystallizes as a pattern—hype → disappointment → budget cuts. citeturn15search1  
- **Defense funding tightens (US):** entity["organization","Defense Advanced Research Projects Agency","us dod agency"] shifted toward mission-oriented deliverables, making open-ended AI research harder to support. citeturn15search1  

**Nonfiction theme:** AI’s history is not a smooth curve; it’s a sequence of **boom–bust cycles** tied to credibility and funding.

---

## Expert systems: the big commercial wave (late 1970s–1980s)

AI rebounds when it finds **narrow domains where rules work**.

- **MYCIN (1970s):** entity["people","Edward Shortliffe","mycin developer"] developed MYCIN (at entity["organization","Stanford University","stanford ca, us"]), a medical expert system that became a canonical example of rule-based AI’s potential. citeturn11search2  
- **Corporate adoption, then backlash:** Expert systems often proved expensive to build/maintain and fragile when conditions changed—fueling a second disappointment cycle and the **late-1980s/1990s downturn**. citeturn15search1turn8search10  

---

## The machine learning turn (mid-1980s–2000s)

Even before deep learning “worked,” the center of gravity moved toward **probability, statistics, and data-driven learning**.

- **Backpropagation (1986):** a landmark neural-network training method (“back-propagation”) was formalized in a widely cited entity["organization","Nature","science journal"] paper—important groundwork for later deep learning success. citeturn13search2  
- **1990s–2000s:** improved compute, larger datasets, and statistical methods (e.g., probabilistic modeling) become mainstream. This is also the period when many practitioners avoided the term “AI” in favor of “machine learning,” “analytics,” etc.—a reputational effect noted in standard AI-winter accounts. citeturn15search1  

---

## Deep learning becomes the flagship (2010s)

Two accelerants dominate nonfiction explanations here:

- **GPUs/compute**, and  
- **benchmark datasets that rewarded scale**.

- **ImageNet/AlexNet shock (2012):** AlexNet’s performance in the ImageNet challenge is widely credited with igniting the modern deep-learning surge. citeturn9search0turn9search8  
  - (Often told as: deep nets + GPUs + lots of labeled data beat older vision pipelines decisively.)
- **Go falls (2016):** entity["company","DeepMind","ai lab london"]’s AlphaGo defeating entity["athlete","Lee Sedol","go player"] became a symbolic milestone because Go was long viewed as resistant to brute-force search and required strong pattern judgment. citeturn13search0turn13news45  

---

## Transformers, foundation models, and mass adoption (2017–2020s)

- **Transformers (2017):** entity["people","Ashish Vaswani","transformer paper author"] and coauthors introduced the Transformer architecture (“Attention Is All You Need”), which became the core design behind most large language models. citeturn16search0turn16search2  
- **BERT (2018):** a major step in pretraining-based NLP performance, showing how large-scale self-supervision plus fine-tuning could dominate many language benchmarks. citeturn14search0  
- **GPT-3 (2020):** scale becomes a central strategy; the GPT-3 paper popularized “few-shot” prompting as a capability that emerges with large models. citeturn14search1  
- **ChatGPT (2022):** entity["company","OpenAI","ai lab san francisco"]’s research preview made conversational LLMs a mass-market phenomenon, heavily influencing how nonfiction now frames “AI” for general audiences (as interactive generative systems, not just back-end classifiers). citeturn17search0turn17search8  
- **GPT-4 (2023):** OpenAI’s GPT-4 technical report documents a further jump in capability and multimodal direction. citeturn17search1  

---

## Governance enters the “main plot” (2024– )

Recent nonfiction histories increasingly treat regulation and standards as part of AI’s evolution (because deployment at scale changes the stakes).

- **EU AI Act milestones (2024):** the entity["organization","European Parliament","eu legislature"] approved the AI Act and the entity["organization","Council of the European Union","eu council"] gave final adoption; the binding text is published on EUR-Lex. citeturn12search2turn12search3turn12search5  
- **International treaty efforts (2024):** the entity["organization","Council of Europe","human rights org"] adopted a legally binding AI treaty framework focused on human rights/rule-of-law principles. citeturn12search7  

---

## The through-lines nonfiction authors emphasize

1. **Definitions drift:** “AI” often names the *frontier*. Once a technique becomes routine, it gets relabeled (e.g., “just software” / “machine learning”). citeturn15search1  
2. **Hype cycles are structural:** they reflect incentives (funding, marketing, competitive pressure) as much as technical readiness. citeturn15search1turn15search7  
3. **Capability jumps track scale + data + compute + architecture:** Dartmouth-era symbolic ambition → expert-system pragmatism → statistical ML → deep learning → Transformers/foundation models. citeturn16search0turn14search1  

---

## Nonfiction starting points if you want book-length history

- entity["book","The Quest for Artificial Intelligence","nilsson 2009"]  
- entity["book","Machines Who Think","mccorduck 2004"]  
- entity["book","Artificial Intelligence: A Modern Approach","russell norvig textbook"]  

If you tell me what level you want (middle school / high school / undergrad / professional), I can recommend a tighter reading path and a timeline tailored to that audience.

## USER
Could you please provide a timeline of the history of artificial intelligence in nonfiction?

## Thoughts
I’m going to gather up-to-date info on key AI milestones, confirming notable dates such as Dartmouth 1956, Turing 1950, and others. Considering the context of "nonfiction," I’ll focus on factual, recognized milestones. I’ll add a note on how this history evolved in nonfiction, including cybernetics and AI winters.
I need to identify entities like people, organizations, and key events. For example, Alan Turing, Dartmouth workshop, and OpenAI are clear entities to wrap. But some, like programs or laws, don't fit the allowed types. I'll use "company" for OpenAI and DeepMind but not for laws or acts.
I need to ensure that entities like Dartmouth workshop and Turing appear only once, even in headings or tables. I will gather citations using search queries like "Dartmouth workshop 1956 AI" and "EU AI Act 2024." I'll also create a chronological timeline with key milestones up to 2024, checking for updates in AI governance.
I’m aiming to share citations instead of raw URLs and add a note on how nonfiction perspectives shifted across major eras, from cybernetics to AI governance. Since the user asked for a timeline, it could be useful to include relevant images, so I’ll add a carousel of images for key events using a visual search.

## Thoughts
I’ll provide a timeline with key AI milestones and make sure to cite important sources – for example, Dartmouth and Turing papers from their respective pages or archives. I'll also ensure we use the image carousel at the beginning, showcasing key events like Turing, Dartmouth, Deep Blue, and AlphaGo. I'll include citations for significant events in the timeline.
I need to ensure that each major event in the timeline gets a valid citation. While I can use authoritative sources like the Computer History Museum or OUP for larger milestones, I also need to do additional searches for events such as Deep Blue, AlphaGo, and others for complete citations.

## Thoughts
I've gathered sources for key milestones like Deep Blue, AlphaGo, Transformer, and ChatGPT. I'll focus on ending the timeline with ChatGPT and the EU AI Act. The timeline will be organized into eras with dates and brief descriptions, and nonfiction framing will be included. Additionally, I may need to search for sources on the Perceptron.
I’ll limit the timeline events to those we can easily cite or are well-known. The perceptron might need further search, but I’ll follow up with additional research. I'll use one more web search to gather sources for key milestones like the perceptron, ELIZA, Lighthill report, and backpropagation. That should cover key moments.

## Thoughts
We’ve got sources for big moments like the perceptron, ELIZA, Lighthill report, and backpropagation. Now I need sources for MYCIN, BERT, GPT-3, and GPT-4. I’ll do one last search to get technical reports and the right citations for these milestones. Then we'll be good to go.

## Thoughts
I now have sources for MYCIN, BERT, GPT-3, and GPT-4. I might include the 2006 "deep learning" term if I can find support, though it's optional. I plan to do a final search for the 1943 McCulloch & Pitts paper, Wiener’s 1948 cybernetics, and possibly other key AI events. Let's get these sources.

## Thoughts
I now have sources for early AI foundations and the definition of AI winter. It's time to start crafting the timeline. I'll focus on wrapping only key people and organizations once to avoid repetition. I’ll minimize names and use terms like "researchers" or "a Nature paper" to keep things simpler.
Some names are iconic and might be requested for inclusion, so I'll keep a list of major entities. I'll include individuals like Alan Turing, John McCarthy, and several others, as well as organizations like Dartmouth College, IBM, Google DeepMind, and the European Commission. Disambiguation terms will be included where needed.
For events and locations, I'll limit city or organization references to avoid wrapping entities. For example, I’ll refer to "Dartmouth" without specifying Hanover or New York City, as places require entity wrappers. For the EU AI Act, I’ll mention it entering into force without specifying certain institutions but reference the European Commission.
It’s okay to use "European Commission" as an entity once, but I’ll mention the EU AI Act without that. I'll create a table with key milestones, noting how nonfiction narratives shifted over time. To reduce citation clutter, I’ll group citations by era but make sure each statement is supported.
I’ll aim for roughly 15 bullet points, each with citations at the end (but not inside bold/italics or parentheses). Key events will include major milestones like McCulloch & Pitts’ 1943 paper, Turing’s 1950 work, the 1956 Dartmouth Workshop, Deep Blue vs. Kasparov, and GPT-3. I'll make sure citations are appropriately placed for consistency.
I’m making sure to include key dates and events in our timeline, like 2023 GPT-4’s technical report and the EU AI Act's entry in August 2024. I'll cite important sources. I'll also note names like Turing, McCarthy, and others with entity wrappers right away, then use them without wrappers in future references.
I think I need to include an image carousel at the beginning, not buried inside the markdown list. The title will be "Timeline (1940s–2020s)." I'll use a bullet list for the milestone years and nonfiction evolution, making citations clear, not in bold. I'll mention the selective nature of the timeline, with disclaimers, of course.
I’ll include key milestones in AI history like McCulloch & Pitts' model in 1943, Turing’s imitation game in 1950, and the Dartmouth workshop in 1956. The timeline will also highlight shifts in how nonfiction framed AI: from symbolic AI to expert systems, statistical ML, deep learning, foundation models, and governance. I'll ensure to cite sources after punctuation, keeping it concise yet informative.

## ASSISTANT
iturn0image0turn0image1turn0image3turn0image2

## Timeline: how nonfiction typically narrates the history of artificial intelligence

### 1940s–1950s: conceptual foundations and the field gets a name
- **1943 — “Artificial neuron” idea formalized.** A foundational mathematical model of neural computation is published (often cited as a precursor to neural networks). citeturn4search4  
- **1948 — Cybernetics frames feedback/control as a general science.** entity["people","Norbert Wiener","mathematician cybernetics"] publishes *Cybernetics*, heavily influencing early thinking about intelligent machines. citeturn4search1  
- **1950 — Behavioral test enters public discourse.** entity["people","Alan Turing","british mathematician"] publishes “Computing Machinery and Intelligence,” proposing the “imitation game” framing. citeturn0search5  
- **1956 — Symbolic reasoning programs appear.** *Logic Theorist* (often described as an early AI program) demonstrates automated theorem proving. citeturn4search2  
- **1956 — “Artificial intelligence” is coined as a research banner.** The Dartmouth Summer Research Project (at entity["organization","Dartmouth College","hanover nh us"]) is organized by entity["people","John McCarthy","computer scientist ai"] and others; nonfiction often treats this as the “founding” moment. citeturn0search0turn0search8  
- **1958 — Early machine learning enters the story.** entity["people","Frank Rosenblatt","perceptron researcher"]’s perceptron is publicly demonstrated, a key ancestor in the neural-network narrative. citeturn2search0  

### 1960s–1970s: impressive demos, then backlash and funding pullbacks
- **1966 — Early NLP becomes a cultural touchstone.** entity["people","Joseph Weizenbaum","computer scientist eliza"] publishes the ELIZA program in *Communications of the ACM*; nonfiction often uses ELIZA to discuss “illusion of understanding.” citeturn2search25  
- **1973 — The “limits” era and the first major credibility shock.** entity["people","James Lighthill","mathematician lighthill report"]’s report sharply criticizes progress and is widely linked (in histories) to UK funding cuts and a broader “AI winter” dynamic. citeturn2search2turn4search7  

### 1970s–1990s: expert systems, then the ML turn and landmark competitions
- **Mid–late 1970s — Expert systems become the commercial face of AI.** The MYCIN project at entity["organization","Stanford University","palo alto ca us"] becomes a canonical example in nonfiction of rule-based medical reasoning. citeturn3search4turn3search0  
- **1986 — Backpropagation helps revive neural networks.** The Nature paper by entity["people","David E. Rumelhart","cognitive scientist backprop"], entity["people","Geoffrey E. Hinton","computer scientist deep learning"], and entity["people","Ronald J. Williams","researcher backprop"] becomes a standard milestone in deep learning histories. citeturn2search3  
- **1997 — Chess match becomes a public symbol.** entity["company","IBM","technology company"]’s Deep Blue defeats entity["people","Garry Kasparov","chess world champion"]; nonfiction often treats this as a “machines can beat humans at elite cognition” headline moment. citeturn1search4  

### 2010s: deep learning dominates the nonfiction storyline
- **2012 — ImageNet/AlexNet triggers the “deep learning revolution” narrative.** AlexNet’s ImageNet results become the go-to turning point for modern perception systems. citeturn0search2  
- **2016 — Go falls, reinforcing “learning + search” as a powerful recipe.** entity["company","Google DeepMind","ai research lab"]’s AlphaGo defeats Lee Sedol 4–1; nonfiction often treats this as a second watershed after ImageNet. citeturn1search1  
- **2017 — Transformers become the new backbone for language (and later, much more).** “Attention Is All You Need” introduces the Transformer architecture. citeturn1search2  
- **2018 — Pretraining + fine-tuning becomes mainstream in NLP.** BERT popularizes a highly effective pretraining paradigm. citeturn3search1  

### 2020s: foundation models, mass adoption, and governance becomes “part of the plot”
- **2020 — Scale becomes a central explanation.** GPT-3 formalizes “few-shot” prompting as a capability that emerges with large models. citeturn3search2  
- **2022 — Mass-market generative AI.** entity["company","OpenAI","ai research company"] releases ChatGPT to the public on Nov 30, 2022 (research preview), reshaping mainstream nonfiction’s default meaning of “AI.” citeturn1search7turn1search3  
- **2023 — Multimodal frontier models.** The GPT-4 technical report documents a large multimodal model and its benchmark performance. citeturn3search7  
- **2024 — Regulation becomes a headline milestone.** The EU AI Act is adopted (May 21, 2024), published in the Official Journal (July 12, 2024), and enters into force (Aug 1, 2024); official EU communications mark this as a major governance turning point. entity["organization","European Commission","eu executive branch"]. citeturn0search3turn0search7  

## A useful nonfiction “through-line” to remember
Nonfiction histories usually emphasize **shifts in what counts as AI**:
- **Symbolic reasoning → expert systems → statistical ML → deep learning → foundation models**, plus recurring **boom/bust (AI winter) cycles** driven by credibility and funding. citeturn4search7

If you want, I can tailor the timeline to a specific nonfiction lens (popular science vs. business vs. policy/ethics) and expand the entries that matter most for that audience.

## USER
Where did artificial intelligence in nonfiction occur?

## Thoughts
The user likely wants to know where significant developments in AI took place. I’ll mention key locations like Dartmouth, MIT, Stanford, Carnegie Mellon, and notable labs like Bell Labs and IBM. Essential research hubs are in the US, UK, Canada, France, and Japan. While I could skip recent browsing, the instructions encourage using web tools when needed.
"Where did AI occur?" can be interpreted as asking about key locations and organizations involved. I’ll list important places like Dartmouth College (Hanover, New Hampshire), MIT (Boston), Stanford University (Palo Alto), Carnegie Mellon University (Pittsburgh), IBM (Yorktown Heights), Bell Labs, and the University of Edinburgh and Toronto. I’ll structure the answer with early origins at Dartmouth and Princeton, and reference Turing’s work in the UK (Manchester).
AI development started in the US and UK, with major waves: 1950s-60s in US hubs, 1970s UK, 1980s Japan's Fifth Generation project, and the 1990s-2000s became global. By the 2010s, AI was centered in Canada (Toronto, Montreal), the US (big tech), and China (Beijing, Shenzhen). The core birth of AI took place at the Dartmouth Workshop in Hanover, NH.
To clarify, in nonfiction histories of AI, key development sites involve notable universities, labs, and companies. I’ll break it into clear sections:  
1. Origin: 1956 Dartmouth workshop.  
2. Early US hubs: MIT, Stanford, Carnegie Mellon.  
3. UK/Europe: University of Edinburgh, University of Manchester.  
4. Corporate labs: IBM, Bell Labs, Xerox PARC.  
5. 1980s Japan: Fifth Generation at MITI/ICOT.  
6. 2010s deep learning: Toronto, Montréal.  
7. Today: Global big tech clusters.  
I'll avoid excess detail and keep disclaimers about key milestones.

## ASSISTANT
In nonfiction histories, AI didn’t “occur” in one place—it **developed across a set of research hubs** (universities + government/industry labs) that kept shifting as funding, compute, and data changed. The most-cited locations are below.

## Where early AI “began” (as a named field)
- **entity["organization","Dartmouth College","ivy league college; hanover nh"]** in **entity["city","Hanover","New Hampshire, US"]** is the canonical “birthplace” in many nonfiction accounts because the 1956 summer project there popularized the term “artificial intelligence.”

## Core university hubs (1950s–1970s)
- **entity["organization","Massachusetts Institute of Technology","research university; cambridge ma"]** (especially early symbolic AI and labs around cognition/robotics)
- **entity["organization","Stanford University","research university; stanford ca"]** (major work on symbolic AI, expert systems, robotics)
- **entity["organization","Carnegie Mellon University","research university; pittsburgh pa"]** in **entity["city","Pittsburgh","Pennsylvania, US"]** (planning, problem solving, early AI programs; later robotics)

## Prominent government/industry labs (1960s–1990s)
- **entity["company","IBM","technology company"]** (notably research sites tied to landmark AI demonstrations)
- **entity["organization","Bell Labs","industrial research lab; murray hill nj"]** in **entity["place","Murray Hill","New Jersey, US"]** (foundational computing and information science work that fed AI progress)

## Major European centers (especially 1960s onward)
- **entity["organization","University of Edinburgh","research university; edinburgh scotland"]** in **entity["city","Edinburgh","Scotland, UK"]** (a long-running AI hub in Europe)
- **entity["organization","University of Manchester","research university; manchester england"]** in **entity["city","Manchester","England, UK"]** (early computing and AI-adjacent research)

## Where the “deep learning” wave is often located (2000s–2010s)
Nonfiction timelines frequently highlight a shift toward a few concentrated deep-learning centers, especially:
- **entity["organization","University of Toronto","research university; toronto on canada"]** in **entity["city","Toronto","Ontario, Canada"]**
- **entity["organization","Université de Montréal","research university; montreal qc canada"]** in **entity["city","Montreal","Quebec, Canada"]**

## Where AI “occurs” now (2010s–present)
Most nonfiction now treats AI as **globally distributed**, but with dense clusters around big-tech and startup ecosystems—especially:
- **entity["place","San Francisco Bay Area","California, US"]**
- **entity["city","Seattle","Washington, US"]**
- **entity["city","London","England, UK"]**
- **entity["city","Paris","France"]**
- **entity["city","Beijing","China"]**

If you meant something different by “where” (for example, *where AI appears as a subject inside nonfiction books—journalism vs. business vs. memoir*), say so and I’ll map it to those nonfiction genres instead.

## USER
Why did artificial intelligence in nonfiction occur?

## ASSISTANT
Artificial intelligence “occurs” in nonfiction—meaning it becomes a recurring subject and explanatory framework—because **real AI systems became scientifically plausible, economically valuable, and socially consequential**, and nonfiction exists to **explain consequential reality**. The deeper “why” is a bundle of drivers that reinforced each other.

## 1) Scientific motivation: can intelligence be mechanized?
A core intellectual project (dating back to early computing) was to test whether reasoning, learning, perception, and language could be modeled as **information processing**.

Nonfiction treats AI as a continuation of:
- formal logic and computation (reasoning as symbol manipulation)
- statistics and learning theory (inference from data)
- neuroscience/cognitive science analogies (imperfect, but motivating)

**Why it matters:** AI is a natural extension of the scientific ambition to explain cognition and build artifacts that reproduce parts of it.

## 2) Military and state funding: automation as strategic advantage
Historically, governments funded AI-adjacent work because it promised:
- faster decision-making and logistics
- translation and signal processing
- surveillance and targeting
- autonomous or semi-autonomous control systems

Nonfiction includes this because it explains **why early research clusters formed** and why progress followed **boom–bust funding cycles**.

## 3) Economic incentive: prediction and automation are profitable
As computing spread, AI became valuable because many high-impact tasks can be reframed as:
- **prediction** (risk, demand, failure, fraud)
- **classification** (spam, defects, disease indicators)
- **optimization** (pricing, routing, staffing)
- **content generation** (drafting, summarizing, design iteration)

Nonfiction covers AI because it changes **productivity**, **business models**, and **labor**—core nonfiction topics.

## 4) Enabling conditions: compute + data + algorithms finally lined up
AI became prominent in nonfiction when conditions shifted from “interesting demos” to “broad deployment”:
- cheaper and faster compute (GPUs/TPUs, cloud)
- massive datasets (web, sensors, digitized records)
- algorithmic improvements (deep learning, transformers, scalable training)

**Result:** AI moved from labs into everyday infrastructure, making it unavoidable for journalists, policy writers, and general-interest authors.

## 5) Cultural narrative: AI is a compelling explanatory lens
Nonfiction also responds to the fact that AI is a *story generator*:
- it raises identity-level questions (“What is intelligence?” “What is creative work?”)
- it provides conflict and stakes (benefits vs harms, disruption, accountability)
- it produces visible milestones (computers beating champions; chat systems that converse)

So AI appears frequently because it’s both **important** and **narratively legible**.

## 6) Social and political impact: the harms forced attention
AI “occurs” in nonfiction not just due to capability, but because of consequences:
- bias/discrimination in high-stakes decisions
- privacy and surveillance expansion
- misinformation and manipulation risks
- safety/security failures
- concentration of power in institutions that build and deploy AI

Nonfiction’s role is to surface these second-order effects and make systems legible to the public.

## 7) “AI” is a convenient umbrella word
Even when authors are really discussing narrower things (ML, deep learning, LLMs), they often say “AI” because it’s the widely recognized label. That linguistic convenience amplifies its presence in nonfiction.

---

### A tight causal summary
AI became a major nonfiction subject because **it was funded as strategic technology, matured through compute+data breakthroughs, scaled into profitable products, and then generated broad social consequences that demanded explanation and governance**.

If you’re writing a paper, tell me your angle (history, economics, ethics, media studies), and I’ll turn this into a thesis paragraph with supporting evidence types you can cite.

## USER
How did artificial intelligence in nonfiction occur?

## Thoughts
The user’s asking about how artificial intelligence appeared in nonfiction narratives, focusing on the process rather than timeline. I’ll provide a structured overview that covers scientific development, institutions, journalism, publishing, and data, highlighting phases like conceptualization, invention, and mass adoption, without needing to browse the web.
To explain how AI made its way into nonfiction, I’ll cover key steps. First, there’s the technical evolution and influence of academic institutions like Dartmouth and Turing. Then, the role of media—popular science books, journalism—helped translate this into nonfiction. Feedback loops and hype cycles followed, leading to demos and products. Finally, generative AI went mainstream.

## ASSISTANT
“**How it occurred**” in nonfiction is basically the story of **how a technical research program became a deployable industry**, and then became **socially consequential enough** that nonfiction (popular science, journalism, policy writing, business books) had to explain it.

Below is the mechanism most nonfiction histories implicitly follow.

## 1) A research agenda became a named field
- Early computing raised a concrete question: *can reasoning, perception, and learning be made computational?*
- The agenda got a durable label at the 1956 workshop at entity["organization","Dartmouth College","ivy league college; hanover nh"], organized by entity["people","John McCarthy","ai researcher; coined term"] and others.
- entity["people","Alan Turing","computer scientist; imitation game"] helped shift discussion toward **testable behavior** (performance), which is the backbone of nonfiction explanations: what systems *do*, not what they *are* philosophically.

**Nonfiction effect:** once there’s a name (“AI”), you get a coherent “topic” that books and articles can track over time.

## 2) Methods evolved through cycles of promise → limits → reinvention
Nonfiction usually narrates AI’s progress as a sequence of methodological regimes:

- **Symbolic/rule-based approaches:** intelligence as explicit rules and logic (works well in constrained domains; brittle in open-ended reality).
- **Expert systems:** rule-based systems scaled in narrow professional contexts (high maintenance; hard to generalize).
- **Statistical machine learning:** intelligence as pattern learning from data (more robust; depends heavily on data quality and task definition).
- **Deep learning and “foundation” models:** scale + neural networks + lots of data/compute produce broad capabilities, especially in perception and language.

**Nonfiction effect:** each regime produces new “AI” narratives—what counts as AI changes as techniques become routine.

## 3) Institutions and funding shaped what got built
AI did not progress evenly; it concentrated where compute, talent, and money converged:
- Universities (e.g., entity["organization","Massachusetts Institute of Technology","research university; cambridge ma"], entity["organization","Stanford University","research university; stanford ca"], entity["organization","Carnegie Mellon University","research university; pittsburgh pa"])
- Government programs (often mission-driven: translation, planning, control)
- Corporate labs and product orgs (e.g., entity["company","IBM","technology company"])

**Nonfiction effect:** the “history” becomes legible as **funding waves**, lab lineages, and institutional priorities—not just clever algorithms.

## 4) Demonstrations and products turned AI into a public narrative
Nonfiction tends to pivot on **high-visibility milestones** (systems doing things previously associated with elite human skill) and then on **mass deployment**.

Two key shifts:
- **From lab demos to infrastructure:** AI becomes embedded in search, ads, logistics, moderation, finance, medicine, etc.
- **From back-end prediction to front-end interaction:** conversational and generative systems become consumer-facing, making AI feel immediate.

You can see this transition in the way later nonfiction increasingly focuses on organizations like entity["company","DeepMind","ai lab; alphago"] and entity["company","OpenAI","ai company; chatgpt"], because public-facing systems create broad cultural impact quickly.

## 5) Once deployed, AI created second-order effects that nonfiction specializes in
After AI moved into real institutions, nonfiction expanded from “how it works” to “what it does to society,” because deployment produced:
- bias and discrimination disputes (measurement + governance problems)
- privacy and surveillance expansion (data + incentives)
- labor reconfiguration (automation + augmentation)
- security risks (adversarial abuse, fraud, misinformation)
- power concentration (who controls models/data/compute)

**Nonfiction effect:** AI stops being a niche technical topic and becomes a standing subject in policy, economics, and social critique.

## 6) A feedback loop formed between media narratives and the field
Nonfiction doesn’t merely report AI; it also **shapes expectations**:
- hype attracts funding and talent
- funding accelerates capability
- capability increases deployment
- deployment produces harms and backlash
- backlash drives regulation/standards and new technical priorities
- the cycle repeats

That loop is why nonfiction histories often read like **boom–bust cycles** rather than a smooth scientific progression.

---

If you mean “how it occurred” in a *literary* sense (how nonfiction writers *construct* “AI” as an idea—metaphors like “brains,” “agents,” “black boxes”), say so and I’ll map the common rhetorical patterns and what they imply.

## USER
When did artificial intelligence in nonfiction occur?

## Thoughts
They're asking about the history of AI in nonfiction, so it's really about the timeline of its emergence. While I might not *need* to browse since this historical information is generally stable, the guidelines suggest I might want to for completeness. Ultimately, I think I’ll provide a clear, concise timeline without browsing, but I’ll include citations if needed.
While the question is historical and stable, it could benefit from checking the exact dates for key events like Dartmouth 1956, Turing 1950, and ELIZA 1966. I’ll search for these details and cite reliable sources, but there’s no need for an image carousel—just the text. I'll verify with researched dates.

## Thoughts
I’ll need to confirm milestones like AlexNet in 2012, the Transformer architecture in 2017, and GPT-3 in 2020. I’ll follow up with searches to double-check and make sure I have accurate dates for these key advancements. Reassessing for clarity and factual details is always a good step.

## Thoughts
I’ll provide a timeline with key periods and dates: early concepts (1940s-50s), the coining of the term (1955-56), the popularization in early decades, AI winters in the 70s/80s, deep learning breakthroughs (2012), the advent of transformers (2017), GPT-3 (2020), and ChatGPT (2022). I'll also cover the regulation wave in 2024. Each milestone will be backed by credible sources.

## ASSISTANT
In nonfiction histories, AI “occurs” as a **series of identifiable eras**—starting when the idea becomes **publicly articulated**, then repeatedly redefined by **technical and institutional milestones**.

## Timeline milestones (with the dates most nonfiction histories anchor on)

- **October 1950** — entity["people","Alan Turing","computer scientist; mind 1950"] publishes “Computing Machinery and Intelligence,” giving the public a concrete way to talk about machine intelligence via observable behavior (the “imitation game”). citeturn0search5  
- **August 31, 1955** — A formal proposal for the Dartmouth summer project circulates, explicitly using “artificial intelligence” as a research banner. citeturn0search8  
- **Summer 1956** — The entity["organization","Dartmouth College","ivy league college; hanover nh"] workshop (“Dartmouth Summer Research Project on Artificial Intelligence”) is widely treated as the **field’s founding moment** in nonfiction. citeturn0search4turn0search0  
- **January 1966** — entity["people","Joseph Weizenbaum","computer scientist; eliza"] publishes ELIZA, an early NLP program that becomes a recurring nonfiction reference point for “the illusion of understanding.” citeturn0search2  
- **2012** — The AlexNet/ImageNet result becomes a standard marker for the modern deep-learning surge in nonfiction timelines. citeturn1search8turn1search0  
- **2017** — “Attention Is All You Need” introduces the Transformer architecture, later becoming central to large language models and “foundation model” narratives in nonfiction. citeturn1search5turn1search1  
- **2020** — The GPT-3 paper (“Language Models are Few-Shot Learners”) is a common waypoint for the “scale drives capability” storyline. citeturn1search2turn1search6  
- **November 30, 2022** — entity["company","OpenAI","ai company; chatgpt"] releases ChatGPT as a “research preview,” which strongly shifts mainstream nonfiction’s default meaning of “AI” toward **generative, interactive systems**. citeturn0search3  
- **August 1, 2024** — The entity["organization","European Commission","executive branch eu"] notes the EU AI Act entering into force—often treated in nonfiction as a governance “phase change” (AI becomes regulated infrastructure, not just technology). citeturn1search7  

## How to read “when” in a nonfiction context
Nonfiction usually treats AI as having:
- **begun as a public idea** by **1950–1956** (Turing → Dartmouth), and  
- **become a mass public subject** in **the 2010s–2020s** (deep learning → transformers → ChatGPT).

If you tell me whether you mean **“when the field began”** or **“when nonfiction writing about AI became mainstream,”** I can tighten the timeline to match that framing.

## USER
When did artificial intelligence in nonfiction begin?

## Thoughts
To answer the user's question, I need to specify the origin of AI as a concept in nonfiction texts. The key discussion started around Turing's 1950 paper. The term "Artificial Intelligence" was coined in 1955/1956. I'll provide context with citations and confirm details through reliable sources.
I’ll focus on the key dates regarding AI in nonfiction. The term "Artificial Intelligence" was first discussed widely following Turing's 1950 paper, and the Dartmouth conference in 1956 is often seen as the field's official start. I'll also mention Wiener’s 1948 work on cybernetics. I'll confirm this with citations.

## Thoughts
To answer the question of when AI began in nonfiction, I’ll clarify two aspects: 

- The broader concept of machine intelligence appeared in 1948 with Wiener’s book.
- The term "Artificial Intelligence" started gaining traction in 1955/1956 with the Dartmouth proposal and Turing’s work.

I’ll include citations for key sources from Turing, Dartmouth, and Wiener’s works.

## ASSISTANT
It depends on what you mean by “begin” in **nonfiction** (i.e., published academic writing, books, and journalism). There are two standard start points:

## Earliest nonfiction about the idea (machine intelligence)
- **1948**: entity["people","Norbert Wiener","mathematician; cybernetics"] publishes *Cybernetics*, a foundational nonfiction text about control/communication in animals and machines that strongly shaped later AI thinking. citeturn0search3  
- **October 1, 1950**: entity["people","Alan Turing","computer scientist; turing test"] publishes “Computing Machinery and Intelligence” in *Mind*, one of the earliest widely cited nonfiction/academic treatments of machine intelligence framed as testable behavior. citeturn0search4

## Beginning of “artificial intelligence” as a named field (the label AI)
- **August 31, 1955**: entity["people","John McCarthy","ai researcher; coined term"] and coauthors circulate the Dartmouth proposal that explicitly uses the term “artificial intelligence.” citeturn0search2turn0search5  
- **Summer 1956**: the Dartmouth summer project at entity["organization","Dartmouth College","ivy league college; hanover nh"] is widely treated in nonfiction histories as the formal “founding” moment of AI as a field. citeturn0search1

**So:** the *idea* shows up clearly in nonfiction by **1948–1950**, while **“artificial intelligence”** as the named subject most nonfiction timelines track begins in **1955–1956**.

## USER
When did artificial intelligence in nonfiction end?

## Thoughts
The question about when AI in nonfiction ended is tricky because it hasn’t ended — it’s still ongoing as of 2026. I’ll explain that while there were dips, like the AI winters of the 1970s and late 1980s, the field has continued to evolve. No need to browse here, as it doesn't require up-to-date citation.

## ASSISTANT
It didn’t end.

**Artificial intelligence in nonfiction is ongoing** because AI systems are still being built, deployed, regulated, and debated—so nonfiction keeps covering them.

What *does* happen (and can feel like an “end”) is that **the label and the narrative shift**.

## Why it can look like it “ended” at times

### 1) “AI” coverage dips during AI winters
Nonfiction histories often describe periods when:
- funding dropped,
- expectations collapsed,
- fewer headline-grabbing demos appeared.

During those cycles, **AI doesn’t end**—it becomes less fashionable and less visible.

### 2) The topic gets relabeled, not abandoned
A common nonfiction pattern is: once a technique becomes routine, writers stop calling it “AI” and start calling it:
- **statistics / pattern recognition**
- **machine learning**
- **data mining / predictive analytics**
- later, **data science**
- now, **foundation models / generative AI / LLMs**

So “AI” can appear to vanish from nonfiction for a while even as the underlying work continues—just under different terminology.

### 3) The “frontier” moves
Nonfiction tends to reserve “AI” for whatever feels most frontier or controversial. When yesterday’s frontier becomes infrastructure, it gets treated as ordinary software.

## If you meant “when did *a particular era* end?”
Then the answer depends on which era you mean (e.g., *symbolic AI*, *expert systems*, *deep learning as a breakthrough story*). Those phases have **inflection points**, but none is a hard “end.”

If you tell me which nonfiction angle you mean—**popular science**, **journalism**, **policy**, or **business writing**—I’ll map the most sensible “end of era” dates for that specific narrative.

## USER
What was the duration of artificial intelligence in nonfiction?

## Thoughts
I need to give a range for the AI timeline, possibly from around 1948-1950 or starting in 1956 to present (Feb 9, 2026). Even though this doesn't require up-to-date facts, it helps to confirm foundational dates through reliable sources. I’ll search important milestones like Turing 1950, Dartmouth 1956, and Wiener Cybernetics 1948.

## Thoughts
I have sources for the Turing date, Dartmouth 1956, and Cybernetics 1948. Now I’ll compute the durations from these dates to February 9, 2026, noting approximate values where exact dates aren't available. For Turing, I’ll use October 1, 1950, and for Cybernetics, I'll base it on the 1948 publication date.

## Thoughts
The duration of artificial intelligence in nonfiction depends on how we define its start. From Turing's 1950 paper, it’s about 75 years, and from the 1955 proposal, it’s around 70 years. If we start from summer 1956, it’s roughly 69-70 years. I’ll clarify this with references to Turing, Wiener, and Dartmouth.
I’ll format entities correctly by wrapping names like Alan Turing and Norbert Wiener as people and "Cybernetics" as a book. "Dartmouth College" should be an organization. I won’t wrap terms like "Mind" or "Dartmouth Summer Research Project," and I’ll make sure citations are added after key facts, avoiding raw URLs.
I'll calculate the durations to February 9, 2026, without citations for the computed durations themselves but will draw attention to where the start date sources come from. There's no need for images here, and I’ll keep it simple. I'll just provide the clear explanation and maybe a basic table, without rich UI elements.

## ASSISTANT
It **hasn’t ended**, so the “duration” is **from whichever start date you choose → today (February 9, 2026)**. Nonfiction histories usually use one of these start markers:

| Start marker used in nonfiction | Start date | Duration to Feb 9, 2026 | What that “start” means |
|---|---:|---:|---|
| entity["people","Norbert Wiener","mathematician; cybernetics"] publishes entity["book","Cybernetics: Or Control and Communication in the Animal and the Machine","wiener; 1948 book"] | **1948 (year)** citeturn0search2 | **≈ 78 years** (exact depends on month/day) | Earliest major nonfiction framing of machine control/communication that later feeds directly into AI narratives |
| entity["people","Alan Turing","computer scientist; turing test"] publishes *“Computing Machinery and Intelligence”* | **Oct 1, 1950** citeturn0search0 | **75 years, 4 months, 8 days** | Early canonical nonfiction/academic articulation of “machine intelligence” as a testable behavioral question |
| Dartmouth proposal explicitly uses “artificial intelligence” (often treated as the label’s “start”) | **Aug 31, 1955** citeturn0search13 | **70 years, 5 months, 9 days** | “AI” becomes a named research banner that nonfiction can track as a distinct field |
| AI as a “field founding moment” (the Dartmouth summer project) at entity["organization","Dartmouth College","ivy league college; hanover nh"] | **Summer 1956** citeturn0search1 | **≈ 69 years** | The institutional “birth” most timelines use for the field’s public history |

**Bottom line:** as of **February 9, 2026**, AI-in-nonfiction has been ongoing for **~69–78 years**, depending on whether you date it from **the named field (1955–1956)** or from **earlier nonfiction about machine intelligence/cybernetics (1948–1950)**.

## USER
Could you please provide a timeline of artificial intelligence in nonfiction?

## Thoughts
I need to share a timeline of artificial intelligence without raw URLs, but it's tricky. I'll double-check the dates and citations to ensure accuracy, especially with niche or up-to-date information. This timeline doesn’t need post-2025 updates but will require careful citation with reliable sources.
I need to put together a timeline of AI development with key milestones in nonfiction without wrapping the entity names. I'll list dates like Turing 1950, Dartmouth 1955-56, and AlphaGo 2016, providing descriptions and annotations on how nonfiction frames these milestones. I'll validate and cite the sources too.
The user asked for a timeline of artificial intelligence without wrapping entities, like people and organizations. I’ll focus on highlighting each unique entity only once. I'll avoid using tables outright, but they’re fine if entities are inside. Now, I'll look up sources and validate information for the timeline.

## Thoughts
I need more sources for specific AI milestones, such as the Lighthill report, MYCIN, backprop paper, Deep Blue, AlphaGo, Transformer, BERT, GPT-3, ChatGPT, GPT-4, and the EU AI Act. I'll search for these sources to gather accurate references for each milestone and event.

## Thoughts
I need sources for events like AlphaGo, Transformer, BERT, GPT-3, ChatGPT release, GPT-4 report, and the EU AI Act. I'll search for them to gather accurate references and ensure the timeline reflects key developments in AI history.

## Thoughts
I need sources for the ChatGPT release date, the GPT-4 report, and details about the EU AI Act entering into force or being adopted. I'll search for these to ensure I have the most accurate and up-to-date information for the timeline.

## Thoughts
I need sources for early AI milestones like the 1943 McCulloch-Pitts models, 1948 Wiener’s Cybernetics, and the 1958 perceptron. I'll search for these to make sure the timeline is comprehensive and accurate, covering key developments in AI’s early history.

## Thoughts
We have sources for the main early AI milestones. Now, I need to clarify and improve the timeline, ensuring better accuracy with citations. I should avoid raw URLs and use citations in the UI. Regarding ChatGPT's release date, I need to check the OpenAI site to confirm the exact date.

## Thoughts
Now that I have the necessary date line and sources, I need to craft a clear and more complete timeline. I’ll break it into periods: conceptual & symbolic era, expert systems, statistical ML, deep learning, and foundation models & governance. Each period will be annotated with themes from nonfiction, like early optimism or the AI winter. I'll ensure each entity is only highlighted once and provide citations in tags, not raw URLs.
I can manage it by mentioning each entity only once in the timeline. For example, I’ll highlight Alan Turing in 1950 and not repeat his name later. I need to define entity types (people, organizations, etc.) and use disambiguation terms as I wrap each identifiable name. The rule allows each entity to appear once, which works.
I need to maintain consistent formatting with the specified entity types like people, organizations, or books. However, papers like *Attention Is All You Need* don’t fit the allowed entity types, so I won’t wrap them. Citations will cover facts, while images aren't essential for the timeline, so we'll skip those for now.
I’ve decided against using an image group or table for the timeline since citations can’t be bold or neatly placed in table cells. Instead, I’ll go with a bullet list format to avoid messiness, ensuring citations are included after each event. For example, for 1943 I'll mention McCulloch & Pitts as key figures.
I'll follow the guidelines and wrap the people and organizations in the timeline as entities, highlighting them only once. For instance, in 1948, Wiener, the book *Cybernetics*, and its citation will be properly noted. For other entries, like Turing's 1950 paper and AlphaGo in 2016, I’ll follow the same approach.
I’ll include the mandatory entity wrapping for names like Vaswani, Lee Sedol, or Demis Hassabis when they appear in the timeline. I’ll also focus on major milestones like the Transformer paper, GPT-4, and the EU AI Act. The timeline's eras will be structured as theoretical foundations, early demos, expert systems, deep learning, foundation models, and governance. I'll refine certain details and citations to keep it concise.
I’ll create a timeline from 1943 to 2024 with minimal yet impactful context. To avoid repetition, I’ll mention important individuals like Geoffrey Hinton or Ilya Sutskever only once. For instance, I’ll mention Hinton in the 1986 entry and reference 2012 as involving "Krizhevsky, Sutskever, and Hinton" without listing all as entities.

## ASSISTANT
## Timeline of artificial intelligence as commonly narrated in nonfiction

### Foundations and naming the field
- **1943** — entity["people","Warren McCulloch","neuroscientist 1943 paper"] and entity["people","Walter Pitts","logician 1943 paper"] publish a mathematical model of “artificial neurons,” a standard starting point for the neural-network lineage in nonfiction histories. citeturn4search4  
- **1948** — entity["people","Norbert Wiener","mathematician; cybernetics"] publishes entity["book","Cybernetics: Or Control and Communication in the Animal and the Machine","1948 book by norbert wiener"], which nonfiction often treats as a key precursor framing intelligence via feedback/control and communication. citeturn4search1  
- **October 1, 1950** — entity["people","Alan Turing","computer scientist; turing test"] publishes “Computing Machinery and Intelligence” in *Mind* (imitation game / “Turing Test”), a canonical early nonfiction/academic articulation of machine intelligence as observable performance. citeturn0search0  
- **August 31, 1955 → Summer 1956** — The term “artificial intelligence” is used explicitly in the Dartmouth proposal and the subsequent summer workshop at entity["organization","Dartmouth College","ivy league college; hanover nh"] in entity["city","Hanover","New Hampshire, US"], organized by entity["people","John McCarthy","ai researcher; coined term"], entity["people","Marvin Minsky","ai researcher; mit"], entity["people","Claude Shannon","information theorist"], and entity["people","Nathaniel Rochester","computer scientist; ibm"]. Nonfiction often treats this as the “founding” of AI as a named field. citeturn0search1turn0search5turn0search9  
- **1958** — entity["people","Frank Rosenblatt","psychologist; perceptron"] publishes “The perceptron” (Psychological Review), an early learning system that becomes a frequent milestone in neural-network narratives. citeturn4search10  

### Early demos, then credibility shocks
- **January 1966** — entity["people","Joseph Weizenbaum","computer scientist; eliza"] publishes ELIZA in *Communications of the ACM*, a recurring nonfiction example for “surface fluency vs. understanding.” citeturn0search2turn0search10  
- **1973** — The “entity["people","James Lighthill","mathematician; lighthill report"] report” (UK) is widely cited as crystallizing skepticism and contributing to funding pullbacks—one of the classic “AI winter” inflection points in nonfiction histories. citeturn1search0turn1search4turn1search8  

### Expert systems and the ML shift
- **1975–1976** — entity["people","Edward Shortliffe","physician-scientist; mycin"] completes work on MYCIN at entity["organization","Stanford University","research university; stanford ca"]; expert systems become the “commercial AI” story in many nonfiction accounts. citeturn1search1turn1search9  
- **1986** — The backpropagation training procedure is formalized in “Learning representations by back-propagating errors,” a standard milestone that sets up later deep-learning success. citeturn1search2  
- **Late 1980s–early 1990s** — Nonfiction often marks a second “AI winter” tied to expert-system maintenance costs and unmet expectations (a hype → disappointment → funding contraction pattern). citeturn4search3turn4search7  

### Public milestones and deep learning dominance
- **May 1997** — entity["company","IBM","technology company"]’s Deep Blue defeats entity["people","Garry Kasparov","chess world champion"], a widely covered symbolic milestone in popular nonfiction timelines. citeturn1search11turn1search7  
- **2012** — The AlexNet ImageNet result (entity["people","Alex Krizhevsky","computer scientist; alexnet"], entity["people","Ilya Sutskever","computer scientist; deep learning"], entity["people","Geoffrey Hinton","computer scientist; deep learning"] at entity["organization","University of Toronto","research university; toronto on canada"]) becomes the canonical “deep learning broke through” turning point in nonfiction. citeturn0search3turn0search7  
- **2016** — entity["company","DeepMind","ai lab; alphago"]’s AlphaGo defeats entity["people","Lee Sedol","go player"]; nonfiction often frames this as a second major “learning + search” watershed after ImageNet. citeturn2search0turn2news42  

### Foundation models, mass adoption, and governance
- **June 12, 2017** — “Attention Is All You Need” (entity["people","Ashish Vaswani","computer scientist; transformer"] et al.) introduces the Transformer architecture, later central to large language models. citeturn2search1  
- **October 11, 2018** — BERT’s pretraining + fine-tuning paradigm becomes a mainstream NLP milestone in many nonfiction accounts. citeturn2search2  
- **May 28, 2020** — The GPT-3 paper popularizes the “scale → emergent capability / few-shot prompting” storyline in nonfiction. citeturn2search3  
- **November 30, 2022** — entity["company","OpenAI","ai company; chatgpt"] releases ChatGPT (research preview), strongly shifting mainstream nonfiction’s default meaning of “AI” toward interactive, generative systems. citeturn6view0  
- **March 2023** — The GPT-4 technical report documents a more capable multimodal model and becomes a major reference point in recent nonfiction discussions of capabilities and risks. citeturn3search1  
- **2024 (EU)** — The EU AI Act is adopted as Regulation (EU) 2024/1689 and later enters into force on **August 1, 2024**, a governance milestone increasingly treated as “AI becomes regulated infrastructure.” citeturn5view2turn3search2  
- **September 5, 2024** — entity["organization","Council of Europe","human rights organization; strasbourg france"] opens its Framework Convention on AI for signature, frequently cited as the first legally binding international AI treaty framework. citeturn5view3turn3search7  

If you want, I can compress this into a one-page “study timeline” (just dates + one-liners), or expand each era with 2–3 representative nonfiction works (popular science, journalism, policy) that typify how the period is written about.

## USER
What occurred before artificial intelligence in nonfiction?

## Thoughts
Before AI, there were many foundational fields like logic, computing, cybernetics, and statistics. Not to mention early computing machines, wartime codebreaking, and the philosophy of mind. I don't need to browse right now since it's historic info, but I will mention key figures like Alan Turing just once and stay transparent.
I’ll focus on key periods and ideas before AI became a term. From the 17th-19th centuries' work on logic and automation, to computing theories in the 1930s, WWII contributions, and cybernetics. I'll mention pivotal concepts like automata theory, control theory, and information processing, with key books and papers to form a timeline.
Before the AI term was coined, writings on machine intelligence focused on terms like "cybernetics," "automatic computing machinery," and "thinking machines." Key moments include Shannon’s 1948 work, Turing’s 1950 paper, and McCulloch & Pitts in 1943. I'll wrap key figures like Turing, Shannon, and von Neumann once to maintain consistency.

## ASSISTANT
Before “artificial intelligence” became a standard label in nonfiction (mid-1950s), writers were already describing *pieces of the AI project* under other disciplines and terms. What “occurred before AI” is basically the convergence of several intellectual streams—logic, computation, control/feedback, and statistics—plus the early digital computer.

## The main precursors nonfiction discusses

### 1) Mechanical and formal visions of reasoning (1600s–1800s)
Nonfiction histories often start with the idea that **reasoning could be formalized**:

- **entity["people","Gottfried Wilhelm Leibniz","philosopher; calculus ratiocinator"]** argued for a “calculus” of reasoning—disputes could, in principle, be settled by calculation.
- **entity["people","George Boole","logician; boolean algebra"]** developed **Boolean logic**, which later became foundational for digital circuits and symbolic reasoning.

**Why this matters:** it established the *premise* that some cognition can be expressed as manipulable symbols and rules.

---

### 2) Theoretical computation and the limits of formal systems (1930s)
Before anyone could build “AI,” nonfiction histories point to the work that defined **what computation is**:

- **entity["people","Kurt Gödel","logician; incompleteness theorems"]** showed there are strict limits to what formal systems can prove.
- **entity["people","Alonzo Church","logician; lambda calculus"]** and **entity["people","Alan Turing","computer scientist"]** formalized computation (Church–Turing framing), giving a rigorous basis for what machines *can* compute.

**Why this matters:** it made “machine reasoning” a mathematically grounded topic rather than pure philosophy.

---

### 3) The emergence of electronic computing (1940s)
Nonfiction commonly treats the 1940s as the point when “thinking machines” became technologically plausible:

- Wartime codebreaking, ballistics, and operations research helped drive early computing practice.
- **entity["people","John von Neumann","mathematician; computer architecture"]** is frequently cited in computing histories for shaping stored-program architecture discussions.

**Why this matters:** AI concepts could now be tested in software instead of remaining speculative.

---

### 4) Cybernetics and feedback/control (late 1940s–early 1950s)
A major “pre-AI” nonfiction tradition is **cybernetics**:

- **entity["people","Norbert Wiener","mathematician; cybernetics"]** framed animals and machines through **feedback, control, and communication** in **entity["book","Cybernetics: Or Control and Communication in the Animal and the Machine","wiener 1948 book"]**.

**Why this matters:** it gave a vocabulary for goal-directed behavior and adaptive systems—concepts that later show up in AI and robotics.

---

### 5) Information theory and communication (1948+)
Another precursor stream is information/communication:

- **entity["people","Claude Shannon","information theorist"]** is central in nonfiction for formalizing **information** and channel limits, which influenced how researchers thought about representation, signals, and learning.

**Why this matters:** it linked “intelligence” to encoding, uncertainty, and statistical structure.

---

### 6) Early neural modeling and learning ideas (1940s–1950s)
Nonfiction histories of modern machine learning often point to early neural inspirations:

- **entity["people","Warren McCulloch","neuroscientist; neural nets"]** and **entity["people","Walter Pitts","logician; neural nets"]** (1943) are commonly cited for early mathematical neuron models.
- Learning as adaptation (in various forms) appears in mid-century psychology/neuroscience and later becomes a core AI pathway.

**Why this matters:** it seeded the “learning from data” line that later overtook purely rule-based AI in many applications.

---

## What nonfiction called it *before* “AI”
Before the term “artificial intelligence” stabilized, nonfiction and academic writing commonly used labels like:

- **cybernetics**
- **automata / automaton theory**
- **information processing**
- **mechanical reasoning / machine reasoning**
- **control theory**
- **pattern recognition**
- **learning machines**

So, “AI in nonfiction” didn’t appear out of nowhere—it’s the point where these threads got bundled into a single field-name and research identity.

---

## The transition point (when “before” becomes “AI”)
Most nonfiction timelines treat the shift as happening when the label **“artificial intelligence”** was promoted as an umbrella research program in **1955–1956** (Dartmouth era). Everything above is what built the intellectual and technical runway.

If you want, I can rewrite this as a clean **pre-AI → AI** timeline with dates in one column and “what changed” in another (useful for an essay).

## USER
What occurred during artificial intelligence in nonfiction?

## Thoughts
The user asks about key milestones, themes, and impacts of AI in nonfiction, including historical narratives. Since the question covers a broad period, I'd ideally want to include up-to-date information, especially up to 2025. I'll check for any major events leading into 2026 since the user's date is Feb 2026.
I’d prefer to search for specific, accurate dates like the AI Act’s implementation or the OpenAI ChatGPT release. Although it's not strictly necessary, I’ll check for any 2025 or early 2026 updates. Including major developments like the EU AI Act milestones and the NIST AI framework could help cover everything.
I’m considering including a navigation list for sources regarding key AI milestones, but I’m not sure if I can, since the sources from the search may not match the required format. Since the navlist requires specific reference IDs, I’ll stick to text and possibly include relevant entities without any extra UI elements.
I need to be careful not to duplicate entities—each one should only appear once throughout my response. I'll focus on organizing my answer into key sections: clarifying the question, providing a timeline with major AI milestones, and highlighting nonfiction themes such as the shift from rules to data and the impact of AI governance.
I’ll set up 4 search queries to gather accurate dates and events for key milestones in AI history, including the Dartmouth conference in 1956, AlexNet in 2012, the EU AI Act in 2024, and ChatGPT's release in 2022. This will help me ensure exact citations for those events.

## Thoughts
For the user's question on AI in nonfiction, I’ll focus on key events and developments, like the Dartmouth proposal, AlexNet, and the EU AI Act. I’ll also highlight recurring themes, citing sources like Reuters. I can use a navlist for recent governance changes but will avoid wrapping entity names the user directly asks about to stay within guidelines.
I need to be careful with entity wrapping. I won't wrap terms like "artificial intelligence" itself, but I will wrap references to organizations, people, and media, like "Dartmouth College," "Alan Turing," and "John McCarthy." I’ll remember not to mention any entity twice or wrap legislation like the EU AI Act, since it doesn’t fit the entity criteria.
I’ll need to wrap identifiable places, people, organizations, or media names like "European Commission" and "Dartmouth College." I'll be cautious to only wrap each entity once in my response and stick to the major ones. I’ll also make sure to cite at least five key sources using the citation format without adding images—since they aren’t necessary here. I'll keep URLs out, and instead, I'll provide links in citations.
To answer the user’s question on AI in nonfiction, I plan to outline key events:

- 1940s-50s: Conceptual foundations and the Dartmouth naming.
- 1960s: Symbolic AI and early NLP demos.
- 1970s: AI winter, funding contractions (and possibly mentioning the Lighthill report). 
I’ll aim to mention Deep Blue and AlphaGo directly but may search for Lighthill info to add citations. I’ll try to keep it concise.

## Thoughts
I need to break this down into categories for clarity: research milestones, commercialization, mass adoption, and governance. The user is asking about major events in AI's development as portrayed in nonfiction, so I’ll focus on:

- Dartmouth’s AI birth (1955-56).
- Early symbolic programs.
- The AI winter post-Lighthill report (1973).
- The rise of expert systems (1970s-80s, as widely known).

I’ll weave these into a clear timeline!
I’ll mention expert systems from the 1970s-80s and backpropagation from 1986—high-level without going into too much detail. Since I don’t have a source for backprop yet, I’ll try to find the Nature paper by Rumelhart, Hinton, and Williams (1986). I’ll do a quick search to cite it properly!

## Thoughts
I’ve gathered key moments in the history of AI: from McCulloch-Pitts in 1943, Turing’s 1950 work, and the 1955 Dartmouth proposal to events like the 1986 backprop breakthrough, 1997’s Deep Blue, 2016 AlphaGo, and the 2020 arrival of GPT-3. It’s likely the user wants a clear, accessible overview of major events in AI’s development for their school assignment.
For clarity, I’ll break this down into categories:

1. **Field formation & early research** (1950s-60s)
2. **Hype & winters** (1970s)
3. **Commercialization (expert systems)**
4. **Data-driven ML shift** (1980s-2000s)
5. **Deep learning era** (2010s)
6. **Foundation models & public adoption** (2020s)
7. **Governance & regulation** (2024+)

Additionally, I'll touch on nonfiction's evolving emphasis: from speculative philosophy to more business/policy-oriented coverage. I'll give examples.
I’ll include citations where needed: Dartmouth proposal, Lighthill report (1973), backprop (1986), AlexNet (2012), transformers (2017), GPT-3 (2020), ChatGPT (2022), and EU Act timeline (2024-2026). For clarity, I’ll add a news navlist highlighting regulation updates and OpenAI shifts. I’ll keep four relevant items, focused on governance.

## ASSISTANT
What “occurred during” AI in nonfiction is the sequence of **technical breakthroughs, institutional shifts, commercial waves, public milestones, and governance responses** that nonfiction writers use to explain how AI moved from an academic idea to deployed infrastructure.

## 1950s: AI becomes discussable and then becomes a field
- **Machine intelligence becomes a public question** via entity["people","Alan Turing","computer scientist; imitation game"]’s 1950 paper framing intelligence as observable behavior. citeturn0search0
- **“Artificial intelligence” becomes the banner term** with the August 31, 1955 Dartmouth proposal and the 1956 summer project at entity["organization","Dartmouth College","ivy league college; hanover nh"] in entity["city","Hanover","New Hampshire, US"]. citeturn0search8turn0search12turn0search0

**Nonfiction takeaway:** the name “AI” consolidates multiple threads (logic, learning, perception) into one storyline.

## 1960s: early programs and early reality checks
Nonfiction typically highlights impressive but constrained demonstrations (e.g., early language programs) and then stresses a recurring pattern: **systems worked in narrow settings and broke in the wild** (brittleness, missing “common sense,” compute limits).

## 1970s: “AI winter” dynamics enter the narrative
- The **1973 Lighthill report** is commonly cited as a credibility and funding shock in the UK, contributing to a broader “AI winter” pattern (hype → disappointment → budget contraction). citeturn1search0turn1search8

**Nonfiction takeaway:** progress is not linear; institutional confidence and funding cycles shape what gets built.

## Late 1970s–1980s: expert systems boom, then the ML/NN revival
- **Expert systems** become a commercial face of AI; MYCIN (work completed as a dissertation in 1975 and later circulated in book form) is a canonical example. citeturn2search1turn2search5
- Neural networks get a major methodological lift from **backpropagation** (1986), which later becomes central to deep learning narratives. citeturn2search0

**Nonfiction takeaway:** the field oscillates between “hand-coded rules” and “learned representations.”

## 1990s: headline victories that reshape public perception
- entity["company","IBM","technology company"]’s **Deep Blue** defeats entity["athlete","Garry Kasparov","chess grandmaster"] in 1997, a widely used nonfiction symbol of machines surpassing humans in a bounded cognitive domain. citeturn1search5turn1news40

**Nonfiction takeaway:** milestone competitions serve as cultural proof-points even when the underlying techniques are specialized.

## 2000s–2010s: data + compute + benchmarks drive a step-change
- **Deep learning “breaks through”** in mainstream narratives with AlexNet’s ImageNet results (2012). citeturn0search1turn0search5
- entity["company","DeepMind","ai lab; alphago"]’s **AlphaGo** defeats entity["athlete","Lee Sedol","go player"] 4–1 in 2016, another canonical watershed. citeturn1search2turn1search6

**Nonfiction takeaway:** AI shifts from niche demos to broad competence in perception and strategy—because scale (data/compute) starts to reliably produce capability.

## Late 2010s–early 2020s: “foundation models” and generative systems become the main plot
- **Transformers** are introduced in “Attention Is All You Need” (2017). citeturn0search2turn0search6
- **Pretraining becomes dominant** in NLP with **BERT** (2018). citeturn2search2
- **Scale-as-a-strategy** becomes a mainstream storyline with **GPT-3** (2020). citeturn2search3turn2search7
- entity["company","OpenAI","ai company; chatgpt"] releases **ChatGPT** to the public as a research preview on **November 30, 2022**, which heavily influences how general-audience nonfiction now uses the term “AI” (interactive, generative, consumer-facing). citeturn1search3turn1search7

**Nonfiction takeaway:** AI becomes *mass-experienced*, not just *mass-deployed* behind the scenes.

## 2024–present: governance becomes part of the history, not an epilogue
Nonfiction increasingly treats AI as regulated infrastructure:
- The **EU AI Act** enters into force **August 1, 2024**; the EU’s own timeline lists staged applicability (e.g., prohibited practices and AI literacy obligations applying from **February 2, 2025**, and obligations for general-purpose AI models from **August 2, 2025**, with “fully applicable” around **August 2, 2026**, plus longer transitions for some high-risk product rules). citeturn0search7
- Coverage continues to track whether timelines hold or shift under political/economic pressure. citeturn0news39turn0news44turn0news46

---

## What nonfiction usually says “occurred” overall (the recurring pattern)
Across the full period, nonfiction tends to emphasize:

1. **Re-definitions of “AI”**: yesterday’s “AI” becomes today’s “ordinary software,” and the label migrates to the frontier.
2. **Method shifts**: rules → expert systems → statistical ML → deep learning → transformers/foundation models.
3. **Deployment and consequences**: once systems shape hiring, finance, policing, health, media, and education, nonfiction pivots from “how it works” to “who it harms/benefits” and “who is accountable.”
4. **Boom–bust cycles**: funding, hype, and credibility repeatedly accelerate and then constrain progress (AI winters are part of the story structure).

navlistRecent reporting on AI governance and industry dynamicsturn0news39,turn0news44,turn0news46,turn1news36

## USER
What occurred after artificial intelligence in nonfiction?

## Thoughts
The user’s question about AI in nonfiction seems to be asking what happens once it becomes normalized. There's no "after" yet, but we can discuss how fields like machine learning, data science, and generative AI might evolve. Since the question is conceptual, I don't think I'll need to check for up-to-the-minute data.
The user’s question about what occurs after AI in nonfiction seems to imply "post-AI mainstreaming." Since AI hasn’t ended, there's no "after," but I can discuss how AI becomes embedded in software, automation, and other domains. I'll consider developments like the generative AI boom and regulation from 2024–2026 for accuracy.
Since the user mentioned "after," which seems to imply recent developments, I'll search for key AI events like the EU AI Act timeline, generative AI advancements, and major events from 2024 to 2026. I’ll use reliable sources and provide citations to support claims, avoiding raw URLs. I'll also include news sources for clarity.

## Thoughts
The user's question about "after AI in nonfiction" suggests they're asking what happens after AI becomes normalized. However, AI in nonfiction hasn’t ended, so there's no "after." Instead, I can talk about developments in AI governance, regulations, and integration since AI became mainstream in nonfiction.
The question could mean:
1) "After AI" refers to when AI becomes a normal part of everyday technology, potentially rebranded.
2) "After the mainstream generative AI wave" starting in 2022, major themes like regulation, governance, treaties, and "foundation models" emerged. 
I'll provide a concise response with key facts from credible sources for developments after 2025, citing the EU AI Act, generative AI changes, and more.
For the "after AI" question, it seems the user may want to know how AI transitions into "normalized" applications, like data science. I'll mention the societal shift, including new regulations like the EU AI Act (fully applicable in 2026), and provide citations for timelines and important ongoing developments.

## ASSISTANT
It **hasn’t**—there is no clean “after.”

In nonfiction, *artificial intelligence* doesn’t “end”; it **changes labels and narrative focus** as the technology becomes normal infrastructure.

## What nonfiction treats as the “after” (two common meanings)

### 1) After something stops being called “AI”
A recurring nonfiction pattern is **relabeling**:

- Once a technique becomes routine, it gets described as **software**, **automation**, **analytics**, or **machine learning**, rather than “AI.”
- The term **AI** then migrates to whatever is newest or most controversial (today: *foundation models / generative AI / agents*).

So the “after” is usually **normalization**—AI becomes background plumbing.

### 2) After AI becomes mainstream as a public nonfiction topic (roughly post-2022)
Nonfiction coverage shifts from “what is it?” to “how do we live with it?” Key developments in that “after” phase include:

- **Mass public adoption of generative systems**: entity["company","OpenAI","ai company; chatgpt"] released ChatGPT as a “research preview” on **Nov 30, 2022**, which pushed AI into everyday consumer experience. citeturn0search1turn0search5  
- **Governance becomes a main plotline**: the **EU AI Act** entered into force **Aug 1, 2024**, with staged applicability (e.g., prohibitions/AI literacy from **Feb 2, 2025**; general-purpose AI model obligations from **Aug 2, 2025**; “fully applicable” from **Aug 2, 2026**, with some high-risk transitions extending further). citeturn0search8turn0search7  
- **International treaty framework efforts**: entity["organization","Council of Europe","human rights org; strasbourg france"] opened its Framework Convention on AI for signature on **Sep 5, 2024**. citeturn0search2turn0search6  
- **Implementation friction and political economy**: reporting shows active debate and proposals to **delay** or adjust parts of enforcement timelines (e.g., a Commission proposal to delay some “high-risk” AI rules to **Dec 2027**, per entity["organization","Reuters","news agency"]). citeturn0news41  

## A concise takeaway
“After AI” in nonfiction usually means **after the hype of a given era fades**—the tech becomes **ordinary infrastructure**, and the writing shifts toward **deployment, accountability, and regulation** rather than origin stories.

If you tell me which sense you meant—**after it was coined (1956)** vs **after it became mainstream (post-2022)**—I can give a tighter, era-specific sequence.

## USER
What were the causes of artificial intelligence in nonfiction?

## Thoughts
I need to focus on the concept of "causes" of AI in nonfiction. Since it’s more conceptual, using web sources isn’t necessary for this particular question. The causes I’ll cover include intellectual, technological, institutional, economic, military, and cultural factors. No URLs or citations needed here since we're avoiding external sources.
To address the question of causes for AI's appearance in nonfiction, I’ll break it down into key factors. These include:  

1. **Conceptual possibility** (logic, computation)  
2. **Enabling technologies** (computers, data, networks)  
3. **Incentives** (military, business)  
4. **Visibility** (breakthroughs, products)  
5. **Societal impacts** (bias, etc)  
6. **Media influence/hype**  
7. **Academic groundwork** (cybernetics, cognitive science, etc)  

I’ll weave these together into a timeline of emergence.

## ASSISTANT
“Causes” here can be read two ways, and nonfiction usually blends them:

1) **What caused AI to emerge as a technical project**, and  
2) **What caused AI to become a sustained topic in nonfiction** (books, journalism, policy writing).

Below are the main causes that nonfiction histories repeatedly point to.

## 1) Intellectual causes: intelligence looked “computable”
Nonfiction often traces AI back to the idea that parts of thinking can be expressed as:
- **formal logic** (rules, symbols, inference)
- **mathematics of computation** (what algorithms can do)
- **information/communication** (encoding, uncertainty, signals)
- **feedback/control** (goal-directed behavior)

This made “machine intelligence” a plausible scientific/engineering objective rather than pure philosophy (a shift strongly associated with figures like entity["people","Alan Turing","computer scientist; imitation game"]).

## 2) Technological causes: the substrate arrived
AI “happened” when there was finally enough:
- **compute** (from early mainframes to GPUs/cloud-scale clusters)
- **data** (digitization, sensors, web-scale text/images, logs)
- **algorithms** (learning methods and architectures that actually scale)
- **infrastructure** (storage, distributed systems, networks)

Nonfiction treats this as a recurring rule: *capability jumps when compute + data + methods align.*

## 3) Institutional causes: funding and lab ecosystems
AI’s direction in nonfiction histories is tightly tied to:
- **government/military R&D** (strategic advantage, translation, planning, control)
- **university labs** that trained generations of researchers
- **corporate research and product teams** that could deploy at scale

The moment AI becomes a named “field”—often anchored to entity["organization","Dartmouth College","ivy league college; hanover nh"] and entity["people","John McCarthy","ai researcher; coined term"]—is treated as an institutional cause because naming consolidates funding, conferences, departments, and career paths.

## 4) Economic causes: prediction and automation pay
Nonfiction is blunt about the economic driver: many valuable problems can be reframed as
- predicting outcomes (risk, demand, failure)
- classifying and ranking (spam, fraud, recommendations)
- optimizing decisions (routing, pricing, scheduling)
- generating content (drafting, summarizing, coding)

Once AI improved margins or productivity, it moved from research to widespread deployment—creating more nonfiction interest.

## 5) Demonstration causes: public milestones created “events”
Nonfiction needs *events* to narrate. High-visibility milestones (e.g., entity["company","IBM","technology company"]’s chess-era symbolism, later headline systems from entity["company","DeepMind","ai lab; alphago"] and entity["company","OpenAI","ai company; chatgpt"]) function as cultural proof-points that keep AI on the nonfiction agenda.

## 6) Social causes: consequences forced coverage
AI became a standing nonfiction subject because deployment created second-order effects:
- bias and discrimination controversies
- privacy/surveillance expansion
- labor displacement and job redesign
- security abuse (fraud, manipulation, misinformation)
- accountability and liability disputes

Once systems affected hiring, housing, finance, education, and media, nonfiction shifted from “cool technology” to “governance problem.”

## 7) Media and language causes: “AI” is a convenient umbrella
Finally, nonfiction uses “AI” because it’s a rhetorically efficient label. Even when the topic is narrower (machine learning, LLMs, computer vision), “AI” packages it into a single, recognizable subject—sometimes at the cost of precision.

---

### If you’re writing this as an essay thesis
A strong causal thesis is:

> AI became a major nonfiction subject because computational theories made intelligence seem mechanizable, compute+data made practical systems feasible, institutions and markets funded deployment, and real-world impacts created sustained public and policy stakes.

If you tell me your course/genre (history, media studies, business, ethics), I can reframe these causes into a tighter argument with topic sentences tailored to that lens.

## USER
What were the main events of artificial intelligence in nonfiction?

## Thoughts
I need to list key milestones in AI history for the user. The events are stable, but to be thorough, I'll check verification of important dates and include citations. I'll also make sure to provide images of historical events like Turing, Dartmouth, Deep Blue, and AlphaGo by using an image carousel.
I’ll search for key events in AI history to create a timeline. I'll focus on crucial milestones like the Dartmouth workshop, Turing's work, and the emergence of key models like GPT-3 and AlphaGo. I’ll ensure citations are formatted correctly without raw URLs. I'll also consider important dates and their relevance.
I’ll group my searches into four queries: one for Dartmouth + McCarthy, another for key deep learning and transformer milestones, one for ChatGPT's release, and one for the EU AI Act. For earlier events, I'll rely on high-quality sources like original papers or Wikipedia. It helps to use broad search terms to stay within four queries.
I’ll run four focused searches: one for Turing’s 1950 paper, one for the Dartmouth AI proposal, one for ELIZA, Lighthill, and Deep Blue, and one for recent milestones like AlexNet, AlphaGo, ChatGPT, and the EU AI Act. However, I’m considering making the searches more specific to avoid messy results.

## Thoughts
The response I got seems incomplete, and the search didn’t return the right sources for key events like AlexNet. I’ll try four queries again—targeting AlexNet, AlphaGo, Transformer, GPT-3, ChatGPT, and the AI Act. For Lighthill, I’ll look for a PDF, and for backprop, I’ll focus on the Nature article.
I’ll search for the 1986 backpropagation paper and the 1958 perceptron paper, possibly citing Rosenblatt’s work. I’ll adjust my searches to ensure I get the right sources and citations. Time to run those searches to gather the needed references!

## Thoughts
I've got sources for AlexNet, AlphaGo, Transformer, and the AI Act, but still need to track down info on ChatGPT's release, GPT-3, BERT, backpropagation, Deep Blue, perceptron, cybernetics, and earlier milestones. I'll search for the missing papers from Nature (for backprop), Rosenblatt's "perceptron," and others.
We need to gather sources for those early milestones. I’ll search for key papers like McCulloch-Pitts in 1943, Wiener’s 1948 Cybernetics, Shannon's 1948 theory, Rosenblatt’s perceptron in 1958, and others. I’ll narrow it down into four search queries so we can cover the major pieces efficiently. Let's get started!

## Thoughts
It looks like the last query got cut off, and I didn’t get results for BERT, GPT-3, ChatGPT, or GPT-4. I’ll run another search specifically for those, and also try again for Rosenblatt’s perceptron. Hopefully, this will give us the full set of results we need!

## Thoughts
I need to find the release date for ChatGPT. I’m thinking of citing OpenAI’s own page or a press release, or possibly Wikipedia. I’ll search for "OpenAI ChatGPT release Nov 30 2022" to make sure I get accurate information. Time to try the search!

## Thoughts
I now have the ChatGPT release date, which is great! Now I need Rumelhart's backprop paper from Nature, 1986. I’m thinking of citing Semantic Scholar since it lists the publication, but I should confirm with Nature’s source. I’ll search for the Nature link, possibly with a DOI for verification. Let’s check!

## Thoughts
Alright, now I need to find the Lighthill report from 1973 and information on AI winters. I can cite the report from the UK or Wikipedia. I'll do a search to find reliable sources related to the Lighthill report and its connection to the AI winters. Let's go ahead!

## Thoughts
I have the Lighthill report PDF and other sources—great. Now I need to describe AI milestones using a timeline: precursors, coining AI, early developments, expert systems, AI winters, and more recent achievements like GPT-3 and the EU AI Act. I'll search quickly for sources related to the DARPA Grand Challenge and autonomous vehicles.

## Thoughts
I have sources for expert systems, AI winters, and the DARPA Grand Challenge, though some citations are from Wikipedia or Holloway. I'll focus on presenting key AI events grouped by eras and narratives. I'll clarify how these events are depicted in nonfiction as breakthroughs, hype, or setbacks. I'll present this as an AI history timeline.
For consistency, I’ll wrap identifiable persons, organizations, and media like Alan Turing, IBM, and AlphaGo, but not terms like "artificial intelligence" since it's a common noun. I’ll wrap entities the first time they appear in the timeline list and avoid repeating wrappers later on to keep things clear.
I'm thinking of using a carousel to display images from web results, like Turing, Dartmouth workshop, Deep Blue vs Kasparov, and AlphaGo vs Lee Sedol. I'll make sure to avoid duplicates and include citations, especially for major events and key dates, but I don’t need to cite every single bullet point.
I need to cite key milestones and events, especially for each era, while keeping the citations manageable. Each major historical fact should have a citation, but I shouldn’t exceed five key pieces of information that carry the most weight. I'll summarize in a concise list with citations but avoid raw references.
The user asked about “main events,” so I’ll focus on key punctual moments like milestone papers and demos, avoiding too much extra detail. I’ll organize this into distinct eras with explanatory contexts. I'll start with an image carousel to visually engage, then offer the timeline with brief milestones, making sure I stay clear and to the point! I'll mention Perceptrons but will look up the citation specifically.

## Thoughts
I want to keep the timeline manageable, so I'll focus on major events—like the Logic Theorist (1956) and LISP (1958/60)—but I need solid sources. Adding too many details, such as early symbolic AI and smaller projects, could overwhelm the user. I’ll structure the timeline in 3-arcs format for clarity. I'll skip unnecessary citations and search for the 1960 LISP paper only if required.
For the "main events of AI in nonfiction," I’ll select 15 key events, making sure each person, organization, or entity appears once. I need to organize events from Transformers/LLMs and governance (2017–present) with 2–4 events for each section. I'll also consider where events occurred, but stay focused on avoiding repetitive entity mentions. Careful planning is key!
For this, I'll use "people" for famous individuals and "organization" for colleges or institutions. For programs like ELIZA or systems like Deep Blue and AlphaGo, I can't wrap them as software or programs because those aren't supported entity types. I need to be careful with how I categorize these entities.
I can't wrap IBM, DeepMind, or similar programs as entities, but I can wrap organizations like IBM. For individual entities like Lee Sedol, I should use disambiguation (e.g., as a "go player"). I'll make sure to adjust classifications for each entity carefully based on allowed types, like organizations and people.
I don't need to worry about wrapping certain entities multiple times, like OpenAI. I'll only wrap them in the first mention to avoid redundancy, and later refer to them with pronouns or other terms like "the company." I'll also be mindful of not overusing entity wrappers, especially in code blocks, though I'll manage the citations carefully along the way.
Here, I’ll cite major AI milestones, like the McCulloch & Pitts 1943 work, Turing’s ideas, and pivotal moments like the Dartmouth proposal and Deep Blue. I’ll emphasize that AI continues with no concrete “end date” and that the key events span across global hubs. I’ll include a brief note on this.

## ASSISTANT
iturn0image5turn0image6turn0image7turn0image10

## Main events commonly highlighted in nonfiction histories of AI

When nonfiction (history books, documentaries, long-form journalism) tells the story of AI, it usually anchors the narrative on a handful of **foundational papers**, **high-visibility demos**, and **funding “boom/bust” inflection points**.

### Foundations and the “AI” name

- **1943 — Formal neuron + logic model.** entity["people","Warren McCulloch","neuroscientist"] and entity["people","Walter Pitts","logician"] publish *“A logical calculus of the ideas immanent in nervous activity,”* a key precursor to later neural-network thinking. citeturn2search4  
- **1948 — Cybernetics and feedback loops.** entity["people","Norbert Wiener","mathematician"] publishes *Cybernetics*, popularizing control/communication/feedback as a unifying frame for machine-and-animal behavior. citeturn2search1turn2search5  
- **1950 — “Can machines think?” becomes a mainstream research question.** entity["people","Alan Turing","computer scientist"] publishes *“Computing Machinery and Intelligence”* (in *Mind*), proposing the imitation game (later “Turing test”) as an operational lens. citeturn0search20  
- **1955–1956 — “Artificial intelligence” is explicitly proposed as a field.** The August 31, 1955 proposal for the 1956 summer project (at entity["organization","Dartmouth College","Hanover, NH, US"]) is widely treated as the field’s naming/agenda-setting moment. citeturn0search9turn0search13  

### Early systems, early setbacks, and the first “winter” motifs

- **1958 — The perceptron era begins.** entity["people","Frank Rosenblatt","psychologist"] publishes the classic perceptron paper in *Psychological Review*. citeturn3search4  
- **1966 — ELIZA and the first chatbot shockwave.** entity["people","Joseph Weizenbaum","computer scientist"]’s ELIZA appears in *Communications of the ACM*, showing how easily people can attribute understanding to text interaction. citeturn0search26  
- **1966 — ALPAC report curtails machine translation funding in the US.** The ALPAC report is frequently cited as an early “expectations vs. reality” reset for language AI. citeturn8search1turn8search3  
- **1969 — Limits of single-layer perceptrons get canonized.** entity["people","Marvin Minsky","cognitive scientist"] (with Seymour Papert) publishes *Perceptrons* (MIT Press), often credited in popular history with dampening early neural-net enthusiasm. citeturn8search0  
- **1973 — The Lighthill report and UK funding pullback.** entity["people","James Lighthill","mathematician"]’s SRC-commissioned review (published 1973) becomes a standard milestone in “AI winter” narratives, especially in the UK. citeturn6search13turn6search10  

### Expert systems boom → bust (the classic “second winter” arc)

- **1980 — Expert systems go industrial.** A well-known example is R1 (XCON) described in an AAAI paper—often used in nonfiction as the symbol of the corporate expert-systems wave. citeturn7search2  
- **1987–early 1990s — Second AI winter framing.** Many accounts point to the collapse of specialized AI hardware (e.g., Lisp machines) and disappointment with brittle expert systems as a major contraction. citeturn7search3turn7search7  

### Statistical ML and “public proof” moments

- **1986 — Backprop becomes the workhorse.** entity["people","David Rumelhart","psychologist"], entity["people","Geoffrey Hinton","computer scientist"], and entity["people","Ronald J. Williams","computer scientist"] publish the famous *Nature* paper on backpropagation, a key hinge point in many histories. citeturn5search0  
- **May 1997 — Deep Blue defeats the world chess champion.** entity["company","IBM","technology company"]’s Deep Blue beating entity["people","Garry Kasparov","chess grandmaster"] is a perennial nonfiction milestone because it’s a clear, media-friendly benchmark. citeturn2search3turn2search7  
- **2005–2007 — DARPA Grand/Urban Challenges catalyze autonomy.** entity["organization","DARPA","us defense research agency"] competitions are often described as jump-starting modern self-driving research: 2005’s desert win (“Stanley”) and 2007’s urban win (“Boss”) are the headline beats. citeturn7search0turn7search5turn7search1turn7search8  

### Deep learning era and the LLM takeoff

- **2012 — AlexNet / ImageNet as the “deep learning breakout.”** entity["people","Alex Krizhevsky","computer scientist"] (with entity["people","Ilya Sutskever","ai researcher"] and Hinton) publish the ImageNet CNN result that becomes the canonical deep-learning turning point in popular histories. citeturn1search0  
- **2016 — AlphaGo defeats a top human Go player.** entity["company","DeepMind","ai lab"]’s AlphaGo result (commonly linked to the match vs. entity["people","Lee Sedol","go player"]) is a defining “capabilities shock” moment in mainstream nonfiction. citeturn1search1turn1news43  
- **2017 — Transformers (“Attention Is All You Need”).** entity["people","Ashish Vaswani","computer scientist"] et al. introduce the Transformer architecture, the backbone for most modern LLM narratives. citeturn1search2turn1search6  
- **2018 — BERT popularizes pretraining + fine-tuning.** BERT becomes a standard milestone for “foundation model” style NLP before the generative boom. citeturn3search1  
- **2020 — GPT-3 and scaling laws go mainstream.** The GPT-3 paper is routinely cited as the “scale changes the game” moment. citeturn3search2  
- **Nov 30, 2022 — ChatGPT as the consumer inflection point.** entity["company","OpenAI","ai research company"] releases ChatGPT as a research preview; nonfiction accounts often treat this as the mass-public adoption trigger. citeturn4search0  
- **2023 — GPT-4 and multimodality.** GPT-4’s technical report is commonly referenced as an escalation in general capability and deployment stakes. citeturn3search3  
- **Aug 1, 2024 — EU AI Act enters into force.** Governance becomes part of the “main events” storyline, with the Act’s staged application timeline frequently noted. citeturn1search3turn1search11  

---

If you want, I can compress this into a clean **one-page chronological timeline** (just dates + one-line significance) or expand any era (e.g., *expert systems*, *AI winters*, *Transformers/LLMs*) into “main actors, main labs, main claims, what failed, what changed.”

## USER
What were the effects of artificial intelligence in nonfiction?

## ASSISTANT
“Effects” can mean two different things in this context, and nonfiction discussions usually mix them:

1) **Effects that AI has on the real world** (which nonfiction documents), and  
2) **Effects that AI has on nonfiction itself** (how nonfiction is written, researched, and trusted).

Below are both, separated cleanly.

---

## Effects of AI that nonfiction describes in society

### 1) Economic and labor effects
- **Automation of routine cognitive work** (basic drafting, classification, scheduling, customer support).
- **Task “unbundling”**: jobs shift from end-to-end work to supervising, auditing, and exception-handling.
- **Productivity gains** in some workflows, paired with **displacement risk** or wage pressure in others.
- **New roles**: model governance, evaluation, safety, AI product ops, data curation.

### 2) Institutional decision-making effects
- More decisions become **score-driven** (risk scores, rankings, eligibility flags).
- Greater **standardization** of judgments—sometimes helpful, sometimes flattening nuance.
- **Accountability diffusion**: “the model said so” can obscure who is responsible.
- Expansion of **auditing and compliance** regimes (especially in regulated domains).

### 3) Information ecosystem effects
- **Cheaper content production** increases volume: summaries, marketing copy, low-effort articles, spam.
- **Search and discovery changes**: recommendations and AI-generated answers influence what people read and believe.
- **Misinformation and persuasion risks** scale when synthetic text/images/audio become easy to generate.

### 4) Inequality and bias effects
- Models can reproduce or amplify **bias** embedded in data and institutional practice.
- Uneven impacts across groups if systems are optimized for aggregate performance but fail on subpopulations.
- “Fairness” becomes a **technical + political** issue (definitions conflict; tradeoffs are unavoidable).

### 5) Security and abuse effects
- **Lowered barrier** to phishing, social engineering, and automated fraud.
- New attack surfaces (prompt injection, data leakage via tools, adversarial manipulation).
- Defensive uses too: anomaly detection, triage, incident response.

### 6) Cultural and psychological effects
- **Shifts in authorship norms** (what counts as “original” work; what is acceptable assistance).
- **Trust recalibration**: people learn to treat outputs as probabilistic rather than authoritative.
- New human–machine interaction habits (asking systems for explanations, drafts, coaching, etc.).

---

## Effects of AI on nonfiction as a genre and practice

### 1) Nonfiction topics and frames changed
- “AI” in nonfiction moved from speculative “thinking machines” to **deployed infrastructure** (education, work, media, government).
- More nonfiction now treats AI as a **socio-technical system**: data pipelines, incentives, labor, governance—not just algorithms.

### 2) Reporting and research workflows changed
- Faster **background synthesis** (getting oriented, generating interview questions, summarizing documents).
- Greater need for **verification discipline** because AI can produce plausible but incorrect claims.
- Increased value of **primary sources** (court filings, datasets, transcripts, technical reports) as a credibility anchor.

### 3) Style and rhetoric shifted
- More attention to distinguishing:
  - *prediction vs. understanding*,
  - *generation vs. truth*,
  - *capability demos vs. reliable performance*.
- A new standard move in strong nonfiction: **specify the system type** (classifier vs. LLM, etc.) instead of saying “AI” generically.

### 4) Credibility and trust pressures intensified
- Reader skepticism rises because:
  - synthetic text can flood the ecosystem,
  - “AI-assisted” writing can be opaque,
  - factual errors can scale.
- Result: more emphasis on **transparency** (methods, sourcing, editorial standards).

### 5) Market and publishing effects
- Flood of low-cost content pushes nonfiction outlets to differentiate via:
  - original reporting,
  - distinctive voice,
  - deep expertise,
  - strong fact-checking and editorial credibility.

---

## The core “effect” nonfiction keeps returning to
AI increases the leverage of **pattern-based automation**—and therefore increases the stakes of:
- **who sets the objective**,  
- **what data is used**, and  
- **what happens when the system is wrong**.

If you tell me which angle you need (school essay, media studies, policy, business), I can turn this into a tighter argument with topic sentences and examples tailored to that lens.

## USER
What forms our understanding of artificial intelligence in nonfiction?

## ASSISTANT
Your understanding of AI “in nonfiction” is typically formed by a *stack* of influences—some technical, some institutional, some rhetorical. The key is that nonfiction doesn’t just report AI; it **selects frames, metaphors, examples, and sources** that strongly shape what readers think AI is.

## 1) Definitions and scope choices
Nonfiction authors implicitly decide what “AI” refers to:
- **umbrella term** (anything “smart”)
- **machine learning** specifically
- **deep learning / neural networks**
- **generative AI / large language models**
- **automation / algorithmic decision systems**

That scope choice determines whether AI feels like:
- a broad historical field, or
- a specific modern technique, or
- a social governance problem.

## 2) The dominant metaphors and narrative frames
Metaphors do heavy lifting. Common frames include:
- **“brain” / “mind”** → suggests understanding, agency, intent
- **“tool” / “calculator”** → suggests instrumentality and controllability
- **“black box”** → suggests opacity and risk
- **“engine” / “infrastructure”** → suggests scale, embedding, dependency
- **“agent”** → suggests autonomy (often overstated)

Your intuition about AI’s “nature” is often mostly a byproduct of which frame an author uses.

## 3) What gets used as evidence (demos vs deployment)
Nonfiction often swings between two evidence styles:

- **Milestone demos** (chess, Go, chatbots)  
  → makes AI feel like sudden leaps and “machines beating humans.”

- **Deployed systems** (hiring screens, credit scoring, content moderation, recommender systems)  
  → makes AI feel like quiet infrastructure shaping institutions.

These lead to very different understandings: *spectacle vs systems.*

## 4) Who is telling the story (source ecology)
Understanding is shaped by which voices dominate:
- **AI researchers** (capabilities, benchmarks, architectures)
- **product companies** (use cases, marketing, adoption curves)
- **journalists** (accountability, harms, secrecy, labor)
- **policy/legal scholars** (rights, liability, governance)
- **affected communities and workers** (on-the-ground impact)

The more nonfiction relies on press releases and executive quotes, the more “AI” reads as inevitability and progress; the more it relies on audits, court cases, and lived experience, the more it reads as power and risk.

## 5) The technical literacy level of the writing
Nonfiction that explains:
- training vs inference,
- data provenance,
- evaluation methods,
- failure modes,
tends to produce a more calibrated understanding.

Nonfiction that stays at the level of “it learns like humans” tends to inflate agency and understanding.

## 6) The incentives of publishing and attention
Media incentives affect emphasis:
- novelty and controversy are rewarded,
- nuance and uncertainty are harder to sell,
- “breakthrough” narratives draw readers.

This biases understanding toward **discrete events** and **big claims** rather than incremental engineering reality.

## 7) Cultural and historical context
AI is interpreted through whatever society is currently anxious about:
- automation and jobs
- misinformation
- surveillance
- inequality
- national competition
- safety and control

So “AI in nonfiction” reflects not only what AI *is*, but what the moment *fears or hopes*.

## 8) Language choices that imply agency
Small wording differences reshape understanding:
- “The model **decided**” vs “The model **output a score**”
- “The system **understands**” vs “The system **predicts**”
- “The AI **wants**” vs “The objective function **optimizes**”

Writers who keep language mechanistic tend to reduce anthropomorphism and overclaim.

---

### Practical takeaway
Your understanding of AI in nonfiction is formed by:
1) **definitions**,  
2) **metaphors**,  
3) **evidence selection (demos vs deployment)**,  
4) **who gets quoted**, and  
5) **incentives of the publication ecosystem**—all filtered through current cultural anxieties.

If you want, paste a paragraph from a nonfiction source you’re reading and I’ll identify the frame it’s using and how that frame shapes the reader’s interpretation.

## USER
What are the main concepts of artificial intelligence in nonfiction?

## ASSISTANT
## Main concepts of artificial intelligence in nonfiction

Nonfiction typically organizes “AI” around a stable set of **core concepts**—how AI systems are defined, built, evaluated, and governed. Below are the concepts you’ll see most often, with brief explanations in nonfiction-friendly terms.

---

## 1) Intelligence as *function*, not consciousness
Nonfiction usually treats AI as **systems that perform intelligence-like tasks** (classifying, predicting, planning, generating language) without claiming they are sentient or self-aware.

Key distinction:
- **Competence** (can it do the task?) vs **consciousness** (does it experience anything?)

---

## 2) Algorithms, models, and systems
Nonfiction differentiates (explicitly or implicitly) between:
- **Algorithm**: the method/procedure (e.g., gradient descent, search).
- **Model**: the learned function/parameter set that maps input → output.
- **System**: the model plus data pipelines, user interface, policies, monitoring, and humans.

This matters because many real-world “AI failures” are **system failures**, not just model errors.

---

## 3) Data as the shaping force
A central nonfiction concept is: **AI behavior reflects its data**.

Topics commonly covered:
- data quality and representativeness
- labeling choices and disagreement
- dataset shift (training world ≠ deployment world)
- provenance, privacy, and consent

---

## 4) Learning paradigms
Nonfiction often introduces AI via “how it learns”:

- **Supervised learning**: learn from labeled examples.
- **Unsupervised learning**: discover structure without labels.
- **Self-supervised learning**: learn by predicting parts of the input (dominant in modern language models).
- **Reinforcement learning**: learn actions from reward feedback.

---

## 5) Representation and features
Older nonfiction talks about **hand-crafted features**; modern nonfiction emphasizes that deep learning learns **representations** automatically.

Core idea:
- the model builds internal encodings that make tasks easier (but can also hide biases/shortcuts).

---

## 6) Optimization and objectives
Nonfiction increasingly highlights that AI is driven by **what you optimize**:

- loss functions / reward signals
- tradeoffs between accuracy, cost, speed, safety, fairness
- misalignment: optimizing the wrong proxy produces harmful outcomes

---

## 7) Generalization and uncertainty
Two key concepts are:
- **Generalization**: performance on new, unseen cases.
- **Uncertainty**: how confident the system should be.

Nonfiction uses these to explain why models can look impressive in demos but fail in real conditions.

---

## 8) Evaluation and benchmarks
Nonfiction discussions rely on:
- benchmarks (standard tests)
- metrics (precision/recall, error rates, calibration, human eval)
- robustness testing (stress tests, adversarial cases)

A common nonfiction theme: *“What gets measured gets optimized.”*

---

## 9) Types of AI tasks
Nonfiction repeatedly returns to a few high-level task families:
- **classification** (spam/not spam)
- **prediction** (risk scoring, forecasting)
- **ranking/recommendation** (feeds, search)
- **generation** (text/images/audio/code)
- **planning/control** (robots, logistics)

---

## 10) Limits and failure modes
Key nonfiction concepts include:
- **bias and disparate impact**
- **hallucination / confabulation** (in generative models)
- **spurious correlations** (shortcut learning)
- **brittleness / edge cases**
- **distribution shift**
- **feedback loops** (model changes behavior of users/society)

---

## 11) Human–AI interaction and oversight
Nonfiction treats humans as part of the system:
- human-in-the-loop review
- automation bias (people over-trust outputs)
- workflow integration (where AI sits in a decision chain)
- accountability and recourse (who can appeal?)

---

## 12) Governance and ethics
In policy and investigative nonfiction, the core concepts broaden to:
- transparency and explainability
- auditing and documentation
- privacy and surveillance
- safety and security (misuse, attacks)
- regulation and liability

---

### If you need this for an essay
A clean “main concepts” thesis sentence is:

> Nonfiction frames AI around learned models, data, objectives, evaluation, and deployment context—emphasizing that AI is not just an algorithm but a socio-technical system with measurable benefits and predictable failure modes.

If you tell me your grade level or the audience for your piece, I can condense this into a tighter list (e.g., 5 concepts) or expand each concept with an example you can cite.

## USER
What are the main theories of artificial intelligence in nonfiction?

## Thoughts
The user asks about the main theories of artificial intelligence. I’ll cover key theoretical approaches like symbolic AI, connectionism, probabilistic models, embodied cognition, hybrid approaches, computationalism, and rational agents. I’ll provide a brief explanation of each, highlighting assumptions, strengths, weaknesses, and how they’re viewed in nonfiction. I'll mention notable figures like Turing, McCarthy, Minsky, and others, along with key concepts like the physical symbol system hypothesis.
I'll cover theories like Symbolic AI, Connectionism, and more, summarizing 7–9 AI paradigms in an in-depth yet concise manner. There’s also an emphasis on clarifying that “theories” in nonfiction mean paradigms or schools of thought. I'll use entities for notable people but keep them consistent and mention each only once. If I include tables, entities won’t get wrapped inside but can be referenced.
I need to clarify that nonfiction refers to "theories" as conceptual frameworks (not laws). Then I’ll list AI paradigms:

1. Symbolic AI (GOFAI) and the Physical Symbol System Hypothesis.
2. Connectionism (neural networks).
3. Probabilistic/Bayesian AI.
4. Reinforcement learning (without necessarily naming figures).
5. Embodied/situated cognition.
6. Evolutionary computation.

For people, I'll wrap them just once to maintain consistency.
I'll add a few more paradigms: Multi-agent systems and rational agent models, referencing Russell & Norvig's book once. I also need to mention neuro-symbolic hybrid systems, and socio-technical theory, along with the "strong AI" versus "weak AI" debate. Each theory connects to nonfiction writing, including popular science and policy. I'll ensure proper disambiguation for people mentioned, such as Alan Turing and John McCarthy.

## ASSISTANT
Nonfiction usually uses “theories of AI” to mean **major conceptual frameworks / schools of thought** about what intelligence is *and* how to build it. There isn’t one unified “theory of AI”; there are several competing (and often complementary) ones.

## Main theories (frameworks) you’ll see in nonfiction

### 1) Symbolic AI (GOFAI): intelligence as symbols + rules
**Core claim:** intelligent behavior comes from manipulating **explicit symbols** using **logical rules** (reasoning, planning, theorem proving).  
Often linked to the “physical symbol system” view associated with entity["people","Allen Newell","computer scientist; ai pioneer"] and entity["people","Herbert A. Simon","cognitive scientist; ai pioneer"], and early AI agenda-setting by entity["people","John McCarthy","ai researcher; coined term"].

- **Nonfiction keywords:** “rules,” “logic,” “knowledge representation,” “expert systems,” “planning”
- **Strengths:** transparency, explicit reasoning, good in constrained domains
- **Weaknesses:** brittleness, hard to encode commonsense knowledge, struggles with messy perception

---

### 2) Connectionism: intelligence as learned representations in neural networks
**Core claim:** intelligence emerges from large networks that learn **distributed representations** from data (modern deep learning and foundation models sit here).  
Commonly associated in nonfiction with researchers like entity["people","Geoffrey Hinton","computer scientist; deep learning"], entity["people","Yann LeCun","computer scientist; deep learning"], and entity["people","Yoshua Bengio","computer scientist; deep learning"].

- **Nonfiction keywords:** “neural networks,” “deep learning,” “representation learning,” “scale”
- **Strengths:** vision, speech, language, pattern-heavy tasks; strong performance with enough data/compute
- **Weaknesses:** opacity, data hunger, brittle under distribution shift, “plausible” generation ≠ truth

---

### 3) Probabilistic / Bayesian AI: intelligence as reasoning under uncertainty
**Core claim:** intelligent agents should represent uncertainty explicitly and update beliefs with evidence (probability models, Bayesian inference, graphical models).  
Nonfiction often points to entity["people","Judea Pearl","computer scientist; bayesian networks"] for causal/probabilistic framing.

- **Nonfiction keywords:** “Bayesian,” “probabilistic models,” “inference,” “causal graphs,” “uncertainty”
- **Strengths:** principled handling of uncertainty, interpretability in some model classes, strong in diagnosis/forecasting
- **Weaknesses:** can be hard to specify good models; scaling to raw perception can be challenging without neural methods

---

### 4) Reinforcement learning and optimal control: intelligence as goal-directed learning
**Core claim:** intelligence is learning to choose actions that maximize long-run reward (trial-and-error, feedback, planning/control).  
Nonfiction uses this to explain game-playing systems, robotics, and sequential decision-making.

- **Nonfiction keywords:** “reward,” “policy,” “exploration vs exploitation,” “agent,” “environment”
- **Strengths:** decision-making over time; control problems; strategy
- **Weaknesses:** sample inefficiency, reward misspecification, safety issues in real environments

---

### 5) Evolutionary computation: intelligence as selection and adaptation
**Core claim:** you can “design” intelligent behavior by evolving populations of candidate solutions (genetic algorithms, neuroevolution).

- **Nonfiction keywords:** “evolutionary,” “genetic algorithms,” “fitness,” “search”
- **Strengths:** works when gradients/labels are unavailable; good for design/search spaces
- **Weaknesses:** can be computationally expensive; less common as the main driver of today’s large-scale AI

---

### 6) Embodied / situated AI: intelligence as inseparable from bodies and environments
**Core claim:** real intelligence comes from being **embedded in the world**—perception, action, feedback loops, and physical constraints matter.  
Nonfiction often uses entity["people","Rodney Brooks","roboticist; behavior-based ai"] to represent this approach.

- **Nonfiction keywords:** “robotics,” “behavior-based,” “situated,” “sensorimotor”
- **Strengths:** robust real-world behavior; avoids overreliance on abstract symbolic models
- **Weaknesses:** hard/slow to scale; physical-world data collection is costly

---

### 7) Rational-agent theory: intelligence as optimal decision-making
**Core claim:** an intelligent system is an **agent** that selects actions to maximize expected utility, given its beliefs and goals.  
This framing is widely popularized in entity["book","Artificial Intelligence: A Modern Approach","russell norvig textbook"].

- **Nonfiction keywords:** “agents,” “utility,” “optimization,” “decision theory”
- **Strengths:** clean conceptual glue connecting planning, learning, and uncertainty
- **Weaknesses:** “optimality” depends on the objective; real-world values are hard to formalize

---

### 8) Hybrid / neuro-symbolic theories: combine rules and learning
**Core claim:** neither pure rules nor pure neural learning is sufficient; practical intelligence often needs **learned perception + symbolic structure** (for reasoning, constraints, and compositionality).

- **Nonfiction keywords:** “neuro-symbolic,” “hybrid AI,” “reasoning + learning”
- **Strengths:** aims for better reasoning, interpretability, and data efficiency
- **Weaknesses:** integration is technically difficult; still an active engineering frontier

---

### 9) Socio-technical theory of AI: intelligence as a system of people + institutions + models
**Core claim:** what we call “AI” in the real world is not just a model; it’s a **socio-technical system**: data pipelines, incentives, human labor, oversight, regulation, and feedback loops.

- **Nonfiction keywords:** “bias,” “governance,” “accountability,” “power,” “deployment context”
- **Strengths:** explains real-world outcomes and harms better than purely technical accounts
- **Weaknesses:** less “clean” as a formal theory; can feel diffuse without technical grounding

---

## How to use this in nonfiction writing
If you’re writing an essay, a reliable move is: **pick 2–3 frameworks**, then compare them on:
- what they treat as “intelligence” (rules, learning, uncertainty, action, embodiment, institutions)
- what they explain well
- what they fail at (brittleness, opacity, scaling, safety, values)

If you tell me what level you’re writing for (middle school / high school / college) and whether the focus is *history*, *technology*, or *ethics*, I can condense this to the 4–6 “main” theories most appropriate for that audience.

## USER
When was artificial intelligence in nonfiction proposed?

## Thoughts
I need to check the exact date for when the term "artificial intelligence" was first proposed, likely referring to the Dartmouth proposal (1955) in nonfiction. I'll search for this info to verify the date and ensure it’s accurate, with proper context and citations for clarity.

## Thoughts
The term "artificial intelligence" was first formally proposed on August 31, 1955, during the Dartmouth College proposal. The workshop was held in the summer of 1956. Later, a publication in AI Magazine in 2006 provided further details, but the original proposal remains central. Citations from sources like the Stanford PDF and AAAI AI Magazine will support this.
On August 31, 1955, the proposal titled "A Proposal for the Dartmouth Summer Research Project on Artificial Intelligence" by John McCarthy, Marvin Minsky, Claude Shannon, and Nathaniel Rochester was submitted. The workshop took place in summer 1956. Some sources mention a formal submission date of September 2, 1955, but the proposal is dated August 31.

## Thoughts
The

## ASSISTANT
The term and research agenda that nonfiction histories treat as the **formal “proposal” of artificial intelligence** comes from the **Dartmouth summer study proposal**:

- **Dated:** **August 31, 1955** — “A Proposal for the Dartmouth Summer Research Project on Artificial Intelligence,” authored by entity["people","John McCarthy","ai researcher; coined term"], entity["people","Marvin Minsky","ai researcher; mit"], entity["people","Claude Shannon","information theorist"], and entity["people","Nathaniel Rochester","ibm researcher"]. citeturn0search0turn0search4turn0search2  
- **What it proposed:** a **two-month (summer 1956)** research project at entity["organization","Dartmouth College","ivy league college; hanover nh"] to study “artificial intelligence.” citeturn0search2turn0search1  

Some secondary histories note the proposal was **formally submitted on September 2, 1955**, even though the document itself is dated **August 31, 1955**. citeturn0search3turn0search16

## USER
Who proposed artificial intelligence in nonfiction?

## Thoughts
I need to make sure to cite the authors of the 1955 Dartmouth proposal about AI development—John McCarthy, Marvin Minsky, Claude Shannon, and Nathaniel Rochester. Using web research will help ensure accuracy and get up-to-date details. Let’s pull the latest information and provide clear, crisp references.

## ASSISTANT
In most nonfiction histories, “artificial intelligence” is treated as having been formally proposed in the **August 31, 1955** Dartmouth research proposal, authored by **entity["people","John McCarthy","ai researcher; dartmouth proposal"]**, **entity["people","Marvin Minsky","ai researcher; dartmouth proposal"]**, **entity["people","Claude Shannon","information theorist; dartmouth proposal"]**, and **entity["people","Nathaniel Rochester","computer scientist; dartmouth proposal"]. citeturn0search1turn0search0

## USER
When was artificial intelligence in nonfiction named?

## Thoughts
The user is asking when the term "artificial intelligence" was coined. I know it was first mentioned in a 1955 proposal dated Aug 31, but it was also discussed at the 1956 Dartmouth Summer Research Project. I'll gather the right details and provide concise citations.

## ASSISTANT
In nonfiction histories, **“artificial intelligence”** is usually considered “named” in the mid-1950s:

- **August 31, 1955** — the phrase appears explicitly in the Dartmouth proposal (“A Proposal for the Dartmouth Summer Research Project on Artificial Intelligence”), authored by **entity["people","John McCarthy","ai researcher; coined term"]** and collaborators. citeturn0search0turn0search2turn0search4  
- **Summer 1956** — the term is then publicly cemented through the Dartmouth Summer Research Project at **entity["organization","Dartmouth College","ivy league college; hanover nh"]**, which many nonfiction accounts treat as the field’s founding event and where the name “AI” became the banner. citeturn0search1turn0search3

## USER
What developments contributed to the naming of artificial intelligence in nonfiction?

## Thoughts
I need to look up the historical facts and developments that led to the naming of AI, including early work in cybernetics, automata theory, logic, Turing, early computers, and the Dartmouth proposal. I'll confirm details on McCarthy's motivations and avoid unnecessary images since it's about developments, not individuals.

## Thoughts
I’ve found some search results, but I need more reliable sources beyond blog posts like Substack or Medium. I’ll look for primary sources like McCarthy’s original proposal, interviews, or quotes from credible institutions like Stanford, IEEE, or ACM. I’m especially interested in McCarthy’s views on cybernetics.

## Thoughts
I’ve found more reliable sources, including a quote from McCarthy in an IEEE document by John Markoff. This seems more authoritative than Substack. I’ll open the PDF to dive into its details and gather the relevant information directly from the source.

## Thoughts
It seems there was an error opening the PDF, possibly due to internal issues. I’ll skip opening it and just cite the search results directly. The PDF reference includes the quote I want to use, and I’ll provide citations for developments in cybernetics (Wiener 1948), information theory (Shannon 1948), and early thinking machines. I’ll also include the Turing paper from 1950.
I’ll rely on Wikipedia for a general overview and primary sources, mentioning the Rockefeller Foundation funding. The Dartmouth proposal text itself outlines learning and intelligence simulation ideas. If I reference the PDF content, I should use a screenshot, but there was an error opening it earlier. I’ll try to open the PDF directly.

## Thoughts
I’m having trouble fetching the desired content, so I’ll turn to other sources with better access. I’ll check AAAI or GitHub for raw versions. For now, I’ll open the AAAI journal version to get the relevant information. Hopefully, this will

## Thoughts
It seems that the open function might be failing because it expects a reference ID from a fetch, but search results aren't

## Thoughts
I can’t open the PDF due to a 403 error. I’ll need to find alternative sources for the primary documents. I see there's a related AI proposal PDF available on cs.swarthmore. Let’s fetch that as an alternative to continue gathering the needed primary information.

## Thoughts
We’ve found accessible PDFs from cs.swarthmore and parhamdata, but we need to use a screenshot tool to analyze them properly. I’ll open one of the PDFs now to create a view ID and then use the screenshot tool for the relevant pages. We can start with the parhamdata PDF.

## Thoughts
We’ve successfully opened the PDF, and now we need to follow the requirement to use the screenshot tool. I’m thinking of capturing pages 0 and 1, as they seem to include relevant content like the title and the first paragraph. I’ll start with those two pages.

## Thoughts
Now that I have the images of key pages, I’ll cite them correctly along with the relevant sources, making sure to reference the web sources. I’ll also pull in authoritative references for cybernetics, Turing, and the Rockefeller Foundation’s role in AI’s beginnings. Time to search for the MIT Press open-access material on cybernetics.

## Thoughts
We’ve got the search snippet and will reference that, even if it’s not a primary source. I’ll also mention the various names in the early 1950s, citing Wikipedia. In the Dartmouth proposal, Shannon and McCarthy edited an important study on automata theory, so I’ll include and cite that.  

I'll organize the response, breaking down factors leading up to the creation of AI and using entity wrappers to help structure the information clearly.
We’ll follow the guidelines and avoid wrapping terms the user directly asks about, like "artificial intelligence." For key figures, I will wrap names such as John McCarthy and Marvin Minsky only once. I’ll discuss the 1955 proposal, addressing confusion over prior terms and the theoretical computing foundation, citing the relevant sources.

I’ll focus on theoretical developments, citing Turing’s work, along with other historical context, while providing disambiguation information. I won't use images here.
I’ll cover the major steps: Advances in early "automatic computers" and stored-program systems, as well as information theory and switching circuits contributions by Shannon in 1948. I’ll also mention neural networks based on McCulloch & Pitts' work. Finally, I’ll reference the Rockefeller Foundation’s involvement and McCarthy's reasoning behind choosing the "AI" term. Citations will come from the proposal, Rockefeller Foundation, and key expert quotes.

## Thoughts
I’ll mention the ETHW oral history but will avoid quoting from it, as it has restrictions. Instead, I’ll look for a more authoritative McCarthy quote about cybernetics—perhaps from his Stanford blog or webpage. I’ll search for the quote regarding why he invented the term "artificial intelligence."

## Thoughts
It looks like I’ve found McCarthy's Stanford review that includes the quote I need. Since it’s on his own page, it’s reliable enough to cite as a primary source. I’ll open it, capture the relevant info, and cite it.

## Thoughts
We’ve got McCarthy’s quote, and it’s perfect for citing on his influence. He mentions Turing and discusses naming AI as neutral. Wikipedia often brings up the term’s neutrality, and we can source it there. The Dartmouth page or Computer History Museum may also support the story, so I’ll check them.

## Thoughts
The CHM event page provides a key statement about the first use of the AI term and its goals, which I'll cite along with McCarthy's review. I’ll also mention predecessors like cybernetics, automata, information theory, and Warren Weaver & Claude Shannon. Discussing cognitive science vs. AI based on McCarthy’s own views is important too—I'll paraphrase thoughtfully to stay within quote guidelines.
To back up the claim about avoiding cybernetics, I'll paraphrase lines 48-49 from McCarthy's review, noting the intention to not directly quote. I'll also ensure that citations appear after the paragraphs, without parentheses. Using markdown headings for clarity, I'll structure the answer with relevant references. I'll start with the naming in the 1955 Dartmouth proposal and 1956 meeting.
I'll reference earlier intellectual movements. First is Turing's computational theory and his machine intelligence test, which McCarthy acknowledges. I'll cite Turing's paper and McCarthy's review.

Next is cybernetics, which influenced early ideas, but McCarthy explicitly distanced AI from it. I'll cite both the RockArch piece and McCarthy's review. We'll also bring in automata theory and information theory with sources from Dartmouth and relevant history.
I'll emphasize the early neural network models, and the proposal mentions "Neuron Nets," referencing key researchers. I'll cite this. Funding was provided by the Rockefeller Foundation for the summer workshop, with the phrase "artificial intelligence" first appearing in their proposal—I'll include citations there too.

The broad research agenda mentioned in the proposal unites various strands of AI work, like language and creativity, and defines why the term stuck. I'll tie it to Rockefeller Foundation references and avoid redundant mentions throughout, but ensure each gets attention in the proper context.
I'll follow the rule to highlight each unique entity only once. Starting with John McCarthy, I'll wrap first mention and leave subsequent mentions in plain text. I'll follow this process for other terms like Dartmouth College (organization), Rockefeller Foundation (organization), and Bell Telephone Laboratories (organization). However, we'll exclude "Computing Machinery and Intelligence" since it's a paper, not a book.

## ASSISTANT
In nonfiction histories, the name **“artificial intelligence”** didn’t appear in a vacuum. It emerged when several *already-active* research threads needed a single banner term—one that was broad enough to cover them, and distinct enough to separate a new community from adjacent movements.

Below are the main developments that contributed to the naming.

---

## 1) Multiple competing labels created a “naming gap”
By the early 1950s, work on “thinking machines” was scattered across partially overlapping labels (notably *cybernetics*, *automata theory*, and *information processing*). Nonfiction accounts emphasize that this fragmentation made it hard to define a coherent research program and attract support under one heading. citeturn6search4

---

## 2) Programmable digital computers made a unified agenda plausible
A key enabling development was the shift from building special-purpose hardware to **programming general-purpose computers**. The 1955 proposal explicitly frames the obstacle as *not* mainly machine capacity, but the inability to write programs that fully exploit available computers. citeturn8view1

entity["people","John McCarthy","computer scientist"] later stressed that the 1956 meeting helped publicly foreground the idea that AI was fundamentally about **programming** computers (not just building clever machines). citeturn12view0

---

## 3) Theoretical foundations in computation and “machine thinking” debates
Nonfiction histories often treat earlier work on computation and the “can machines think?” framing as intellectual groundwork. entity["people","Alan Turing","computer scientist"]’s 1950 paper is a common reference point in that lineage. citeturn0search3  
McCarthy also pointed directly to Turing as having already made the “this is about programming” point, even if it wasn’t widely read at the time. citeturn12view0

---

## 4) Cybernetics was influential—but “AI” was partly a deliberate break from it
A major precursor field was **cybernetics**, associated with feedback, control, and communication. The Rockefeller Archive Center’s historical account explicitly ties entity["people","Norbert Wiener","mathematician"] and the cybernetics tradition to the same mid-century ecosystem that later funded the Dartmouth work. citeturn10view2

But a core *naming* driver, per McCarthy’s own retrospective account, was the desire to **avoid association with cybernetics**, especially its emphasis on analog feedback and the intellectual “turf” around Wiener. citeturn12view0  
So “AI” functioned as both:
- a technical umbrella, and
- a boundary marker separating a new research identity from cybernetics.

---

## 5) Automata theory + information theory were adjacent foundations that needed a broader umbrella
The Dartmouth proposal itself shows how close the organizers were to automata and information theory—e.g., it lists entity["people","Claude Shannon","mathematician"]’s information-theory work and notes an automata volume he and McCarthy were editing. citeturn8view2  
Nonfiction often presents “AI” as the broader term that could *include* automata-style formalisms without being *reduced* to them.

---

## 6) Early neural-network / brain-model research was already part of the agenda
Another active thread was computational neuroscience / early neural nets. The proposal names “Neuron Nets” as one of the main aspects of the “AI problem,” citing existing lines of research and positioning them under the same umbrella. citeturn8view1  
This mattered for naming because it reinforced that the intended field was **pluralistic** (logic, learning, language, neural models), not a single technique.

---

## 7) Field-building and funding pressures pushed toward a crisp, inclusive label
The “AI” label hardened in the context of funding and institution-building. The proposal was submitted to entity["organization","The Rockefeller Foundation","philanthropy; new york"] and explicitly asked for financial support. citeturn8view2  
Later institutional retrospectives note that the foundation received and funded the proposal and that the term was coined in that context. citeturn10view1turn10view2

Similarly, entity["organization","Computer History Museum","history museum; mountain view ca"] summarizes the episode as a 1955 proposal (to Rockefeller) that used what was “apparently the first appearance” of the phrase and laid out a broad program (language, abstractions, problems, self-improvement). citeturn13view0

---

## Why these developments mattered for the *name*
Nonfiction treatments converge on this: the term “artificial intelligence” succeeded because it was **broad enough** to unite multiple technical threads (programming, learning, language, neural nets, computation theory) while also being **politically/disciplinarily useful**—a clean flag distinct from cybernetics and narrower automata framings. citeturn12view0turn8view1

If you want, I can turn this into a short “cause → effect” paragraph suitable for an essay, or a timeline focused specifically on naming-related milestones (1940s–1956).

## USER
What is the history of the concept of artificial intelligence in nonfiction?

## Thoughts
I need to provide a comprehensive history of the concept of AI, relying on current, accurate sources. While images could enhance it, they aren't strictly necessary. I may include key images like Turing, Dartmouth, Deep Blue, AlphaGo if relevant. I'll gather the latest content and ensure proper citations.
I'll explore how the concept of AI has evolved in nonfiction, from early ideas like cybernetics to modern developments like deep learning and regulation. I'll highlight key figures and milestones such as Turing, McCarthy, and Dartmouth, while being careful to follow entity guidelines. No markdown tables.

## Thoughts
I’ll focus on how the concept of AI has evolved in nonfiction, covering key periods like cybernetics, symbolic AI, expert systems, and deep learning. I'll include important milestones such as the Dartmouth workshop and AI winters. For visuals, I’ll include images like the Turing portrait and AlphaGo vs Kasparov.
To properly answer the question, I need to discuss both key events and how the concept of AI has changed over time. I’ll highlight definitional shifts (like the AI effect) and provide examples, citing important statements with sources like Russell & Norvig. I’ll ensure I include dates and important references like the EU AI Act and notable papers.
I’ll conduct a search aiming to gather sources for crucial moments in AI history, like the 1966 ELIZA paper, the 1986 backpropagation breakthrough, AlexNet in 2012, and the 2017 transformer model ("Attention Is All You Need"). I’ll include a query for ChatGPT's 2022 mini launch if needed.
I’ll prioritize searching for important AI developments: the 1986 backpropagation paper, AlexNet in 2012, and the 2017 transformer model. I'll include a second and third round of searches for these topics and also look for ChatGPT's release date and details on GPT-3 and foundation models. No need for ELIZA right now.

## Thoughts
Next, I'll run a search focusing on the release of ChatGPT, GPT-3, and the concept of foundation models. I’ll check sources on their foundation, related research like Stanford's CRFM paper, and the rational agent concept from AI textbooks. This will help capture the key moments in the history of these concepts.

## Thoughts
I’ve gathered sources on ChatGPT, GPT-3, and foundation models. Now, it’s time to outline how the idea of AI has evolved. I'll start with a timeline by focusing on key periods like pre-1956, where cybernetics, mechanistic reasoning, and Turing laid foundational ideas for AI's development.
AI's definition has evolved significantly over time. In the 1950s, it was ambitious and broad, focused on symbolic reasoning. By the 1960s, debates on "thinking machines" and the confusion between understanding and pattern matching grew. The 1970s brought AI winters, narrowing the concept to expert systems. In the 1980s, AI became synonymous with knowledge engineering, then shifted in the late 1980s to a focus on machine learning. Moving into the 2010s, deep learning and data-driven approaches dominated, with AI becoming a representation-learning system and later evolving into generative models post-2022, prompting a focus on creativity, risk, and regulation by the 2020s.
AI's definition has shifted over time, particularly with the "AI effect" — once something is solved, it's no longer considered AI. It's key to mention AI pioneers like Turing, Wiener, McCarthy, Minsky, Shannon, and others alongside organizations like OpenAI and Stanford CRFM. Also, it's important to mention foundational works like *Cybernetics* and *Artificial Intelligence: A Modern Approach*. ChatGPT, GPT-3, and transformers are significant systems/products, but ChatGPT is not an organization, even though it plays a major role in the conversation.
ChatGPT is a product/service, which isn't in the allowed types, so it shouldn’t be entity-wrapped, nor should GPT-3. We can wrap OpenAI, though. The key rule is to mention each key person and organization only once with the wrapper. After that, refer to them normally in plain text.

## ASSISTANT
iturn0image0turn0image1turn0image2turn0image3

The “concept” of artificial intelligence in nonfiction has **shifted repeatedly**. What counts as “AI” in popular science, journalism, and policy writing tends to track (a) the dominant technical approach of the era and (b) what feels like the “frontier” at the time.

Below is the conceptual history as it’s most commonly narrated.

---

## 1) Before “AI”: machine intelligence as computation, control, and communication (1940s–1955)

### AI as “machines that might think”
Nonfiction often starts with **entity["people","Alan Turing","computer scientist; imitation game"]**, whose 1950 paper reframed “Can machines think?” into an *operational* question about behavior (the imitation game). citeturn0search5  
**Conceptual effect:** intelligence becomes something you can discuss in terms of **performance** rather than metaphysics.

### AI as feedback and systems
Another major precursor is **entity["people","Norbert Wiener","mathematician; cybernetics"]** and his book **entity["book","Cybernetics: Or Control and Communication in the Animal and the Machine","wiener 1948 book"]**. citeturn0search2  
**Conceptual effect:** “intelligence” is framed as **goal-directed control** and **communication**, not just logical reasoning.

---

## 2) The concept gets a name and a research identity (1955–1956)

Nonfiction usually treats the naming as the pivotal step: **“artificial intelligence”** appears explicitly in the 1955 Dartmouth proposal, authored by **entity["people","John McCarthy","ai researcher; coined term"]**, **entity["people","Marvin Minsky","cognitive scientist; ai pioneer"]**, **entity["people","Claude Shannon","information theorist"]**, and **entity["people","Nathaniel Rochester","computer scientist; ibm"]**, calling for a summer 1956 study at **entity["organization","Dartmouth College","ivy league college; hanover nh"]. citeturn0search0turn0search4  
**Conceptual effect:** AI becomes an umbrella idea—language, learning, abstraction, and self-improvement all fall under one label.

---

## 3) Early optimism: AI as symbolic reasoning and language (late 1950s–1960s)

In this period, nonfiction often treats AI as **explicit reasoning**: symbols, rules, and “high-level” cognition—plus early language demos.

A canonical example is **entity["people","Joseph Weizenbaum","computer scientist; eliza"]**’s ELIZA (1966). citeturn1search16  
**Conceptual effect:** nonfiction begins to wrestle with a persistent theme—**surface fluency vs. genuine understanding**.

---

## 4) Constraints and “AI winter” narratives: AI as brittle and overpromised (1970s–1990s)

Even when systems worked, they often worked **only in narrow, controlled settings**. Nonfiction histories use this era to introduce a structural idea:

- AI progress is **not linear**; it moves in **boom–bust cycles** tied to funding, credibility, and compute.

**Conceptual effect:** the popular concept of AI narrows from “general intelligence” toward “systems that work reliably in constrained domains.”

---

## 5) Learning takes over: AI as statistical inference and trained models (1980s–2000s)

As nonfiction follows the field’s center of gravity, “AI” increasingly means **learning from data** rather than hand-coded rules.

A key hinge point in many histories is the 1986 backpropagation paper (Rumelhart, Hinton, Williams). citeturn1search1  
**Conceptual effect:** intelligence is reframed as **optimized prediction**—fit a model to data and generalize.

---

## 6) Deep learning era: AI as representation + scale (2010s)

The 2012 ImageNet/AlexNet result becomes a standard nonfiction milestone for why deep learning “won” many perception tasks. citeturn1search2  
**Conceptual effect:** AI becomes associated with **feature learning** (representations learned automatically) and with the triad **data + compute + architecture**.

---

## 7) Transformers and “foundation models”: AI as general-purpose pretrained capability (late 2010s–2020s)

The Transformer paper (“Attention Is All You Need,” 2017) is widely treated as the architectural inflection point behind modern language models. citeturn1search3

Then nonprofit/academic synthesis popularized the idea of **foundation models**—models trained on broad data (often self-supervised) that can be adapted to many tasks, with GPT-3 and BERT as examples. citeturn2search10turn2search1  
**Conceptual effect:** “AI” in nonfiction shifts from “a model for a task” to “a general capability substrate” that can be repurposed via prompting or fine-tuning.

---

## 8) Mass public concept shift: AI as a conversational, generative interface (2022– )

OpenAI’s “Introducing ChatGPT” post (Nov 30, 2022) is frequently treated as the moment the mainstream concept of AI becomes **interactive and generative** for everyday readers. citeturn2search0  
**Conceptual effect:** the public-facing “AI” idea shifts toward *assistant/agent metaphors* (often with more anthropomorphism than the technical reality warrants).

---

## 9) Governance phase: AI as regulated infrastructure (2024– )

Nonfiction increasingly treats AI less as a gadget and more as **governable infrastructure**. The EU’s AI Act timeline (entered into force Aug 1, 2024; staged applicability through 2026/2027) is an example of this shift. citeturn0search3  
**Conceptual effect:** “AI” becomes a **risk-classified category of systems** (what matters is deployment context, impact, accountability), not just a technical method.

---

## The meta-pattern nonfiction emphasizes
A durable nonfiction lesson is definitional drift: **“AI” often names the frontier**. Once a technique becomes reliable and ordinary, it stops being described as “AI” and becomes “software,” “automation,” or “analytics,” while “AI” migrates to whatever is newest (today: foundation/generative models and agentic systems).

If you want, I can rewrite this as:
- a **one-page study timeline** (dates + one-liners), or
- a **concept map** showing how “AI” splits into symbolic AI, machine learning, deep learning, foundation models, and governance frames.

## USER
Could you please provide a timeline of the history of the concept of artificial intelligence in nonfiction?

## Thoughts
The user wants a timeline of AI's development in nonfiction, which will require some up-to-date searches. I’ll gather info on key events and people—like Turing, Dartmouth, Deep Blue, AlphaGo, and ChatGPT. While images could help make it more engaging, they’re not strictly necessary here, but I’ll include them just in case. I'll check major developments including recent regulations like the EU AI Act.
To build a timeline highlighting the evolution of AI in nonfiction, I'll search for key dates and sources, like Dartmouth’s 1955 proposal, Wiener’s Cybernetics (1948), Turing's 1950 article, the 2021 Stanford report, and recent events like the EU AI Act. I'll organize everything with relevant concepts, shifts, and significant works.
I’ll create a timeline covering AI’s major milestones, like the 1973 Lighthill report, 1997's Deep Blue, and 2024’s EU AI Act. I’ll add citations for each claim, keeping them concise with 5 per paragraph and placing them at the end of each bullet. I'll also make sure to properly wrap entities like Turing and Dartmouth College.
I need to ensure each entity (person, place, organization) is wrapped only once in the timeline. After the first mention, I’ll leave them as plain text. I also can't use raw URLs, so I’ll stick to citations instead. I'll track everything carefully to avoid any repeated violations and manage the process efficiently.
To enhance the timeline, I’ll include an image carousel at the top with 4 key images: Turing, Dartmouth 1956, Deep Blue vs Kasparov 1997, and AlphaGo vs Lee Sedol 2016. ChatGPT could be the 5th, but I’ll stick to the 4. I’ll gather images and citations for the timeline now.

## Thoughts
I’ve got sources for key dates like 1948, 1950, 1955, and the updated EU AI Act for 2026. Now I need sources for AlexNet 2012, AlphaGo 2016, Transformer 2017, GPT-3 2020, and other important events like the Lighthill 1973 and ALPAC 1966 reports. I'll search for them now.

## Thoughts
I’ve got sources for ELIZA, Lighthill, backprop, and AlexNet. Now I need to gather sources for Deep Blue vs. Kasparov in May 1997, AlphaGo’s 2016 Nature paper, the Transformer paper from 2017, and other major milestones like GPT-3 (2020), GPT-4 (2023), and the EU AI Act regulation. Time to search again!

## Thoughts
I need to track down sources for the ChatGPT launch, the GPT-4 report, the Foundation Models report, and ALPAC. The timeline of AI history might also include governance aspects. I’ll look for the Stanford CRFM Foundation Model report (2021), OpenAI's ChatGPT blog (2022), GPT-4 (2023), and the Council of Europe AI convention (2024).

## Thoughts
We have sources for the Foundation Models report and ChatGPT, but I need the exact publication dates for both. The OpenAI ChatGPT page probably lists the date (likely November 30, 2022). I'll check there to confirm. Also, I won't include raw URLs—only citations. I'll open the pages and look for the dates.

## Thoughts
I need to check the EU AI Act page for key dates like the entry into force on August 1, 2024, and its applicability. I'll search for terms like “August” or “entered into force” to find the precise details directly from the page.

## Thoughts
I need to develop a timeline for the conceptual evolution of AI using key milestones, from McCulloch & Pitts (1943) to the rise of chatbots and AI regulation by 2024+. I'll categorize these under frames like "cybernetics," "symbolic AI," and "deep learning." Each key date needs proper citations for clarity.
To build a timeline with 15-20 entries, I'll include key milestones like McCulloch & Pitts (1943), Rosenblatt's perceptron (1958), ALPAC (1966), Minsky & Papert (1969), expert systems like XCON (1980), and others. I’ll search for sources and citations to make it well-supported, without going too far into detail.

## Thoughts
I need to find sources related to expert systems like XCON to properly cite them. I’ll search for detailed information on it and ensure I’m using reliable sources. This will help me provide accurate, credible references for the timeline and related entries.

## Thoughts
We need to think about key nonfiction works like Wiener (1948), Turing (1950), or Weizenbaum (1976), which help describe how AI was perceived outside of technical circles. These could anchor various periods in the timeline, but they're not strictly necessary. However, for a comprehensive overview, mentioning some books would be helpful, particularly for the "concept of AI" as it appeared to the public.
I'll structure the timeline focusing on key milestones: starting with "Cybernetics" in 1948, Turing’s paper in 1950, then major dates like the Dartmouth proposal (1955), Perceptrons, ELIZA, XCON, and breakthroughs like Deep Blue and GPT-4. Conceptual shifts like from symbolic AI to statistical learning will also be part of this. Citations will go at the end of paragraphs or in bullet points, and I’ll avoid raw URLs or placing citations inside bold text.
Entities include people like Norbert Wiener and Alan Turing, but non-human entities like IBM and Deep Blue may not fit entity types for people or products. Dartmouth College is a point of interest, and books like "Cybernetics" and "Artificial Intelligence: A Modern Approach" are valid book entries. Research papers, however, don’t match entity types, so I won’t wrap them as entities.
To meet the requirement, I need to wrap each identifiable entity once — like books, people, companies, and places. For example, "Cybernetics" is a book, and "Artificial Intelligence: A Modern Approach" is a book, but I won’t wrap blog posts like "Introducing ChatGPT." There are many names, but I’ll ensure each entity is mentioned only once in the timeline. It’s a bit tedious, but manageable.
To keep the timeline manageable, I'll focus on key figures like McCulloch and Pitts, Turing, McCarthy, and others, while reducing references to authors. For examples like AlexNet and the EU AI Act, I’ll mention just the relevant organizations or main names, but avoid repetitive wrapping. I'll also ensure entities aren’t wrapped unnecessarily.

## ASSISTANT
iturn0image0turn0image1turn0image2turn0image3

Below is a **timeline of how the *concept* of artificial intelligence is framed in nonfiction** (popular science, history of computing, journalism, policy writing). The point isn’t just “what happened,” but **how nonfiction tends to *define* AI in each era**.

---

## Timeline: the evolving concept of AI in nonfiction

### 1940s: “intelligence” as **control + communication**
- **1943 — Neural logic models appear**: early formal neurons make “mind as machine” mathematically discussable (a conceptual ancestor of neural nets). citeturn6search8  
- **1948 — “Cybernetics” frame**: nonfiction often treats AI-adjacent ideas as **feedback, control, and communication** in animals and machines. entity["people","Norbert Wiener","mathematician; cybernetics"]’s *entity["book","Cybernetics: Or Control and Communication in the Animal and the Machine","wiener 1948 book"] is the flagship. citeturn0search0turn0search4

### 1950s: AI becomes a named research program
- **1950 — “Can machines think?” becomes an operational question**: entity["people","Alan Turing","computer scientist; turing test"] reframes the debate toward **behavioral criteria** (what a machine can do, not what it “is”). citeturn0search5turn0search9  
- **1955–1956 — “Artificial intelligence” is named and scoped**: the Dartmouth proposal explicitly uses the term and bundles problems like learning, language, and abstraction under one umbrella—crucial for how nonfiction later narrates “AI” as a field. entity["people","John McCarthy","ai researcher; dartmouth"] and collaborators propose the 1956 summer study at entity["point_of_interest","Dartmouth College","hanover nh usa"]. citeturn0search2turn0search6  
- **1958 — “Learning machines” enter the story**: the perceptron gives nonfiction an early template for AI as **brain-inspired learning** (not only rules/logic). entity["people","Frank Rosenblatt","psychologist; perceptron"]. citeturn6search5

### 1960s: AI as **symbols, language, and conversation**
- **1966 — Chat-like interaction becomes a public-facing trope**: entity["people","Joseph Weizenbaum","computer scientist; eliza"]’s ELIZA becomes a recurring nonfiction example for **anthropomorphism** (people attributing understanding to surface fluency). citeturn1search0turn1search20  
- **1969 — The “limits of simple neural nets” enters the canon**: *Perceptrons* is frequently cited in nonfiction as shaping skepticism about early neural approaches (and reinforcing symbolic approaches for a time). entity["people","Marvin Minsky","cognitive scientist; ai pioneer"] co-authors *entity["book","Perceptrons","minsky papert 1969 book"]. citeturn6search3

### 1970s: “AI” becomes associated with **overpromising and brittleness**
- **1973 — Formal critique → “AI winter” storyline**: the entity["people","James Lighthill","mathematician; lighthill report"] report is often used in nonfiction as evidence that early AI claims outpaced real-world robustness, contributing to funding pullbacks. citeturn1search5turn1search21turn1search17

### 1980s: AI as **expert knowledge encoded in rules**
- **1980–1981 — Expert systems define “practical AI” in industry writing**: systems like XCON/R1 become nonfiction’s example of AI as **knowledge engineering** (if–then rules + domain experts), not “general intelligence.” citeturn7search0turn7search1  
- **1986 — Backpropagation modernizes the “learning” concept**: nonfiction histories often treat this as a hinge that makes neural networks trainable at scale (setting up the later deep learning story). citeturn1search2

### 1990s: AI as **narrow superhuman performance**
- **1997 — Deep Blue vs. Kasparov becomes a cultural symbol**: nonfiction frames this as “machines beating humans,” while also underscoring that it’s **domain-specific** intelligence. entity["company","IBM","technology company"] vs entity["athlete","Garry Kasparov","chess world champion"]. citeturn2search4turn2search8

### 2000s: AI as **data + statistical learning + deployment**
- **2005 — Robotics/autonomy becomes a public benchmark again**: the DARPA Grand Challenge helps nonfiction reframe AI as **perception + control in messy environments** (not just games or rule bases). citeturn7search2turn7search6

### 2010s: AI becomes synonymous with **deep learning at scale**
- **2012 — “Deep learning works (if you scale it)” becomes the headline**: ImageNet/AlexNet is widely used in nonfiction as the moment AI shifts from feature engineering to **learned representations** as the default story. citeturn1search3turn1search7  
- **2016 — AlphaGo reframes AI as search + deep nets + self-play**: nonfiction treats this as a breakthrough combining learning and planning in a way that “feels strategic.” entity["company","DeepMind","ai research lab"]’s AlphaGo defeats entity["athlete","Lee Sedol","go player"] in a widely covered match. citeturn2search1turn2news50  
- **2017 — Transformers shift the concept of language AI**: nonfiction increasingly explains progress in language as an architecture + scale story (attention/transformers). citeturn2search2turn2search6  
- **2018–2019 — “Pretraining” becomes mainstream**: BERT is a common nonfiction milestone for “general language representations” learned from large corpora. citeturn7search3turn7search7

### 2020s: AI as **foundation models**, mass adoption, and regulation
- **2020 — “Few-shot / prompting” enters the public narrative**: GPT-3 popularizes the idea that one big model can do many tasks via prompts (a conceptual shift from “one model per task”). citeturn2search3  
- **2021 — “Foundation models” as a unifying concept**: entity["organization","Stanford Center for Research on Foundation Models","stanford research center"] publishes a major synthesis that pushes the idea of **general-purpose pretrained models** as a new paradigm (and spotlights systemic risks). citeturn3search4turn4view1  
- **Nov 30, 2022 — Generative AI becomes a consumer interface**: entity["company","OpenAI","ai research company"] releases ChatGPT (research preview), driving nonfiction to frame AI as a **conversational, general-purpose tool**—and to focus more on hallucinations, misuse, and social impact. citeturn4view0  
- **2023 — “Frontier model” framing hardens**: the GPT-4 technical report is commonly cited in nonfiction to discuss capability scaling, evaluation, and safety governance around highly capable general models. citeturn3search2turn3search6  
- **2024 — AI becomes governed infrastructure (international)**: the entity["organization","Council of Europe","intergovernmental organization"] opens a binding AI treaty for signature, reinforcing nonfiction’s shift toward AI as **human-rights-and-rule-of-law governance**. citeturn3search3turn3search19  
- **2024–2027 — AI becomes governed infrastructure (EU regulatory timeline)**: the entity["organization","European Union","political and economic union"]’s AI Act enters into force (Aug 1, 2024) with staged applicability (notably 2025–2027 obligations). citeturn5view0turn5view1

---

## One-sentence summary of the whole arc
Nonfiction’s concept of AI moves from **control systems** → **symbolic reasoning** → **knowledge/rules** → **statistical learning** → **deep learning at scale** → **foundation models as general-purpose infrastructure** → **governed socio-technical systems**. (The “what counts as AI” tends to track whatever feels like the current frontier.)

If you want, I can also provide:
- a **shorter 10-item “study timeline”**, or  
- a **timeline focused only on nonfiction themes** (e.g., “anthropomorphism,” “AI winter,” “black box,” “alignment,” “regulation”), rather than technical milestones.

## USER
What is the historiography of artificial intelligence in nonfiction?

## Thoughts
I need to dive into historiography, exploring how histories are written, the shifts in debate, sources, and methodologies. For a deeper response on AI's historiography, I’ll pull in up-to-date works post-2025. I’ll include books like *The Quest for Artificial Intelligence* and *The Myth of Artificial Intelligence*, then back it up with mainstream sources and academic articles.
I need to provide a broad view of historiography in AI, explaining its key themes—like the heroic inventor narrative, hype cycles, sociopolitical factors, and the shifts from symbolic to statistical AI. I’ll touch on important figures and organizations, making sure to use each entity only once to maintain clarity.
I should list entities and wrap them only in their first mention, then use their last name or pronouns for later references. Since the user asked about "artificial intelligence" and not a specific entity, I can avoid wrapping names after the first use. I'll need to gather more info, so I'll do that now.

## Thoughts
I need to focus on more authoritative sources, like Cambridge, ACM, and AAAI, for the historiography of AI. Haigh’s article on AI winters and Mirowski's review of McCorduck look good. I'll also look for sources on AI as a boundary object and other key history works for a stronger foundation.
I’m considering books like *The Myth of Artificial Intelligence* and *The Alignment Problem*, though these are critiques more than histories. I also need to include cultural histories like *Ghost Work* and works about labor. I'll search for resources around AI historiography, Haigh’s work, and critical perspectives.

## Thoughts
I’ve got strong sources for Haigh and Boden, and a Mirowski review of McCorduck. Now I need more on Nilsson and McCorduck. I'll dive into historiographical approaches like internalist vs externalist and Whig history. It's essential to include sources critiquing the AI winter myth as well. Let me search more for critical histories and STS perspectives.

## Thoughts
I've got Cambridge HPS project and the "Histories of Artificial Intelligence" special issue for historiography. I should cite that, along with Pasquinelli’s book for social history. For labor, I’ll reference "Ghost Work" by Gray & Suri and could fetch publisher sources. Crawford’s *Atlas of AI* is important for social history too.

## Thoughts
I’ll define historiography here as the study of how AI history has been written, focusing on genres, methods, and significant debates. I’ll break it down by major periods:   
1) Early insider narratives (1950s-80s) centered on myths and scientific progress, citing McCorduck (1979) and Nilsson (2009).  
2) Later hype and boom-bust cycles (1990s-2000s) with Haigh challenging the "AI winters" myth. I'll include citations for Haigh's work too.
I’ll cover how social and political factors come into play in recent AI histories, focusing on labor and infrastructure with works like *Ghost Work* (2019) and *Atlas of AI* (2021), and also mention critical genealogies from the past decade. The Cambridge Mellon Sawyer project and *Histories of AI* will be referenced to show how current historiography moves beyond myth-making, shifting away from US-centric narratives. I'll also touch on rhetorical patterns in AI origins, citing sources like Quote Investigator and CACM.
I’ll highlight some key concepts like presentism—where the current LLM wave is read backward—and the debate between "great man" theories and collective infrastructure. Corporate branding, especially around LLMs as AI, will also be explored, referencing works like Haigh’s commentary on branding. I’ll cover primary sources vs. oral histories and include regions and disciplines like cybernetics vs. AI. A simple, clear historiography map with bullet points or a mini table seems useful.
For the table, I’ll list works with entity wrappers, ensuring each entity appears only once. We'll refer to texts generically without repeating names outside of the table. Key books and authors can be wrapped in the table, and citations should be links. The term "historiography" refers to the writing of history—I'll cite Britannica. I’ll also mention McCorduck's "Machines Who Think" (1979) and Nilsson’s book (2009/2013), citing the appropriate sources. Haigh's works in CACM will also be included.
The user is asking about the "historiography of AI in nonfiction," which seems to refer to how AI history is written within nonfiction texts—primarily in English-language books and articles. I'll define this, map out major historiographical traditions with examples, highlight debates, and discuss how to analyze nonfiction AI histories. I'll include a reading list and note key works by authors and organizations without overloading with entities. Entities like "Communications of the ACM" will be treated as organizations.
I’ll highlight certain books like *Machines Who Think* and *The Quest for Artificial Intelligence*, while ensuring citations for each. I need to be mindful of entity-wrapping rules and avoid unnecessary repetition of names like Turing and Dartmouth College. I'll carefully balance mention of key figures and entities, wrapping them only once.
I’ll carefully wrap entities like *BJHS Themes* and avoid wrapping academic articles since they don’t count as “media.” For the reading list with works and style, I'll limit entities to once and reference them appropriately, avoiding repetition. Citations will come from reliable web sources, ensuring it's clear where each piece originates.
I'll define historiography and add context about evolving AI histories. Major "schools" include the foundational myth (Turing and Dartmouth), insider accounts (McCorduck, Nilsson), the boom-bust narrative (with Haigh's revisionist views), socio-political perspectives (Ghost Work, Atlas), and global power dynamics (Cambridge seminar). For citations, I'll pull from relevant sources.
In AI historiography, scholars often debate what defines AI, whether it's a progress narrative or focuses on infrastructure, and whether the debate centers on ideas or institutions like funding organizations and labs. Other issues include a U.S.-centric versus global perspective, and what sources to use, such as technical papers and oral histories.

## ASSISTANT
## What “historiography” means here  
**Historiography** is the study of **how history gets written**—what sources authors rely on, what they emphasize or omit, and what interpretive frameworks they use. citeturn3search7

So, the historiography of *artificial intelligence in nonfiction* is not “the history of AI,” but **the history of nonfiction narratives about AI**: origin stories, periodizations (e.g., “AI winters”), heroes/villains, and the social/political meanings attached to “AI” over time.

---

## The main historiographical “schools” in AI nonfiction

### 1) Origin-myth and “founding moment” histories  
A very common nonfiction template anchors AI to a few emblematic “birth” events—especially **entity["organization","Dartmouth College","hanover, nh, us"]** (as a field-defining convening) and **entity["people","Alan Turing","computer scientist; 1950 imitation game"]** (as a philosophical/operational starting point). This approach is tidy and teachable, but it can over-center a small set of actors and underplay parallel lineages and infrastructures.

**What it tends to produce:** linear “breakthrough → breakthrough” stories and a strong US/elite-lab focus.

---

### 2) Insider / participant histories (lab culture + personal memory)  
These are written by people close to the field (or deeply embedded with its protagonists) and often become the *canon* that later nonfiction repeats.

Representative examples:
- **entity["book","Machines Who Think: A Personal Inquiry into the History and Prospects of Artificial Intelligence","mccorduck 1979 book"]** by **entity["people","Pamela McCorduck","author; ai historian"]**, frequently described as an early “modern history” of AI in book form. citeturn3search22turn3search6  
- **entity["book","The Quest for Artificial Intelligence","nilsson 2009 book"]** by **entity["people","Nils J. Nilsson","ai researcher; author"]** (published by Cambridge University Press), an influential retrospective that reads like a field memoir crossed with a technical survey. citeturn0search12turn0search16  

**Strength:** detailed texture and strong internal understanding.  
**Bias risk:** hero narratives, “progress as destiny,” and selective memory.

---

### 3) “Boom–bust” periodization and the AI-winter storyline  
A second major nonfiction frame treats AI history as **hype cycles**: optimism → overpromising → disappointment → funding cuts → revival. It’s compelling, but the dates and causal stories are often simplified.

A notable historiographical revision is **entity["people","Thomas Haigh","historian of computing"]**’s argument (in **entity["organization","Communications of the ACM","acm magazine"]**) that some commonly repeated “first AI winter” narratives don’t match the funding and institutional record as cleanly as people claim. citeturn1search0turn1search16  

**Why this matters historiographically:** it shows that “AI winter” is not just a neutral description; it’s a *story device* used to explain reputational swings and to justify new waves.

---

### 4) Genealogies of disciplines and institutions (AI as field-making)  
This approach asks: how did “AI” become an academic and professional identity? Here the emphasis is on **departments, conferences, funding agencies, and disciplinary boundary work**, not just algorithms.

Haigh’s “conjoined twins” argument—that AI and computer science co-developed in institutional terms—fits this genre. citeturn2search0turn2search4  

---

### 5) Socio-technical and political-economy histories (labor, extraction, infrastructure)  
More recent nonfiction (and adjacent scholarship written for broad audiences) shifts the unit of analysis from “the algorithm” to the **full socio-technical system**: data supply chains, labor, energy, geopolitics, and governance.

Representative examples:
- **entity["book","Ghost Work","gray suri 2019 book"]** by **entity["people","Mary L. Gray","anthropologist; author"]** and **entity["people","Siddharth Suri","computer scientist; author"]**, foregrounding the hidden human labor that keeps “automated” systems functioning. citeturn3search0turn3search12  
- **entity["book","Atlas of AI","crawford 2021 book"]** by **entity["people","Kate Crawford","researcher; ai and society"]**, framing AI as an extractive industry (materials, energy, labor, data). citeturn3search1  
- **entity["book","The Eye of the Master","pasquinelli 2023 book"]** by **entity["people","Matteo Pasquinelli","author; media theorist"]**, offering a “social history” lens. citeturn2search1  

**Historiographical consequence:** the “main events” become supply chains, platforms, and governance—less chess/Go spectacle, more infrastructure.

---

### 6) “Plural origins” and power-oriented genealogies (global + longer arcs)  
A newer strand explicitly argues that standard origin myths are too narrow and that AI should be situated in **deeper histories and broader geographies**, treating AI as a “genealogy of power” rather than a single invention story. The **University of Cambridge**’s seminar project and resulting **entity["organization","BJHS Themes","history of science journal"]** special issue are direct statements of this agenda. citeturn2search9turn2search13  

---

## Recurrent debates that shape AI nonfiction (and your understanding)

### “What counts as AI?” is itself a historical battleground  
Nonfiction repeatedly notes a boundary-shifting phenomenon sometimes summarized as: when something works reliably, people stop calling it AI. That idea has a traceable quote-history and is used to explain why “AI” feels like a moving target. citeturn2search3turn2search23  

### Presentism vs. historical specificity  
Many contemporary accounts read earlier AI through today’s lens (especially post-LLM). Historiographically, that’s risky: it can flatten old debates (symbolic vs statistical vs cybernetics) into a single march toward “today’s AI.”

### Great people vs. great systems  
Older popular histories often foreground a handful of charismatic researchers. Newer work emphasizes **institutions, funding structures, datasets, labor markets, and corporate strategy** as causal forces.

---

## How to *do* historiography of AI nonfiction (practically)
If you’re writing a historiography section (for a paper or project), do three passes on each source:

1) **Genre + positionality**  
   Is it insider memoir, journalistic synthesis, policy argument, or critical social theory?

2) **Periodization choices**  
   What are the author’s “turning points” (Dartmouth, winters, deep learning, foundation models)? What gets sidelined?

3) **Source base**  
   Are they using primary documents, oral history, corporate PR, or mostly secondary retellings? (A short guide from UC Berkeley on reading historiography is useful for this checklist style of analysis.) citeturn3search15  

---

If you want, I can produce a 1–2 page annotated historiography outline (themes + representative works + “what each lens explains well / poorly”) tailored to your assignment’s level (high school, undergrad, grad).

## USER
Could you please provide a timeline of the historiography of artificial intelligence in nonfiction?

## Thoughts
I need to create a timeline of AI history, charting how it's been written over time. I'll focus on shifts in narrative style—from early cybernetics to the latest generative AI. I'll cite key works, authors, and historical contexts, but avoid including raw URLs and unnecessary images. I'll gather recent data and verify the publication dates.

## Thoughts
I need to gather works focusing on the history and narratives of AI, starting with key milestones. Pamela McCorduck's 1979 "Machines Who Think" seems crucial, but I also need to highlight early cybernetics, Turing’s 1950 work, and later academic histories, like Nilsson's 2009 piece. Inclusion of retrospectives like "The Mind's I" or "The Very Idea" might also help.
I want to check the publication years for several important AI history books: Michael Wooldridge's "A Brief History of AI" (2020/2021), Kate Crawford's "The Atlas of AI" (2021), "Ghost Work" (2019), and "The Eye of the Master" (2023). I'll search for these titles to confirm the publication dates and cite them accurately.

## Thoughts
I want to gather authoritative sources for accurate publication dates—like Yale, Macmillan, and Cambridge—rather than platforms like Amazon. Regarding historiography, I'll focus on the writing of AI history, starting with early retrospectives, possibly in the 1960s. Turing’s 1950 work and "Cybernetics" are foundational but not truly historiography.
The timeline of AI historiography focuses on how nonfiction narratives about AI evolved. Starting with 1950s-60s "future-facing" narratives in popular media, we can trace major milestones: von Neumann’s 1958 "The Computer and the Brain," Turing’s 1950 ideas, the Dartmouth proposal, McCorduck's 1979 history, and 1980s expert systems books. Citations will be necessary.
For the 1990s, the critical "AI winter" narrative solidified, while 2009 saw Nilsson's authoritative history. The 2010s introduced more accessible histories, like Melanie Mitchell's 2019 book. By 2021, Wooldridge and Crawford brought new perspectives. The 2023 works, including Haigh's and BJHS special issue, reflect updated views.
I’m considering mentioning works from 2023-2024, like "The Coming Wave," but it isn't strictly history. I should include books like "Machines of Loving Grace" and "Genius Makers," which provide journalistic takes on AI. These add to the discussion of AI, but I still need to search for citations.

## Thoughts
I’ve got some sources, but they aren’t all ideal. For "Machines of Loving Grace," I might use the Ecco publisher page instead of Amazon. For Markoff's book, HarperCollins could be a better source. I'll search for those publisher pages to get more reliable citations.

## Thoughts
When considering the historiography of AI, we can break it down into key phases. 

From the 1940s-60s, AI was portrayed as imminent, mainly through press and scientists’ conceptual works. In 1979, McCorduck’s comprehensive narrative history marks a big shift. In 1983, the "Fifth Generation" AI competition influenced the narrative within historiography, followed by the influence of milestone events like Deep Blue in 1997. The "AI winter" period in the 1990s-2000s helped establish the current narrative.
To approach the timeline of AI historiography, I’ll need to cite sources that help define critical phases, like Haigh for the “AI winter” concept, and Nilsson’s 2009 work.

I’ll also identify important works that bridge particularly significant viewpoints, like Markoff's "Machines of Loving Grace" from 2015, and Mitchell's 2019 guide. Lastly, it’s important to clarify that some works fall into the category of "history writing about AI" rather than historiography itself. I’ll make it clear by categorizing pivotal works in various phases.
I need to be careful with entity wrapping—each unique name, such as books or authors, can only be wrapped once. While identifying multiple books and authors, I must avoid repeating the same entity. The entity-wrapping rule means when mentioned again, they’ll appear as plain text, though the user won’t directly see the wrapping.
The rule is to highlight each unique entity just once. It doesn't stop me from mentioning the same entity again, but I must avoid wrapping it again. So, the first mention gets wrapped, and subsequent ones appear as plain text. Every identifiable entity must be wrapped at least once to follow the rules.
I can organize the timeline using a markdown table, but I need to keep entity wrapping simple by ensuring each entity is wrapped only once. Tables are fine as long as entity use is consistent, and citations should be placed at the end of paragraphs. URLs should not appear in the text unless directly asked. For each publication, I'll provide the appropriate citation from library or publisher sources.

## Thoughts
The timeline of AI history in nonfiction unfolds in key shifts:

- 1940s-60s: Origin myths forming, not yet history.
- 1979: McCorduck defines canonical narrative.
- 1983: Geopolitical shift with Fifth Generation.
- 2009: Nilsson’s technical retrospective.
- 2015: Markoff explores cybernetics vs AI.
- 2019-2021: Wave of public explanation with works like Mitchell, Ghost Work.
- 2023: Haigh, academic revisionism; Pasquinelli’s social history.
- 2024–2026: Post-ChatGPT revisions, focus on regulation.
2022 saw generative AI spark new debates in AI histories. It's worth mentioning as a key inflection point, though the citation could be tricky. If necessary, it could be linked to sources discussing ChatGPT, using non-raw citations. A timeline might work well for presenting these shifts.
Here’s a clear timeline of AI historiography:

- 1948-1956: "Field-as-future" origin myths emerge.
- 1979: McCorduck's "participant history" with *Machines Who Think*.
- 1983: Fifth Generation and "geopolitical competition."
- 2009: Nilsson offers "technical insider synthesis."
- 2015: Markoff dives into "two traditions/cultural history."
- 2019: Calibration and hype skepticism (Mitchell, *Ghost Work*).
- 2021: Accessible field history and deep learning mavericks.
- 2023: Revisionist genealogies (Haigh, BJHS, Pasquinelli).
- 2024-2026: Post-foundation-model historiography.
I need to ensure each entity is mentioned only once, but still provide a representative list. Key entities include:

- Books: *Machines Who Think*, *Fifth Generation*, *The Quest for Artificial Intelligence*, *Machines of Loving Grace*, *Artificial Intelligence: A Guide for Thinking Humans*, *Ghost Work*, *A Brief History of Artificial Intelligence*, *Genius Makers*, *Atlas of AI*.
  
- People: Pamela McCorduck, Edward Feigenbaum, Nils J. Nilsson, John Markoff, Melanie Mitchell, Mary L. Gray, Siddharth Suri, Michael Wooldridge, Cade Metz, Kate Crawford, Thomas Haigh, Matteo Pasquinelli.

- Organizations: BJHS Themes, University of Cambridge. You could also consider the Mellon Sawyer Seminar, though I'm unsure.
For "Communications of the ACM," it's a publication but doesn't fit the allowed entity types like magazine or journal. So, I'll reference ACM as an organization instead. Similarly, "BJHS Themes" is also a journal, so it won't be wrapped, but the university names like "University of Cambridge" and "Dartmouth College" are allowed entities, so they’ll be considered organizations.

I’ll start my response with a brief definition of historiography, then create the timeline table, following with interpretive notes on narrative shifts. I’ll include citations where needed—avoiding overwhelming the reader with too many.

No image or web UI elements, just in-text citations for clarity. Let's proceed from here.

## ASSISTANT
## What this timeline is (historiography, not “AI history”)
**Historiography** is the study of **how history gets written**—what narratives, sources, and interpretive frames authors use. citeturn4search0

So a “timeline of the historiography of AI in nonfiction” tracks **how nonfiction authors have narrated AI over time** (founding myths, hype-cycle stories, insider memoirs, critical socio-technical accounts, and recent revisionist/global turns).

---

## Timeline: historiography of AI in nonfiction (major narrative phases)

| When | What changes in nonfiction history-writing about AI | Representative works (as “historiographical markers”) |
|---:|---|---|
| **1950s–1960s** | **Field-building origin stories begin** (AI framed as a new research program, often told as a “soon we’ll solve intelligence” story). Later nonfiction frequently inherits these early framings as *origin myths*. | (Not yet “histories” so much as agenda-setting narratives; this is the *pre-historiography* stage.) |
| **1979** | **Participant/insider narrative history becomes a recognizable genre**: AI is told through labs, personalities, and research culture, producing a canon others repeat. | entity["book","Machines Who Think","mccorduck 1979 book"] by entity["people","Pamela McCorduck","science writer; ai history"]. citeturn0search16turn0search4 |
| **1983** | **Geopolitics + “race” framing** enters popular AI nonfiction strongly: AI history is told via national competition, industrial strategy, and “next generation” computing initiatives. | entity["book","The Fifth Generation","feigenbaum mccorduck 1983"] by entity["people","Edward Feigenbaum","computer scientist; expert systems"] (with McCorduck). citeturn2search12 |
| **2009** | **Technically grounded “field history” consolidates**: nonfiction histories increasingly aim to be systematic (ideas, methods, milestones), not just anecdotal. | entity["book","The Quest for Artificial Intelligence","nilsson 2009 book"] by entity["people","Nils J. Nilsson","ai researcher; historian"] (Cambridge Univ. Press). citeturn0search1turn0search17 |
| **2015** | **“Two traditions” and cultural lineage histories**: nonfiction starts reweaving AI into longer arcs (cybernetics, counterculture, robotics, human–machine relations), complicating the single-origin “Dartmouth-only” tale. | entity["book","Machines of Loving Grace","markoff 2015 book"] by entity["people","John Markoff","journalist; technology writer"]. citeturn3search12 |
| **2019** | **Calibration + “limits” and “hidden labor” frames sharpen**: nonfiction pushes back on hype and centers the *work* and *systems* behind “automation.” | entity["book","Artificial Intelligence: A Guide for Thinking Humans","mitchell 2019 book"] by entity["people","Melanie Mitchell","computer scientist; science author"]. citeturn3search17  • entity["book","Ghost Work","gray suri 2019 book"] by entity["people","Mary L. Gray","anthropologist; labor studies"] and entity["people","Siddharth Suri","computer scientist; labor platforms"]. citeturn1search8turn1search0 |
| **2021** | **Diverging popular historiographies**: (a) accessible “here’s the whole arc” histories; (b) hero-centered “deep learning mavericks” narratives; (c) political-economy / extractive-infrastructure critiques become mainstream nonfiction AI history. | entity["book","A Brief History of Artificial Intelligence","wooldridge 2021 book"] by entity["people","Michael Wooldridge","computer scientist; ai researcher"]. citeturn3search5  • entity["book","Genius Makers","metz 2021 book"] by entity["people","Cade Metz","journalist; technology writer"]. citeturn2search6  • entity["book","Atlas of AI","crawford 2021 book"] by entity["people","Kate Crawford","researcher; ai policy"]. citeturn1search1 |
| **2020–2023** | **Academic historiography explicitly reorients**: “AI history” is reframed as plural, global, and power-inflected—less “great men and breakthroughs,” more institutions, infrastructures, and governance. | entity["organization","University of Cambridge","university; cambridge uk"] hosts a Mellon Sawyer seminar (May 2020–Dec 2021) that yields a BJHS Themes special issue (published Dec 2023). citeturn0search7turn0search19  • Special-issue framing: “genealogy of power” and “plural genealogies” critique standard origin myths. citeturn0search3 |
| **2023** | **Revisionism about the standard story structures** (especially “AI winter” periodization) gains high visibility: some long-repeated narratives are challenged as oversimplified or empirically weak. | entity["people","Thomas Haigh","historian; computing history"] argues “There was no ‘first AI winter’” (published 2023). citeturn0search6turn0search2 |
| **2023** | **Social history of AI intensifies**: AI is narrated as management technology, surveillance, and labor organization—less “machine minds,” more political economy. | entity["book","The Eye of the Master","pasquinelli 2023 book"] by entity["people","Matteo Pasquinelli","media theorist; ai history"]. citeturn1search15turn1search11 |

---

## What this timeline shows (the big historiographical shift)
Across late-20th-century to 2020s nonfiction, the dominant “how we write AI history” trend is:

1) **From**: origin myths + charismatic labs + milestone demos  
2) **To**: socio-technical systems (data, labor, energy, platforms) + governance + global/longer genealogies  
3) **Plus**: revisionist work that questions the neat “AI winter / revival” storytelling. citeturn0search6turn0search3

---

If you tell me what kind of assignment you’re doing (e.g., a historiography essay vs. a presentation), I can reformat this into either:
- an annotated bibliography organized by historiographical “schools,” or
- a tighter 8–10 point timeline with one sentence of “what changed in the narrative” per item.

## USER
What is the significance of artificial intelligence in nonfiction?

## ASSISTANT
## Significance of artificial intelligence in nonfiction

AI is significant in nonfiction for two overlapping reasons:

1) **It is a major real-world force** (economic, political, cultural), so nonfiction has to cover it.  
2) **It challenges nonfiction’s own norms** (truth, authorship, evidence, trust), so nonfiction has to adapt.

Below are the main dimensions of that significance.

---

## 1) AI is now “infrastructure,” not a niche technology
Nonfiction treats AI as significant because it’s embedded in:
- hiring and HR screening
- credit, insurance, and fraud detection
- medical triage and imaging support
- policing/surveillance and border systems
- search, recommendations, moderation, advertising

This turns AI into a standard topic for investigative reporting, policy writing, and social analysis.

---

## 2) It reshapes work and institutions
AI’s significance is not just automation; it changes *how decisions are made*:
- decisions become more **scored, ranked, and optimized**
- responsibility can become **diffuse** (“the model decided”)
- new governance functions emerge (audit, compliance, monitoring)

Nonfiction covers AI because it changes the **structure of accountability** inside institutions.

---

## 3) It alters the information environment nonfiction relies on
AI increases the volume and velocity of content:
- synthetic text and imagery
- spam and persuasion at scale
- faster production of “good-enough” summaries and articles

For nonfiction, this raises the stakes of:
- source verification
- provenance tracking
- editorial standards

---

## 4) It forces new ethical and political questions
Nonfiction is where the public argument happens about:
- fairness and discrimination
- privacy and surveillance
- misinformation and manipulation
- safety, misuse, and security
- ownership and intellectual property
- concentration of power (data/compute/model control)

AI is significant because it creates **new categories of contested governance**.

---

## 5) It changes nonfiction practice (research, writing, and credibility)
AI tools affect nonfiction creators by:
- accelerating background research and drafting
- enabling new workflows (transcription, translation, summarization)
- creating new risks (plausible-but-wrong text, fabricated citations)

This makes “how the piece was made” more relevant—methods disclosure and fact-checking become more central.

---

## 6) It pushes nonfiction toward more precise language
As AI becomes culturally loaded, stronger nonfiction distinguishes:
- *ML model* vs *LLM* vs *rules engine*
- *prediction* vs *understanding*
- *generation* vs *truth*
- *capability demo* vs *reliable deployment*

This precision is itself significant: it shapes public literacy and policy outcomes.

---

### Bottom line
AI is significant in nonfiction because it is both:
- a **transformative subject** (changing society), and
- a **pressure test** for nonfiction’s core commitments (truth, evidence, accountability, authorship).

If you tell me the type of nonfiction you mean (school essay, journalism, policy, business), I can turn this into a tighter thesis paragraph with supporting examples tailored to that genre.

## USER
What is the importance of artificial intelligence in nonfiction?

## ASSISTANT
## Importance of artificial intelligence in nonfiction

AI is important in nonfiction for two reasons at once:

1) **AI is shaping reality** (economies, institutions, media), and nonfiction’s job is to explain reality.  
2) **AI is reshaping nonfiction itself** (how research and writing are done, and how trust is earned).

### 1) It’s a major subject because it’s embedded in everyday systems
Nonfiction treats AI as important because it is already part of:
- hiring and HR screening
- credit, insurance, fraud detection
- medical imaging and triage support
- search, recommendations, advertising
- moderation, surveillance, and security tooling

These systems influence opportunity, resources, and rights—core nonfiction terrain.

### 2) It changes how decisions are made and who is accountable
AI pushes institutions toward:
- **scored/ranked** decisions (risk scores, eligibility flags)
- **automation of judgment** at scale
- **diffuse responsibility** (“the model decided,” vendor blame, unclear oversight)

Nonfiction covers AI because it changes governance and accountability, not just technology.

### 3) It alters the information ecosystem nonfiction depends on
AI increases:
- the volume of content (synthetic text/images)
- the ease of persuasion and misinformation
- the importance of provenance, verification, and sourcing

This matters because nonfiction relies on stable norms of evidence and credibility.

### 4) It creates new ethical, legal, and policy stakes
Nonfiction is where public debate happens about:
- bias and discrimination
- privacy and surveillance
- security misuse and fraud
- intellectual property and ownership
- safety and regulation

AI is important because it forces societies to decide what rules should govern powerful systems.

### 5) It changes nonfiction practice and standards
AI tools affect nonfiction creators by:
- accelerating summarization, drafting, translation, transcription
- creating new failure modes (plausible errors, fabricated citations)
- increasing the value of primary sources and strong fact-checking

So AI matters both as *topic* and as *tool*.

---

### One-sentence summary
AI is important in nonfiction because it is **transforming institutions and information flows**, while also **pressuring nonfiction’s core commitments** to accuracy, sourcing, and accountability.

If you tell me whether you’re answering this for a class prompt or writing a longer essay, I can format this as a thesis + 3–5 supporting paragraphs.

## USER
Could you please provide a detailed alphanumeric outline of the topics of this conversation?

## ASSISTANT
## Detailed alphanumeric outline of the topics in this conversation

### A. Artificial intelligence “in nonfiction”: definition and scope  
1. Meaning of “artificial intelligence” as a nonfiction subject  
   a. AI as real-world computational systems and methods  
   b. Nonfiction emphasis on factual description (capabilities, limits, impacts)  
2. Common nonfiction framings of AI  
   a. Technical framing (methods and model families)  
   b. Practical/product framing (features and applications)  
   c. Socio-technical framing (systems, institutions, consequences)  
3. What nonfiction generally distinguishes AI from  
   a. Narrow/specialized AI vs general intelligence (AGI)  
   b. Functional intelligence vs consciousness/sentience  

### B. Terminology and naming conventions in nonfiction  
1. Alternative terms used instead of “artificial intelligence”  
   a. General-audience substitutes (e.g., “intelligent systems”)  
   b. Technical substitutes (e.g., machine learning, NLP, computer vision)  
   c. Policy/governance terms (e.g., automated decision-making systems)  
   d. Business/industry euphemisms (e.g., predictive analytics)  
2. Why the term “artificial intelligence” is used in nonfiction  
   a. “Artificial” as non-biological/engineered  
   b. “Intelligence” as functional capability (not consciousness)  
   c. “AI” as an umbrella label for heterogeneous methods  
3. Naming and proposal milestones  
   a. When “AI” was proposed (Dartmouth proposal, 1955)  
   b. Who proposed it (McCarthy, Minsky, Shannon, Rochester)  
   c. When it was named (1955 proposal; cemented 1956 workshop)  
   d. Developments contributing to naming (cybernetics, automata, computation, funding/ecosystem pressures)  

### C. Historical narrative of AI as treated in nonfiction (field history)  
1. Pre-AI foundations (before the label “AI”)  
   a. Formal logic and mechanized reasoning traditions  
   b. Computation theory and early digital computing  
   c. Cybernetics and feedback/control  
   d. Information theory and communication  
   e. Early neural modeling and learning ideas  
2. Core eras commonly used in nonfiction timelines  
   a. 1940s–1950s: foundations and naming  
   b. 1960s: early demos, symbolic programs, NLP touchstones  
   c. 1970s: skepticism and “AI winter” dynamics  
   d. late 1970s–1980s: expert systems boom; neural revival  
   e. 1990s: high-visibility milestone systems (e.g., chess)  
   f. 2010s: deep learning surge (benchmarks + compute + data)  
   g. late 2010s–2020s: transformers, foundation models, mass adoption  
   h. 2020s: governance/regulation becomes part of the storyline  
3. Time-structure questions asked and answered  
   a. When AI “occurred” in nonfiction  
   b. When it began (idea vs named field)  
   c. Whether it ended (it didn’t; relabeling/normalization instead)  
   d. Duration (from selected start point to present)  
   e. What occurred before, during, and after (conceptual and institutional shifts)  

### D. Geography and institutional locations (“where” it occurred)  
1. Early naming locus (Dartmouth)  
2. Major academic hubs (MIT, Stanford, Carnegie Mellon, etc.)  
3. Corporate/government labs and ecosystems  
4. Global expansion and contemporary clusters (North America, Europe, Asia)  

### E. Causation and mechanisms (“why” and “how” it occurred)  
1. Intellectual drivers  
   a. The mechanization of reasoning and learning as an idea  
2. Material/technical drivers  
   a. Compute availability  
   b. Data availability  
   c. Algorithmic/architectural improvements  
3. Institutional and economic drivers  
   a. Funding regimes (state, military, industry)  
   b. Commercial incentives (prediction, automation, optimization, generation)  
4. Narrative drivers  
   a. Milestones as media-friendly events  
   b. Boom–bust cycles as a recurrent explanatory template  
5. Deployment drivers and feedback loops  
   a. Products → adoption → societal impacts → regulation → new priorities  

### F. Concepts, theories, and intellectual frameworks discussed  
1. Main concepts used in nonfiction explanations  
   a. Models/algorithms/systems distinction  
   b. Data provenance and representation  
   c. Learning paradigms (supervised, unsupervised, self-supervised, RL)  
   d. Optimization/objectives and tradeoffs  
   e. Evaluation/benchmarks and robustness  
   f. Failure modes (bias, brittleness, hallucinations, shift)  
   g. Human oversight and accountability  
   h. Governance/ethics and institutional context  
2. Main “theories” / schools of thought referenced  
   a. Symbolic AI (rules, logic, knowledge representation)  
   b. Connectionism (neural networks, deep learning)  
   c. Probabilistic/Bayesian approaches (uncertainty, inference, causality)  
   d. Reinforcement learning and control (goal-directed learning)  
   e. Evolutionary computation (selection/search)  
   f. Embodied/situated AI (sensorimotor coupling)  
   g. Rational-agent framing (utility maximization)  
   h. Hybrid/neuro-symbolic integration  
   i. Socio-technical theory (AI as institutional system)  

### G. Events, milestones, and “main events” lists  
1. Canonical early milestones (Turing; Dartmouth; perceptron; ELIZA)  
2. “AI winter” and skepticism inflection points  
3. Expert systems era and corporate adoption  
4. Public demonstration milestones (e.g., chess; Go)  
5. Deep learning milestones (ImageNet/AlexNet)  
6. Transformer/foundation model milestones (transformers; GPT-era; ChatGPT)  
7. Governance milestones (EU AI Act; Council of Europe treaty framework)  

### H. Consequences, effects, and significance/importance in nonfiction  
1. Effects of AI on society as covered in nonfiction  
   a. Labor and productivity changes  
   b. Institutional decision-making and accountability shifts  
   c. Information ecosystem changes (volume, misinformation risks)  
   d. Bias and inequality concerns  
   e. Security misuse and defense  
   f. Cultural shifts (authorship norms, trust)  
2. Effects of AI on nonfiction as a practice/genre  
   a. Research and reporting workflow changes  
   b. Verification and sourcing pressures  
   c. Shifts in rhetoric and precision of language  
   d. Publishing market pressures and differentiation  
3. Significance/importance claims distilled  
   a. AI as infrastructure and governance object  
   b. AI as a stress test for nonfiction credibility norms  

### I. Historiography of AI in nonfiction  
1. Definition of historiography applied to AI narratives  
2. Major historiographical approaches  
   a. Origin-myth “founding moment” histories  
   b. Insider/participant memoir histories  
   c. Boom–bust (“AI winter”) periodization narratives  
   d. Institutional/disciplinary field-building histories  
   e. Socio-technical and political-economy histories (labor, extraction, infrastructure)  
   f. Plural, global, and revisionist histories (challenging canonical stories)  
3. Historiography timeline (how AI histories have been written over time)  
   a. Early participant histories and geopolitics framing  
   b. Consolidated field retrospectives  
   c. Critical labor/infrastructure turns  
   d. Recent revisionism and global genealogies

## USER
[ARTIFICIAL INTELLIGENCE IN NONFICTION]

AI-GENERATED TITLE: "AI in Nonfiction"

ASSISTANT: ChatGPT (GPT-5.2 Thinking - Extended Thinking)

DEVELOPER: OpenAI

USER: John Blattner

SETTINGS
LANGUAGE: ENGLISH (US)

PERSONALIZATION
BASE STYLE AND TONE: PROFESSIONAL

CHARACTERISTICS
WARM: LESS
ENTHUSIASTIC: LESS
HEADERS & LISTS: MORE
EMOJI: LESS

CUSTOM INSTRUCTIONS: NONE

ABOUT YOU
NICKNAME: NONE
OCCUPATION: NONE
MORE ABOUT YOU: NONE

MEMORY
REFERENCE SAVED MEMORIES: OFF
REFERENCE BROWSER MEMORIES: OFF
REFERENCE CHAT HISTORY: OFF

RECORD MODE
REFERENCE RECORD HISTORY: OFF

ADVANCED
WEB SEARCH: ON
CODE: ON
CANVAS: OFF
CHATGPT VOICE: OFF
ADVANCED VOICE: OFF
CONNECTOR SEARCH: OFF

TIMESTAMP: Monday, February 9th, 2026 at 01:58:53 UTC (+00:00) - RFC 2822: Mon, 09 Feb 2026 01:58:53 +0000 - ISO 8601: 2026-02-09T01:58:53.6000Z - [TIMESTAMP AND CHAT DETAILS RECORDED FOR ARCHIVAL REFERENCE] - Could you please provide a summary of this conversation?

## ASSISTANT
## Summary of this conversation: **“AI in Nonfiction”**

### A. Core focus
You asked a comprehensive set of questions about **artificial intelligence as a subject in nonfiction**, moving from basic definition to deeper conceptual, historical, and historiographical angles.

---

### B. What “artificial intelligence in nonfiction” means
- We treated AI in nonfiction as **real-world computational systems and methods** (not fictional portrayals), emphasizing:
  - what AI is and does (learning, prediction, generation, decision support),
  - how it’s built and evaluated (data, models, objectives, benchmarks),
  - and how it affects society (institutions, labor, information ecosystems, governance).

---

### C. Terminology and naming
- You asked for **other terms** used in nonfiction. We covered:
  - general substitutes (e.g., “intelligent systems”),
  - technical terms (e.g., machine learning, deep learning, NLP),
  - policy/business terms (e.g., automated decision-making, predictive analytics).
- You asked **why it’s called AI** in nonfiction:
  - “artificial” = engineered (non-biological),
  - “intelligence” = functional capability, not consciousness.
- You asked **when/where/who proposed and named AI**:
  - anchored to the **1955 Dartmouth proposal** and **1956 Dartmouth workshop**,
  - associated with McCarthy, Minsky, Shannon, Rochester.

---

### D. Historical coverage (AI as narrated in nonfiction)
You requested multiple historical views:
- **In-depth histories** and **timelines** of AI as a field (foundations → symbolic AI → expert systems → statistical ML → deep learning → transformers/foundation models → mass adoption).
- Time-structured questions:
  - when AI began (idea vs named field),
  - whether it ended (it didn’t),
  - duration (ongoing from mid-20th century to present),
  - what came before/during/after AI in nonfiction (precursors, phases, normalization/relabeling).

---

### E. Geography and “where it occurred”
- You asked where AI “occurred” in nonfiction histories:
  - key early hubs (Dartmouth; major US universities),
  - later global research/industry clusters.

---

### F. Causation, mechanisms, events, and effects
You asked:
- **Why** AI in nonfiction occurred: scientific plausibility + funding + economic incentives + cultural salience + social consequences.
- **How** it occurred: research agendas → methods → institutions → deployment → feedback loops (hype, funding, regulation).
- **Main events**: canonical milestones and phases (founding moments, “AI winters,” expert systems, deep learning breakthroughs, transformer/foundation model era, governance milestones).
- **Effects**: on society (labor, decisions, information environment, bias/security) and on nonfiction itself (verification, sourcing norms, authorship, credibility).

---

### G. Concepts and theories
- You asked for the **main concepts** of AI in nonfiction (data, models, objectives, evaluation, failure modes, oversight, governance).
- You asked for **main theories/frameworks**:
  - symbolic AI, connectionism/deep learning, probabilistic/Bayesian approaches, reinforcement learning/control, evolutionary computation, embodied AI, rational-agent framing, hybrid/neuro-symbolic approaches, and socio-technical framing.

---

### H. Historiography (how AI history is written in nonfiction)
- You asked what the **historiography** of AI in nonfiction is and requested a **timeline** of that historiography.
- We summarized how nonfiction narratives shifted across time:
  - origin-myth/founding-moment accounts,
  - insider/participant histories,
  - hype-cycle (“AI winter”) periodizations,
  - institutional/disciplinary histories,
  - socio-technical/political-economy critiques (labor, infrastructure, power),
  - recent revisionist and global/plural genealogies.

---

### I. Wrap-up deliverable you requested
- You asked for a **detailed alphanumeric outline** of the conversation topics; this was provided as a structured outline from definitions and terminology through timelines, events, effects, and historiography.

If you want, I can also compress the above into a one-paragraph abstract suitable for attaching to an assignment or archive record.

