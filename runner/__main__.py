"""``python -m runner``: open the test runner page."""

from __future__ import annotations

import argparse
import logging
import os
import sys
import webbrowser

from runner.catalog import CatalogError, build, collect, last_results
from runner.run import Runner, target_url
from runner.server import Server
from utils.api_client import is_local

logger = logging.getLogger("runner")


def main() -> int:
    parser = argparse.ArgumentParser(prog="python -m runner", description="Run the OrangeHRM tests from a local web page.")
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--workers", type=int, choices=range(1, 9), help="tests at once (default: 4 locally, 3 on the demo)")
    parser.add_argument("--url", help="the OrangeHRM to test, instead of BASE_URL in .env (for example OrangeHRM-Python)")
    parser.add_argument("--php-url", help="also enable the A/B parity tests: compare the app at --url (or BASE_URL), taken to be "
                                          "OrangeHRM-Python, with the PHP OrangeHRM answering here")
    parser.add_argument("--no-browser", action="store_true", help="don't open the page automatically")
    options = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    if options.url:
        os.environ["BASE_URL"] = options.url.rstrip("/")  # read by run.target_url() and, through the environment, by pytest
    if options.php_url:
        os.environ["PARITY_PHP_URL"], os.environ["PARITY_PY_URL"] = options.php_url.rstrip("/"), target_url()

    logger.info("Listing the tests...")
    try:
        catalog = build(collect())
    except CatalogError as error:
        logger.error("%s", error)
        return 1
    runner = Runner(catalog, last_results(), options.workers or (4 if is_local(target_url()) else 3))
    try:
        server = Server(options.port, runner)
    except OSError as error:
        logger.error("Port %d can't be used (%s). Is the runner already open? Otherwise try --port %d.",
                     options.port, error, options.port + 1)
        return 1
    address = f"http://127.0.0.1:{server.server_port}/"
    logger.info("%d tests for %s\nOpen %s\nPress Ctrl+C to quit.", len(catalog), target_url(), address)
    if not options.no_browser:
        webbrowser.open(address)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    server.server_close()
    if runner.active:
        logger.info("Waiting for the running tests to finish and clean up. Press Ctrl+C again to end them now.")
        try:
            runner.stop()
            runner.wait()
        except KeyboardInterrupt:
            runner.stop(force=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
