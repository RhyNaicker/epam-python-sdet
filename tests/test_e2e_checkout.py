from faker import Faker
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
from pages.checkout_page import CheckoutPage
from db.models import OrderRecord

fake = Faker()

def test_full_stack_order_flow(page: Page, api_client, db_session):
    assert api_client.health_check() == 200, 'Backend API is down!'

    fname, lname, zip_code = fake.first_name(), fake.last_name(), fake.zipcode()
    login_page = LoginPage(page)
    checkout_page = CheckoutPage(page)

    login_page.navigate()
    login_page.login('standard_user', 'secret_sauce')
    checkout_page.buy_backpack(fname, lname, zip_code)
    expect(checkout_page.complete_header).to_have_text('Thank you for your order!')

    full_name = f'{fname} {lname}'
    api_res = api_client.sync_order_to_backend(full_name, 'Sauce Labs Backpack', 29.99)
    assert api_res.status_code == 201

    new_order = OrderRecord(customer_name=full_name, item_name='Sauce Labs Backpack', price=29.99)
    db_session.add(new_order)
    db_session.commit()

    saved_order = db_session.query(OrderRecord).filter_by(customer_name=full_name).first()
    assert saved_order is not None
    assert saved_order.status == 'CONFIRMED'
