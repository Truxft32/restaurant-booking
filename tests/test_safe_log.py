from booking.safe_log import mask


def test_mask_phone():
    assert mask("Бронь: +77001234567") == "Бронь: +7******4567"


def test_mask_keeps_text():
    assert mask("Стол 4, гостей 3") == "Стол 4, гостей 3"
