"""Журнал без персональных данных гостей."""
import logging
import re

PHONE = re.compile(r"\+?7\d{6}(\d{4})")


def mask(text):
    return PHONE.sub(lambda m: "+7******" + m.group(1), str(text))


class MaskFilter(logging.Filter):
    def filter(self, record):
        record.msg = mask(record.msg)
        record.args = tuple(mask(a) for a in record.args) if record.args else record.args
        return True


def get_logger(name="booking"):
    log = logging.getLogger(name)
    if not log.handlers:
        h = logging.StreamHandler()
        h.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s", "%H:%M:%S"))
        h.addFilter(MaskFilter())
        log.addHandler(h)
        log.setLevel(logging.INFO)
    return log
