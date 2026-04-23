# Knowledge Notes

## Corpus Overview
- Total sources: 38
- Primary papers/reports: 38
- Sources from 2023+: 21

## Seed-Driven Extraction
- Mandatory arXiv seeds were fetched as full PDFs and parsed into text for technical extraction:
- `knowledge/pdfs/2604.05018.pdf` -> `knowledge/text/2604.05018.txt`
- `knowledge/pdfs/2402.00854.pdf` -> `knowledge/text/2402.00854.txt`

## Formalization Signals for Quarks-Oriented Theory
- Contract semantics anchor: Hoare triples `{P} C {Q}`, higher-order contracts, and design-by-contract discipline.
- Temporal and transition-system anchor: LTL, timed automata, and model checking for phase transition validity.
- Solver anchor: SMT architecture (Z3) and explicit constraint satisfaction for validator-style phase gates.
- Workflow anchor: Petri-net workflow modeling and orchestration/choreography decomposition.

## Cross-Source Similarities
- Multi-agent LLM systems repeatedly decompose planning/execution/verification roles.
- Reliability improvements are tied to explicit intermediate states, validation loops, and tool contracts.
- Benchmarks for agentic systems increasingly use realistic external environments (web, codebases, workflows).

## Cross-Source Differences
- LLM-agent papers emphasize empirical agent utility; formal methods papers emphasize proof obligations and decidability regimes.
- Design-by-contract literature encodes strict interface invariants, while recent LLM orchestration papers often rely on heuristic validators.
- Workflow and orchestration sources offer graph/process abstractions but differ in static vs. adaptive rerouting assumptions.

## Notation and Scope Seeds
- Proposed reusable graph abstraction for downstream phases: `G=(V,E,phi,psi)` where `phi` maps phase contracts and `psi` maps validators/policies.
- Execution state seed: `x_t in X` with transition `x_{t+1}=T_pi(x_t,u_t)` under policy `pi` and validation guards `V(x_t,u_t)=1`.
- Contract safety seed: precondition/postcondition predicates over typed phase inputs/outputs.

## Source-by-Source Notes

### S001: PaperOrchestra: A Multi-Agent Framework for Automated AI Research Paper Writing
- URL: https://arxiv.org/abs/2604.05018
- Citation: Song, Yiwen et al. (2026). PaperOrchestra: A Multi-Agent Framework for Automated AI Research Paper Writing. arXiv. https://arxiv.org/abs/2604.05018
- Why it matters: Abstract page for arXiv paper 2604.05018: PaperOrchestra: A Multi-Agent Framework for Automated AI Research Paper Writing
- Key equations/definitions:
  - VERTEX-like ranking objective is instantiated as pairwise quality comparison over generated manuscripts with win-rate margin metrics: m = wins(system) - wins(baseline), evaluated on human pairwise judgments.
  - Pipeline state definition from the paper prose can be represented as S = (I, E, T, G), where I=Idea Summary, E=Experimental Log, T=LaTeX template, G=conference guidelines, and manuscript M is produced by multi-agent transform f(S).
- Assumptions:
  - Input pre-writing bundle includes decontextualized idea summaries and experimental logs.
  - Evaluation relies on pairwise human preference judgments with anonymized outputs.
  - Agent decomposition improves manuscript quality versus monolithic baselines.
- Limitations:
  - Benchmarks and evaluators may still reflect publication-style priors and not all scientific domains.
  - Quality gains depend on robustness of upstream materials and retrieval quality.

### S002: SymbolicAI: A framework for logic-based approaches combining generative models and solvers
- URL: https://arxiv.org/abs/2402.00854
- Citation: Dinu, Marius-Constantin et al. (2024). SymbolicAI: A framework for logic-based approaches combining generative models and solvers. arXiv. https://arxiv.org/abs/2402.00854
- Why it matters: Abstract page for arXiv paper 2402.00854: SymbolicAI: A framework for logic-based approaches combining generative models and solvers
- Key equations/definitions:
  - Compositional neuro-symbolic pipeline can be viewed as g = o_n \circ ... \circ o_1 over polymorphic operations, where each o_i may dispatch to differentiable or symbolic solver backends.
  - Constraint-guided execution is represented as solve(phi) subject to C, where C is a list of constraints checked after semantic parsing to executable form.
- Assumptions:
  - LLMs can act as semantic parsers over natural and formal language instructions.
  - External symbolic/differentiable solvers are available and callable during execution.
  - Quality of graph execution can be evaluated by relational trajectory similarity metrics.
- Limitations:
  - Context-size constraints and chunking can degrade shared-context reasoning across steps.
  - Pipeline quality remains sensitive to parser fidelity and solver interface design.

### S003: AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation
- URL: https://arxiv.org/abs/2308.08155
- Citation: Wu, Qingyun et al. (2023). AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation. arXiv. https://arxiv.org/abs/2308.08155
- Why it matters: Abstract page for arXiv paper 2308.08155: AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation

### S004: MetaGPT: Meta Programming for A Multi-Agent Collaborative Framework
- URL: https://arxiv.org/abs/2308.00352
- Citation: Hong, Sirui et al. (2023). MetaGPT: Meta Programming for A Multi-Agent Collaborative Framework. arXiv. https://arxiv.org/abs/2308.00352
- Why it matters: Abstract page for arXiv paper 2308.00352: MetaGPT: Meta Programming for A Multi-Agent Collaborative Framework

### S005: ChatDev: Communicative Agents for Software Development
- URL: https://arxiv.org/abs/2307.07924
- Citation: Qian, Chen et al. (2023). ChatDev: Communicative Agents for Software Development. arXiv. https://arxiv.org/abs/2307.07924
- Why it matters: Abstract page for arXiv paper 2307.07924: ChatDev: Communicative Agents for Software Development

### S006: CAMEL: Communicative Agents for &#34;Mind&#34; Exploration of Large Language Model Society
- URL: https://arxiv.org/abs/2303.17760
- Citation: Li, Guohao et al. (2023). CAMEL: Communicative Agents for &#34;Mind&#34; Exploration of Large Language Model Society. arXiv. https://arxiv.org/abs/2303.17760
- Why it matters: Abstract page for arXiv paper 2303.17760: CAMEL: Communicative Agents for &#34;Mind&#34; Exploration of Large Language Model Society

### S007: AgentVerse: Facilitating Multi-Agent Collaboration and Exploring Emergent Behaviors
- URL: https://arxiv.org/abs/2308.10848
- Citation: Chen, Weize et al. (2023). AgentVerse: Facilitating Multi-Agent Collaboration and Exploring Emergent Behaviors. arXiv. https://arxiv.org/abs/2308.10848
- Why it matters: Abstract page for arXiv paper 2308.10848: AgentVerse: Facilitating Multi-Agent Collaboration and Exploring Emergent Behaviors

### S008: BOLAA: Benchmarking and Orchestrating LLM-augmented Autonomous Agents
- URL: https://arxiv.org/abs/2308.05960
- Citation: Liu, Zhiwei et al. (2023). BOLAA: Benchmarking and Orchestrating LLM-augmented Autonomous Agents. arXiv. https://arxiv.org/abs/2308.05960
- Why it matters: Abstract page for arXiv paper 2308.05960: BOLAA: Benchmarking and Orchestrating LLM-augmented Autonomous Agents

### S009: AgentBench: Evaluating LLMs as Agents
- URL: https://arxiv.org/abs/2308.03688
- Citation: Liu, Xiao et al. (2023). AgentBench: Evaluating LLMs as Agents. arXiv. https://arxiv.org/abs/2308.03688
- Why it matters: Abstract page for arXiv paper 2308.03688: AgentBench: Evaluating LLMs as Agents

### S010: WebArena: A Realistic Web Environment for Building Autonomous Agents
- URL: https://arxiv.org/abs/2307.13854
- Citation: Zhou, Shuyan et al. (2023). WebArena: A Realistic Web Environment for Building Autonomous Agents. arXiv. https://arxiv.org/abs/2307.13854
- Why it matters: Abstract page for arXiv paper 2307.13854: WebArena: A Realistic Web Environment for Building Autonomous Agents

### S011: SWE-bench: Can Language Models Resolve Real-World GitHub Issues?
- URL: https://arxiv.org/abs/2310.06770
- Citation: Jimenez, Carlos E. et al. (2023). SWE-bench: Can Language Models Resolve Real-World GitHub Issues?. arXiv. https://arxiv.org/abs/2310.06770
- Why it matters: Abstract page for arXiv paper 2310.06770: SWE-bench: Can Language Models Resolve Real-World GitHub Issues?

### S012: Tree of Thoughts: Deliberate Problem Solving with Large Language Models
- URL: https://arxiv.org/abs/2305.10601
- Citation: Yao, Shunyu et al. (2023). Tree of Thoughts: Deliberate Problem Solving with Large Language Models. arXiv. https://arxiv.org/abs/2305.10601
- Why it matters: Abstract page for arXiv paper 2305.10601: Tree of Thoughts: Deliberate Problem Solving with Large Language Models

### S013: Voyager: An Open-Ended Embodied Agent with Large Language Models
- URL: https://arxiv.org/abs/2305.16291
- Citation: Wang, Guanzhi et al. (2023). Voyager: An Open-Ended Embodied Agent with Large Language Models. arXiv. https://arxiv.org/abs/2305.16291
- Why it matters: Abstract page for arXiv paper 2305.16291: Voyager: An Open-Ended Embodied Agent with Large Language Models

### S014: Plan-and-Solve Prompting: Improving Zero-Shot Chain-of-Thought Reasoning by Large Language Models
- URL: https://arxiv.org/abs/2305.04091
- Citation: Wang, Lei et al. (2023). Plan-and-Solve Prompting: Improving Zero-Shot Chain-of-Thought Reasoning by Large Language Models. arXiv. https://arxiv.org/abs/2305.04091
- Why it matters: Abstract page for arXiv paper 2305.04091: Plan-and-Solve Prompting: Improving Zero-Shot Chain-of-Thought Reasoning by Large Language Models

### S015: Reflexion: Language Agents with Verbal Reinforcement Learning
- URL: https://arxiv.org/abs/2303.11366
- Citation: Shinn, Noah et al. (2023). Reflexion: Language Agents with Verbal Reinforcement Learning. arXiv. https://arxiv.org/abs/2303.11366
- Why it matters: Abstract page for arXiv paper 2303.11366: Reflexion: Language Agents with Verbal Reinforcement Learning

### S016: Toolformer: Language Models Can Teach Themselves to Use Tools
- URL: https://arxiv.org/abs/2302.04761
- Citation: Schick, Timo et al. (2023). Toolformer: Language Models Can Teach Themselves to Use Tools. arXiv. https://arxiv.org/abs/2302.04761
- Why it matters: Abstract page for arXiv paper 2302.04761: Toolformer: Language Models Can Teach Themselves to Use Tools

### S017: ReAct: Synergizing Reasoning and Acting in Language Models
- URL: https://arxiv.org/abs/2210.03629
- Citation: Yao, Shunyu et al. (2022). ReAct: Synergizing Reasoning and Acting in Language Models. arXiv. https://arxiv.org/abs/2210.03629
- Why it matters: Abstract page for arXiv paper 2210.03629: ReAct: Synergizing Reasoning and Acting in Language Models

### S018: Self-Refine: Iterative Refinement with Self-Feedback
- URL: https://arxiv.org/abs/2303.17651
- Citation: Madaan, Aman et al. (2023). Self-Refine: Iterative Refinement with Self-Feedback. arXiv. https://arxiv.org/abs/2303.17651
- Why it matters: Abstract page for arXiv paper 2303.17651: Self-Refine: Iterative Refinement with Self-Feedback

### S019: DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines
- URL: https://arxiv.org/abs/2310.03714
- Citation: Khattab, Omar et al. (2023). DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines. arXiv. https://arxiv.org/abs/2310.03714
- Why it matters: Abstract page for arXiv paper 2310.03714: DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines

### S020: Scaling Large Language Model-based Multi-Agent Collaboration
- URL: https://arxiv.org/abs/2406.07155
- Citation: Qian, Chen et al. (2024). Scaling Large Language Model-based Multi-Agent Collaboration. arXiv. https://arxiv.org/abs/2406.07155
- Why it matters: Abstract page for arXiv paper 2406.07155: Scaling Large Language Model-based Multi-Agent Collaboration

### S021: From LLM Reasoning to Autonomous AI Agents: A Comprehensive Review
- URL: https://arxiv.org/abs/2504.19678
- Citation: Ferrag, Mohamed Amine, Tihanyi, Norbert, Debbah, Merouane (2025). From LLM Reasoning to Autonomous AI Agents: A Comprehensive Review. arXiv. https://arxiv.org/abs/2504.19678
- Why it matters: Abstract page for arXiv paper 2504.19678: From LLM Reasoning to Autonomous AI Agents: A Comprehensive Review

### S022: Balancing Autonomy and Alignment: A Multi-Dimensional Taxonomy for Autonomous LLM-powered Multi-Agent Architectures
- URL: https://arxiv.org/abs/2310.03659
- Citation: Händler, Thorsten (2023). Balancing Autonomy and Alignment: A Multi-Dimensional Taxonomy for Autonomous LLM-powered Multi-Agent Architectures. arXiv. https://arxiv.org/abs/2310.03659
- Why it matters: Abstract page for arXiv paper 2310.03659: Balancing Autonomy and Alignment: A Multi-Dimensional Taxonomy for Autonomous LLM-powered Multi-Agent Architectures

### S023: Applying 'design by contract'
- URL: https://doi.org/10.1109/2.161279
- Citation: B. Meyer (1992). Applying 'design by contract'. Computer. https://doi.org/10.1109/2.161279
- Why it matters: This source contributes concepts relevant to Applying 'design by contract' and is included for orchestration, verification, or contract-theoretic grounding.

### S024: Design by contract: the lessons of Ariane
- URL: https://doi.org/10.1109/2.562936
- Citation: J.-M. Jazequel and B. Meyer (1997). Design by contract: the lessons of Ariane. Computer. https://doi.org/10.1109/2.562936
- Why it matters: This source contributes concepts relevant to Design by contract: the lessons of Ariane and is included for orchestration, verification, or contract-theoretic grounding.

### S025: Contracts for higher-order functions
- URL: https://doi.org/10.1145/581478.581484
- Citation: Robert Bruce Findler and Matthias Felleisen (2002). Contracts for higher-order functions. Proceedings of the seventh ACM SIGPLAN international conference on Functional programming. https://doi.org/10.1145/581478.581484
- Why it matters: This source contributes concepts relevant to Contracts for higher-order functions and is included for orchestration, verification, or contract-theoretic grounding.

### S026: An axiomatic basis for computer programming
- URL: https://doi.org/10.1145/363235.363259
- Citation: C. A. R. Hoare (1969). An axiomatic basis for computer programming. Communications of the ACM. https://doi.org/10.1145/363235.363259
- Why it matters: In this paper an attempt is made to explore the logical foundations of computer programming by use of techniques which were first applied in the study of geometry and have later been extended to other branches of mathematics. This involves the elucidation of sets of axioms and rules of inference which can be used in proofs of the properties of computer programs. Examples are given of such axioms and rules, and a formal proof of a simple theorem is displayed. Finally, it is argued that important advantage, both theoretical and practical, may follow from a pursuance of these topics.
- Key equations/definitions:
  - Hoare triple: {P} C {Q}, with P and Q predicates over program states and C a command.
- Assumptions:
  - Program semantics can be reasoned via axioms/rules over pre/postconditions.
  - Assertions are interpreted in a classical logical state model.
- Limitations:
  - Original system addresses partial correctness and depends on suitable loop invariants.

### S027: Time, clocks, and the ordering of events in a distributed system
- URL: https://doi.org/10.1145/359545.359563
- Citation: Leslie Lamport (1978). Time, clocks, and the ordering of events in a distributed system. Communications of the ACM. https://doi.org/10.1145/359545.359563
- Why it matters: The concept of one event happening before another in a distributed system is examined, and is shown to define a partial ordering of the events. A distributed algorithm is given for synchronizing a system of logical clocks which can be used to totally order the events. The use of the total ordering is illustrated with a method for solving synchronization problems. The algorithm is then specialized for synchronizing physical clocks, and a bound is derived on how far out of synchrony the clocks can become.

### S028: The temporal logic of programs
- URL: https://doi.org/10.1109/SFCS.1977.32
- Citation: Amir Pnueli (1977). The temporal logic of programs. 18th Annual Symposium on Foundations of Computer Science (sfcs 1977). https://doi.org/10.1109/SFCS.1977.32
- Why it matters: This source contributes concepts relevant to The temporal logic of programs and is included for orchestration, verification, or contract-theoretic grounding.

### S029: A theory of timed automata
- URL: https://doi.org/10.1016/0304-3975(94)90010-8
- Citation: Rajeev Alur and David L. Dill (1994). A theory of timed automata. Theoretical Computer Science. https://doi.org/10.1016/0304-3975(94)90010-8
- Why it matters: This source contributes concepts relevant to A theory of timed automata and is included for orchestration, verification, or contract-theoretic grounding.
- Key equations/definitions:
  - Timed automaton A = (L, l0, C, Sigma, E, Inv), where C is a finite set of clocks and E transition guards/reset relations.
- Assumptions:
  - Time is dense and non-negative; clocks evolve synchronously with unit rate.
  - Guards and invariants are clock constraints over C.
- Limitations:
  - State-space growth and undecidability emerge for richer hybrid extensions.

### S030: Automatic verification of finite-state concurrent systems using temporal logic specifications
- URL: https://doi.org/10.1145/5397.5399
- Citation: E. M. Clarke, E. A. Emerson, A. P. Sistla (1986). Automatic verification of finite-state concurrent systems using temporal logic specifications. ACM Transactions on Programming Languages and Systems. https://doi.org/10.1145/5397.5399
- Why it matters: We give an efficient procedure for verifying that a finite-state concurrent system meets a specification expressed in a (propositional, branching-time) temporal logic. Our algorithm has complexity linear in both the size of the specification and the size of the global state graph for the concurrent system. We also show how this approach can be adapted to handle fairness. We argue that our technique can provide a practical alternative to manual proof construction or use of a mechanical theorem prover for verifying many finite-state concurrent systems. Experimental results show that state machines with several hundred states can be checked in a matter of seconds.

### S031: Z3: An Efficient SMT Solver
- URL: https://doi.org/10.1007/978-3-540-78800-3_24
- Citation: Leonardo de Moura and Nikolaj Bjørner (2008). Z3: An Efficient SMT Solver. Lecture Notes in Computer Science. https://doi.org/10.1007/978-3-540-78800-3_24
- Why it matters: This source contributes concepts relevant to Z3: An Efficient SMT Solver and is included for orchestration, verification, or contract-theoretic grounding.
- Key equations/definitions:
  - SMT satisfiability query: decide Sat(phi) for first-order formula phi over background theories T.
- Assumptions:
  - Formulas are encoded in decidable theory fragments supported by solver engines.
- Limitations:
  - Performance depends on encoding quality and theory-combination structure.

### S032: Distributed snapshots
- URL: https://doi.org/10.1145/214451.214456
- Citation: K. Mani Chandy and Leslie Lamport (1985). Distributed snapshots. ACM Transactions on Computer Systems. https://doi.org/10.1145/214451.214456
- Why it matters: This paper presents an algorithm by which a process in a distributed system determines a global state of the system during a computation. Many problems in distributed systems can be cast in terms of the problem of detecting global states. For instance, the global state detection algorithm helps to solve an important class of problems: stable property detection. A stable property is one that persists: once a stable property becomes true it remains true thereafter. Examples of stable properties are “computation has terminated,” “ the system is deadlocked” and “all tokens in a token ring have disappeared.” The stable property detection problem is that of devising algorithms to detect a given stable property. Global state detection can also be used for checkpointing.

### S033: ACM SIGACT news distributed computing column 5
- URL: https://doi.org/10.1145/568425.568433
- Citation: Sergio Rajsbaum (2001). ACM SIGACT news distributed computing column 5. ACM SIGACT News. https://doi.org/10.1145/568425.568433
- Why it matters: The Distributed Computing Column covers the theory of systems that are composed of a number of interacting computing elements. These include problems of communication and networking, databases, distributed shared memory, multiprocessor architectures, operating systems, verification internet, and the web.This issue consists of four parts:• a survey of SIROCCO'01 by Pierre Fraigniaud,• a survey of POMC'01 by Rui Fan,• a survey of PODC'01 by myself,• the paper "Paxos Made Simple" by Leslie Lamport.This year was the 20-th anniversary of PODC, and included a special celebration honoring the work of Leslie Lamport, on the occasion of his 60th birthday, and was collocated with the Workshop on Principles of Mobile Computing (POMC). I briefly describe the PODC conference, and reproduce the toast by Fred Schneider in the honor of Leslie. The Business Meeting report is by Gil Neiger. Finally, there is Leslie's paper on his own algorithm which was discussed in a few of the PODC lectures. I am very grateful to the many people contributing to this issue.

### S034: THE APPLICATION OF PETRI NETS TO WORKFLOW MANAGEMENT
- URL: https://doi.org/10.1142/S0218126698000043
- Citation: W. M. P. VAN DER AALST (1998). THE APPLICATION OF PETRI NETS TO WORKFLOW MANAGEMENT. Journal of Circuits, Systems and Computers. https://doi.org/10.1142/S0218126698000043
- Why it matters: Workflow management promises a new solution to an age-old problem: controlling, monitoring, optimizing and supporting business processes. What is new about workflow management is the explicit representation of the business process logic which allows for computerized support. This paper discusses the use of Petri nets in the context of workflow management. Petri nets are an established tool for modeling and analyzing processes. On the one hand, Petri nets can be used as a design language for the specification of complex workflows. On the other hand, Petri net theory provides for powerful analysis techniques which can be used to verify the correctness of workflow procedures. This paper introduces workflow management as an application domain for Petri nets, presents state-of-the-art results with respect to the verification of workflows, and highlights some Petri-net-based workflow tools.

### S035: Web services orchestration and choreography
- URL: https://doi.org/10.1109/MC.2003.1236471
- Citation: C. Peltz (2003). Web services orchestration and choreography. Computer. https://doi.org/10.1109/MC.2003.1236471
- Why it matters: This source contributes concepts relevant to Web services orchestration and choreography and is included for orchestration, verification, or contract-theoretic grounding.

### S036: Continuous Formal Verification of Microservice-Based Process Flows
- URL: https://doi.org/10.1007/978-3-030-59155-7_31
- Citation: Matteo Camilli (2020). Continuous Formal Verification of Microservice-Based Process Flows. Communications in Computer and Information Science. https://doi.org/10.1007/978-3-030-59155-7_31
- Why it matters: This source contributes concepts relevant to Continuous Formal Verification of Microservice-Based Process Flows and is included for orchestration, verification, or contract-theoretic grounding.

### S037: Business Process Management: A Comprehensive Survey
- URL: https://doi.org/10.1155/2013/507984
- Citation: Wil M. P. van der Aalst (2013). Business Process Management: A Comprehensive Survey. ISRN Software Engineering. https://doi.org/10.1155/2013/507984
- Why it matters: Business Process Management (BPM) research resulted in a plethora of methods, techniques, and tools to support the design, enactment, management, and analysis of operational business processes. This survey aims to structure these results and provide an overview of the state-of-the-art in BPM. In BPM the concept of a process model is fundamental. Process models may be used to configure information systems, but may also be used to analyze, understand, and improve the processes they describe. Hence, the introduction of BPM technology has both managerial and technical ramifications and may enable significant productivity improvements, cost savings, and flow-time reductions. The practical relevance of BPM and rapid developments over the last decade justify a comprehensive survey.

### S038: Runtime Verification
- URL: https://doi.org/10.1007/978-3-540-89247-2
- Citation: Institutional Authors (2008). Runtime Verification. Lecture Notes in Computer Science. https://doi.org/10.1007/978-3-540-89247-2
- Why it matters: This source contributes concepts relevant to Runtime Verification and is included for orchestration, verification, or contract-theoretic grounding.
## Iteration 2 Update (2026-04-23T14:23:12.246169+00:00)

### Corpus Repair and Expansion
- Canonical corpus synchronized to 42 deduplicated sources keyed by canonical URL.
- Citation repair completed: full author-name citations are now used across all paper/article/report records.
- Added four full-text-grounded sources:
  - S039: The AI Scientist (arXiv 2408.06292)
  - S040: SWE-agent (arXiv 2405.15793)
  - S041: Benchmark Self-Evolving (arXiv 2402.11443)
  - S042: Nature 2026 end-to-end automation article

### Definition and Notation Seeds for Downstream Theory
- Contract-governed pipeline state can be formalized as a typed transition system over phase states and validator outputs.
- Reusable symbols now grounded across sources include:
  - `C_paper`: end-to-end cost per generated paper (AI Scientist/Nature context)
  - `BA = (TPR + TNR)/2`: reviewer quality metric
  - `pass@1 = solved/total`: software-agent benchmark success metric
  - `D' = union_k r_k(D)`: self-evolving benchmark transformation schema

### Cross-Paper Similarities and Differences
- Similarity: multi-agent decomposition is consistently used to improve long-horizon reliability and modularity.
- Similarity: benchmark-driven feedback loops are central in all recent orchestration works.
- Difference: SWE-agent focuses on environment-interface design, whereas AI Scientist focuses on lifecycle breadth.
- Difference: Benchmark Self-Evolving targets evaluation robustness, while Nature/AI Scientist targets complete research-cycle automation.

### Limits and Reuse Notes
- Many inherited 2023 records remain abstract-level and should be deepened with full-text extraction in literature_review.
- Runtime Verification source is now resolved with named editor metadata and retained as formal verification grounding.

## Iteration Update (2026-04-23)
- Added procedure/parameter/provenance extraction for seed papers S001, S002, S039, S040, S041, and S042.
- S039 and S042 now provide explicit stage-level runtime/round constraints useful for downstream proof-oriented orchestration bounds.
- S040 and S041 now provide benchmark/evaluation configuration parameters that support reproducibility-aware comparator framing.
