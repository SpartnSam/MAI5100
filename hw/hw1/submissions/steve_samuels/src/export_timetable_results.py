"""Run timetable experiments and update the C2.1 results table in written.md."""

from pathlib import Path

import timetable


INSTANCES = ("ug_tiny", "ug_small", "ug_medium")
TABLE_HEADER = (
    "| Instance | Solver | Solved | Assignments | Checks | ms | Back-to-back |\n"
    "|---|---|---|---:|---:|---:|---:|"
)


def makeResultsTable():
    rows = [TABLE_HEADER]
    for instance in INSTANCES:
        _, results = timetable.collectExperimentResults(instance)
        for result in results:
            status = result["solved"]
            if status is True:
                status = "Yes"
            elif status is False:
                status = "No"
            else:
                status = "Gave up"

            rows.append(
                "| %s | %s | %s | %d | %d | %.1f | %s |"
                % (
                    instance,
                    result["solver"],
                    status,
                    result["assignments"],
                    result["checks"],
                    result["ms"],
                    result["back_to_back"],
                )
            )
    return "\n".join(rows)


def updateWrittenResults():
    writtenPath = Path(__file__).resolve().parent.parent / "written.md"
    content = writtenPath.read_text(encoding="utf-8")
    startHeading = "### C2.1 Results table"
    endHeading = "### C2.2 Analysis"
    start = content.find(startHeading)
    end = content.find(endHeading, start + len(startHeading))
    if start < 0 or end < 0:
        raise ValueError("Could not locate the C2.1 results table section.")

    tableStart = start + len(startHeading)
    updated = (
        content[:tableStart]
        + "\n\n"
        + makeResultsTable()
        + "\n\n"
        + content[end:]
    )
    writtenPath.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    updateWrittenResults()
