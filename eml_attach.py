import email, os, sys, urllib.request
raw = urllib.request.urlopen(sys.argv[1], timeout=10).read()
msg = email.message_from_bytes(raw)
use_color = "NO_COLOR" not in os.environ and sys.stdout.isatty()
for part in msg.walk():
    name = part.get_filename()
    if name:
        size = len(part.get_payload(decode=True) or b"")
        label = f"\033[36m{name}\033[0m" if use_color else name
        print(f"{label}\t{size}")