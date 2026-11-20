import pytest
from faker import Faker

from models.contact import Contact
from pages.add_contact_page import ContactPage


fake = Faker()


def create_contact():
    return Contact(
        name=fake.first_name(),
        last_name=fake.last_name(),
        phone=fake.numerify("05#########"),
        email=fake.email(),
        address=fake.street_address(),
        description=fake.sentence(nb_words=2)
    )


@pytest.mark.parametrize(
    "field, invalid_value",
    [
        ("name", ""),
        ("last_name", ""),
        ("phone", ""),
        ("email", ""),
        ("email", "invalid-email"),
    ],
    ids=[
        "empty_name",
        "empty_last_name",
        "empty_phone",
        "empty_email",
        "invalid_email",
    ]
)
def test_add_contact_negative(authenticated, field, invalid_value):
    contact_page = ContactPage(authenticated)

    contact = create_contact()

    setattr(contact, field, invalid_value)

    contact_page.open_contact_form()
    contact_page.fill_contact_form(contact)
    contact_page.submit_contact()

    assert contact_page.is_contact_form_open(), (
        f"Contact form was closed after submitting invalid {field}"
    )
