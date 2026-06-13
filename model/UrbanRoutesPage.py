from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.common.keys import Keys


class UrbanRoutesPage:

    def __init__(self, driver):
        self.driver = driver

    # elementos

    # Direcciones
    from_field = (By.ID, 'from')
    to_field = (By.ID, 'to')

    # Pedir taxi
    pedir_taxi_button = (By.CSS_SELECTOR, '.button.round')

    # Tarifa Comfort
    comfort_text = (By.XPATH, '//div[text()="Comfort"]')
    tariff_active = (By.CSS_SELECTOR, 'div.tcard.active .tcard-title')

    # Teléfono
    phone_number_button = (By.CLASS_NAME, 'np-text')
    siguiente_button = (By.XPATH, '//button[text()="Siguiente"]')
    phone_number_field = (By.ID, 'phone')
    phone_code_field = (By.ID, 'code')
    phone_code_confirm_button = (By.XPATH, '//button[text()="Confirmar"]')

    # Método de pago
    efectivo_text = (By.CLASS_NAME, 'pp-value-text')
    agregar_tarjeta_text = (By.XPATH, '//div[@class="pp-title" and text() = "Agregar tarjeta"]')
    card_number_field = (By.ID, 'number')
    card_code_field = (By.NAME, 'code')
    agregar_button = (By.XPATH, '//button[text()="Agregar"]')
    close_button = (By.XPATH, '//div[@class="section active"]//button[@class="close-button section-close"]')

    # Mensaje
    message_field = (By.ID, 'comment')

    # Manta y pañuelos
    checkbox = (By.CLASS_NAME, 'switch-input')
    slider = (By.CSS_SELECTOR, 'div.r-sw-container div.r-sw div.switch > span.slider.round')

    # Helados
    ice_creams_plus = (By.XPATH, '//div[text()="+"]')
    count_text = (By.CLASS_NAME, 'counter-value')

    # Modal pedir taxi
    pedir_taxi_modal_button = (By.CLASS_NAME, 'smart-button')
    modal = (By.XPATH, '//div[text()="Buscar automóvil"]')

    # 1.Configurar la dirección (esta parte se ha escrito para ti como ejemplo).

    def get_from(self):  # obtiene el elemento from
        return WebDriverWait(self.driver, 5).until(ec.visibility_of_element_located(self.from_field)).get_property(
            'value')

    def get_to(self):  # obtiene el elemento to
        return WebDriverWait(self.driver, 5).until(ec.visibility_of_element_located(self.to_field)).get_property(
            'value')

    def set_route(self, from_field, to_field):  # Escribe las direcciones en los elemento from and to
        WebDriverWait(self.driver, 5).until(ec.visibility_of_element_located(self.from_field)).send_keys(
            from_field)  # East 2nd Street, 601
        WebDriverWait(self.driver, 5).until(ec.visibility_of_element_located(self.to_field)).send_keys(
            to_field)  # 1300 1st St

    def on_click_pedir_taxi(self):
        WebDriverWait(self.driver, 5).until(
            ec.element_to_be_clickable(self.pedir_taxi_button)).click()  # hace click al botón pedir taxi

    # 2. Seleccionar la tarifa Comfort.
    def get_tariff_active(self):
        return WebDriverWait(self.driver, 5).until(
            ec.visibility_of_element_located(self.tariff_active)).text  # regresa el elemento seleccionado

    def select_tariff(self):
        WebDriverWait(self.driver, 5).until(
            ec.visibility_of_element_located(self.comfort_text)).click()  # Selecciona la tarifa Comfort

    # 3. Rellenar el número de teléfono.
    def get_phone_number(self):
        return WebDriverWait(self.driver, 5).until(
            ec.visibility_of_element_located(self.phone_number_field)).get_property(
            'value')  # regresa el valor del campo phone number >> +1 123 123 12 12

    def fill_phone_number(self, phone):
        WebDriverWait(self.driver, 5).until(
            ec.element_to_be_clickable(self.phone_number_button)).click()  # hace click en el botón Número de teléfono
        WebDriverWait(self.driver, 5).until(ec.visibility_of_element_located(self.phone_number_field)).send_keys(
            phone)  # escribe +1 123 123 12 12 en el campo número de teléfono

    def on_click_siguiente(self):
        WebDriverWait(self.driver, 5).until(ec.element_to_be_clickable(self.siguiente_button)).click()

    def get_phone_code(self):
        return WebDriverWait(self.driver, 5).until(
            ec.visibility_of_element_located(self.phone_code_field)).get_property(
            'value')  # regresa el valor del campo phone code >> 2310

    def fill_phone_code(self, code):
        WebDriverWait(self.driver, 5).until(ec.visibility_of_element_located(self.phone_code_field)).send_keys(
            code)  # escribe el código >> 2310 en el campo phone code

    def on_click_confirmar(self):
        WebDriverWait(self.driver, 5).until(
            ec.element_to_be_clickable(self.phone_code_confirm_button)).click()  # hace click en el botón Confirmar

    # 4. Agregar una tarjeta de crédito
    def get_card_number(self):
        return WebDriverWait(self.driver, 5).until(
            ec.visibility_of_element_located(self.card_number_field)).get_property('value')

    def get_card_code(self):
        return WebDriverWait(self.driver, 5).until(ec.visibility_of_element_located(self.card_code_field)).get_property(
            'value')

    def add_credit_card(self, card, code):
        WebDriverWait(self.driver, 5).until(
            ec.visibility_of_element_located(self.efectivo_text)).click()  # hace click en método de pago
        WebDriverWait(self.driver, 5).until(
            ec.visibility_of_element_located(self.agregar_tarjeta_text)).click()  # hace click en agregar tarjeta
        WebDriverWait(self.driver, 5).until(ec.visibility_of_element_located(self.card_number_field)).send_keys(
            card)  # escribe 1234 5678 9100 en el campo número de tarjeta
        WebDriverWait(self.driver, 5).until(ec.visibility_of_element_located(self.card_code_field)).send_keys(
            code)  # escribe 111 en el campo código de la tarjeta
        WebDriverWait(self.driver, 5).until(ec.visibility_of_element_located(self.card_code_field)).send_keys(
            Keys.TAB)  # cambia el foco

    def on_click_agregar_and_close(self):
        WebDriverWait(self.driver, 5).until(ec.element_to_be_clickable(self.agregar_button)).click()
        WebDriverWait(self.driver, 5).until(ec.presence_of_all_elements_located(self.close_button))[
            1].click()  # cierra el modal de método de pago

    # 5. Escribir un mensaje para el controlador.
    def get_message(self):
        return WebDriverWait(self.driver, 5).until(ec.visibility_of_element_located(self.message_field)).get_property(
            'value')  # regresa el mensaje para el conductor

    def write_message_for_driver(self, message):
        WebDriverWait(self.driver, 5).until(ec.visibility_of_element_located(self.message_field)).send_keys(
            message)  # escribe el mensaje para el conductor en el campo de mensaje

    # 6. Pedir una manta y pañuelos.
    def get_active_checkbox(self):
        return WebDriverWait(self.driver, 5).until(ec.presence_of_all_elements_located(self.checkbox))[0].get_property(
            'checked')  # retorna el valor True o False según su estado actual

    def ask_blanket_and_handkerchiefs(self):
        WebDriverWait(self.driver, 5).until(
            ec.presence_of_element_located(self.slider)).click()  # hace click en el checkbox

    # 7. Pedir 2 helados.
    def get_count(self):
        return WebDriverWait(self.driver, 5).until(ec.visibility_of_element_located(self.count_text)).text

    def aks_two_ice_creams(self, count):
        for n in range(count):
            WebDriverWait(self.driver, 5).until(ec.visibility_of_all_elements_located(self.ice_creams_plus))[
                0].click()  # hace click 2 veces para aumentar el contador

    # 8. Aparece el modal para buscar un taxi.
    def get_modal(self):
        return WebDriverWait(self.driver, 5).until(ec.visibility_of_element_located(self.modal)).text

    def option_to_search_taxi(self):
        WebDriverWait(self.driver, 5).until(
            ec.element_to_be_clickable(self.pedir_taxi_modal_button)).click()  # hace click en el botón pedir taxi