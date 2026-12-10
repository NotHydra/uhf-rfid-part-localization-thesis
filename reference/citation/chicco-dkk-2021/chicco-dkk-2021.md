# Reference: chicco-dkk-2021

## 1. Bibliographic Metadata

| Parameter | Source-Grounded Value |
|---|---|
| **Citation Key** | `chicco-dkk-2021` |
| **Source Title** | *The coefficient of determination R-squared is more informative than SMAPE, MAE, MAPE, MSE and RMSE in regression analysis evaluation* (PMC JATS XML `<article-title>`) |
| **Authors or Organization** | Davide Chicco, Matthijs J. Warrens, and Giuseppe Jurman (PMC JATS XML `<contrib-group>`) |
| **Publication** | *PeerJ Computer Science*, Volume 7, Article e623 (PMC JATS XML `<article-meta>`) |
| **Publication Date** | 5 July 2021 (PMC JATS XML `<pub-date pub-type="epub">`) |
| **Archival Format** | Official NCBI PMC JATS XML (`chicco-dkk-2021.xml`, `PMCID: PMC8279135`, `PMID: 34307865`) |
| **DOI or Identifier** | [10.7717/peerj-cs.623](https://doi.org/10.7717/peerj-cs.623), `PMCID: PMC8279135` |
| **Access and License Statement** | Open access under the Creative Commons Attribution 4.0 International (CC BY 4.0) license (PMC JATS XML `<license>`) |

---

## 2. Standard Citation (Harvard Style)

> Chicco, D., Warrens, M.J. and Jurman, G., 2021. The coefficient of determination R-squared is more informative than SMAPE, MAE, MAPE, MSE and RMSE in regression analysis evaluation. *PeerJ Computer Science*, 7, e623. https://doi.org/10.7717/peerj-cs.623.

---

## 3. Source-Supported Summary

- The study systematically compares statistical evaluation metrics commonly used in regression analysis, including the coefficient of determination ($R^2$), symmetric mean absolute percentage error (SMAPE), mean absolute error (MAE), mean absolute percentage error (MAPE), mean square error (MSE), and root mean square error (RMSE) (Abstract; Methods).
- Because MAE, MSE, RMSE, and MAPE range over $[0, +\infty)$ with $0$ representing zero error, their standalone values depend on target variable scale and fail to communicate regression fit quality without external context (Results and Discussion; Conclusions).
- Across synthetic use cases and biomedical regression scenarios, $R^2$ is shown to be more informative and truthful than SMAPE, MAE, MAPE, MSE, and RMSE because $R^2$ yields a high score only when predicted values accurately track ground-truth observations relative to their distribution (Results and Discussion; Conclusions).
- The study also notes that negative $R^2$ values indicate poor model performance without bounded lower-scale interpretability because $R^2$ spans $(-\infty, 1]$ (Conclusions).
