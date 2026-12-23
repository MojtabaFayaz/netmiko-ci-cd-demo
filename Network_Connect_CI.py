
import json
import os

from netmiko import ConnectHandler
from netmiko.exceptions import NetmikoAuthenticationException, NetmikoTimeoutException


def main():
    username = os.environ["NETMIKO_USERNAME"]
    password = os.environ["NETMIKO_PASSWORD"]
    
    with open("devices.json", "r") as file:
        devices = json.load(file)
    
    apply_changes = os.getenv("APPLY_CHANGES", "no")
    
    for device in devices:
        device["username"] = username
        device["password"] = password
        host = device["host"]
        connection = None
    
        try:
            connection = ConnectHandler(**device)
            print(f"Connected to {host}")
    
            # Pre-check
            pre_check = connection.send_command(
                "show running-config | i snmp-server"
            )
    
            with open(f"{host}_precheck.txt", "w") as file:
                file.write(pre_check)
    
            # SNMP configuration
            if apply_changes.lower() == "yes":
                connection.send_config_set([
                    "snmp-server community DEMO_RO group network-operator",
                    "snmp-server host 192.0.2.10 traps version 2c DEMO_RO",
                    "snmp-server enable traps link"
                ])
    
            # Post-check
            post_check = connection.send_command(
                "show running-config | i snmp-server"
            )
    
            with open(f"{host}_postcheck.txt", "w") as file:
                file.write(post_check)
    
            # Verification
            if (
                "snmp-server community DEMO_RO group network-operator" in post_check
                and "snmp-server host 192.0.2.10 traps version 2c DEMO_RO" in post_check
                and "snmp-server enable traps link" in post_check
            ):
                print("SNMP configuration verified")
            else:
                print("SNMP verification failed")
    
        except NetmikoAuthenticationException:
            print(f"Authentication failed: {host}")
    
        except NetmikoTimeoutException:
            print(f"Connection timeout: {host}")
    
        finally:
            if connection:
                connection.disconnect()
        if __name__ == "__main__":
           main()
