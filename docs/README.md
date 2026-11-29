# Automatic Stamping Machine — Design Documentation

This folder is the project's design record. It follows the engineering design process from the need statement through the finished build. It was migrated from the GitHub wiki so that the documentation is versioned and reviewed together with the code.

## Contents

| # | Section | What it covers |
|---|---------|----------------|
| 0 | [Abstract](00-abstract.md) | One-paragraph summary and keywords |
| 1 | [Need Statement](01-need-statement.md) | The client's problem (manual stamping at ABC Packaging) |
| 2 | [Gathering Pertinent Information](02-gathering-pertinent-information.md) | Background on printing/stamping, existing machines, references |
| 3 | [Problem Definition](03-problem-definition.md) | Client Q&A, objectives, constraints, functions, problem statement revisions |
| 4 | [Conceptual Design & Product Architecture](04-conceptual-design-and-product-architecture.md) | Function tree, clustering, morphological chart, 4 concepts, Pugh chart |
| 5 | [Virtual Implementation](05-virtual-implementation.md) | 3D models, circuit diagrams, flowcharts, bill of materials, motor/battery sizing |
| 6 | [Sprint 1 — Building Phase](06-sprint-1-building-phase.md) | Movement (conveyor) unit build + demo |
| 7 | [Sprint 2 — Building Phase](07-sprint-2-building-phase.md) | Stamping unit build + demo |
| 8 | [Complete Model](08-complete-model.md) | Final integrated machine + demo |

**Original deliverables** (in [`reports/`](reports/)):
- [`project-report-group10.docx`](reports/project-report-group10.docx): the written project report
- [`final-presentation-2021-05.pptx`](reports/final-presentation-2021-05.pptx): final presentation (sprints 1–2, complete model)
- [`early-presentation-2021-02.pptx`](reports/early-presentation-2021-02.pptx): early concept presentation

CAD models are in [`../hardware/`](../hardware/README.md).

## Layout

```
docs/
├── README.md     this index
├── NN-*.md       one file per design-process stage
├── images/       diagrams, CAD renders, concept sketches, build photos
├── media/        demo videos (local copies of the GitHub-hosted videos)
└── reports/      original report and presentations
```

## Editing guidelines

- Store images in `images/` and link to them with relative paths (`images/foo.png`). Don't hotlink from other repos.
- Use lowercase, hyphenated file names.
- Make documentation changes through pull requests, the same way as code changes.
