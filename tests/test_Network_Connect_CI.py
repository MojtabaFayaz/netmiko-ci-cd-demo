import Network_Connect_CI


def test_main_exists():
    assert callable(Network_Connect_CI.main)

# import json
# from unittest.mock import patch

# import Network_Connect_CI


# def test_successful_connection(monkeypatch, tmp_path):
#     monkeypatch.chdir(tmp_path)
#     monkeypatch.setenv("NETMIKO_USERNAME", "test_user")
#     monkeypatch.setenv("NETMIKO_PASSWORD", "test_password")
#     monkeypatch.setenv("APPLY_CHANGES", "no")

#     devices = [
#         {
#             "device_type": "cisco_nxos",
#             "host": "192.0.2.1"
#         }
#     ]

#     (tmp_path / "devices.json").write_text(json.dumps(devices))

#     with patch("Network_Connect_CI.ConnectHandler") as mock_connect:
#         connection = mock_connect.return_value
#         connection.send_command.return_value = "SNMP configuration"

#         Network_Connect_CI.main()

#         mock_connect.assert_called_once_with(
#             device_type="cisco_nxos",
#             host="192.0.2.1",
#             username="test_user",
#             password="test_password"
#         )

#         assert connection.send_command.call_count == 2
#         connection.send_config_set.assert_not_called()
#         connection.disconnect.assert_called_once()
