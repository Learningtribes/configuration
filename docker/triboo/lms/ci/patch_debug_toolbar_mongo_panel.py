import sys

PATH = "/usr/local/lib/python3.13/site-packages/debug_toolbar_mongo/panel.py"

OLD = "from debug_toolbar.panels import DebugPanel"

NEW = """try:
    from debug_toolbar.panels import DebugPanel
except ImportError:
    from debug_toolbar.panels import Panel as DebugPanel"""


def main():
    with open(PATH) as f:
        src = f.read()

    if OLD not in src:
        sys.stderr.write(
            "DebugPanel not found in %s; refuse to patch\n" % PATH
        )
        return 1

    with open(PATH, "w") as f:
        f.write(src.replace(OLD, NEW, 1))

    print("Patched %s to fix issue" % PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
