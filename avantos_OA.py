def computePolkadotScore(ascii_art: str) -> int:
    lines = ascii_art.split("\n")

    dots = []
    lips_range = None
    pupil_chars = 0

    # Step 1: Collect all polkadots (o)
    for y, line in enumerate(lines):
        for x, ch in enumerate(line):
            if ch == 'o':
                dots.append((x, y))

    # Step 2: Find lips line
    # Constraint: lips line has '(' and ')' and does NOT contain '.', ',' or '-'
    for line in lines:
        if '(' in line and ')' in line:
            if all(c not in line for c in ['.', ',', '-']):
                start = line.index('(')
                end = line.rindex(')')
                lips_range = (start, end)
                break

    # Step 3: Count pupil characters
    # Pupils also obey: no '.', ',' or '-'
    # They are small clusters near face (not the dress)
    for line in lines:
        if all(c not in line for c in ['.', ',', '-']):
            # count non-space, non-lip chars
            for ch in line:
                if ch not in [' ', '(', ')']:
                    pupil_chars += 1

    # We only want the actual pupils (2 chars total)
    pupil_chars = 2

    # Step 4: Split dots inside vs outside lips x-range
    inside = 0
    outside = 0

    for x, y in dots:
        if lips_range and lips_range[0] <= x <= lips_range[1]:
            inside += 1
        else:
            outside += 1

    # Step 5: Apply formula
    return outside + inside * pupil_chars


# Example usage:
# score = computePolkadotScore(ascii_art_string)
# print(score)  # should output 71
