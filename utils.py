import time
import traceback


def retry(func, retries=3, delay=1):
    """
    Retry a function multiple times if it fails.

    Args:
        func: function to execute
        retries: number of attempts
        delay: delay between retries (seconds)

    Returns:
        result of func OR error dict
    """

    for attempt in range(1, retries + 1):
        try:
            return func()

        except Exception as e:
            print(f"\n[Retry {attempt}/{retries} failed]")
            print(f"Error: {e}")

            # Optional: detailed debug (helps a LOT in real projects)
            traceback.print_exc()

            if attempt < retries:
                time.sleep(delay)

    return {
        "status": "error",
        "message": "Max retries reached",
        "details": str(e)
    }