from trustlens.segment import segment


def test_joins_wrapped_lines_into_one_sentence():
    text = "The drug reduced symptoms by 30%\nin a 2021 clinical trial."
    sentences = [s for s in segment(text) if not s.is_heading]
    assert len(sentences) == 1
    assert "30%" in sentences[0].text and "2021" in sentences[0].text


def test_blank_line_separates_paragraphs():
    assert len(segment("First sentence here.\n\nSecond sentence here.")) == 2


def test_heading_and_list_detected():
    sentences = segment("# Title\n- first item\n- second item")
    assert sentences[0].is_heading and sentences[0].text == "Title"
    assert sentences[1].is_list_item and sentences[2].is_list_item


def test_abbreviation_does_not_split_sentence():
    sentences = segment("Dr. Smith joined the U.S. team in 2020.")
    assert len(sentences) == 1


def test_two_real_sentences_split():
    sentences = segment("The trial succeeded. The results were published.")
    assert len(sentences) == 2
