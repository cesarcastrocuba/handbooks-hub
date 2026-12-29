# Library records

One record per source, term and product cited by the handbooks (HandbookForge `HF-DEC-022`). Books
cite a record by key, `[EU AI Act]{source=eu-regulation-2024-1689}`, and generate their references,
Further Reading lists and glossary tables from it. Each book copies the records it uses into its own
`library.lock.json`, so a change here reaches a published book only at its next edition.

| File | One record per |
| --- | --- |
| `sources.yaml` | Book, article, report, web page, documentation, standard, framework, law, guideline, specification, talk or dataset |
| `terms.yaml` | Glossary term or acronym, with its definition and where it is defined |
| `products.yaml` | Product named in a dated "Market examples" table |

Fields and commands: HandbookForge [library records](https://github.com/cesarcastrocuba/handbookforge/blob/main/docs/library.md).

**State.** The first records come from the Enterprise AI Governance Handbook (199 sources, 139
terms), imported without changing their words. `kind` and `label` were guessed by the import and
corrected by hand only for the sources its chapters 1 to 3 cite in prose. No record carries
`reviewed` yet: that date is set only after a person checks the record against its source.
