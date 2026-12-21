# Fastest Run-Length Encoder.
#
# One line of lowercase letters in, its run-length encoding out: every
# maximal run becomes its letter followed by its length in decimal, with no
# separators (aaabbc -> a3b2c1). itertools.groupby walks the bytes in C and
# hands over one group per run; consuming a group into bytes (also C) gives
# the run's length, so the whole 900,000-letter line encodes far inside the
# 1.3-second cap.
import os
from itertools import groupby

INPUT_DIR = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
OUTPUT_DIR = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')


def main():
    in_files = [f for f in os.listdir(INPUT_DIR) if f.endswith('.in')]
    in_file = in_files[0]
    with open(os.path.join(INPUT_DIR, in_file), 'rb') as fh:
        data = fh.read()

    # One line of lowercase letters plus its line end. The line end is
    # stripped before encoding so it is never counted as a run.
    data = data.rstrip(b'\r\n')

    # itertools.groupby walks the bytes in C and hands over one group per
    # maximal run; consuming a group into bytes (also C) gives the run's
    # length. Each run is written as its letter followed by its length in
    # decimal, with no separators: aaabbc becomes a3b2c1.
    out = []
    append = out.append
    for letter, group in groupby(data):
        append(bytes([letter]))
        append(str(len(bytes(group))).encode())

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, in_file[:-3] + '.out'), 'wb') as fh:
        fh.write(b''.join(out) + b'\n')


main()
