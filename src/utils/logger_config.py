import logging
import os
import sys
import time
import re
from typing import Optional, TextIO
from datetime import datetime

# Global variables for log file management
_log_file_path: Optional[str] = None
_log_file_handle: Optional[TextIO] = None
_session_timestamp: Optional[str] = None


def get_session_timestamp() -> str:
    """
    Get or create the session timestamp for consistent naming.

    Returns:
        str: Timestamp string in milliseconds format.
    """
    global _session_timestamp
    if _session_timestamp is None:
        _session_timestamp = str(int(time.time() * 1000))
    return _session_timestamp


def set_session_timestamp(timestamp: str) -> None:
    """
    Set the session timestamp manually (for consistency with report names).

    Args:
        timestamp: Timestamp string to use for this session.
    """
    global _session_timestamp
    _session_timestamp = timestamp


def strip_ansi_codes(text: str) -> str:
    """
    Remove ANSI color codes from text.

    Args:
        text: Text potentially containing ANSI escape codes.

    Returns:
        str: Clean text without ANSI codes.
    """
    ansi_pattern = re.compile(r'\x1b\[[0-9;]*m')
    return ansi_pattern.sub('', text)


def init_logger(
    log_dir: str = "./example/logs",
    log_level: int = logging.INFO,
    console_output: bool = True
) -> str:
    """
    Initialize the logging system with both file and console handlers.

    Args:
        log_dir: Directory to save log files.
        log_level: Logging level (default: INFO).
        console_output: Whether to output to console as well.

    Returns:
        str: Path to the log file.
    """
    global _log_file_path, _log_file_handle

    # Create log directory if it doesn't exist
    try:
        os.makedirs(log_dir, exist_ok=True)
    except OSError as e:
        print(f"⚠️ Warning: Failed to create log directory: {log_dir}, error: {e}")
        return ""

    # Generate log file name with session timestamp
    timestamp = get_session_timestamp()
    log_filename = f"log_{timestamp}.txt"
    _log_file_path = os.path.join(log_dir, log_filename)

    # Open log file for writing
    try:
        _log_file_handle = open(_log_file_path, 'w', encoding='utf-8')
    except IOError as e:
        print(f"⚠️ Warning: Failed to open log file: {_log_file_path}, error: {e}")
        return ""

    # Configure root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(log_level)

    # Remove existing handlers to avoid duplicates
    for handler in root_logger.handlers[:]:
        root_logger.removeHandler(handler)

    # Create file handler with detailed format
    file_formatter = logging.Formatter(
        fmt='[%(asctime)s] [%(levelname)s] [%(name)s] %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )

    class LogFileHandler(logging.FileHandler):
        """Custom file handler that writes to the session log file."""

        def __init__(self):
            super().__init__(_log_file_path, mode='a', encoding='utf-8')

    file_handler = LogFileHandler()
    file_handler.setLevel(log_level)
    file_handler.setFormatter(file_formatter)
    root_logger.addHandler(file_handler)

    # Create console handler if needed
    if console_output:
        console_formatter = logging.Formatter(
            fmt='[%(levelname)s] %(message)s'
        )
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(log_level)
        console_handler.setFormatter(console_formatter)
        root_logger.addHandler(console_handler)

    # Write session start header
    write_to_log(f"{'=' * 60}")
    write_to_log(f"🚀 DeepResearch Session Started")
    write_to_log(f"📅 Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    write_to_log(f"📁 Log file: {_log_file_path}")
    write_to_log(f"{'=' * 60}\n")

    print(f"📝 Log file initialized: {_log_file_path}")

    return _log_file_path


def write_to_log(text: str, include_timestamp: bool = False) -> None:
    """
    Write text directly to the log file (for colored_print output).

    Args:
        text: Text to write to log file.
        include_timestamp: Whether to prepend timestamp.
    """
    global _log_file_handle

    if _log_file_handle is None:
        return

    try:
        # Strip ANSI color codes for clean log output
        clean_text = strip_ansi_codes(text)

        if include_timestamp:
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            _log_file_handle.write(f"[{timestamp}] {clean_text}")
        else:
            _log_file_handle.write(clean_text)

        _log_file_handle.flush()
    except Exception:
        pass  # Silently ignore write errors to avoid disrupting main flow


def get_log_file_path() -> Optional[str]:
    """
    Get the current log file path.

    Returns:
        Optional[str]: Path to the current log file, or None if not initialized.
    """
    return _log_file_path


def close_logger() -> None:
    """
    Close the log file and clean up resources.
    """
    global _log_file_handle, _log_file_path, _session_timestamp

    if _log_file_handle is not None:
        try:
            write_to_log(f"\n{'=' * 60}")
            write_to_log(f"✅ DeepResearch Session Ended")
            write_to_log(f"📅 Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            write_to_log(f"{'=' * 60}")
            _log_file_handle.close()
        except Exception:
            pass
        finally:
            _log_file_handle = None

    _log_file_path = None
    _session_timestamp = None


def is_logger_initialized() -> bool:
    """
    Check if the logger has been initialized.

    Returns:
        bool: True if logger is initialized, False otherwise.
    """
    return _log_file_handle is not None


if __name__ == "__main__":
    # Test the logger configuration
    log_path = init_logger()
    print(f"✅ Log initialized at: {log_path}")

    # Test writing
    write_to_log("This is a test log message\n")
    write_to_log("Another test message with timestamp\n", include_timestamp=True)

    # Test standard logging
    logger = logging.getLogger(__name__)
    logger.info("Test info message")
    logger.warning("Test warning message")
    logger.error("Test error message")

    close_logger()
    print("✅ Logger test completed")

