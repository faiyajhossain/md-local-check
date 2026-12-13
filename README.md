# md-local-check

Catch broken relative paths before publishing documentation. Requires Python 3.8+ only.

~~~sh
python3 check.py --test
printf '%s' '[Guide](missing.md)' > sample.md
python3 check.py sample.md
# sample.md:1: missing missing.md
~~~

Pass multiple files to check them together. Paths resolve from each document's directory. Missing targets produce exit code 1. A clean run exits 0.

Checks simple inline links and images. Skips fenced blocks and web URLs. Does not validate fragments or parse titles, inline code, reference links or nested parentheses.
