import logging
import os


class WorkerFilter(logging.Filter):
    def filter(self, record):
        record.worker = os.environ.get("PYTEST_XDIST_WORKER", "main")
        return True


def get_logger(name="TestSetup"):

    logger = logging.getLogger(name)

    if logger.hasHandlers():
        return logger

    logger.setLevel(logging.INFO)

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(worker)s | %(name)s | %(message)s",
        "%Y-%m-%d %H:%M:%S"
    )

    worker = os.environ.get("PYTEST_XDIST_WORKER", "main")

    log_folder = "logs"
    os.makedirs(log_folder, exist_ok=True)

    file_handler = logging.FileHandler(f"{log_folder}/test_{worker}.log")
    file_handler.setFormatter(formatter)

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    worker_filter = WorkerFilter()

    logger.addFilter(worker_filter)
    file_handler.addFilter(worker_filter)
    console_handler.addFilter(worker_filter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger