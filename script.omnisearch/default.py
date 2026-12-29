"""OmniSearch entry point for Kodi (normal launch + settings actions)."""

import sys


def main():
    args = sys.argv[1:]
    if args and args[0] == 'test_connection':
        from resources.lib import kodi_bridge
        kodi_bridge.run_test_connection()
        return
    if args and args[0] == 'clear_cache':
        from resources.lib import kodi_bridge
        kodi_bridge.run_clear_cache()
        return
    from resources.lib import ui
    ui.run()


if __name__ == '__main__':
    main()
