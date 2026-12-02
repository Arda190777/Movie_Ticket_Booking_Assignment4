
from drivers.booking_driver import BookingDriver


def test_successful_booking():
    # Given
    driver = BookingDriver()
    driver.create_movie("The Batman", 20)
    driver.create_customer("John", 25)

    # When
    driver.book_tickets(2)

    # Then
    assert driver.booking_successful() is True
    assert driver.remaining_seats() == 18


def test_minimum_valid_age():
    # Given
    driver = BookingDriver()
    driver.create_movie("The Batman", 10)
    driver.create_customer("John", 13)

    # When
    driver.book_tickets(1)

    # Then
    assert driver.booking_successful() is True
    assert driver.remaining_seats() == 9


def test_booking_all_seats():
    # Given
    driver = BookingDriver()
    driver.create_movie("The Batman", 5)
    driver.create_customer("John", 20)

    # When
    driver.book_tickets(5)

    # Then
    assert driver.booking_successful() is True
    assert driver.remaining_seats() == 0


def test_underage_customer():
    # Given
    driver = BookingDriver()
    driver.create_movie("The Batman", 20)
    driver.create_customer("John", 12)

    # When
    driver.book_tickets(2)

    # Then
    assert driver.booking_successful() is False
    assert driver.get_message() == "Customer does not meet age requirement"
    assert driver.remaining_seats() == 20


def test_zero_tickets():
    # Given
    driver = BookingDriver()
    driver.create_movie("The Batman", 20)
    driver.create_customer("John", 25)

    # When
    driver.book_tickets(0)

    # Then
    assert driver.booking_successful() is False
    assert driver.get_message() == "Invalid ticket quantity"
    assert driver.remaining_seats() == 20


def test_negative_tickets():
    # Given
    driver = BookingDriver()
    driver.create_movie("The Batman", 20)
    driver.create_customer("John", 25)

    # When
    driver.book_tickets(-1)

    # Then
    assert driver.booking_successful() is False
    assert driver.get_message() == "Invalid ticket quantity"
    assert driver.remaining_seats() == 20


def test_insufficient_seats():
    # Given
    driver = BookingDriver()
    driver.create_movie("The Batman", 3)
    driver.create_customer("John", 25)

    # When
    driver.book_tickets(4)

    # Then
    assert driver.booking_successful() is False
    assert driver.get_message() == "Not enough seats available"
    assert driver.remaining_seats() == 3


def test_sold_out_movie():
    # Given
    driver = BookingDriver()
    driver.create_movie("The Batman", 0)
    driver.create_customer("John", 25)

    # When
    driver.book_tickets(1)

    # Then
    assert driver.booking_successful() is False
    assert driver.get_message() == "Movie sold out"
    assert driver.remaining_seats() == 0


def test_booking_after_selling_out():
    # Given
    driver = BookingDriver()
    driver.create_movie("The Batman", 2)
    driver.create_customer("John", 25)

    # When
    driver.book_tickets(2)

    # Then
    assert driver.booking_successful() is True
    assert driver.remaining_seats() == 0

    # When
    driver.book_tickets(1)

    # Then
    assert driver.booking_successful() is False
    assert driver.get_message() == "Movie sold out"
    assert driver.remaining_seats() == 0
