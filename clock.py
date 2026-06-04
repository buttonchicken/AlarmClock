import time
import datetime
import os
import platform
import subprocess

def prevent_sleep(seconds):
    sys = platform.system()
    if sys == 'Darwin':
        return subprocess.Popen(['caffeinate', '-t', str(int(seconds + 5))])
    elif sys == 'Windows':
        import ctypes
        ctypes.windll.kernel32.SetThreadExecutionState(0x80000003)
        return 'windows'
    return None

def allow_sleep(handle):
    if handle == 'windows':
        import ctypes
        ctypes.windll.kernel32.SetThreadExecutionState(0x80000000)
    elif handle is not None:
        handle.terminate()

def set_alarm():
    alarm_str = input("Enter alarm time in 24-hr format (HH:MM): ")
    try:
        alarm_time = datetime.datetime.strptime(alarm_str, "%H:%M").time()
    except ValueError:
        print("Invalid format! Use HH:MM.")
        return

    now = datetime.datetime.now()
    alarm_dt = datetime.datetime.combine(now.date(), alarm_time)

    if alarm_dt <= now:
        alarm_dt += datetime.timedelta(days=1)

    seconds_to_wait = (alarm_dt - now).total_seconds()
    print(f"Alarm set for {alarm_dt.strftime('%Y-%m-%d %H:%M')}")
    print("Sleeping until the target time... (Press Ctrl+C to cancel)")

    sleep_handle = prevent_sleep(seconds_to_wait)
    try:
        time.sleep(seconds_to_wait)
        trigger_alarm()
    except KeyboardInterrupt:
        print("\nAlarm cancelled.")
    finally:
        allow_sleep(sleep_handle)

def trigger_alarm():
    print("\n*** WAKE UP! ***")
    sys = platform.system()
    if sys == 'Windows':
        import winsound
        for _ in range(5):
            winsound.Beep(1000, 500)
            time.sleep(0.5)
    elif sys == 'Darwin':
        for _ in range(5):
            os.system('afplay /System/Library/Sounds/Ping.aiff')
        os.system('say "Wake up! Alarm!"')
    else:
        if os.system('paplay /usr/share/sounds/alsa/Front_Center.wav 2>/dev/null') != 0:
            if os.system('aplay /usr/share/sounds/alsa/Front_Center.wav 2>/dev/null') != 0:
                os.system('spd-say "Wake up" 2>/dev/null || echo -ne "\\a"')

if __name__ == "__main__":
    set_alarm()
