import sys

PATH = '/edx/app/edxapp/edx-platform/lms/envs/test.py'

OLD = "ACE_ROUTING_KEY = 'edx.core.low'"

NEW = """ACE_ROUTING_KEY = 'edx.core.low'

# FIX MISSIMG SETTINGS
POLICY_CHANGE_GRADES_ROUTING_KEY = LOW_PRIORITY_QUEUE
RECALCULATE_GRADES_ROUTING_KEY = LOW_PRIORITY_QUEUE
RECALCULATE_PROGRESS_ROUTING_KEY = LOW_PRIORITY_QUEUE
"""

MISSING_SETTINGS = ['POLICY_CHANGE_GRADES_ROUTING_KEY', 'RECALCULATE_GRADES_ROUTING_KEY', 'RECALCULATE_PROGRESS_ROUTING_KEY']


def main():
    with open(PATH) as f:
        src = f.read()

    for i in MISSING_SETTINGS:
        if i in src:
            sys.stderr.write(
                "Missing SETTINGS found in %s; refuse to patch\n" % PATH
            )
            return 1

    with open(PATH, "w") as f:
        f.write(src.replace(OLD, NEW, 1))

    print("Patched %s to fix issue" % PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
