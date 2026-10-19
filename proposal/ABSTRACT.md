# ***DESIGN AND CONSTRUCTION OF A UHF RFID-BASED HEAVY EQUIPMENT PART LOCALIZATION SYSTEM USING TRILATERATION AND LOG-DISTANCE PATH LOSS MODEL IN THE PT KOMATSU REMANUFACTURING ASIA PRE-MACHINING AREA***

| | |
|---|---|
| *By* | *: Rizky Irswanda Ramadhana* |
| *Student Identity Number* | *: 11231089* |
| *Supervisor* | *: Boby Mugi Pratama, S.Si., M.Han.* |
| *Co-Supervisor* | *: Adi Mahmud Jaya Marindra, S.T., M.Eng., Ph.D.* |

## ***ABSTRACT***

*High internal logistics dynamics and varied placement of heavy equipment parts within the PT Komatsu Remanufacturing Asia pre-machining area create manual tracking challenges and operational search delays. The open workshop layout measuring $13.00\text{ m} \times 7.00\text{ m}$ containing massive metallic parts such as carbon steel and cast iron induces intense multipath interference and electromagnetic signal attenuation. These physical conditions trigger non-linear fluctuations in Received Signal Strength Indicator (RSSI) measurements from passive Ultra-High Frequency Radio Frequency Identification (UHF RFID) tags, complicating accurate distance estimation. This study aims to design and construct an automated UHF RFID-based part localization system to estimate continuous two-dimensional $(x, y)$ coordinates in real time without altering factory floor configurations. The system architecture integrates on-metal passive tags attached to part-associated tag carriers, three perimeter directional Chainway Ant-RC05 antennas, and one Chainway URA4 fixed reader. Telemetry RSSI data is processed using a sliding window and truncated mean filter to suppress signal fluctuations. Radial distance estimation is calculated using an empirically calibrated Log-Distance Path Loss (LDPL) model for each antenna, then deterministically resolved via a two-dimensional Linear Least Squares (LLS) trilateration matrix formulation on a spatial inference server. The estimated coordinates are synchronized to an application server for visualization on an interactive web monitoring dashboard. System performance is evaluated through functional black box testing, position accuracy using Mean Absolute Error (MAE) and Root Mean Square Error (RMSE) at evaluation reference points, repeatability precision of position estimates, robustness across density variations up to 100 active tags simultaneously, and end-to-end telemetry update latency responsivity.*

***Keywords*** *: UHF RFID, RSSI, part localization, trilateration, Log-Distance Path Loss*
