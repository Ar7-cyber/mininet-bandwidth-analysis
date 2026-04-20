import os

def run():
    print("\nCleaning previous Mininet instances...")
    os.system("sudo mn -c")

    print("\nRunning Bandwidth Tests...")
    os.system("sudo python3 experiments/bandwidth_test.py")

    print("\nRunning Delay/Loss Tests...")
    os.system("sudo python3 experiments/delay_loss_test.py")

if __name__ == "__main__":
    run()
