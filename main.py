import requests
from network import WLAN, STA_IF
from socket import socket, getaddrinfo, AF_INET, SOCK_DGRAM
from time import sleep
from machine import Pin, reset
from servo import Servo
import json

ssid = ""
password = ""

my_servo = Servo(pin_id=16)

def connect():
    wlan = WLAN(STA_IF)
    wlan.active(True)
    wlan.connect(ssid, password)
    
    while not wlan.isconnected():
        print("Waiting for connection")
        sleep(1)
    IP = wlan.ifconfig()[0]
    print("Connected. IP:", IP)
    return IP

def open_socket(ip):
    address = (ip, 80)
    connection = socket()
    connection.bind(address)
    connection.listen(1)
    
    return connection

def get_client_ip():
    udp = socket(AF_INET, SOCK_DGRAM)
    udp.connect(("8.8.8.8", 80)) 
    ip_address = udp.getsockname()[0]
    udp.close()
    return ip_address
    
def web_json(door, angle):
    data = {
        "door": door,
        "angle": angle
    }
    return json.dumps(data)

def log_to_text(message):
    with open('log.txt', 'a') as file:
        file.write(message + '\n')

def log_to_json(log_data):
    with open('log.json', 'a') as file:
        json.dump(log_data, file)
        file.write('\n')

def serve(connection):
    door = ""
    angle = 0.0
    while True:
        try:
            client, addr = connection.accept()
            print("New connection from:", addr[0])
            request = client.recv(1024)
            request = str(request)
            request = request.split()[1]
            print(request)
        except IndexError:
            pass
        
        if request == '/open' or request == '/open?':
            my_servo.write(0)
            door = "open"
            angle = 0.0
        elif request == '/close' or request == '/close?':
            my_servo.write(180)
            door = "close"
            angle = 180.0
        
        log_message = f"Door: {door}, Angle: {angle}, Client IP: {addr[0]}"
        log_to_text(log_message)  # for saving txt file
        
        log_data = {"door": door, "angle": angle, "client_ip": addr[0]}
        log_to_json(log_data)  # for saving json file
        
        client.send(web_json(door, angle).encode())
        client.close()

def fetch_api():
    try:
        response = requests.get('https://192.168.1.147/api/data.json')
        if response.status_code == 200:
            print("API Data:")
            print(response.json())  # for printing fetched data
        else:
            print(f"Failed to fetch API data. Status code: {response.status_code}")
    except Exception as e:
        print(f"An error occurred while fetching API data: {e}")

try:
    ip = connect()
    connection = open_socket(ip)
    serve(connection)
    fetch_api()
    
except KeyboardInterrupt:
    reset() 