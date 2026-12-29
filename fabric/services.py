from os import sep
import subprocess, threading
from typing import Callable
from gi.repository import GLib # type: ignore
from fabric.utils import logger, invoke_repeater
from fabric import Fabricator
from fabric.notifications import Notification, Notifications

### music class!
# info:
# callbacks signature: callback(formatted: str, artist: str, name: str)

class AudioService():
    PLAYERCTL_FORMAT = "{{artist}} – {{trunc(title,25)}}"

    def __init__(self,) -> None:
        self.music_name = ""
        self.music_artist = ""
        self.formatted = "Nothing playing"

        # what does playerctl take to format
        
        # separator to set the 3 variables
        # by default its an em-dash ( – ), not a hyphen
        self.separator = "–"

        self.callbacks: list[Callable] = []

        init_info = subprocess.run(["playerctl", "metadata", "--format", self.PLAYERCTL_FORMAT,], capture_output=True, text=True)
        if init_info.returncode == 0: self._update_info(init_info.stdout.rstrip("\n"))
        for callback in self.callbacks.copy():
                            GLib.idle_add(callback, self.formatted, self.music_artist, self.music_name)

        #tracker
        def worker():
            while True:
                proc = subprocess.Popen(
                    ["playerctl", "--follow", "metadata", "--format", self.PLAYERCTL_FORMAT,],
                    stdout=subprocess.PIPE,
                    stderr=subprocess.DEVNULL,
                    text=True,
                    bufsize=1,
                )
    
                if proc.stdout:
                    for line in proc.stdout:
                        self._update_info(line.rstrip("\n"))
                        for callback in self.callbacks.copy():
                            GLib.idle_add(callback, self.formatted, self.music_artist, self.music_name)
    
        self._thread = threading.Thread(target=worker, daemon=True)

        return self._thread.start()

    def _update_info(self, formatted: str):
        """update music info and state in AudioService"""

        # in this case, by default its using the string left of separator is artist
        # and right of separator is music name, hence [0] and [1], switch accordingly

        if formatted == "": 
            self.music_artist = "" 
            self.music_name = "" 
            self.formatted = "Nothing playing" 
            return 

        self.formatted = formatted

        splitted = formatted.split(self.separator, 1)
        if len(splitted) == 2:
            self.music_artist = splitted[0].strip()
            self.music_name = splitted[1].strip()
        else:
            self.music_artist = ""
            self.music_name = ""
            

    def add_callback(self, callback_fn: Callable):
        """add callback when music metadata updates"""
        if not callable(callback_fn):
            logger.error(
                f"[services.py/AudioService] are you fucking serious, {getattr(callback_fn, '__name__', repr(callback_fn))!r} "
                "is not even callable :("
            )
        self.callbacks.append(callback_fn)\
    
    @staticmethod
    def _call_playerctl(cmd: str):
        """call playerctl with `cmd` as the command"""
        try: subprocess.run(["playerctl", cmd], check=True)
        except subprocess.CalledProcessError: logger.error(f"[services.py/AudioService] playerctl (cmd: {cmd}) failed.")
        except FileNotFoundError: logger.warning("[services.py/AudioService] playerctl isn't installed.")

    def play_pause(self):
        """toggles play and pause"""
        self._call_playerctl("play-pause")

    def previous(self):
        """change to previous song or restart song (depends on player)"""
        self._call_playerctl("previous")

    def next(self):
        """advance to next song"""
        self._call_playerctl("next")


    @staticmethod
    def _call_wpctl(arguments: list[str]) -> str:
        """call wpctl with `arguments` as.. arguments."""
        try: 
            r = subprocess.run(
                    ["wpctl"] + arguments, 
                    check=True, capture_output = True, text=True
            )
            return r.stdout.strip()
        except subprocess.CalledProcessError as e: 
            logger.error(f"[services.py/AudioService] wpctl (with args: {' '.join(arguments)}) failed. (stderr: {e.stderr.strip()})")
            return ""
        except FileNotFoundError: 
            logger.warning(f"[services.py/AudioService] wpctl doesnt even exist")
            return ""

    def set_volume(self, value: float | int, relative: bool = False):
        """(pipewire) turn up the volume of the (current) default audio sink; `int` if percentage, `float` if normalized"""
        percent = abs(value) * (1 if isinstance(value, float) else 100)
        sign = ("+" if value >= 0 else "-") if relative else ""
        self._call_wpctl(["set-volume", "@DEFAULT_AUDIO_SINK@", f"{percent}%{sign}"])

    def get_volume(self, normalized: bool = False) -> tuple[int | float, bool]:
        """
        (pipewire) get volume of the (current) default audio sink; 
        `int` if percentage, `float` if normalized, `bool` means muted or not; 
        ret type: `(int | float, bool)` ;; `(0.0, True)` maybe means error...
        """

        output = self._call_wpctl(["get-volume", "@DEFAULT_AUDIO_SINK@"])
        if output == "": return (0.0 if normalized else 0, True)
        output = output.split(": ")[1].split()
        return (float(output[0]) if normalized else round(float(output[0])*100), 
                True if len(output) == 2 and output[1] == "[MUTED]" else False)



# variable singleton
audio_service: AudioService = AudioService()

### end of music class

### notifications class!
# info:
## callback signature: callback (action: str["added" | "removed" (will add later)], notification: Notification | None)

class NotificationService():
    def __init__(self,) -> None:
        self.callbacks: list[Callable] = []
        self._service = Notifications()

        def _on_notif_added(notification_id: int):
            ntfcn = self._service.get_notification_from_id(notification_id)
            for callback in self.callbacks.copy():
                GLib.idle_add(callback, "added", ntfcn)

        self._service.connect("notification_added", _on_notif_added)

        


         


notification_service: NotificationService = NotificationService()
