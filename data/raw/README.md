Place source files here before running `python scripts/import_data.py`.

## ESCO (`data/raw/esco/`)
Download CSV exports from https://esco.ec.europa.eu/en/use-esco/download
- `skills_en.csv`
- `occupations_en.csv`
- `occupationSkillRelations_en.csv`

## O*NET (`data/raw/onet/`)
Download from https://www.onetcenter.org/database.html
- `Occupation Data.txt`
- `Skills.txt`

## BLS (`data/raw/bls/`)
OEWS / projections CSV with O*NET-SOC crosswalk
- `oews.csv`

## PBS (`data/raw/pbs/`)
Pakistan LFS extracts
- `lfs_*.csv`
- Optional mapping: `data/mappings/pbs_occupation_map.csv`

## BE&OE (`data/raw/beoe/`)
Overseas employment statistics
- `overseas_employment.csv`

Processed outputs land in `data/processed/`. SQLite DB: `data/careerlab.db`.
