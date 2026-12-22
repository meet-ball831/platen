import hashlib, sys

NEW_SHA256 = "b71360ce017be72551cf16f0e6988ebf230cd7ba08146740b2baaa47265be725"

# The update script applies the tested changes to index.html
s = open("index.html", encoding="utf-8", newline="").read()
if hashlib.sha256(s.encode("utf-8")).hexdigest() == NEW_SHA256:
    print("Already up to date")
    sys.exit(0)
