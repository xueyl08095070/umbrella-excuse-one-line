import pathlib
SENTENCE = "After three ribs snapped in one gust and you still called me 'the good umbrella,' I moved into the taxi's lost-and-found and changed my name to Spare."
def write_entry():
    pathlib.Path("/output/entry.txt").write_text(SENTENCE, encoding="utf-8")
write_entry()
