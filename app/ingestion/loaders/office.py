import logfire


def _parse_docx(file_path: str) -> str:
    from docx import Document

    doc = Document(file_path)
    parts: list[str] = [p.text for p in doc.paragraphs if p.text.strip()]

    for table in doc.tables:
        for row in table.rows:
            cells = [c.text.strip() for c in row.cells if c.text.strip()]
            if cells:
                parts.append(" | ".join(cells))

    return "\n\n".join(parts)


def _parse_pptx(file_path: str) -> str:
    from pptx import Presentation

    prs = Presentation(file_path)
    slides: list[str] = []

    for idx, slide in enumerate(prs.slides, start=1):
        lines: list[str] = []
        for shape in slide.shapes:
            if shape.has_text_frame:
                text = shape.text_frame.text.strip()
                if text:
                    lines.append(text)
            elif getattr(shape, "has_table", False) and shape.has_table:
                for row in shape.table.rows:
                    cells = [c.text.strip() for c in row.cells if c.text.strip()]
                    if cells:
                        lines.append(" | ".join(cells))

        if slide.has_notes_slide:
            notes = slide.notes_slide.notes_text_frame.text.strip()
            if notes:
                lines.append(f"Notes: {notes}")

        if lines:
            slides.append(f"Slide {idx}\n" + "\n".join(lines))

    return "\n\n".join(slides)


def parse_office(file_path: str) -> str:
    """
    Parse Office documents (.docx, .pptx) with python-docx / python-pptx.

    Not using `unstructured` here: it imports python-magic, which on Windows
    hangs or segfaults while loading libmagic.
    """
    with logfire.span("📄 Office Document Parsing", filename=file_path):
        try:
            ext = file_path.lower().rsplit(".", 1)[-1]
            if ext == "docx":
                full_text = _parse_docx(file_path)
            elif ext == "pptx":
                full_text = _parse_pptx(file_path)
            else:
                raise ValueError(f"Unsupported office format: .{ext}")

            if not full_text.strip():
                logfire.warning(f"⚠️ No text extracted from {file_path}")
            else:
                logfire.info(f"✅ Successfully parsed {len(full_text)} characters")

            return full_text
        except Exception as e:
            logfire.error(f"❌ Office Parse Failed: {e}")
            raise
