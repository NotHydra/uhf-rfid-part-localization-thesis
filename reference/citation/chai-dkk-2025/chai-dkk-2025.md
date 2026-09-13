# Reference: chai-dkk-2025

## 1. Bibliographic Metadata

| Parameter | Source-Grounded Value |
|---|---|
| **Citation Key** | `chai-dkk-2025` |
| **Source Title** | *DUA-MQTT: A Distributed High-Availability Message Communication Model for the Industrial Internet of Things* (p. 1) |
| **Authors or Organization** | Anying Chai, Wanda Yin, Mengjia Lian, Yunpeng Sun, Chenyang Guo, Lei Wang, and Zhaobo Fang (p. 1) |
| **Publication** | *Sensors*, Volume 25, Issue 16, Article 5071, pp. 1–26 (p. 1) |
| **Publication Date** | 12 August 2025 (p. 1) |
| **PDF Length** | 26 pages |
| **DOI or Identifier** | [10.3390/s25165071](https://doi.org/10.3390/s25165071) (p. 1) |
| **Access and License Statement** | Open access under the Creative Commons Attribution 4.0 International (CC BY 4.0) license (p. 1) |

---

## 2. Standard Citation (Harvard Style)

> Chai, A., Yin, W., Lian, M., Sun, Y., Guo, C., Wang, L. dan Fang, Z., 2025. DUA-MQTT: A Distributed High-Availability Message Communication Model for the Industrial Internet of Things. *Sensors*, 25(16), 5071, pp.1–26. https://doi.org/10.3390/s25165071.

---

## 3. Source-Supported Summary

- Achieving stable communication with low latency and high throughput in dynamic and complex industrial environments remains a core challenge, where unexpected disconnections and transmission bottlenecks can degrade network performance (Section 1, p. 2).
- The MQTT protocol supports three distinct Quality of Service (QoS) levels: QoS 0 (at most once) without acknowledgments or retries, QoS 1 (at least once) with acknowledgments, and QoS 2 (only once) with a four-step handshake (Section 3.2, pp. 11–12).
- When agents experience abnormal disconnections or message timeouts (identified via KEEPALIVE failure or PINGRESP timeout), fault recovery mechanisms and reconnection procedures are triggered (Section 3.2, p. 12).
- During fault handling, reconnection, and retransmission across distributed brokers and nodes, there is an inherent risk of message duplication (Section 3.2, pp. 11–12).
- To prevent message duplication and routing loops, each message is assigned a globally unique Message Identifier (MID) upon generation, and communicating nodes maintain an in-memory deduplication cache with a limited time-to-live (TTL) to filter repeated messages before processing (Section 3.2, pp. 11–12).
