import os
import re

# A run of two or more identical units in the interleaved form
# (letter, "1", letter, "1", ...): the whole match is one maximal run.
_LONG_RUN = re.compile(rb"(?P<x>.)1(?:(?P=x)1)+")
# Any doubled letter in the original line.
_DOUBLED = re.compile(rb"(?P<x>.)(?P=x)")


def encode(data):
    if not data:
        return b""
    # One maximal run (also covers the 900,000-letter case): the first
    # 64 bytes being identical is the cheap trigger for the full check,
    # so ordinary lines never pay for the count scan.
    if data[:64] == data[:1] * 64 and data.count(data[:1]) == len(data):
        return data[:1] + str(len(data)).encode()
    # Interleave every letter with a "1" count at C speed: the strided
    # slice assignment drops the letters into the even slots of a
    # bytearray already filled with "1"s.  Every length-1 run is now
    # already encoded correctly.
    interleaved = bytearray(b"1" * (2 * len(data)))
    interleaved[::2] = data
    if _DOUBLED.search(data) is None:
        return bytes(interleaved)
    # Collapse each run of length >= 2 ("a1a1a1" -> "a3").  The regex
    # engine scans in C and the callback fires once per long run, not
    # once per run; replacements for short runs repeat constantly
    # (few letters x few lengths), so they are cached by match bytes.
    cache = {}
    cache_get = cache.get

    def collapse(match):
        whole = match[0]
        encoded = cache_get(whole)
        if encoded is None:
            encoded = whole[:1] + str(len(whole) // 2).encode()
            if len(whole) <= 64:
                cache[whole] = encoded
        return encoded

    # The bytearray goes straight to the regex engine: converting it
    # to bytes first would copy the whole interleaved line for nothing.
    return _LONG_RUN.sub(collapse, interleaved)


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(input_dir)[0]
    with open(os.path.join(input_dir, name), "rb") as handle:
        data = handle.read().rstrip(b"\r\n")
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(output_dir, stem + ".out"), "wb") as handle:
        handle.write(encode(data) + b"\n")


if __name__ == "__main__":
    main()
