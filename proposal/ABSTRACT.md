# ***DESIGN AND CONSTRUCTION OF A UHF RFID-BASED PART LOCALIZATION SYSTEM USING TRILATERATION AND LOG-DISTANCE PATH LOSS MODEL IN THE PT XYZ PRE-MACHINING AREA***

| | |
|---|---|
| *By* | *: Rizky Irswanda Ramadhana* |
| *Student Identity Number* | *: 11231089* |
| *Supervisor* | *: Boby Mugi Pratama, S.Si., M.Han.* |
| *Co-Supervisor* | *: Adi Mahmud Jaya Marindra, S.T., M.Eng., Ph.D.* |

## ***ABSTRACT***

*High internal logistics dynamics and the heterogeneous placement of heavy metallic parts within the PT XYZ pre-machining area lead to manual tracking challenges and operational search delays. The open layout characteristic of this manufacturing facility, covering an area of $13.069\text{ m} \times 6.996\text{ m}$, induces severe multipath reflections and electromagnetic wave attenuation caused by surrounding metallic surfaces, which trigger significant non-linear fluctuations in Received Signal Strength Indicator (RSSI) measurements from passive Ultra-High Frequency Radio Frequency Identification (UHF RFID) tags. This study aims to design and construct an automated UHF RFID-based part localization system to estimate continuous two-dimensional $(x, y)$ coordinates in real time without altering existing factory floor configurations. The system architecture integrates a perception layer consisting of on-metal passive tags mounted on part-associated tag carriers, three perimeter circular directional Chainway Ant-RC05 antennas (5 dBi), and an edge-computing Chainway URA4 fixed reader running the Android 13 operating system. Raw telemetry observations are aggregated using a dynamic sliding time-window ($2\text{--}3\text{ s}$) and filtered via a truncated mean algorithm that removes 20% of distribution tail extremes to suppress signal noise. Range estimates are computed through an empirically calibrated Log-Distance Path Loss (LDPL) model per antenna, which are subsequently resolved deterministically via a closed-form two-dimensional Linear Least Squares (LLS) trilateration matrix solver hosted on a dedicated Python FastAPI inference microservice. This service interfaces with a Laravel 13 application backend via MQTT telemetry and HTTP REST API protocols, rendering real-time part coordinates on an interactive web dashboard. System evaluation comprises functional black box testing, spatial position accuracy assessment using Mean Absolute Error (MAE) and Root Mean Square Error (RMSE) across 15 reference points, repeatability precision dispersion, multi-tag density stress testing up to 100 parts, and end-to-end telemetry update latency responsivity.*

***Keywords*** *: UHF RFID, RSSI, part localization, trilateration, Log-Distance Path Loss*
