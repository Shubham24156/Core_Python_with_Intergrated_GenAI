import sys

from src.logger_config import setup_logger

if sys.platform != "win32":
    import numpy as np

logger = setup_logger()


def trigger_buzzer(duration_seconds=2):
    """Play synchronously; GUI callers dispatch this on a worker thread."""
    try:
        if duration_seconds not in (2, 5):
            raise ValueError("Choose a buzzer duration of 2 or 5 seconds.")
        duration_ms = int(duration_seconds * 1000)
        if sys.platform == "win32":
            import winsound
            winsound.Beep(1000, duration_ms)
            logger.info("Windows buzzer completed (%s seconds).", duration_seconds)
        else:
            from IPython import get_ipython
            from IPython.display import Audio, display
            if not getattr(get_ipython(), "kernel", None):
                raise RuntimeError("Desktop sound requires Windows; notebook audio requires a kernel.")
            sample_rate = 22050
            t = np.linspace(0, duration_seconds, int(sample_rate * duration_seconds), endpoint=False)
            signal = np.sin(2 * np.pi * 1000 * t)
            display(Audio(signal, rate=sample_rate, autoplay=True))
            logger.info("Requested notebook audio; playback cannot be confirmed.")
        return True
    except (ImportError, RuntimeError, OSError, ValueError, TypeError, OverflowError) as e:
        logger.exception("Failed to play audio alert: %s", e)
        print(f"Could not play buzzer sound: {e}")
        return False
