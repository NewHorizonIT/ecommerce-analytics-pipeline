from pathlib import Path

import pandas as pd


class MarkdownExporter:
    """Render ProfileReport to Markdown."""

    @staticmethod
    def render(report) -> str:
        sections = [
            MarkdownExporter._summary(report),
            MarkdownExporter._schema(report),
        ]

        if report.missing:
            sections.append(MarkdownExporter._missing(report))

        if report.uniqueness:
            sections.append(MarkdownExporter._uniqueness(report))

        numeric = MarkdownExporter._numeric_statistics(report)
        if numeric:
            sections.append(numeric)

        categorical = MarkdownExporter._categorical_statistics(report)
        if categorical:
            sections.append(categorical)

        findings = MarkdownExporter._findings(report)
        if findings:
            sections.append(findings)

        recommendations = MarkdownExporter._recommendations(report)
        if recommendations:
            sections.append(recommendations)

        return "\n\n---\n\n".join(sections)

    @staticmethod
    def _summary(report) -> str:
        return f"""# {Path(report.dataset_name).stem}

## Dataset Summary

| Metric | Value |
|--------|------:|
| Rows | {report.rows:,} |
| Columns | {report.columns} |
| Missing Columns | {len(report.missing)} |
| Duplicate Rows | {len(report.duplicates)} |
"""

    @staticmethod
    def _schema(report) -> str:
        schema = report.schema.copy()

        schema["Nullable"] = schema["Nullable"].map(
            {
                True: "Yes",
                False: "No",
            }
        )

        return (
            "## Schema\n\n"
            + schema.to_markdown(index=False)
        )

    @staticmethod
    def _missing(report) -> str:
        df = pd.DataFrame(report.missing)

        df = df.rename(
            columns={
                "column": "Column",
                "missing": "Missing",
                "percentage": "Missing %",
            }
        )

        df["Missing %"] = (
            df["Missing %"] * 100
        ).round(2).map(lambda x: f"{x}%")

        return (
            "## Missing Values\n\n"
            + df.to_markdown(index=False)
        )

    @staticmethod
    def _uniqueness(report) -> str:

        if isinstance(report.uniqueness[0], int):

            df = pd.DataFrame(
                {
                    "Column": report.schema["Column Name"],
                    "Unique Values": report.uniqueness,
                }
            )

        else:
            df = pd.DataFrame(report.uniqueness)

        return (
            "## Unique Values\n\n"
            + df.to_markdown(index=False)
        )

    @staticmethod
    def _numeric_statistics(report):

        rows = []

        for column, stat in report.statistics.items():

            if pd.isna(stat["mean"]):
                continue

            rows.append(
                {
                    "Column": column,
                    "Mean": round(stat["mean"], 2),
                    "Std": round(stat["std"], 2),
                    "Min": stat["min"],
                    "25%": stat["25%"],
                    "50%": stat["50%"],
                    "75%": stat["75%"],
                    "Max": stat["max"],
                }
            )

        if not rows:
            return ""

        return (
            "## Numeric Statistics\n\n"
            + pd.DataFrame(rows).to_markdown(index=False)
        )

    @staticmethod
    def _categorical_statistics(report):

        rows = []

        for column, stat in report.statistics.items():

            if pd.isna(stat["top"]):
                continue

            rows.append(
                {
                    "Column": column,
                    "Unique": stat["unique"],
                    "Top": stat["top"],
                    "Frequency": stat["freq"],
                }
            )

        if not rows:
            return ""

        return (
            "## Categorical Statistics\n\n"
            + pd.DataFrame(rows).to_markdown(index=False)
        )

    @staticmethod
    def _findings(report):

        findings = []

        if report.missing:
            findings.append(
                f"{len(report.missing)} columns contain missing values."
            )

            for item in report.missing:
                findings.append(
                    f"{item['column']} has {item['missing']} missing values ({item['percentage'] * 100:.2f}%)."
                )

        if report.duplicates.empty:
            findings.append("No duplicate rows detected.")

        if report.uniqueness[0] == report.rows:
            findings.append("Primary key appears to be unique.")

        if not findings:
            return ""

        text = "\n".join(
            f"- {item}"
            for item in findings
        )

        return f"""## Findings

{text}
"""

    @staticmethod
    def _recommendations(report):

        recommendations = []

        if report.missing:
            recommendations.append(
                "Investigate missing values before loading into the warehouse."
            )

        if report.duplicates.empty is False:
            recommendations.append(
                "Remove duplicate rows before transformation."
            )

        if recommendations == []:
            return ""

        text = "\n".join(
            f"- {item}"
            for item in recommendations
        )

        return f"""## Recommendations

{text}
"""