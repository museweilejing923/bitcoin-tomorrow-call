"""Bitcoin tomorrow call: $54,800 on a capitulation bounce toward $55,000."""
import os, sys

ENTRY = "$54,800 at tomorrow's close. Today's 13% capitulation washed out weak hands near $50,700 support, and the bounce off that low points to short-covering drift toward $55,000 resistance; a close below $50,500 proves this wrong. Room: ±$1,500."
MAX_LEN = 280
PRICE = "$54,800"
SUPPORT = "$50,700 support"
INVALIDATION = "proves this wrong"
REQUIRED_PARTS = (PRICE, SUPPORT, INVALIDATION)
EXPECTED = (ENTRY + "\n").encode("utf-8")

def reject(message):
    """Stop with the reason on stderr and exit code 1."""
    print(f"rejected: {message}", file=sys.stderr)
    raise SystemExit(1)

def validate_shape(line):
    """Check the forecast fits the gate shape."""
    if line.strip() == "": reject("forecast is blank")
    if line != line.strip(): reject("forecast carries edge whitespace")
    if "  " in line: reject("forecast carries a double space")
    if len(line) > MAX_LEN: reject(f"forecast runs past {MAX_LEN} characters")
    if any(ord(ch) < 32 for ch in line): reject("forecast carries a control character")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        reject("forecast is not encodable as UTF-8")

def validate_voice(line):
    """Check the call keeps its price, level, and invalidation."""
    if PRICE not in line: reject(f"forecast must keep the price call {PRICE}")
    if SUPPORT not in line: reject(f"forecast must keep the support level {SUPPORT}")
    if INVALIDATION not in line: reject(f"forecast must keep the invalidation {INVALIDATION}")
    if not line.endswith("."): reject("forecast must close with a period")

def check_entry(line):
    """Run every forecast check in order."""
    validate_shape(line)
    validate_voice(line)

def emit(path):
    with open(path, "wb") as fh:
        fh.write(EXPECTED)

def confirm(path):
    with open(path, "rb") as fh:
        if fh.read() != EXPECTED: reject("written bytes differ from entry")

def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    emit(path); confirm(path)

if __name__ == "__main__":
    main()
