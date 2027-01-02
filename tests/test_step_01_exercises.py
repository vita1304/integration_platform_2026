def add_line(line, lines=None):
    if lines is None:
        lines = []
    lines.append(line)
    return lines


def test_lines_of_two_documents_do_not_mix():
    line_1 = add_line("line 1")
    line_2 = add_line("line 2")
    assert line_1 == ["line 1"]
    assert line_2 == ["line 2"]
