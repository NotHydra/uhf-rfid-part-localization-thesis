# Reference: kapoor-dan-narayanan-2023

## 1. Bibliographic Metadata

| Parameter | Source-Grounded Value |
|---|---|
| **Citation Key** | `kapoor-dan-narayanan-2023` |
| **Source Title** | *Leakage and the reproducibility crisis in machine-learning-based science* (PMC JATS XML `<article-title>`) |
| **Authors or Organization** | Sayash Kapoor and Arvind Narayanan (PMC JATS XML `<contrib-group>`) |
| **Publication** | *Patterns*, Volume 4, Issue 9, Article 100804 (PMC JATS XML `<article-meta>`) |
| **Publication Date** | 4 August 2023 (online epub); 8 September 2023 (issue collection) (PMC JATS XML `<pub-date>`) |
| **Archival Format** | Official NCBI PMC JATS XML (`kapoor-dan-narayanan-2023.xml`, `PMCID: PMC10499856`, `PMID: 37720327`) |
| **DOI or Identifier** | [10.1016/j.patter.2023.100804](https://doi.org/10.1016/j.patter.2023.100804), `PMCID: PMC10499856` |
| **Access and License Statement** | Open access under the Creative Commons Attribution 4.0 International (CC BY 4.0) license (PMC JATS XML `<license>`) |

---

## 2. Standard Citation (Harvard Style)

> Kapoor, S. and Narayanan, A., 2023. Leakage and the reproducibility crisis in machine-learning-based science. *Patterns*, 4(9), 100804. https://doi.org/10.1016/j.patter.2023.100804.

---

## 3. Source-Supported Summary

- The study surveys 22 reproducibility review papers across 17 scientific fields affecting 294 published papers and finds data leakage to be a recurring cause of overoptimistic and irreproducible empirical conclusions (Abstract; Results: *Data leakage causes irreproducible results*).
- The authors establish an eight-type taxonomy of data leakage across data collection, pre-processing, modeling, and evaluation stages (Abstract; Results: *Toward a solution: A taxonomy of data leakage*).
- Under taxonomy category `[L1]` (*Lack of clean separation of training and test dataset*), failing to keep training/fitting data cleanly separated from the test dataset across all pre-processing, modeling, and evaluation steps gives the model access to test-set information before evaluation and invalidates reported generalization metrics (Results: *Toward a solution: A taxonomy of data leakage*).
- The authors propose model info sheets requiring explicit methodological arguments demonstrating clean separation between training and evaluation datasets to detect and prevent leakage (Results: *Model info sheets for detecting and preventing leakage*; *Scientific arguments to surface and prevent leakage*).
