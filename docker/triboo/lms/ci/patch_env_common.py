import sys

PATH = ['/edx/app/edxapp/edx-platform/lms/envs/common.py', '/edx/app/edxapp/edx-platform/cms/envs/common.py']

OLD = "INSTALLED_APPS = ["

NEW = """INSTALLED_APPS = [
    # FIX MISSING APPS
    'openedx.core.djangoapps.bookmarks.apps.BookmarksConfig',
    'openedx.core.djangoapps.schedules.apps.SchedulesConfig',
    'openedx.core.djangoapps.theming.apps.ThemingConfig',

    """

MISSING_APPS = ['openedx.core.djangoapps.bookmarks.apps.BookmarksConfig', 'openedx.core.djangoapps.schedules.apps.SchedulesConfig', 'openedx.core.djangoapps.theming.apps.ThemingConfig']

def main():
    for i in PATH:
        with open(i) as f:
            src = f.read()

        for j in MISSING_APPS:
            if j in src:
                sys.stderr.write(
                    "Missing APPs found in %s; refuse to patch\n" % i
                )
                return 1

        with open(i, "w") as f:
            f.write(src.replace(OLD, NEW, 1))

        print("Patched %s to fix issue" % i)


if __name__ == "__main__":
    sys.exit(main())
