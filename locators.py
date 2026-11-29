from selenium.webdriver.common.by import By


class Locators:
    # Шапка сайта
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']")  # Кнопка Конструктор в шапке
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//p[text()='Личный Кабинет']")  # Кнопка Личный Кабинет в шапке
    LOGO = (By.XPATH, "//div[contains(@class,'AppHeader_header__logo')]")  # Логотип Stellar Burgers

    # Главная страница
    CONSTRUCTOR_TITLE = (By.XPATH, "//h1[text()='Соберите бургер']")  # Заголовок Соберите бургер
    LOGIN_TO_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Войти в аккаунт']")  # Кнопка «Войти в аккаунт» на главной
    ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")  # Кнопка Оформить заказ
    BUNS_TAB = (By.XPATH, "//span[text()='Булки']/parent::div")  # Вкладка Булки
    SAUCES_TAB = (By.XPATH, "//span[text()='Соусы']/parent::div")  # Вкладка Соусы
    FILLINGS_TAB = (By.XPATH, "//span[text()='Начинки']/parent::div")  # Вкладка Начинки
    CURRENT_TAB = (By.XPATH, "//div[contains(@class,'tab_tab_type_current')]")  # Выбранная вкладка конструктора

    # Поля форм 
    NAME_INPUT = (By.XPATH, "//label[text()='Имя']/following-sibling::input")  # Поле Имя
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")  # Поле Email
    PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")  # Поле Пароль

    # Страница регистрации 
    REGISTER_BUTTON = (By.XPATH, "//button[text()='Зарегистрироваться']")  # Кнопка Зарегистрироваться
    PASSWORD_ERROR = (By.XPATH, "//p[text()='Некорректный пароль']")  # Ошибка Некорректный пароль

    # Страница входа 
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")  # Кнопка Войти
    REGISTER_LINK = (By.XPATH, "//a[text()='Зарегистрироваться']")  # Ссылка Зарегистрироваться
    FORGOT_PASSWORD_LINK = (By.XPATH, "//a[text()='Восстановить пароль']")  # Ссылка Восстановить пароль

    # Формы регистрации и восстановления пароля
    LOGIN_LINK = (By.XPATH, "//a[text()='Войти']")  # Ссылка «Войти»

    # Личный кабинет 
    PROFILE_LINK = (By.XPATH, "//a[text()='Профиль']")  # Ссылка «Профиль»
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")  # Кнопка «Выход»