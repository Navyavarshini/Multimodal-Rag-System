from src.ingestion.document_parser import DocumentParser


def test_pdf_parsing():

    parser = DocumentParser()

    data = parser.parse_pdf("sample_documents/research_paper.pdf")

    assert len(data) > 0


def test_text_parsing():

    parser = DocumentParser()

    data = parser.parse_text_file("sample_documents/test.txt")

    assert data[0]["content_type"] == "text"