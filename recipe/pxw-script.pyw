import sys
from pathlib import Path

from px.main import main

if __name__ == "__main__":
    sys.argv[0] = str(Path(__file__).with_name("pxw.exe"))
    sys.exit(main())
