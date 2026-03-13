# Venue-Specific Conventions for Academic Paper Refinement

This reference provides venue-specific conventions for formatting, style, and reviewer expectations at major CS conferences and journals. Use it during paper refinement to tailor the output to the target venue.

---

## NeurIPS (Neural Information Processing Systems)

**Focus**: Theoretical rigor + empirical validation
**Page limit**: 9 pages (main) + unlimited appendix
**Style**: Concise, equation-centered, formal

**Reviewer expectations**:
- Strong theoretical motivation or analysis
- Comprehensive ablation studies
- Comparison with recent baselines (within 1-2 years)
- Reproducibility: full hyperparameter details expected in appendix
- Limitations section: **required** since 2021

**Writing tips**:
- Lead with the technical contribution, not the application story
- Equations should be numbered and referenced in text
- Figures should be information-dense (no decorative graphics)
- Related work can be brief if space is tight — focus on positioning

**Common pitfalls**:
- Overclaiming novelty without adequate comparison
- Missing recent concurrent work from arXiv
- Insufficient ablation (reviewers expect component-wise analysis)

---

## ICML (International Conference on Machine Learning)

**Focus**: Algorithmic innovation + theoretical grounding
**Page limit**: 9 pages (main) + unlimited appendix
**Style**: Technical, precise, theorem-proof structure valued

**Reviewer expectations**:
- Clear problem formulation with formal notation
- Theoretical analysis (convergence, complexity, generalization bounds)
- Empirical evaluation on standard benchmarks
- Fair baselines with matching compute budgets
- Broader impact statement

**Writing tips**:
- If you have a theorem, put it prominently — reviewers value provable results
- Use consistent notation throughout (notation table in appendix helps)
- Experimental setup should be reproducible from the paper alone
- Discuss failure cases and limitations honestly

**Common pitfalls**:
- Handwavy theoretical claims without formal statements
- Cherry-picking metrics or datasets
- Missing wall-clock time comparisons alongside accuracy metrics

---

## ICLR (International Conference on Learning Representations)

**Focus**: Representation learning, deep learning methodology
**Page limit**: 9 pages (main) + unlimited appendix
**Style**: Accessible but rigorous, open review culture

**Reviewer expectations**:
- Strong empirical results with thorough analysis
- Clear explanation of why the method works (not just that it works)
- Visualization of learned representations when applicable
- Response to all reviewer concerns during rebuttal (public reviews)
- Code availability strongly encouraged

**Writing tips**:
- Intuition before formalism — explain the idea accessibly, then formalize
- Include learning curves, not just final numbers
- Qualitative analysis (attention maps, t-SNE, etc.) adds value
- Open review means reviewers can see each other's comments — be thorough in rebuttal

**Common pitfalls**:
- Ignoring reviewer questions during rebuttal (public record)
- Insufficient analysis of when/why the method fails
- Missing comparison with concurrent ICLR/NeurIPS submissions

---

## ACL / EMNLP / NAACL (Computational Linguistics)

**Focus**: Language understanding, NLP methodology
**Page limit**: 8 pages (long) or 4 pages (short) + unlimited appendix
**Style**: Detailed, error-analysis-heavy, linguistically precise

**Reviewer expectations**:
- Extensive related work section (NLP reviewers expect thorough citations)
- Error analysis: categorize failure types, provide examples
- Multiple datasets across different domains
- Human evaluation for generation tasks
- Ethical considerations for datasets and models

**Writing tips**:
- Related work should be organized thematically, not chronologically
- Include example model inputs/outputs in the paper
- For generation tasks, human evaluation is expected alongside automatic metrics
- Discuss dataset biases and their impact on results

**Common pitfalls**:
- Relying only on automatic metrics for generation tasks
- Insufficient related work coverage (NLP reviewers know the literature deeply)
- Not discussing limitations of crowdsourced annotations
- Missing analysis of performance across different languages/domains

---

## CVPR / ICCV / ECCV (Computer Vision)

**Focus**: Visual recognition, image/video understanding
**Page limit**: 8 pages (main) + unlimited supplementary
**Style**: Visual-results-heavy, figure-dense

**Reviewer expectations**:
- Strong qualitative results (visual comparisons are critical)
- Quantitative results on standard benchmarks (ImageNet, COCO, etc.)
- Computational efficiency analysis (FLOPs, inference time)
- Supplementary with additional visual results and videos
- Comparison with published results, not just reimplementations

**Writing tips**:
- Figure 1 should immediately convey the key idea
- Include failure cases in supplementary
- Visual comparisons should use the same image/scene across methods
- Report FPS/FLOPs alongside accuracy

**Common pitfalls**:
- Low-quality figures (resolution matters for visual papers)
- Missing inference time comparison
- Only showing cherry-picked visual results
- Not comparing with methods from the most recent CVPR/ICCV

---

## KDD / WWW / SIGIR (Data Mining & Information Retrieval)

**Focus**: Scalability, real-world applicability, system design
**Page limit**: 9 pages (KDD), 12 pages (WWW)
**Style**: Problem-motivated, systems-oriented

**Reviewer expectations**:
- Real-world dataset evaluation (not just synthetic benchmarks)
- Scalability analysis (runtime vs data size)
- Deployment considerations and practical impact
- Reproducibility: dataset and code release encouraged
- For industry papers: A/B test results highly valued

**Writing tips**:
- Lead with the real-world problem, not the method
- Include scalability curves (log-scale x-axis)
- Discuss deployment challenges if applicable
- Online/offline metric correlation is a strong signal

**Common pitfalls**:
- Only evaluating on small academic datasets
- Missing scalability analysis
- Not discussing how the method handles missing data, noise, or distribution shift
- Ignoring computational cost in comparison

---

## AAAI / IJCAI (Artificial Intelligence, General)

**Focus**: Broad AI, including planning, reasoning, knowledge representation
**Page limit**: 7 pages (AAAI), 7 pages (IJCAI) + 2 extra for references
**Style**: Formal, clear problem definition, broad audience

**Reviewer expectations**:
- Clear positioning: which AI subfield does this contribute to?
- Broad accessibility: avoid jargon specific to a narrow subfield
- Theoretical contributions welcome (proofs in appendix)
- Comparison with methods from different AI communities

**Writing tips**:
- Define all notation and terminology — audience is diverse
- Position the work clearly within the broader AI landscape
- Short page limit means every sentence must count
- Prioritize clarity over completeness

**Common pitfalls**:
- Writing for a specialist audience (AAAI/IJCAI reviewers come from many subfields)
- Exceeding page limit (strict enforcement)
- Insufficient problem motivation

---

## High-Impact Journals (JMLR, TPAMI, AIJ)

**Focus**: Comprehensive treatment, archival quality
**Page limit**: Flexible (20-40 pages typical)
**Style**: Thorough, self-contained, archival

**Reviewer expectations**:
- Comprehensive related work and positioning
- Complete proofs (not just sketches)
- Extensive experiments across multiple settings
- Clear improvement over conference version (if extending a conference paper)
- Self-contained — reader should not need to consult other papers

**Writing tips**:
- Use the space: include full proofs, detailed experiments, extended analysis
- Discuss connections to related work in depth
- Include a notation table
- For journal extensions of conference papers: clearly state what is new

**Common pitfalls**:
- Submitting a conference paper with minimal additions
- Incomplete proofs (journals have stricter standards)
- Not discussing connections to older literature (journals value historical context)
