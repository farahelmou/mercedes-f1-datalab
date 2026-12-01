
# Data Quality Report — Mercedes F1 DataLab

## 1. Executive Summary

### Project Context

Mercedes F1 DataLab is an end-to-end Data Engineering and Analytics project
focused on exploring and analyzing Formula 1 historical data from the 2024 season.

The project uses publicly available data collected through the Jolpica-F1 API.
Its main objective is to build a reliable data foundation for analyzing
race results, driver performance, lap times, and pit stop strategies.

### Data Quality Assessment

A data quality assessment was conducted on the collected datasets to evaluate
their structure, completeness, consistency, uniqueness, and referential integrity.

The assessment covered:

- 24 Formula 1 races.
- 24 circuits.
- 25 drivers.
- 10 constructors.
- 479 race result records.
- 3,395 lap time records.
- 94 pit stop records.

### Key Findings

The analysis identified the following findings:

- No business key duplicates were detected in race results, lap times, or pit stops.
- No unknown driver or constructor references were found.
- All race references were matched to the race reference dataset.
- All circuit references were matched to the circuit reference dataset.
- All primary keys tested in the four reference datasets were unique.
- Missing values were identified in the `Time` and `FastestLap` fields.
- Atypical lap times and pit stop durations were observed, particularly during the Monaco Grand Prix.

### Overall Assessment

The collected datasets passed the implemented structural, numerical,
uniqueness, and referential integrity checks.

However, some missing and atypical values require contextual interpretation
before downstream transformations and analytical use.

The raw datasets will therefore be preserved without modification.
Any future cleaning or transformation will be documented and performed
in subsequent processing stages.


## 2. Dataset Overview

### 2.1 Data Sources

The datasets were collected from the Jolpica-F1 API, which provides
historical Formula 1 data.

The analysis focuses on the 2024 season and covers all 24 championship races.
Detailed lap time and pit stop data were collected for three selected Grand Prix:
Bahrain, Monaco, and Abu Dhabi.

### 2.2 Dataset Inventory

| Dataset | Records | Description |
|---|---:|---|
| Races | 24 | Season race calendar and event information |
| Circuits | 24 | Circuit identification and geographical information |
| Drivers | 25 | Driver reference information |
| Constructors | 10 | Constructor reference information |
| Race Results | 479 | Individual driver race results |
| Bahrain Lap Times | 1,129 | Lap-by-lap timing records |
| Monaco Lap Times | 1,233 | Lap-by-lap timing records |
| Abu Dhabi Lap Times | 1,033 | Lap-by-lap timing records |
| Bahrain Pit Stops | 43 | Pit stop records |
| Monaco Pit Stops | 23 | Pit stop records |
| Abu Dhabi Pit Stops | 28 | Pit stop records |
| **Total** | **5,041** | **Records across all datasets** |

### 2.3 Data Organization

The collected data is stored in JSON format in the Raw layer.

The directory structure is organized by season and, for detailed race data,
by Grand Prix.

```text
data/
└── raw/
    └── 2024/
        ├── races.json
        ├── circuits.json
        ├── drivers.json
        ├── constructors.json
        ├── race_results.json
        ├── bahrain/
        │   ├── lap_times.json
        │   └── pit_stops.json
        ├── monaco/
        │   ├── lap_times.json
        │   └── pit_stops.json
        └── abu_dhabi/
            ├── lap_times.json
            └── pit_stops.json
```

### 2.4 Data Granularity

The datasets have different levels of granularity:

- **Season level:** races, circuits, drivers, and constructors.
- **Race level:** race results, with one record per driver per Grand Prix.
- **Lap level:** lap times, with one record per driver and lap.
- **Pit stop level:** pit stops, with one record per driver stop.

Understanding this granularity is essential for defining appropriate keys,
avoiding incorrect joins, and building reliable analytical datasets.


## 3. Data Profiling Results

### 3.1 Race Results Profiling

A total of 479 individual race result records were analyzed.

#### Points Distribution

| Metric | Value |
|---|---:|
| Number of records | 479 |
| Minimum points | 0 |
| Maximum points | 26 |
| Average points | 5.10 |

All 479 records contain a points value.

#### Race Status Distribution

| Status | Number of Records |
|---|---:|
| Finished | 287 |
| Lapped | 138 |
| Retired | 49 |
| Did not start | 3 |
| Disqualified | 2 |
| **Total** | **479** |

The status distribution shows that most drivers were classified as
Finished or Lapped. Retirements and other exceptional race outcomes
represent a smaller portion of the dataset.

#### Driver and Constructor Participation

The dataset contains 25 drivers in the reference data and 10 constructors.

Most drivers participated in all 24 races. However, some drivers joined
or left the championship during the season, resulting in different
participation counts.

The Australian Grand Prix contains 19 result records instead of 20.
Only one Williams driver was classified in this race.

### 3.2 Lap Times Profiling

A total of 3,395 lap time records were analyzed across three Grand Prix.

| Grand Prix | Lap Time Records |
|---|---:|
| Bahrain | 1,129 |
| Monaco | 1,233 |
| Abu Dhabi | 1,033 |
| **Total** | **3,395** |

The lap time analysis revealed unusually high values in Monaco,
particularly during the first lap.

These values are associated with the race interruption following
the first-lap accident and should not automatically be interpreted
as ordinary lap durations or invalid records.

### 3.3 Pit Stops Profiling

A total of 94 pit stop records were analyzed.

| Grand Prix | Pit Stops | Minimum Duration | Maximum Duration | Average Duration |
|---|---:|---:|---:|---:|
| Bahrain | 43 | 23.866 s | 74.773 s | 26.639 s |
| Monaco | 23 | 23.813 s | 2,394.053 s | 1,659.602 s |
| Abu Dhabi | 28 | 21.276 s | 41.144 s | 24.521 s |

The Monaco dataset contains 16 unusually long first-lap pit stop
durations, ranging from approximately 38 to 40 minutes.

These values are associated with the race interruption and must be
interpreted in their historical context.

Additional unusually long pit stops were observed in Bahrain and
Abu Dhabi. These records require further investigation before any
potential treatment.


## 4. Data Quality Findings

### 4.1 Missing Values Analysis

Missing values were investigated in the race results dataset,
which contains 479 individual records.

| Field | Missing Records | Missing Rate |
|---|---:|---:|
| FastestLap | 17 | 3.55% |
| Time | 47 | 9.81% |

All missing values correspond to absent JSON keys.
No explicit null or empty-string values were found for these fields.

#### Missing Values by Race Status

The missing values are strongly associated with race status:

- All Finished and Lapped records contain both fields.
- Missing FastestLap values are concentrated among Retired,
  Did not start, and Disqualified records.
- Missing Time values are also concentrated among these statuses,
  particularly Retired records.

The absence of these fields may be related to race participation
and classification circumstances. However, the status alone does
not explain every individual case.

No missing values were replaced with zero or another artificial value.

### 4.2 Duplicate Detection

Duplicate detection was performed using dataset-specific business keys.

| Dataset | Total Records | Business Key Duplicates |
|---|---:|---:|
| Race Results | 479 | 0 |
| Lap Times | 3,395 | 0 |
| Pit Stops | 94 | 0 |

The business keys used were:

- Race Results: (season, round, driverId)
- Lap Times: (grand_prix, driverId, lap)
- Pit Stops: (grand_prix, driverId, stop)

No business key duplicates were detected in the three datasets.

### 4.3 Atypical Values and Outliers

Several unusual values were identified during data profiling.

#### Monaco Grand Prix

- First-lap lap times are unusually high.
- Sixteen first-lap pit stop durations range from approximately
  38 to 40 minutes.
- These observations are associated with the race interruption
  following a first-lap accident.

These values should be treated as race-context-dependent observations,
not automatically as invalid records.

#### Bahrain Grand Prix

Three unusually long pit stops were identified:

- Valtteri Bottas: 74.773 seconds.
- Nico Hulkenberg: 36.604 seconds.
- Logan Sargeant: 35.729 seconds.

#### Abu Dhabi Grand Prix

Four unusually long pit stops were identified:

- Valtteri Bottas: 41.144 seconds.
- Oscar Piastri: 32.774 seconds.
- Max Verstappen: 32.652 seconds.
- Liam Lawson: 32.317 seconds.

The Bahrain and Abu Dhabi observations require further investigation
before deciding whether they represent unusual race events,
operational delays, or data issues.

### 4.4 Structural and Schema Observations

The schema analysis identified optional fields in the race data.

For example:

- SecondPractice and ThirdPractice are absent from some race records.
- Sprint and SprintQualifying are present only for sprint weekends.
- FastestLap and Time are not available in every individual race result.

These variations are consistent with differences in race weekend formats
and individual race outcomes. They should not automatically be classified
as schema errors.


## 5. Validation Results

This section summarizes the validation checks performed to assess
the consistency and reliability of the collected datasets.

### 5.1 Numerical Validation

Numerical validation was performed on the following race result fields:

- grid
- laps
- points
- position

The checks evaluated numeric convertibility, negative values,
and integer constraints where applicable.

| Field | Invalid Numeric Values | Non-Integer Values | Business Rule Violations |
|---|---:|---:|---:|
| grid | 0 | 0 | 0 |
| laps | 0 | 0 | 0 |
| points | 0 | N/A | 0 |
| position | 0 | 0 | 0 |

No violations were detected under the implemented validation rules.

### 5.2 Business Consistency Validation

A consistency check was performed between the `position` and
`positionText` fields.

The validation considered both numeric classification positions
and special classification codes:

- R: Retired
- W: Did not start
- D: Disqualified

All 479 race result records passed the implemented consistency rule.

No inconsistent records were detected.

### 5.3 Referential Integrity Validation

Referential integrity checks were performed to ensure that identifiers
used across datasets correspond to existing reference records.

| Relationship | Unknown References |
|---|---:|
| Race Results → Drivers | 0 |
| Race Results → Constructors | 0 |
| Lap Times → Drivers | 0 |
| Pit Stops → Drivers | 0 |
| Race Results → Races | 0 |
| Races → Circuits | 0 |

All tested references were successfully matched to their corresponding
reference datasets.

### 5.4 Reference Key Uniqueness

Primary and business reference keys were checked for uniqueness
in the reference datasets.

| Reference Dataset | Key | Total Records | Duplicate Keys |
|---|---|---:|---:|
| Drivers | driverId | 25 | 0 |
| Constructors | constructorId | 10 | 0 |
| Circuits | circuitId | 24 | 0 |
| Races | season + round | 24 | 0 |

All tested reference keys were unique.

### 5.5 Duplicate Validation Summary

Business key duplicate detection was performed on the operational datasets.

| Dataset | Records | Duplicate Business Keys |
|---|---:|---:|
| Race Results | 479 | 0 |
| Lap Times | 3,395 | 0 |
| Pit Stops | 94 | 0 |

No duplicate business keys were detected.

The race results duplicate check also found no duplicates
according to the selected comparison fields.

---

## 6. Data Quality Decisions

Based on the profiling and validation results, the following
data quality decisions were established.

### 6.1 Data Preservation

All original JSON files will be preserved in the Raw layer.

No records will be deleted, modified, or overwritten during
the data quality assessment.

This ensures data traceability and allows future processing
decisions to be reproduced.

### 6.2 Missing Values Treatment

Missing values in `FastestLap` and `Time` will be preserved.

They will not be replaced with zero or arbitrary values because
their absence may be related to race participation and classification.

Future analytical transformations must account for missing values
according to the objective of each analysis.

### 6.3 Outlier Treatment

Unusual lap times and pit stop durations will not be automatically removed.

The Monaco observations will be retained with their race interruption
context.

The unusually long pit stops identified in Bahrain and Abu Dhabi
will remain flagged for further investigation.

### 6.4 Schema Variations

Optional fields such as `Sprint`, `SprintQualifying`,
`SecondPractice`, and `ThirdPractice` will be handled according
to their availability in each race weekend.

Their absence will not automatically be considered a data quality error.

### 6.5 Validation and Transformation Strategy

The validation results indicate that the datasets satisfy
the implemented structural, numerical, uniqueness, and
referential integrity checks.

However, the assessment does not guarantee that every business
rule or source-level value is correct.

Any future transformation or cleaning operation must:

- Preserve the original raw data.
- Be performed in a separate processing layer.
- Document the reason for each transformation.
- Preserve the original value when a correction or interpretation
  is applied.
- Avoid removing valid race-context-dependent observations.

---

## 7. Conclusion

The data quality assessment of the 2024 Formula 1 datasets
provided a clear understanding of their structure, completeness,
consistency, and potential limitations.

The collected datasets contain 5,051 records across 11 JSON files,
covering race information, reference entities, race results,
lap times, and pit stops.

The implemented validation checks identified:

- No business key duplicates in the analyzed operational datasets.
- No unknown references across the tested relationships.
- No duplicate keys in the four reference datasets.
- No violations of the implemented numerical and business rules.
- Missing values in selected race result fields.
- Atypical lap times and pit stop durations requiring contextual
  interpretation.

The assessment confirms that the datasets provide a suitable
foundation for the next stage of the Mercedes F1 DataLab project,
provided that the identified limitations are considered during
subsequent processing and analysis.

The Raw layer will remain unchanged. The next phase will focus
on designing and implementing the Batch Data Lakehouse architecture,
where the collected data will be organized into structured processing
layers and prepared for downstream analytics.

---

## 8. Assessment Scope and Limitations

This report documents the checks actually implemented during
the data quality assessment.

The validation scope was not exhaustive:

- Numerical and business rule validation focused on selected
  race result fields.
- Missing value analysis focused primarily on `FastestLap` and `Time`.
- Duplicate detection used dataset-specific business keys.
- Referential integrity was checked for the relationships
  explicitly listed in this report.
- Atypical values were investigated selectively and were not
  all independently verified against official timing records.

Consequently, passing the implemented checks should not be interpreted
as a guarantee that every source record is error-free.

Further validation may be introduced during downstream processing
when additional business requirements become clear.
