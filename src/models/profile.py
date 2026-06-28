from dataclasses import dataclass

@dataclass
class ProfileReport:
    dataset_name: str
    rows: int
    columns: int
    schema: list
    missing: list
    duplicates: list
    statistics: dict
    uniqueness: list
    findings: list
    validation_rules: list