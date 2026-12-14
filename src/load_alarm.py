import functools

import alarms
import clock
import services
import zone
from sims4.localization import LocalizationHelperTuning
from ui.ui_dialog_notification import UiDialogNotification

# Change this to adjust the delay (in real seconds at normal game speed).
DELAY_SECONDS = 30

_alarm_handle = None


def inject_to(target_object, target_function_name):
    """Wrap a game function so our code runs around the original."""
    def _wrap(new_function):
        original = getattr(target_object, target_function_name)

        @functools.wraps(original)
        def _wrapper(*args, **kwargs):
            return new_function(original, *args, **kwargs)

        setattr(target_object, target_function_name, _wrapper)
        return new_function
    return _wrap


def _on_alarm(_handle=None):
    """Runs once, DELAY_SECONDS after the zone finishes loading."""
    try:
        sim_info = services.active_sim_info()
        if sim_info is None:
            return
        notification = UiDialogNotification.TunableFactory().default(
            sim_info,
            text=lambda **_: LocalizationHelperTuning.get_raw_text(
                '{} seconds have passed since loading!'.format(DELAY_SECONDS)),
            title=lambda **_: LocalizationHelperTuning.get_raw_text('Alarm'),
        )
        notification.show_dialog()
    except Exception:
        pass  # never let a mod error crash the game


@inject_to(zone.Zone, 'on_loading_screen_animation_finished')
def start_load_alarm(original, self, *args, **kwargs):
    global _alarm_handle
    result = original(self, *args, **kwargs)
    try:
        # Cancel any leftover alarm (e.g. after travelling to another lot).
        if _alarm_handle is not None:
            alarms.cancel_alarm(_alarm_handle)
        _alarm_handle = alarms.add_alarm(
            self,
            clock.interval_in_real_seconds(DELAY_SECONDS),
            _on_alarm,
            repeating=False,
        )
    except Exception:
        pass
    return result
