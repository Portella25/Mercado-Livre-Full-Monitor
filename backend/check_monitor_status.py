from core.monitor import monitor

if __name__ == '__main__':
    status = monitor.get_status()
    print(f"Status do monitoramento: {status}")