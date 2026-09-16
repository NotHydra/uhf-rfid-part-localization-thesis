# Reference: schyga-dkk-2022

## 1. Bibliographic Metadata

| Parameter | PDF-Grounded Value |
|---|---|
| **Citation Key** | `schyga-dkk-2022` |
| **Source Title** | *Meaningful Test and Evaluation of Indoor Localization Systems in Semi-Controlled Environments* (p. 1) |
| **Authors** | Jakob Schyga, Johannes Hinckeldeyn, and Jochen Kreutzfeldt (p. 1) |
| **Publication** | *Sensors*, Volume 22, Article 2797 (p. 1) |
| **Publication Date** | 6 April 2022 (p. 1) |
| **PDF Length** | 37 pages |
| **DOI** | [10.3390/s22072797](https://doi.org/10.3390/s22072797) (p. 1) |
| **Access and License Statement** | Open access under the Creative Commons Attribution 4.0 license (p. 1) |

## 2. Standard Citation (Harvard Style)

> Schyga, J., Hinckeldeyn, J. and Kreutzfeldt, J., 2022. Meaningful Test and Evaluation of Indoor Localization Systems in Semi-Controlled Environments. *Sensors*, 22, 2797. https://doi.org/10.3390/s22072797.

## 3. Source-Supported Summary

- System testing evaluates a localization system as a whole, while black-box testing designs the evaluation without relying on knowledge of the system's internal workings (Section 2.3, p. 8).
- The proposed framework adopts a system-level black-box approach and treats absolute position and timestamp data as the localization-system output (Section 3.1.1, p. 11).
- Evaluation data pair aligned location estimates with synchronized reference data at specified evaluation poses (Sections 3.7 and 3.8, pp. 18-19).
- The paper defines coordinate-error vectors and obtains horizontal position error by applying the Euclidean norm to the relevant components (Equations 1 and 2, p. 19).
- The evaluated performance metrics include mean, standard deviation, median, RMSE, variance of magnitudes, and percentiles (Section 3.8, pp. 19-20).
- Repeatability or reproducibility can be assessed by comparing performance results from repeated experiments (Section 3.8, p. 20).
- The source classifies RMSE among position-error performance metrics; it does not define RMSE as a measure of measurement precision (Sections 3.8 and 5, pp. 19-20 and 30).

---

## 4. Key Mathematical Formulations (Verbatim Equations)

### Horizontal Position Error (Equation 2, p. 19)

$$e_{\text{pos}} = \|\Delta\mathbf{p}_{xy}\|_2 = \sqrt{\Delta x^2 + \Delta y^2}$$

where:
- $\Delta x = x_{\text{est}} - x_{\text{ref}}$ and $\Delta y = y_{\text{est}} - y_{\text{ref}}$ are the coordinate error components between the estimated position and ground truth.
- $e_{\text{pos}}$ represents the horizontal 2D Euclidean position error.

### Position Error Metrics vs. Repeatability Evaluation (pp. 19–20)

- **Position Error Metrics (Accuracy)**: Mean, median, RMSE, and percentiles quantify the deviation of estimated positions from true reference coordinates.
- **Repeatability Precision**: Assessed through repeated experimental runs at static reference poses, measuring the sample dispersion / sample standard deviation of repeated position estimates around their sample mean.
