import time
from data import data as data
from utils import retrive_phone_code
from model.UrbanRoutesPage import UrbanRoutesPage as UrbanRoutesPage
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service


class TestUrbanRoutes:
    driver = None

    @classmethod
    def setup_class(cls):
        options = Options()
        options.set_capability("goog:loggingPrefs", {"performance": "ALL"})
        cls.driver = webdriver.Chrome(service=Service(), options=options)
        cls.driver.get(data.urban_routes_url)
        cls.urban_routes = UrbanRoutesPage(cls.driver)

    # 1. Configurar la dirección:
    def test_set_route(self):
        address_from = data.address_from
        address_to = data.address_to
        self.urban_routes.set_route(address_from, address_to)
        assert self.urban_routes.get_from() == address_from
        assert self.urban_routes.get_to() == address_to
        self.urban_routes.on_click_pedir_taxi()

    # 2. Seleccionar la tarifa Comfort:
    def test_select_tariff(self):
        self.urban_routes.select_tariff()
        assert self.urban_routes.get_tariff_active() == 'Comfort'

    # 3. Rellenar el número de teléfono:
    def test_fill_phone_number(self):
        phone_number = data.phone_number
        self.urban_routes.fill_phone_number(phone=phone_number)
        assert self.urban_routes.get_phone_number() == phone_number
        self.urban_routes.on_click_siguiente()
        code = retrive_phone_code.retrieve_phone_code(self.driver)
        self.urban_routes.fill_phone_code(code=code)
        assert self.urban_routes.get_phone_code() == code
        self.urban_routes.on_click_confirmar()

    # 4. Agregar una tarjeta de crédito:
    def test_add_credit_card(self):
        card_number = data.card_number
        card_code = data.card_code
        self.urban_routes.add_credit_card(card=card_number, code=card_code)
        assert self.urban_routes.get_card_number() == card_number
        assert self.urban_routes.get_card_code() == card_code
        self.urban_routes.on_click_agregar_and_close()

    # 5. Escribir un mensaje para el controlador:
    def test_write_message_for_driver(self):
        message = data.message_for_driver
        self.urban_routes.write_message_for_driver(message=message)
        assert self.urban_routes.get_message() == message

    # 6. Pedir una manta y pañuelos:
    def test_ask_blanket_and_handkerchiefs(self):
        self.urban_routes.ask_blanket_and_handkerchiefs()
        assert self.urban_routes.get_active_checkbox() != False

    # 7. Pedir 2 helados:
    def test_aks_two_ice_creams(self):
        n = 2
        self.urban_routes.aks_two_ice_creams(count=n)
        assert self.urban_routes.get_count() == str(n)

    # 8. Aparece el modal para buscar un taxi.
    def test_option_to_search_taxi(self):
        self.urban_routes.option_to_search_taxi()
        assert self.urban_routes.get_modal() == 'Buscar automóvil'

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()

