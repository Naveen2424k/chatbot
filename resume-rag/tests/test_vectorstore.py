from rag.vectorstore import chunk_text

def test_chunk_text():
    sample_text = "Python developer with extensive knowledge of machine learning and natural language processing. " * 30
    chunks = chunk_text(sample_text, chunk_size=300, chunk_overlap=50)
    
    assert len(chunks) > 1
    for chunk in chunks:
        assert len(chunk) <= 350
