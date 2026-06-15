import configparser

config = configparser.ConfigParser()
config.read("config/config.ini")


class ConfigReader:

    @staticmethod
    def get_base_url():
        return config.get("DEFAULT", "base_url")

    @staticmethod
    def get_username():
        return config.get("DEFAULT", "username")

    @staticmethod
    def get_password():
        return config.get("DEFAULT", "password")

    @staticmethod
    def get_browser():
        return config.get("DEFAULT", "browser")