
def export_report_to_markdown(report, output_file):
    """
    Export the given report to a Markdown file.

    Args:
        report (dict): The report data to be exported.
        output_file (str): The path to the output Markdown file.
    """
    with open(output_file, 'w') as f:
        f.write("# Report\n\n")
        for section, content in report.items():
            f.write(f"## {section}\n\n")
            f.write(f"{content}\n\n")
    