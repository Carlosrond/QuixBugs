
def wrap(text, cols):
    lines = []
    while len(text) > cols:
        end = text.rfind(' ', 0, cols + 1)
        if end == -1:
            end = cols
        elif end == 0:
            # Preserve the leading space and leave the next word intact.
            end = 1
        line, text = text[:end], text[end:]
        lines.append(line)

    lines.append(text)
    return lines

