from typing import List
import logfire

def chunk_text(text: str, chunk_size: int = 1500) -> List[str]:
    """
    Simple semantic-ish chunker that splits by paragraphs.
    Ensures chunks do not exceed the specified size.
    """
    with logfire.span("✂️ Text Chunking", text_length=len(text)):
        if not text.strip(): 
            return []
            
        # Split on blank lines; break any paragraph that is still too large
        # (e.g. HTML text joined with single newlines) by line, then by length.
        paragraphs = []
        for para in text.split("\n\n"):
            if len(para) < chunk_size:
                paragraphs.append(para)
                continue
            for line in para.split("\n"):
                for i in range(0, len(line), chunk_size - 1):
                    paragraphs.append(line[i : i + chunk_size - 1])

        chunks = []
        current_chunk = ""
        
        for p in paragraphs:
            if len(current_chunk) + len(p) < chunk_size:
                current_chunk += p + "\n\n"
            else:
                if current_chunk.strip():
                    chunks.append(current_chunk.strip())
                current_chunk = p + "\n\n"
        
        if current_chunk.strip():
            chunks.append(current_chunk.strip())
            
        valid_chunks = [c for c in chunks if c.strip()]
        logfire.info(f"✅ Generated {len(valid_chunks)} chunks")
        return valid_chunks