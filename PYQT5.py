import os
from dotenv import load_dotenv

load_dotenv()

import sys
import requests
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel,QLineEdit , QPushButton , QVBoxLayout)


from PyQt5.QtCore import Qt

class WeatherApp(QWidget):
    def __init__(self) :
        super().__init__()
        self.city_label = QLabel("Enter city name", self)
        self.city_input = QLineEdit(self)
        self.get_Weather_button = QPushButton("get weather" , self)
        self.temperature_label = QLabel(self)
        self.description_label = QLabel(self)
        self.initUI()


    def initUI(self):
        self.setWindowTitle("weather app")

        vbox = QVBoxLayout()

        vbox.addWidget (self.city_label)
        vbox.addWidget (self.city_input)
        vbox.addWidget (self.get_Weather_button)
        vbox.addWidget (self.temperature_label)
        vbox.addWidget (self.description_label)


        self.setLayout(vbox)


        self.city_label.setAlignment(Qt.AlignCenter)
        self.city_input.setAlignment(Qt.AlignCenter)
        self.temperature_label.setAlignment(Qt.AlignCenter)
        self.description_label.setAlignment(Qt.AlignCenter)

        self.city_label.setObjectName("city_label")
        self.city_input.setObjectName("city_input")
        self.get_Weather_button.setObjectName("get_Weather_button")
        self.temperature_label.setObjectName("temperature_label")
        self.description_label.setObjectName("description_label")

        self.setStyleSheet("""
            QLabel,QPushButton{
                font-family : arial
            }
            QLabel#city_label{
                font-size: 40px;
                font-style : italic;
            }
            QLineEdit#city_input{
                font-size: 40px;
            }
            QPushButton#get_Weather_button{
                font-size: 30px;
                font-weight:bold;
            }
            QLabel#temperature_label{
                font-size:80px;
                font-family: calibri;
            }
            QLabel#description_label{
                font-size: 30px;

            }
            


        """)

        self.get_Weather_button.clicked.connect(self.get_weather)



    def get_weather(self):

        api_key =  os.getenv("API_KEY")
        city = self.city_input.text()
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"

        try:

            response = requests.get(url)
            response.raise_for_status()
            data = response.json()
            

            if data["cod"] == 200:
                self.displayweather(data)

        except requests.exceptions.HTTPError as http_error:
            match response.status_code:
                case 400:
                    self.display_error("bad request \n check input")
                case 401:
                    self.display_error("unauthorised request \n api key invalid")
                case 403:
                    self.display_error("forbidden \n acccess is denied")
                case 404:
                    self.display_error("city not found \n check input")
                case 500:
                    self.display_error("server error\n try again later")
                case 502:
                    self.display_error("bad gateway \n invalid server reponse")
                case 503:
                    self.display_error("service unavailable \n server down")
                case 504:
                    self.display_error("timeout \n server unresponsive")
                case _:
                    self.display_error("http error occured \n {http_error}")

        except requests.exceptions.RequestException as req_error:
            self.display_error(f"request error\n{req_error}")

    def display_error(self, message):
        self.temperature_label.setStyleSheet("font-size : 30px")
        self.temperature_label.setText(message)


    def displayweather(self,data):
        temp_k = data["main"]["temp"]
        temp_c = round(temp_k - 273.15, 2)
        desc = data["weather"][0]["description"]
        
        self.temperature_label.setStyleSheet("font-size : 75px")
        self.temperature_label.setText(f"{temp_c }°C")
        self.description_label.setText(desc)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    weather_app = WeatherApp()
    weather_app.show()
    sys.exit(app.exec_())