import fund_why as fw


def test_sentences_naming_and_labels():
    text = "We raised $50 million in a private placement led by RA Capital. The weather was fine. RA Capital's partner joined our board of directors."
    hits = fw.sentences_naming(text, "RA Capital")
    assert len(hits) == 2 and hits[0].startswith("We raised")
    assert fw.label("The shares were acquired for investment purposes.") == ["investment purposes only"]
    assert "financing participation" in fw.label("Pursuant to the Securities Purchase Agreement the Reporting Persons purchased shares.")
    rel = fw.relation([{"quote": "Added the chief investment officer of Perceptive: it is great."}, {"quote": "a term loan agreement with OrbiMed"}])
    assert "fund's own words" in rel and "lender" in rel


def test_text_of_strips_markup():
    assert fw.text_of("<p>A&amp;B <b>bold</b></p><script>x()</script>") == "A&B bold"
