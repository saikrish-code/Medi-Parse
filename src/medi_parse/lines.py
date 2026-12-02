"""Group segments into visual rows, in reading order."""

from medi_parse.schema import Segment


def group_rows(segments: list[Segment]) -> list[list[Segment]]:
    rows: list[list[Segment]] = []
    for segment in sorted(segments, key=lambda s: s.cy):
        if rows:
            last = rows[-1][-1]
            if abs(segment.cy - last.cy) < 0.5 * min(segment.height, last.height):
                rows[-1].append(segment)
                continue
        rows.append([segment])
    return [sorted(row, key=lambda s: s.x0) for row in rows]


def row_text(row: list[Segment]) -> str:
    return "  ".join(segment.text for segment in row)
